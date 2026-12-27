"""Criterion 2's side-by-side, and the passive simulators it runs.

Arithmetic tests read a TOY god (every number chosen so the hand computation
is one line) or the files frozen in `fixtures/frozen/side_by_side/` on
2026-11-02 (items, Medusa and her Conquest note at Open Beta 46). Never
regenerate those to make a test pass. The invariants at the bottom read the
live data.
"""
import ast
import json
import math
from datetime import date
from pathlib import Path

import pytest

from smite import aspect_matches, combat, passive_sim as ps, recommend, side_by_side as sbs

FROZEN = Path(__file__).resolve().parent / "fixtures" / "frozen" / "side_by_side"
PIPELINE = Path(__file__).resolve().parents[1]


def frozen_items():
    return {it["name"]: it for it in json.loads((FROZEN / "items.json").read_text(encoding="utf-8"))}


def toy_god(abilities=(), melee=False, attack_speed=1.0):
    """Level-20 attack power 0.81 x 100 = 81, no growth, 1.0 swings/s."""
    details = ["Damage Scaling: 100% Strength + 20% Intelligence + 100% Attack Damage",
               f"Range: {1.92 if melee else 8.8} meters"]
    return {"name": "Toy", "damage_type": "physical", "role": "Carry",
            "base_stats": {"health": {"base": 2000.0, "per_level": 0.0},
                           "physical_prot": {"base": 0.0, "per_level": 0.0},
                           "magical_prot": {"base": 0.0, "per_level": 0.0},
                           "attack_speed": {"base": attack_speed, "per_level": 0.0},
                           "attack_power": {"base": 100.0, "per_level": 0.0}},
            "abilities": [{"slot": "Basic Attack", "name": "Toy Basic Attack", "details": details}]
            + list(abilities)}


def toy_ability(name="Nuke", damage=100, cooldown=4, ult=False, scaling="50% Strength"):
    return {"slot": "Ultimate" if ult else "1", "name": name, "cooldown": [cooldown],
            "details": [f"Damage: {damage}", f"Damage Scaling: {scaling}"]}


def target(prot=0.0, base_health=2000.0, item_health=0.0, **kw):
    t = {"base_health": base_health, "item_health": item_health,
         "physical_prot": prot, "magical_prot": prot, "plating": 0.0, "dampening": 0.0}
    t.update(kw)
    t["max_health"] = t["base_health"] + t["item_health"]
    return t


def item(name, stats=None, passive="", cost=2500, tier=3):
    return {"name": name, "stats": stats or {"Strength": "10"}, "passive": passive,
            "cost": cost, "tier": tier}


def ctx(items, stats=None, stacks="full"):
    return ps.StatContext(items=items, stats=stats or dict(items), level=20, stacks=stacks)


# ── Stat hooks, hand-computed off each item's text ────────────────────────

def test_devourers_full_stacks_is_75_stacks_plus_the_evolution():
    assert ps._devourers(ctx({})) == {"Strength": 40.0, "Lifesteal %": 6.75, "Penetration": 5.0}
    assert ps._devourers(ctx({}, stacks="none")) == {}


def test_thebes_full_is_600_plus_100_health_and_ten_protections():
    assert ps._thebes(ctx({})) == {"Max Health": 700, "Physical Protection": 10.0,
                                   "Magical Protection": 10.0}


def test_book_of_thoth_reads_item_mana_and_its_own_stacks():
    # 350 item mana + 500 stack mana + 100 evolved = 950, at 7% = 66.5.
    assert ps._thoth_converts(ctx({"Max Mana": 350.0})) == {"Intelligence": pytest.approx(66.5)}
    # Unstacked: 350 at 5%.
    assert ps._thoth_converts(ctx({"Max Mana": 350.0}, stacks="none")) == {
        "Intelligence": pytest.approx(17.5)}


def test_transcendence_is_three_percent_with_no_evolved_increase():
    assert ps._transcendence_converts(ctx({"Max Mana": 250.0})) == {"Strength": pytest.approx(25.5)}
    assert ps._transcendence_grants(ctx({})) == {"Penetration": 10.0}


def test_nimble_ring_counts_whole_tens_of_intelligence():
    assert ps._nimble(ctx({}, {"Intelligence": 139.0})) == {"Attack Damage": 13.0, "Attack Speed %": 13.0}


def test_adaptive_takes_the_higher_printed_item_stat_and_strength_on_a_tie():
    g = ps._adaptive(30.0, 55.0)
    assert g(ctx({"Strength": 50.0, "Intelligence": 60.0})) == {"Intelligence": 55.0}
    assert g(ctx({"Strength": 60.0, "Intelligence": 60.0})) == {"Strength": 30.0}


def test_rod_of_tahuti_adds_a_quarter_of_item_intelligence_after_grants():
    real = {"Rod of Tahuti": item("Rod of Tahuti", {"Intelligence": "85"}),
            "Nimble Ring": item("Nimble Ring", {"Intelligence": "35"})}
    stats, _, _ = sbs.build_stats(list(real), real)
    # converts run in build order: Tahuti sees 120 -> +30 = 150; Nimble sees 150.
    assert stats["Intelligence"] == pytest.approx(150.0)
    assert stats["Attack Damage"] == pytest.approx(15.0)


# ── The clock ─────────────────────────────────────────────────────────────

def test_a_bare_swing_is_hand_computable():
    # 81 attack power, no items, 1.0/s, 0 protection: hits at t=0..9 -> 10 x 81.
    s = sbs.Sim(toy_god(), [], {}, target())
    assert s.run_window() == pytest.approx(810.0)


def test_mitigation_matches_combat_exactly_when_no_passive_adds_anything():
    s = sbs.Sim(toy_god(), [], {}, target(prot=70.0))
    expect = combat.damage_dealt(100.0, 70.0)
    assert s.mitigated(100.0, "physical", 0.0, kind="ability") == pytest.approx(expect)


def test_uncapped_penetration_stacks_past_the_cap():
    items = {"Pen": item("Pen", {"Penetration": "60%"})}
    s = sbs.Sim(toy_god(), ["Pen"], items, target(prot=100.0))
    # Capped at 40%, plus 20% uncapped -> 60% off 100 -> 40 protection.
    assert s.mitigated(100.0, "physical", 0.0, kind="proc", uncapped=0.20) == pytest.approx(100 * 100 / 140)


def test_abilities_recast_on_effective_cooldown_and_resolve_before_the_swing():
    god = toy_god([toy_ability(damage=100, cooldown=4)])
    s = sbs.Sim(god, [], {}, target())
    s.run_window()
    # Casts at 0, 4, 8 -> 3 x 100 (no Strength); 10 swings x 81.
    assert s.by_channel["ability"] == pytest.approx(300.0)
    assert s.by_channel["attack"] == pytest.approx(810.0)


def test_cooldown_rate_and_world_stone_shorten_the_clock():
    god = toy_god([toy_ability(cooldown=90, ult=True)])
    items = {"The World Stone": item("The World Stone", {"Cooldown Rate": "25"})}
    s = sbs.Sim(god, ["The World Stone"], items, target())
    assert s.rotation[0]["effective_cooldown"] == pytest.approx(90 * 0.75 * 100 / 125)


def test_burst_is_every_ability_once_then_one_swing():
    god = toy_god([toy_ability(damage=100), toy_ability(name="Two", damage=50)])
    assert sbs.Sim(god, [], {}, target(), window=None).run_burst() == pytest.approx(231.0)


# ── On-hit and on-ability passives through the clock ─────────────────────

def test_odysseus_reads_attack_damage_as_the_swing_and_hits_the_target_three_times():
    items = {"Odysseus' Bow": item("Odysseus' Bow", {"Attack Damage": "20"})}
    s = sbs.Sim(toy_god(), ["Odysseus' Bow"], items, target())
    s.run_window()
    # Swing = 81 attack power + 100% x 20 Attack Damage = 101. Swings 4 and 8
    # of 10, each 3 chain hits on the lone target of 15 + 0.6 x 101.
    assert s.by_item["Odysseus' Bow"] == pytest.approx(2 * 3 * (15 + 0.6 * 101))


def test_frozen_odysseus_text_and_value_on_medusa():
    """Frozen OB46 item text and Medusa: the proc is 15 + 60% of HER swing
    (81.564 attack power, no other stat), never 15 + 60% of a 0 stat."""
    items = frozen_items()
    text = items["Odysseus' Bow"]["passive"]
    assert "Every fourth Attack Hit" in text and "15 (+60% Attack Damage)" in text
    assert "Can hit the same target more than once" in text
    assert ps.ODYSSEUS_HITS_ON_TARGET == 3
    god = json.loads((FROZEN / "gods.json").read_text(encoding="utf-8"))["Medusa"]
    s = sbs.Sim(god, ["Odysseus' Bow"], items, target())
    assert s.attack_power == pytest.approx(81.564)
    assert s.attacks_per_second() == pytest.approx(1.8357, abs=1e-4)
    s.run_window()
    # 19 swings in 10s at 1.8357/s -> procs on swings 4, 8, 12, 16.
    assert s.by_item["Odysseus' Bow"] == pytest.approx(4 * 3 * (15 + 0.6 * 81.564))
    assert round(s.by_item["Odysseus' Bow"], 2) == 767.26


def test_silverbranch_arrows_count_whole_attacks_per_second():
    items = {"Silverbranch Bow": item("Silverbranch Bow", {"Attack Speed": "100%"})}
    s = sbs.Sim(toy_god(), ["Silverbranch Bow"], items, target())
    s.run_window()
    # 2.0/s -> 20 swings, every third -> 6 procs, 2 arrows x 25% x 81 each.
    assert s.by_item["Silverbranch Bow"] == pytest.approx(6 * 2 * 0.25 * 81.0)


def test_executioner_shred_lands_after_the_hit_and_caps_at_four():
    items = {"The Executioner": item("The Executioner", {"Attack Speed": "0%"})}
    s = sbs.Sim(toy_god(), ["The Executioner"], items, target(prot=100.0))
    s.run_window()
    # Adaptive +30 Strength -> swing 111. Hits see 0,1,2,3,4,4,... stacks of 7%.
    expect = sum(111.0 * 100 / (100 + 100 * (1 - 0.07 * min(k, 4)))  for k in range(10))
    assert s.by_channel["attack"] == pytest.approx(expect)


def test_soul_reaver_is_four_ticks_once_per_ability():
    god = toy_god([toy_ability(cooldown=4)])
    items = {"Soul Reaver": item("Soul Reaver", {"Intelligence": "0"})}
    t = target(base_health=2000.0, item_health=500.0)
    s = sbs.Sim(god, ["Soul Reaver"], items, t)
    s.run_window()
    assert s.by_item["Soul Reaver"] == pytest.approx(4 * (0.012 * 2000 + 0.03 * 500))


def test_heartseeker_is_two_percent_of_strength_as_percent_max_health():
    god = toy_god([toy_ability(cooldown=100)])
    items = {"Heartseeker": item("Heartseeker", {"Strength": "100"})}
    s = sbs.Sim(god, ["Heartseeker"], items, target(base_health=3000.0), window=None)
    s.run_burst()
    assert s.by_item["Heartseeker"] == pytest.approx(0.02 * 100 / 100 * 3000)


def test_shattering_is_shared_and_fires_once_per_ten_seconds():
    god = toy_god([toy_ability(damage=100, cooldown=4, scaling="0% Strength")])
    items = {"Titan's Bane": item("Titan's Bane", {"Strength": "0"}),
             "Obsidian Shard": item("Obsidian Shard", {"Intelligence": "0"})}
    s = sbs.Sim(god, list(items), items, target(prot=100.0))
    s.run_window()
    # Casts at 0, 4, 8; only the first gets 20% -> 80 protection.
    assert s.by_channel["ability"] == pytest.approx(100 * 100 / 180 + 2 * 50.0)


def test_tyrfing_caps_at_six_stacks_at_level_twenty():
    items = {"Tyrfing": item("Tyrfing", {"Strength": "0"})}
    s = sbs.Sim(toy_god(), ["Tyrfing"], items, target())
    s.run_window()
    assert s.by_item["Tyrfing"] == pytest.approx(sum(15 + 15 * min(k, 6) for k in range(10)))


def test_hydra_reads_melee_from_the_scraped_range():
    god = toy_god([toy_ability(cooldown=100, scaling="0% Strength")], melee=True)
    items = {"Hydra's Lament": item("Hydra's Lament", {"Strength": "0"})}
    s = sbs.Sim(god, list(items), items, target(), window=None)
    s.run_burst()
    assert s.by_channel["attack"] == pytest.approx(81.0 * 1.30)


def test_barbed_carver_stacks_after_the_ability_and_repeats_a_share_of_each_hit():
    god = toy_god([toy_ability(damage=100, cooldown=100, scaling="0% Strength")])
    items = {"Barbed Carver": item("Barbed Carver", {"Lifesteal": "0%"})}
    s = sbs.Sim(god, list(items), items, target(), window=None)
    s.run_burst()
    # The ability applies one stack and gets none; the swing gets 8% of 81.
    assert s.by_item["Barbed Carver"] == pytest.approx(0.08 * 81.0)


def test_spear_of_the_magus_marks_from_the_next_hit_including_inside_a_burst():
    god = toy_god([toy_ability(damage=100, cooldown=100, scaling="0% Strength")])
    items = {"Spear of the Magus": item("Spear of the Magus", {"Intelligence": "0"})}
    s = sbs.Sim(god, list(items), items, target(), window=None)
    s.run_burst()
    assert s.by_channel["ability"] == pytest.approx(100.0)
    assert s.by_channel["attack"] == pytest.approx(81.0 * 1.05)


def test_disabling_a_passive_keeps_its_printed_stats():
    items = {"Tyrfing": item("Tyrfing", {"Strength": "25"})}
    on = sbs.Sim(toy_god(), ["Tyrfing"], items, target())
    off = sbs.Sim(toy_god(), ["Tyrfing"], items, target(), disabled={"Tyrfing"})
    assert on.run_window() > off.run_window() == pytest.approx(10 * 106.0)


# ── Effective health ──────────────────────────────────────────────────────

def test_health_gated_protection_is_integrated_over_the_bar():
    items = {"Berserker's Shield": item("Berserker's Shield", {"Max Health": "0"})}
    p, m, h = sbs.effective_health(toy_god(), ["Berserker's Shield"], items)
    assert p == pytest.approx(0.4 * 2000 + 0.6 * 2000 * 1.15)
    assert m == pytest.approx(p)


def test_freya_and_berserker_overlap_slice_by_slice():
    items = {"Berserker's Shield": item("Berserker's Shield", {"Max Health": "0"}),
             "Freya's Tears": item("Freya's Tears", {"Max Health": "0"})}
    p, _, _ = sbs.effective_health(toy_god(), list(items), items)
    expect = 2000 * (0.25 * 1.0 + 0.15 * 1.15 + 0.10 * 1.30 + 0.50 * 1.45)
    assert p == pytest.approx(expect)


# ── Cleaning, rates, verdict ──────────────────────────────────────────────

def test_community_six_replaces_components_from_the_record_never_from_us():
    note = json.loads((FROZEN / "medusa_conquest.json").read_text(encoding="utf-8"))
    god = json.loads((FROZEN / "gods.json").read_text(encoding="utf-8"))["Medusa"]
    six, subs = sbs.community_six(god, note, frozen_items())
    assert six == ["Devourer's Gauntlet", "Dagger of Frenzy", "Dominance", "Riptalon",
                   "Silverbranch Bow", "The Executioner"]
    assert subs == [{"slot": 6, "dropped": "Manchu Bow", "class": "unfinished",
                     "used": "The Executioner", "position": 6,
                     "note": "most-picked finished alternate in the record"}]


def test_one_cleanup_rule_drop_then_fill_appended():
    """The side-by-side and `community_target` agree on what the community
    CHOSE (the scored slots, in order); the fill comes after them and is
    never a slot choice."""
    from smite import community_target as ct
    items = {n: item(n) for n in ("A", "B", "C", "D", "E", "F", "G")}
    items["Comp"] = item("Comp", tier=2)
    items["Relic"] = dict(item("Relic", tier=None), stats={})
    slots = [{"name": "A"}, {"name": "Comp", "alternates": [{"name": "B", "pick_rate": 0.1},
                                                            {"name": "F", "pick_rate": 0.3}]},
             {"name": "C"}, {"name": "Relic"}, {"name": "D"}, {"name": "E",
             "alternates": [{"name": "G", "pick_rate": 0.2}]}]
    six, fills = ct.comparison_six(slots, items)
    assert ct.target(slots, items) == ["A", "C", "D", "E"]
    assert six == ["A", "C", "D", "E", "F", "G"]            # scored first, fills appended
    assert [(f["dropped"], f["class"], f["used"], f["position"]) for f in fills] == [
        ("Comp", "unfinished", "F", 5), ("Relic", "unscoreable", "G", 6)]


def test_community_rates_prefer_the_slot_pick_over_an_alternate():
    note = json.loads((FROZEN / "medusa_conquest.json").read_text(encoding="utf-8"))
    assert sbs.community_rates(note, "Riptalon") == {"pick_rate": 0.28, "win_rate": 0.53,
                                                     "where": "slot 4"}
    assert sbs.community_rates(note, "The Executioner")["where"] == "slot 4 alternate"


@pytest.mark.parametrize("d,s,expect", [
    (1.10, 1.00, "Ichor better"), (1.00, 1.06, "Ichor better"),
    (0.90, 1.00, "community better"), (1.04, 0.94, "community better"),
    (1.10, 0.90, "trade-off"), (0.90, 1.10, "trade-off"),
    (1.04, 0.96, "level"),
])
def test_verdict_rule(d, s, expect):
    assert sbs.verdict(d, s) == expect


def test_frozen_medusa_reproduces_the_worked_example():
    items = frozen_items()
    god = json.loads((FROZEN / "gods.json").read_text(encoding="utf-8"))["Medusa"]
    t = target(prot=70.0, base_health=2212.6)
    six = ["Devourer's Gauntlet", "Dagger of Frenzy", "Dominance", "Riptalon",
           "Silverbranch Bow", "The Executioner"]
    s = sbs.Sim(god, six, items, t, disabled={"Dagger of Frenzy"})
    s.run_window()
    # 145 Strength (35 + 40 full-stack Devourer's + 40 Dominance + 30 adaptive),
    # 2.66 swings/s; pinned so a change to the clock is a visible diff. With
    # Dagger of Frenzy's active off (its only effect), PR #77's figure stands:
    # nothing else in the clock moved when the FIGHT block was added (this
    # toy target carries no enemy, and no other item here reacts to a takedown).
    assert s.stat("Strength") == pytest.approx(145.0)
    assert s.attacks_per_second() == pytest.approx(2.6586, abs=1e-4)
    # 8854 until 2026-11-04, when the per-ability label rule put Viper Shot
    # (`Damage Scaling Per Tick:`) into the rotation. Re-derived by hand: one
    # cast in the 10s window, raw 30 + 8% x 145 Strength = 41.6, through
    # 70 x (1 - 0.20) - 5 = 51 protection -> x 100/151 = 27.55. The ability
    # channel moves by exactly that; attack and proc are unchanged to the digit.
    # 8882 until 2026-12-25, when Riptalon's "+10% damage above 50% health"
    # clause, which the item no longer has, left the simulator
    # (`test_ob50_passives`). The attack channel moves by exactly 1/1.10
    # (6858.1 -> 6234.6); ability and proc are unchanged to the digit.
    assert round(s.total()) == 8258
    # The active on (2026-11-02): pressed at t=0, +90 Attack Damage and +40%
    # attack speed for 6 attacks, 15s cooldown, refreshed by the one kill.
    on = sbs.Sim(god, six, items, t)
    on.run_window()
    assert on.kills == 1 and on.assists == 1
    # 10473 until 2026-12-25 (10445 + the same 27.55); Riptalon's removed
    # clause takes the attack channel to 1/1.10 again (8143.4 -> 7403.1).
    assert round(on.total()) == 9732


# ── Invariants over the live data ─────────────────────────────────────────

FIFTEEN = ("Devourer's Gauntlet", "Gauntlet of Thebes", "The Executioner", "Barbed Carver",
           "Book of Thoth", "Magi's Cloak", "Soul Reaver", "Brawler’s Beat Stick", "Nimble Ring",
           "Odysseus' Bow", "Polynomicon", "Bancroft's Talon", "Ethereal Staff",
           "Transcendence", "Gem of Isolation")


def test_every_item_the_analysis_named_has_a_decision():
    for name in FIFTEEN:
        p = ps.REGISTRY[name]
        assert p.status in (ps.SIMULATED, ps.PARTIAL, ps.NOT_SIMULATED)
        if p.status != ps.SIMULATED:
            assert p.assumptions, f"{name} is {p.status} and must say why"


def test_every_registry_name_is_a_live_item():
    from smite import recommend
    live = {it["name"] for it in recommend.load_items()}
    assert sorted(set(ps.REGISTRY) - live) == []


def test_nothing_in_the_model_imports_the_diagnostic():
    for mod in ("scoring", "assemble", "recommend", "build_index", "efficiency"):
        tree = ast.parse((PIPELINE / f"{mod}.py").read_text(encoding="utf-8"))
        names = {a.name for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))
                 for a in n.names}
        assert not names & {"side_by_side", "passive_sim", "smite.side_by_side", "smite.passive_sim"}


# ── Aspect matching ───────────────────────────────────────────────────────

def _note(aspect, rate):
    return {"builds": [{"source": "community", "aspect": aspect, "aspect_pick_rate": rate,
                        "aspect_win_rate": 0.55, "slot_order": []}]}


def test_an_aspect_played_by_most_of_the_community_is_the_kit():
    k = sbs.kit_for(_note("Aspect of Heartbreak", 0.79))
    assert (k["kit"], k["simulated"]) == ("Aspect of Heartbreak", False)


def test_a_minority_or_exactly_half_aspect_leaves_the_base_kit():
    assert sbs.kit_for(_note("Aspect of X", 0.50))["kit"] == "base"
    assert sbs.kit_for(_note("Aspect of X", 0.20)) ["simulated"] is True
    assert sbs.kit_for(_note(None, None))["kit"] == "base"


def test_an_unsimulated_aspect_god_gets_no_verdict_and_no_count():
    flat = lambda d, s: {k: (d, s) for k in sbs.BREAKPOINTS}
    rows = [{"role": "Mid", "damage_axis": 0.5, "survival_axis": 2.0,
             "verdict": sbs.ASPECT_NOT_SIMULATED, "coverage": {"ok": True},
             "breakpoint_axes": flat(0.5, 2.0),
             "kit": {"aspect": "A", "pick_rate": 0.8, "kit": "A", "simulated": False}},
            {"role": "Mid", "damage_axis": 1.2, "survival_axis": 1.0, "verdict": "Ichor better",
             "coverage": {"ok": True}, "breakpoint_axes": flat(1.2, 1.0),
             "kit": {"aspect": None, "pick_rate": None, "kit": "base", "simulated": True}}]
    assert sbs.verdict_counts(rows) == {"Mid": {"Ichor better": 1}}
    assert [r["kit"]["aspect"] for r in sbs.aspect_excluded(rows)] == ["A"]


def test_the_frozen_medusa_note_is_on_the_base_kit():
    note = json.loads((FROZEN / "medusa_conquest.json").read_text(encoding="utf-8"))
    assert sbs.kit_for(note)["kit"] == "base"


# ── Which community: the no-aspect record (noaspect_record) ─────────────

def _store(tmp_path, games, slug="toy"):
    """A one-window match store holding `games` for the toy god."""
    (tmp_path / "ob50").mkdir()
    (tmp_path / "_meta.json").write_text(json.dumps(
        {"windows": {"ob50": {"start": "2026-12-01T00:00:00Z"}}}), encoding="utf-8")
    (tmp_path / "ob50" / f"{slug}.jsonl").write_text(
        "".join(json.dumps(g) + "\n" for g in games), encoding="utf-8")
    return tmp_path


def _game(items, role="Mid", aspect=None, won=True):
    return {"aspect": aspect, "role": role, "placement": 1 if won else 2, "items": items}


TOY_SHOP = {n: item(n) for n in ("Alpha", "Beta", "Gamma", "Delta", "Echo", "Foxtrot", "Golf")}
MAGE = ["alpha", "beta", "gamma", "delta", "echo", "foxtrot"]


def test_the_no_aspect_six_is_read_from_the_main_roles_no_aspect_games(tmp_path):
    games = ([_game(MAGE) for _ in range(90)] + [_game(MAGE[:5] + ["golf"], won=False)] * 30
             + [_game(["golf"] * 6, role="Support")] * 40             # the other role
             + [_game(["golf"] * 6, aspect="aspect-of-x")] * 300)     # the aspect's games
    entry, src = sbs.noaspect_record({"name": "Toy"}, _note("Aspect of X", 0.46), TOY_SHOP,
                                     _store(tmp_path, games))
    assert (src["kind"], src["role"], src["matches"], src["window"]) == ("no aspect", "Mid", 120, "ob50")
    assert [s["name"] for s in entry["slot_order"]] == ["Alpha", "Beta", "Gamma", "Delta", "Echo", "Foxtrot"]
    last = entry["slot_order"][5]
    assert (last["pick_rate"], last["win_rate"]) == (0.75, 1.0)
    assert last["alternates"] == [{"name": "Golf", "pick_rate": 0.25, "win_rate": 0.0}]
    assert (entry["god_matches_played"], entry["god_win_rate"]) == (120, 0.75)
    six, _ = sbs.community_six({"name": "Toy"}, {"builds": [entry]}, TOY_SHOP)
    assert six == ["Alpha", "Beta", "Gamma", "Delta", "Echo", "Foxtrot"]


def test_too_few_no_aspect_games_keep_the_pooled_record(tmp_path):
    root = _store(tmp_path, [_game(MAGE)] * (sbs.NOASPECT_MIN_MATCHES - 1))
    entry, src = sbs.noaspect_record({"name": "Toy"}, _note("Aspect of X", 0.46), TOY_SHOP, root)
    assert entry is None and src["kind"] == "pooled" and src["matches"] == 99


def test_the_pooled_record_stays_without_a_store_a_rare_aspect_or_an_aspect_kit(tmp_path):
    root = _store(tmp_path, [_game(MAGE)] * 500)
    cases = {"no store": (_note("Aspect of X", 0.46), None),
             "rare": (_note("Aspect of X", sbs.NOASPECT_ASPECT_SHARE - 0.01), root),
             "none": (_note(None, None), root),
             "aspect kit": (_note("Aspect of X", 0.79), root)}
    for case, (note, store) in cases.items():
        entry, src = sbs.noaspect_record({"name": "Toy"}, note, TOY_SHOP, store)
        assert entry is None and src["kind"] == "pooled" and src["reason"], case
    assert sbs.noaspect_record({"name": "Toy"}, _note("Aspect of X", sbs.NOASPECT_ASPECT_SHARE),
                               TOY_SHOP, root)[1]["kind"] == "no aspect"


def test_only_main_reads_the_store():
    """Every test, audit and sensitivity run reads the pooled record unless it
    passes a store: the frozen reference builds never see the match store."""
    assert sbs.MATCH_STORE is None


# ── The lead build reads the same record (register §4.36) ───────────────

def _lead_note(aspect="Aspect of X", rate=0.46):
    note = _note(aspect, rate)
    note["builds"][0].update(god_win_rate=0.5, god_matches_played=900, starter="Toy Starter")
    note["builds"].append({"source": "ichor", "slot_order": [{"name": "Golf"}]})
    return note


def test_with_noaspect_record_swaps_the_community_slots_and_keeps_the_rest(tmp_path):
    root = _store(tmp_path, [_game(MAGE)] * 150 + [_game(["golf"] * 6, aspect="aspect-of-x")] * 300)
    note = _lead_note()
    out, src = aspect_matches.with_noaspect_record("Toy", note, TOY_SHOP, root)
    community, other = out["builds"]
    assert src["kind"] == "no aspect"
    assert [s["name"] for s in community["slot_order"]] == ["Alpha", "Beta", "Gamma", "Delta", "Echo", "Foxtrot"]
    assert (community["god_matches_played"], community["god_win_rate"]) == (150, 1.0)
    assert (community["aspect"], community["starter"]) == ("Aspect of X", "Toy Starter")
    assert other == note["builds"][1]
    assert note["builds"][0]["slot_order"] == []          # the input is not mutated


def test_kit_record_reads_the_store_only_for_a_base_kit_conquest_build_when_main_sets_it(tmp_path,
                                                                                       monkeypatch):
    root = _store(tmp_path, [_game(MAGE)] * 150)
    god, note, on = {"name": "Toy"}, _lead_note(), {"lead_noaspect_record": True}

    def slots(mode="Conquest", overlay=None, weights=on):
        built = recommend.kit_record(god, note, mode, overlay, weights, TOY_SHOP)
        return [s["name"] for s in built["builds"][0]["slot_order"]]

    assert recommend.NOASPECT_STORE is None and slots() == []        # tests and audits: pooled
    monkeypatch.setattr(recommend, "NOASPECT_STORE", root)
    assert slots() == ["Alpha", "Beta", "Gamma", "Delta", "Echo", "Foxtrot"]
    assert slots(mode="Joust") == [] and slots(overlay={"aspect": "x"}) == []
    assert slots(weights={}) == []
    assert recommend.kit_record(god, None, "Conquest", None, on, TOY_SHOP) is None


# ── Fairness: coverage, the 2/4/6 rule, phase labels ─────────────────────

def test_simulated_share_counts_only_fully_simulated_or_passiveless_gold():
    items = {"Riptalon": item("Riptalon", cost=3000),             # simulated
             "Plain": item("Plain", cost=1000),                   # no passive
             "Tekko-Kagi": item("Tekko-Kagi", passive="x", cost=2000),   # not simulated
             "Ethereal Staff": item("Ethereal Staff", passive="x", cost=2000)}   # partial
    assert sbs.simulated_share(list(items), items) == pytest.approx(4000 / 8000)


@pytest.mark.parametrize("ours,theirs,ok", [
    (0.80, 0.70, True), (0.49, 0.49, False), (0.90, 0.75, False), (0.64, 0.50, True)])
def test_coverage_check_threshold_and_gap(ours, theirs, ok):
    assert sbs.coverage_check(ours, theirs)[0] is ok


# ── The withheld reason names what couldn't be priced (criterion 2) ──────

@pytest.fixture
def no_stated_zero(monkeypatch):
    """The 2026-12-09 tests read Stampede as unpriced, which it is only with
    the stated zero off (under it, it is counted as covered and named in
    `coverage.stated_zero` instead: `test_a_stated_zero_is_not_named_as_unpriced`)."""
    monkeypatch.setattr(sbs, "STATED_ZERO", False)


def _ares_like():
    """Ares' 2026-12-09 shape: the community six holds Stampede (refused)
    and Circe's Hexstone (refused); Ichor's holds Toxic Blade (partial) and
    shares Riptalon (simulated) with them."""
    items = {"Stampede": item("Stampede", passive="x", cost=2700),
             "Circe's Hexstone": item("Circe's Hexstone", passive="x", cost=2500),
             "Toxic Blade": item("Toxic Blade", passive="x", cost=2600),
             "Riptalon": item("Riptalon", cost=3000)}
    return items, ["Toxic Blade", "Riptalon"], ["Stampede", "Circe's Hexstone", "Riptalon"]


def test_unpriced_items_are_the_refused_and_partial_ones_most_gold_first(no_stated_zero):
    items, ours, theirs = _ares_like()
    assert sbs.unpriced_items(theirs, items) == [
        {"item": "Stampede", "gold": 2700.0, "status": ps.NOT_SIMULATED,
         "missing": "active: slow immunity and movement speed"},
        {"item": "Circe's Hexstone", "gold": 2500.0, "status": ps.NOT_SIMULATED,
         "missing": "active: a dash that knocks up and damages"}]
    # A partial names the clause it does not run, not the half it does.
    assert sbs.unpriced_items(ours, items) == [
        {"item": "Toxic Blade", "gold": 2600.0, "status": ps.PARTIAL,
         "missing": "the -7% attack speed debuff on the target is not simulated"}]


def test_the_withheld_reason_names_the_items_by_gold_and_keeps_the_percentage(no_stated_zero):
    items, ours, theirs = _ares_like()
    unpriced = {"ichor": sbs.unpriced_items(ours, items),
                "community": sbs.unpriced_items(theirs, items)}
    why = sbs.unpriced_reason(unpriced, "coverage differs by 35% (maximum 14%)")
    assert why == (
        "community's Stampede (2,700g; active: slow immunity and movement speed) is not simulated; "
        "Ichor's Toxic Blade (2,600g; the -7% attack speed debuff on the target is not simulated) "
        "is partly simulated; "
        "community's Circe's Hexstone (2,500g; active: a dash that knocks up and damages) "
        "is not simulated; "
        "coverage differs by 35% (maximum 14%)")


def test_an_unpriced_item_in_both_sixes_is_named_once_as_both_builds(no_stated_zero):
    items, _, _ = _ares_like()
    u = sbs.unpriced_items(["Stampede"], items)
    why = sbs.unpriced_reason({"ichor": u, "community": u}, "p")
    assert why.startswith("both builds' Stampede (2,700g;") and why.count("Stampede") == 1


def test_the_aspect_reason_names_the_aspect_and_its_share():
    k = sbs.kit_for(_note("Aspect of Heartbreak", 0.79))
    assert sbs.aspect_reason(k) == ("the community plays Aspect of Heartbreak in 79% of games, "
                                    "and combat.py cannot play that aspect")


def test_every_withheld_god_in_the_viewer_files_names_an_item_or_an_aspect():
    """Live invariant over the committed `--json` output, every mode. A
    refresh that writes a withheld page with only a percentage fails here."""
    base = Path(__file__).resolve().parents[3] / "viewer" / "public" / "side_by_side"
    files = [f for f in base.rglob("*.json") if f.name != "_meta.json"]
    assert files
    for f in files:
        d = json.loads(f.read_text(encoding="utf-8"))
        if d["verdict"] == sbs.NOT_ENOUGH_SIMULATED:
            names = [u["item"] for s in ("ichor", "community") for u in d["coverage"]["unpriced"][s]]
            assert names and all(n in d["withheld_reason"] for n in names), f
        elif d["verdict"] == sbs.ASPECT_NOT_SIMULATED:
            assert d["kit"]["aspect"] in d["withheld_reason"], f
        else:
            assert d["withheld_reason"] is None, f


def test_the_coverage_gap_is_the_band_over_one_median_passive():
    # One item is ~1/6 of a build's gold; the median simulated passive is
    # worth 5.8% on the damage axis (module comment). The gap is the share
    # at which that stand-in moves the axis by exactly the band.
    assert sbs.COVERAGE_GAP == pytest.approx(sbs.BAND / (6 * 0.058), abs=0.005)


def test_weighted_axes_are_the_weighted_geometric_mean():
    bp = {2: (1.21, 1.0), 4: (1.0, 1.0), 6: (0.81, 1.0)}
    d, s = sbs.weighted_axes(bp)
    assert d == pytest.approx((1.21 * 0.81) ** (1 / 3))
    assert s == pytest.approx(1.0)
    assert sum(sbs.BREAKPOINT_WEIGHTS.values()) == pytest.approx(1.0)


def _row(bp, cov_ok=True, simulated=True):
    return {"kit": {"simulated": simulated}, "coverage": {"ok": cov_ok},
            "breakpoint_axes": bp, "damage_axis": bp[6][0], "survival_axis": bp[6][1]}


def test_ahead_early_behind_at_six_is_an_early_game_build_not_a_loss():
    bp = {2: (1.19, 1.0), 4: (1.08, 1.0), 6: (0.69, 1.0)}     # Medusa's shape
    assert sbs.judge_six_only(_row(bp)) == "community better"
    assert sbs.judge(_row(bp)) == sbs.EARLY_GAME
    late = {2: (0.85, 1.0), 4: (0.9, 1.0), 6: (1.2, 1.0)}
    assert sbs.judge(_row(late)) == sbs.LATE_GAME


def test_coverage_withholds_before_any_win_or_loss_and_aspect_comes_first():
    bp = {2: (1.3, 1.0), 4: (1.3, 1.0), 6: (1.3, 1.0)}
    assert sbs.judge(_row(bp)) == "Ichor better"
    assert sbs.judge(_row(bp, cov_ok=False)) == sbs.NOT_ENOUGH_SIMULATED
    assert sbs.judge(_row(bp, cov_ok=False), withhold=False) == "Ichor better"
    assert sbs.judge(_row(bp, cov_ok=False, simulated=False)) == sbs.ASPECT_NOT_SIMULATED


# ── The community window the page is labelled with (2026-11-05) ──────────
#
# `_meta.json`'s `data` string used to read BOTH halves off `data/_patch.json`,
# which records the current GAME patch — so its community half asserted
# something nothing had checked. It read "community window Open Beta 47"
# identically at 5e960b76 (a healthy Open Beta 46 window), at 6158066f (the
# one-day window that deleted 55 comparison pages, 166 items behind it) and at
# dc03ded4 (restored, 67,532 matches). A reader could not tell the three apart,
# and that is the one blind spot of the four a person would have caught the
# incident with.


def _items_table(window, played_use):
    return {"division": "obsidian", "window": window, "matches_analyzed": None,
            "window_start": "", "window_end": "",
            "items": {n: {"matches_played": p, "use_rate": u, "win_rate": 0.5,
                          "matches_won": p // 2}
                      for n, (p, u) in played_use.items()}}


def test_the_label_names_the_window_that_was_read_not_the_current_patch(tmp_path):
    """The regression this exists for: an Open Beta 46 table must not be
    labelled Open Beta 47 just because that is the live patch. This fixture
    has `matches_analyzed` null, as every file written before 2026-11-05 does,
    so the label falls back to the derivation and says BUILDS."""
    p = tmp_path / "_community_items.json"
    p.write_text(json.dumps(_items_table("ob46", {"Adroit Ring": (399, 0.005908310134454777)})),
                 encoding="utf-8")
    assert sbs.community_window_label(p) == "Open Beta 46, 67,532 builds"


def test_the_label_says_matches_once_the_file_carries_the_match_count(tmp_path):
    """And the same table with the field populated, which is what
    `refresh.window_provenance` writes from 2026-11-05: 14,667 MATCHES, the
    figure STATE.md section 7's "Community sample" row has always carried,
    against 67,532 builds in the same window."""
    table = _items_table("ob46", {"Adroit Ring": (399, 0.005908310134454777)})
    table["matches_analyzed"] = 14667
    p = tmp_path / "_community_items.json"
    p.write_text(json.dumps(table), encoding="utf-8")
    assert sbs.community_window_label(p) == "Open Beta 46, 14,667 matches"


def test_a_thin_window_is_visible_in_the_label(tmp_path):
    """The one-day Open Beta 47 window, as the 2026-11-04 refresh read it: the
    count is what makes it obvious, so it has to be in the string."""
    p = tmp_path / "_community_items.json"
    p.write_text(json.dumps(_items_table("ob47", {"Adroit Ring": (1, 0.005154639175257732)})),
                 encoding="utf-8")
    label = sbs.community_window_label(p)
    assert label == "Open Beta 47, 194 builds"
    assert label != sbs.community_window_label.__doc__   # not a constant


def test_the_derivation_counts_builds_and_every_item_agrees():
    """`matches_played / use_rate` is the source's own denominator and is
    exact — every item gives the same integer — but it is a share of BUILDS,
    so the denominator is god-builds observed and NOT the match count. PR #109
    labelled it "matches"; it is ~4.5x the real figure, because the god index
    records about 4.5 of a match's ten seats.

    What it asserts is that builds and matches are DIFFERENT quantities, and
    that the gap between them is one the game allows — NOT a figure to one
    decimal. It pinned `round(builds / matches, 1) == 4.5` until 2026-11-07,
    and that ratio moves every day, not just at a boundary: 4.468 on the 11-06
    table and 4.533 on 11-07, inside one window, against 4.604 for the whole
    of Open Beta 46. 11-06 sat 0.018 from rounding to 4.4. The bounds that
    replace it are physical, not fitted: above 1, because #109's conflation
    makes the two the same number; at most 10, because a Conquest match has
    ten seats, so more builds than that per match means one of the counts is
    not what it says. `live_window.py` has the convention."""
    table = json.loads(sbs.COMMUNITY_ITEMS_PATH.read_text(encoding="utf-8"))
    derived = {round(r["matches_played"] / r["use_rate"])
               for r in table["items"].values() if r.get("use_rate")}
    assert len(derived) == 1, sorted(derived)
    builds = derived.pop()
    assert sbs.community_sample(dict(table, matches_analyzed=None)) == (builds, "builds")
    # And the two really are different quantities on the shipped table.
    matches, unit = sbs.community_sample(table)
    assert unit == "matches" and matches < builds
    assert 1 < builds / matches <= 10, (builds, matches, round(builds / matches, 3))


def test_the_stated_match_count_wins_over_the_derivation():
    """The file's own figure is authoritative when it has one; the derivation
    is the fallback for the files that do not (everything before 2026-11-05)."""
    table = _items_table("ob46", {"Adroit Ring": (399, 0.005908310134454777)})
    table["matches_analyzed"] = 12345
    assert sbs.community_sample(table) == (12345, "matches")
    assert sbs.community_sample(dict(table, matches_analyzed=None))[1] == "builds"


def test_the_label_degrades_rather_than_lying(tmp_path):
    missing = tmp_path / "nope.json"
    assert sbs.community_window_label(missing) == "unknown window"
    no_window = tmp_path / "no_window.json"
    no_window.write_text(json.dumps({"items": {}}), encoding="utf-8")
    assert sbs.community_window_label(no_window) == "unknown window"
    odd = tmp_path / "odd.json"
    odd.write_text(json.dumps(_items_table("1m", {"X": (10, 0.5)})), encoding="utf-8")
    assert sbs.community_window_label(odd) == "1m, 20 builds"


def test_the_items_and_gods_half_still_tracks_the_current_patch():
    """Only the community half was wrong. The wiki IS re-scraped on patch day,
    so `data_patch`'s first half reads `_patch.json` as it always did."""
    patch = json.loads((sbs.REPO_ROOT / "data" / "_patch.json").read_text(encoding="utf-8"))
    label = sbs.data_patch()
    assert label.startswith(f"items/gods {patch['data_patch']},")
    assert f"community window {sbs.community_window_label()}" in label


def test_the_shipped_label_names_the_community_window_and_its_real_size():
    """The live assertion: the label names the shipped table's OWN window,
    derived here from the table's `window` field, and the table's own size.

    Until 2026-11-09 the window half was pinned, `"community window Open Beta
    47, "`, so that moving it declared a new window established. Jacob decided
    on 2026-11-08 that a new window lands by itself, and the first OB48
    refresh would have failed here and blocked the day's pull request. Derived,
    it catches more than the pin did: the pre-#109 code read `_patch.json` for
    both halves and said "community window Open Beta 47" over an Open Beta 46
    table, which the pin could see only on a day the patch and the window
    differed. Here it fails on any day the label names anything but the
    table's window. (The same regression, on a fixture that always differs,
    is `test_the_label_names_the_window_that_was_read_not_the_current_patch`.)

    The SIZE half has been derived since 2026-11-07, when "2,859 matches" and
    "not 12,774" were found to be one day's figures (4,089 over 18,535 the
    next day, same window). What they caught still fails, on any day: the
    label carries the table's MATCH count, and not its derived BUILDS count —
    #109's unit error. `live_window.py` has the convention."""
    import re
    table = json.loads(sbs.COMMUNITY_ITEMS_PATH.read_text(encoding="utf-8"))
    matches, unit = sbs.community_sample(table)
    builds, builds_unit = sbs.community_sample(dict(table, matches_analyzed=None))
    assert (unit, builds_unit) == ("matches", "builds") and matches != builds
    window = re.fullmatch(r"ob(\d+)", str(table.get("window")))
    assert window, table.get("window")      # well-formedness is test_refresh's too
    name = f"Open Beta {window.group(1)}"
    label = sbs.data_patch()
    assert f"community window {name}, {matches:,} matches" in label, label
    assert f"{builds:,}" not in label, (builds, label)


def test_the_shipped_match_count_agrees_with_the_documented_community_sample():
    """The cross-check that would have caught #109's unit error: STATE.md
    section 7 has carried the match count all along. Its newest dated reading
    is the first figure after the row's link to CURRENT.md
    (`doc_audit.community_reading`).

    WHILE THE ROW DESCRIBES THE SHIPPED WINDOW (its start day is the table's),
    #123's consistency checks hold on every day of a healthy window: the row's
    figure is a match count of this window recorded on some earlier day, so it
    can be no larger than the shipped count, and its end falls inside the
    shipped window. Until 2026-11-07 the row had to hold the shipped count
    EXACTLY, and that blocked every day's data, since the row is written by
    hand and the refresh never edits it.

    IN ANY OTHER WINDOW the row is history, and this skips. Until 2026-11-09 a
    start day different from the table's failed here, "declare the new window
    and update the row", and the first OB48 refresh would have stopped on it.
    A new window lands by itself now (Jacob, 2026-11-08), and the live figure
    is generated into CURRENT.md in the same pull request, so a row whose
    newest reading is a window behind is not wrong, only not yet extended.
    `doc_audit` says so as a WARNING, and as a finding if the row describes a
    window NEWER than the data. #109's own failure, a builds count reported as
    matches, is caught on every day by
    `test_the_derivation_counts_builds_and_every_item_agrees` and the label
    test above. `live_window.py` has the convention."""
    from smite import doc_audit
    state = (sbs.REPO_ROOT / "docs" / "STATE.md").read_text(encoding="utf-8")
    row = doc_audit.state_rows(state)["Community sample"]
    reading = doc_audit.community_reading(row)
    assert reading, row[:160]
    doc_count, _, doc_start, doc_end = reading
    table = json.loads(sbs.COMMUNITY_ITEMS_PATH.read_text(encoding="utf-8"))
    count, unit = sbs.community_sample(table)
    assert unit == "matches"
    start = date.fromisoformat(table["window_start"])
    if doc_audit.day_near(doc_start, start) != start:
        pytest.skip(f"STATE.md's newest Community sample reading starts {doc_start}, "
                    f"another window than the shipped `{table['window']}` "
                    f"({doc_audit._day(table['window_start'])}). doc_audit reports "
                    f"it, as a warning when the row is behind the data and a "
                    f"finding when it is ahead; CI does not")
    assert int(doc_count.replace(",", "")) <= count, (doc_count, count)
    end = doc_audit.day_near(doc_end, start)
    assert start <= end <= date.fromisoformat(table["window_end"]), (doc_end, table["window_end"])


# ── The stated zero (2026-11-11) ──────────────────────────────────────────

#: A reason that names a dimension the comparison does not contain.
ABSENT = ("no movement", "the comparison contains no movement", "no crowd control",
          "the comparison contains no crowd control", "the comparison contains no ally", "no wards",
          "the active displaces our god", "the knock-up is crowd control",
          "no enemy shield in the comparison")
#: Refused for an absent dimension, and NOT a stated zero: the item's text
#: holds a clause that is damage, mitigation, healing or a stat in the duel.
#: Each was read against its text when the rule was written
#: (`passive_sim.OUT_OF_SCOPE`); listing one here is the decision.
IN_THE_DUEL_ANYWAY = {
    "Ragnarok's Wake", "Radiant Bulwark", "Chandra's Grace", "Heartwood Charm", "Rod of Asclepius",
    "Soul Locket", "Damaru", "Circe's Hexstone", "Mantle Of Discord", "Spectral Armor",
    "Ring of Dispel", "Pharaoh's Curse", "War Banner",
}
#: An in-duel refusal for the coverage tests below. It was Erosion until
#: Erosion became a stated zero (2026-12-14).
IN_DUEL = "Sharpshooter's Arrow"


def _absent(reason):
    return reason.startswith(ABSENT)


def test_every_stated_zero_is_a_refused_item_with_an_absent_dimension_on_record():
    for name, outside in ps.OUT_OF_SCOPE.items():
        p = ps.REGISTRY[name]
        assert p.status == ps.NOT_SIMULATED, name
        assert outside and any(_absent(a) for a in p.assumptions), name


def test_a_new_refusal_for_an_absent_dimension_has_to_be_decided():
    """Every registry item refused for movement, crowd control, an ally or
    wards is either a stated zero or named as in the duel anyway. A new
    refusal lands in neither set and fails here until its text is read."""
    refused = {n for n, p in ps.REGISTRY.items()
               if p.status == ps.NOT_SIMULATED and any(_absent(a) for a in p.assumptions)}
    assert refused == set(ps.OUT_OF_SCOPE) | IN_THE_DUEL_ANYWAY
    assert not set(ps.OUT_OF_SCOPE) & IN_THE_DUEL_ANYWAY


def test_a_stated_zero_is_only_ever_read_off_a_refused_item():
    assert ps.stated_zero({"name": "Tekko-Kagi", "passive": "x"}) == ("movement",)
    assert ps.stated_zero({"name": "Deathbringer", "passive": "x"}) == ()
    assert ps.stated_zero({"name": "Ragnarok's Wake", "passive": "x"}) == ()
    assert ps.stated_zero({"name": "Some New Item", "passive": "Does a thing."}) == ()


def test_erosion_is_zero_here_because_its_only_trigger_is_an_enemy_shield():
    """Jacob, 2026-12-14: no enemy applies a shield in the duel, so neither
    clause of Erosion fires. Pharaoh's Curse names the same absence but also
    slows and cuts attack speed, so it stays in the duel anyway."""
    assert ps.stated_zero({"name": "Erosion", "passive": "x"}) == ("enemy shields",)
    assert "Pharaoh's Curse" not in ps.OUT_OF_SCOPE


def _toy(names):
    return {n: {"name": n, "cost": 1000, "passive": "x", "stats": {}} for n in names}


def test_the_counted_share_adds_stated_zeros_and_nothing_else(monkeypatch):
    names = ["Tekko-Kagi", IN_DUEL, "Deathbringer", "Ragnarok's Wake"]
    items = _toy(names)
    assert sbs.simulated_share(names, items) == pytest.approx(0.25)       # Deathbringer
    assert sbs.counted_share(names, items) == pytest.approx(0.50)         # and Tekko-Kagi
    monkeypatch.setattr(sbs, "STATED_ZERO", False)
    assert sbs.counted_share(names, items) == pytest.approx(0.25)


def test_one_movement_item_no_longer_withholds_and_one_in_duel_refusal_still_does():
    full = ["Deathbringer"] * 5
    items = _toy(full + ["Tekko-Kagi", IN_DUEL])
    share = lambda six: sbs.counted_share(six, items)
    assert sbs.coverage_check(share(full + ["Tekko-Kagi"]), share(full + ["Deathbringer"]))[0]
    assert not sbs.coverage_check(share(full + [IN_DUEL]), share(full + ["Deathbringer"]))[0]
    # The pair that used to cancel no longer does: one is zero here, one is not.
    assert not sbs.coverage_check(share(full + [IN_DUEL]), share(full + ["Tekko-Kagi"]))[0]


def test_the_words_name_each_item_counted_as_zero_once():
    cov = {"stated_zero": {"ichor": [{"item": "Tekko-Kagi", "outside": ["movement"]}],
                           "community": [{"item": "Tekko-Kagi", "outside": ["movement"]},
                                         {"item": "Heroism", "outside": ["ally", "crowd control"]}]}}
    assert sbs.stated_zero_words(cov) == ("; counted as zero here, outside the comparison: "
                                          "Tekko-Kagi (movement), Heroism (ally, crowd control)")
    assert sbs.stated_zero_words({"stated_zero": {"ichor": [], "community": []}}) == ""


# ── The damage-only label (2026-12-14) ────────────────────────────────────

def test_a_shown_verdict_that_counted_a_stated_zero_is_labelled_damage_only():
    cov = {"stated_zero": {"ichor": [{"item": "Tekko-Kagi", "outside": ["movement"]}],
                           "community": [{"item": "Tekko-Kagi", "outside": ["movement"]},
                                         {"item": "Stampede", "outside": ["movement"]}]}}
    assert sbs.damage_only({"verdict": "Ichor better", "coverage": cov}) == [
        {"item": "Tekko-Kagi", "outside": ["movement"]}, {"item": "Stampede", "outside": ["movement"]}]
    for withheld in (sbs.NOT_ENOUGH_SIMULATED, sbs.ASPECT_NOT_SIMULATED):
        assert sbs.damage_only({"verdict": withheld, "coverage": cov}) == []
    assert sbs.damage_only({"verdict": "level",
                            "coverage": {"stated_zero": {"ichor": [], "community": []}}}) == []


def test_a_stated_zero_is_not_named_as_unpriced():
    items = _toy(["Tekko-Kagi", IN_DUEL, "Deathbringer"])
    assert [u["item"] for u in sbs.unpriced_items(["Tekko-Kagi", IN_DUEL, "Deathbringer"], items)] \
        == [IN_DUEL]

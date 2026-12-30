"""The model audit harness (`smite.model_audit`) and the whole-model sanity
invariants it carries as tests.

Everything here reads the FROZEN reference inputs
(`fixtures/frozen/reference/`, Open Beta 47, captured 2026-11-03) with the
LIVE code and `_weights.yaml`, so a red test here means the MODEL moved, never
that the data refreshed — `stats_gate` rejects a refresh that turns a test red
(STATE.md §6), and a test that pinned live data would block every patch.
"""
import copy
import math

import pytest

from smite import model_audit as ma
from smite import passive_sim, recommend, scoring, side_by_side as sbs


@pytest.fixture(scope="module")
def frozen():
    return ma.load_frozen()


@pytest.fixture(scope="module")
def weights():
    return scoring.load_weights(recommend.WEIGHTS_PATH)


@pytest.fixture(scope="module")
def tags_map():
    return scoring.load_tags(recommend.TAGS_PATH)


@pytest.fixture(scope="module")
def ibn(frozen):
    return {it["name"]: it for it in frozen["items"]}


@pytest.fixture(scope="module")
def snapshot():
    return ma.read_snapshot()


@pytest.fixture(scope="module")
def recomputed(frozen, weights, tags_map):
    return ma.compute_reference(frozen, weights, tags_map)


# ── 1. Reference builds ──────────────────────────────────────────────────

def test_reference_builds_and_verdicts_unchanged(snapshot, recomputed):
    changes = ma.diff_reference(snapshot, recomputed)
    assert not changes, (
        "The model's reference builds or verdicts moved:\n  " + "\n  ".join(changes) +
        "\nIf this is intended, run `python -m smite.model_audit reference --write` and explain "
        "every line above in the PR description.")


def test_reference_is_two_gods_per_role(frozen):
    from smite import build_quality as bq
    for role, names in ma.REFERENCE_GODS.items():
        assert len(names) == 2
        for n in names:
            assert bq.primary_role(frozen["gods"][n]) == role, n


def test_snapshot_covers_every_mode_and_has_a_model_build(snapshot):
    assert set(snapshot) == set(ma.reference_names())
    for god, row in snapshot.items():
        for mode in ma.MODES:
            assert "core" in row[mode]["builds"] and "model" in row[mode]["builds"], (god, mode)


def test_diff_reference_names_what_moved():
    old = {"X": {"Conquest": {"builds": {"core": ["a", "b"]}, "verdict": "level"}}}
    new = {"X": {"Conquest": {"builds": {"core": ["a", "c"]}, "verdict": "Ichor better"}}}
    lines = ma.diff_reference(old, new)
    assert "X / Conquest verdict: level -> Ichor better" in lines
    assert "X / Conquest / core: -['b'] +['c']" in lines
    assert ma.diff_reference(old, old) == []


# ── 2. Held-out split ────────────────────────────────────────────────────

def test_split_is_a_fixed_function_of_the_name():
    # Pinned: if these move, every held-out comparison ever reported moved.
    assert ma.split_of("Medusa") == "heldout"
    assert ma.split_of("Zeus") == "tuning"
    assert ma.split_of("Thor") == "heldout"
    assert ma.split_of("Agni") == "tuning"


def test_split_share_is_near_the_target_on_the_live_roster():
    names = [g["name"] for g in recommend.load_gods()]
    share = sum(ma.split_of(n) == "heldout" for n in names) / len(names)
    assert 0.15 <= share <= 0.45


def test_split_metrics_partitions_the_gods():
    per_god = {n: {"coverage": 0.5, "win_weighted": 0.5, "pairs": [(1.0, 0.5), (2.0, 0.6)]}
               for n in ("Medusa", "Zeus", "Thor", "Agni")}
    m = ma.split_metrics(per_god)
    assert m["heldout"]["gods"] + m["tuning"]["gods"] == 4
    assert m["heldout"]["gods"] == 2


def test_heldout_report_grades_a_drop_against_the_one_point_tolerance():
    """Jacob, 2026-11-03: up to 1 point lower on either held-out metric merges
    if the PR explains it; more blocks. A tuning-half drop is never judged."""
    head = {"tuning": {"gods": 1, "win_weighted": .5, "spearman": .3, "coverage": .5},
            "heldout": {"gods": 1, "win_weighted": .4, "spearman": .3, "coverage": .4}}
    base = copy.deepcopy(head)
    assert ma.heldout_report(head, base)[1] == ma.PASS
    base["tuning"]["win_weighted"] = 0.6
    assert ma.heldout_report(head, base)[1] == ma.PASS
    base["heldout"]["win_weighted"] = 0.41          # exactly one point lower
    lines, outcome = ma.heldout_report(head, base)
    assert outcome == ma.EXPLAIN and "within 1 point" in lines[-1]
    base["heldout"]["win_weighted"] = 0.4101
    assert ma.heldout_report(head, base)[1] == ma.FAIL
    base["heldout"]["win_weighted"] = 0.4
    base["heldout"]["spearman"] = 0.32               # Spearman alone can block
    assert ma.heldout_report(head, base)[1] == ma.FAIL
    base["heldout"]["spearman"] = 0.305
    assert ma.heldout_report(head, base)[1] == ma.EXPLAIN
    assert ma.heldout_report(head)[1] == ma.PASS    # no base, no delta to judge


def test_heldout_outcome_takes_the_worse_metric_and_tolerates_a_missing_spearman():
    assert ma.heldout_outcome(+0.02, -0.005) == ma.EXPLAIN
    assert ma.heldout_outcome(-0.005, -0.02) == ma.FAIL
    assert ma.heldout_outcome(0.0, None) == ma.PASS
    assert ma.heldout_outcome(-0.011, None) == ma.FAIL


# ── 3. Passive firing ────────────────────────────────────────────────────

def test_an_ability_proc_fires_and_a_dead_kit_never_fires_it(frozen, ibn, weights):
    tg = ma._targets(frozen["context"])["Conquest"]
    agni = frozen["gods"]["Agni"]
    six = ["Soul Gem", "Spear of the Magus", "Obsidian Shard", "Rod of Tahuti",
           "Book of Thoth", "Spear of Desolation"]
    with ma.pricing(weights):
        live = ma.classify_build(agni, six, ibn, tg)
        assert live["Soul Gem"][0] == ma.FIRES and live["Soul Gem"][1] > 0
        # No damaging ability parsed (Ares on OB47): nothing triggers an ability-hit passive.
        dead = dict(agni, abilities=[a for a in agni["abilities"] if "Basic Attack" in (a.get("slot") or "")])
        melee = {"ally_support": None, "melee": "test"}   # so Soul Gem's ally rider is reachable
        assert ma.classify_build(dead, six, ibn, tg, melee)["Soul Gem"][0] == ma.NEVER


def test_lotus_sickle_is_kit_blocked_on_agni_and_not_on_a_supporting_kit(frozen, ibn, weights):
    from smite import kit_fit
    tg = ma._targets(frozen["context"])["Conquest"]
    six = ["Lotus Sickle", "Spear of the Magus", "Obsidian Shard", "Rod of Tahuti",
           "Book of Thoth", "Soul Gem"]
    with ma.pricing(weights):
        out = ma.classify_build(frozen["gods"]["Agni"], six, ibn, tg)
        assert out["Lotus Sickle"][0] == ma.KIT_BLOCKED
        caps = {"ally_support": "test", "melee": None}
        assert ma.classify_build(frozen["gods"]["Agni"], six, ibn, tg, caps)["Lotus Sickle"][0] == ma.UNSIMULATED
    assert kit_fit.item_needs(ibn["Lotus Sickle"]) == {"ally_support"}


def test_firing_report_lists_flagged_items():
    rows = [{"mode": "Joust", "god": "Agni", "build": "core", "item": "Lotus Sickle",
             "class": ma.KIT_BLOCKED, "fires": 0},
            {"mode": "Joust", "god": "Agni", "build": "core", "item": "Soul Gem",
             "class": ma.FIRES, "fires": 9, "ally_rider": True}]
    text = "\n".join(ma.firing_lines(rows))
    assert "| Lotus Sickle | 1 | 0 | 0 | 1 |" in text
    assert "| Soul Gem | 1 |" in text


# ── 4. Weight sensitivity (the machinery; the sweep itself is slow) ─────────

def test_every_nudge_finds_its_weight(weights):
    for label, apply in ma.NUDGES:
        w = copy.deepcopy(weights)
        assert apply(w, 1.2), f"{label} is not in _weights.yaml any more"
        assert w != weights, label


def test_nudge_scales_only_its_target(weights):
    w = copy.deepcopy(weights)
    dict(ma.NUDGES)["kit_blend"](w, 0.8)
    assert w["kit_blend"] == pytest.approx(weights["kit_blend"] * 0.8)
    assert w["signals"] == weights["signals"]


# ── 5. Coverage ──────────────────────────────────────────────────────────

def test_coverage_counts_are_consistent(frozen, weights):
    gods = list(frozen["gods"].values())
    c = ma.coverage(frozen["items"], gods, weights)
    i = c["items"]
    assert i["simulated"] + i["partial"] + i["not_simulated"] == i["with_passive"] <= i["buildable"]
    assert c["aspects"]["simulated"] == len(sbs.SIMULATED_ASPECTS)
    assert c["aspects"]["tuned"] <= c["aspects"]["total"]
    assert 0 < c["gods"]["self_heals_simulated"] <= c["gods"]["tracked"] == len(gods)
    assert "# Model coverage" in "\n".join(ma.coverage_lines(c))


# ── Sanity invariants over the whole model ───────────────────────────────

def _builds(snapshot, mode="Conquest", archetypes=("core", "model")):
    for god in ma.reference_names():
        for arch in archetypes:
            yield god, arch, snapshot[god][mode]["builds"][arch]


def test_adding_an_item_never_lowers_a_stat_it_grants(frozen, ibn, snapshot):
    pool = [it["name"] for it in frozen["items"] if scoring.is_buildable(it)]
    own = {n: sbs.printed_totals([n], ibn)[0] for n in pool}
    bad, checks = [], 0
    for god, arch, six in _builds(snapshot):
        for k in range(6):
            pre = six[:k]
            before, _, _ = sbs.build_stats(pre, ibn)
            for x in pool:
                if x in pre:
                    continue
                after, _, _ = sbs.build_stats(pre + [x], ibn)
                for stat, v in own[x].items():
                    if v > 0:
                        checks += 1
                        if after.get(stat, 0.0) < before.get(stat, 0.0) - 1e-9:
                            bad.append((god, arch, k, x, stat))
    assert checks > 10_000
    assert not bad, bad[:10]


#: Breakpoints where a figure FALLS from 2 to 4 or 4 to 6 items, on the frozen
#: inputs. Reviewed 2026-11-03, NOT fixed by the audit session; each was a
#: finding in its PR. A NEW entry fails the test; one that stops occurring is
#: reported stale.
#:   * Bellona sustained_*: Berserker's Shield reads the fight's health bar, so
#:     Hussar's Wings' 500 health keeps her above its threshold longer.
#: Gone 2026-11-04, the cause fixed (`side_by_side` SURVIVAL block): eight
#: ehp_* entries on Thanatos and Zeus (core and model), where the fight run's
#: lifesteal and kill-heals landed only on a LIVE target, so more damage
#: killed the squishy sooner and healed less — Thanatos's core read 6704 ->
#: 5457 physical from 4 to 6 items, now 6784 -> 6784. Fenrir's `model` pair
#: had stopped occurring on 2026-11-04 for an unrelated reason (its six changed).
#: Gone 2026-11-05 with `price_passive_sim` (register §4.32): Bellona's `core`
#: six changed, the Berserker's Shield / Hussar's Wings pairing above no longer
#: occurs in it, and both sustained_* entries stopped. Her build moved; the
#: mechanism in `side_by_side` is untouched and will reappear on any build
#: that pairs the two.
#: Added 2026-12-14 (STATE.md §4.35, NOT fixed there): Chaac's `model` six
#: became Jotunn's Revenge, Kinetic Cuirass, Shield Splitter, Freya's Tears,
#: Draconic Scale, Amanita Charm. sustained_squishy reads 3651 at five items
#: and 3466 at six: the ability channel loses 240 (1591 -> 1351, one cast's
#: worth) while Kinetic Cuirass's proc rises 51 on Amanita's 300 health, with
#: the same one kill and one assist. Amanita added to any four or five of the
#: others does not reproduce it, so it is the clock's cast timing on this
#: exact six rather than the item; worth a look in `side_by_side`'s schedule.
#: Back 2026-12-25 with the full passive-value re-measure: Bellona's `core`
#: six is again a Berserker's Shield / Hussar's Wings pairing (Berserker's
#: Shield, Shield Splitter, Kinetic Cuirass, Freya's Tears, Hussar's Wings,
#: Amanita Charm). sustained_squishy 3053 -> 2977 and sustained_tank 1864 ->
#: 1814 from 4 to 6 items, the mechanism in the first bullet above.
#: Gone 2026-12-25 the same day: Chaac's `model` six is unchanged, but with
#: Kinetic Cuirass charging on 4 attacks the cast timing no longer loses the
#: ability (1591 at 4, 5 and 6 items); sustained_squishy reads 3408 -> 3455 ->
#: 3495.
#: Gone 2026-12-27 with register §4.36 (the lead build's no-aspect record and
#: `unknown_win_shrink` 1.0): Bellona's `core` swaps Shield Splitter for Hide
#: of the Nemean Lion. Berserker's Shield and Hussar's Wings are both still in
#: it, so the mechanism is untouched; this six simply no longer reads a drop
#: at either breakpoint.
KNOWN_POWER_DROPS = set()


@pytest.fixture(scope="module")
def breakpoint_power(frozen, ibn, snapshot):
    tg = ma._targets(frozen["context"])["Conquest"]
    return {(god, arch): {k: sbs.power(frozen["gods"][god], six[:k], ibn, tg) for k in (2, 4, 6)}
            for god, arch, six in _builds(snapshot)}


def test_power_rises_from_two_to_four_to_six_items(breakpoint_power):
    drops = set()
    for (god, arch), pw in breakpoint_power.items():
        for key in sbs.DAMAGE_KEYS + sbs.SURVIVAL_KEYS:
            a, b, c = (pw[k][key] for k in (2, 4, 6))
            if a > b + 1e-6 or b > c + 1e-6:
                drops.add((god, arch, key))
    assert not drops - KNOWN_POWER_DROPS, f"new power drops: {sorted(drops - KNOWN_POWER_DROPS)}"
    assert not KNOWN_POWER_DROPS - drops, f"stale (fixed?): {sorted(KNOWN_POWER_DROPS - drops)}"


def test_composite_power_rises_with_no_exceptions(breakpoint_power):
    def composite(pw):
        d = math.prod(pw[k] for k in sbs.DAMAGE_KEYS) ** (1 / len(sbs.DAMAGE_KEYS))
        s = math.prod(pw[k] for k in sbs.SURVIVAL_KEYS) ** (1 / len(sbs.SURVIVAL_KEYS))
        return math.sqrt(d * s)
    for key, pw in breakpoint_power.items():
        a, b, c = (composite(pw[k]) for k in (2, 4, 6))
        assert a < b < c, (key, a, b, c)


def test_power_figures_are_finite_and_positive(breakpoint_power):
    for key, pw in breakpoint_power.items():
        for k, figs in pw.items():
            for m in sbs.DAMAGE_KEYS + sbs.SURVIVAL_KEYS:
                assert math.isfinite(figs[m]) and figs[m] > 0, (key, k, m, figs[m])


def test_no_score_is_nan_or_accidentally_zero(frozen, weights, tags_map):
    from smite import efficiency
    with ma.pricing(weights):
        eff, _ = efficiency.efficiency_scores(frozen["items"])
        for v in eff.values():
            assert math.isfinite(v["score"]) and 0.0 <= v["score"] <= 1.0
        for god in ma.reference_names():
            for mode in ma.MODES:
                gb = frozen["notes"][god] if mode == "Conquest" else {"builds": []}
                rows = scoring.score_god_items(frozen["gods"][god], frozen["items"], gb, eff, weights,
                                               tags_map, scoring.resolve_profile(weights, mode))
                assert rows
                for r in rows:
                    for k, v in r.items():
                        if isinstance(v, float):
                            assert math.isfinite(v), (god, mode, r["item"], k)
                    # Zero is allowed only for a reason: no stat on this god's map
                    # (fit 0, and `offmap_efficiency` charges the rest).
                    if r["quality"] == 0.0:
                        assert r["fit"] == 0.0, (god, mode, r["item"], r)
                    assert r["total"] >= 0.0


def _strip_modes(weights):
    w = copy.deepcopy(weights)
    w.pop("modes", None)
    (w.get("team_tags") or {}).pop("share", None)
    return w


def test_modes_differ_only_through_mode_rules(frozen, weights, tags_map):
    """With the `modes` block (and the per-mode team-tag shares) removed, the
    same god on the same community record gets the same builds in all three
    modes: no code path branches on the mode's NAME."""
    stripped = _strip_modes(weights)
    for god in ("Agni", "Thanatos", "Atlas"):
        g = frozen["gods"][god]
        with ma.pricing(stripped):
            per_mode = {m: recommend.build_suggested_entries(g, frozen["items"], {"builds": []},
                                                             stripped, tags_map, m)
                        for m in ma.MODES}
        assert per_mode["Conquest"] == per_mode["Joust"] == per_mode["Arena"], god


def test_a_mode_that_sets_every_signal_ignores_the_base_signals(frozen, weights, tags_map):
    """Joust and Arena override all four signals, so the base `signals` block
    (Conquest's) must not reach them by ANY path. The strip-modes test above
    cannot see a leak from the base weights — it deletes the modes, not the
    base — and one shipped: `assemble.conversion_args` / `overflow_args` read
    base efficiency (0.35) in place of the mode's 0.5 (PR #96, finding 4).
    Perturbing the base must leave those modes' builds exactly as they were."""
    full = {m for m in ("joust", "arena")
            if set((weights["modes"][m] or {}).get("signals") or {}) >= set(weights["signals"])}
    assert full == {"joust", "arena"}, "the premise moved: a mode no longer sets every signal"
    moved = copy.deepcopy(weights)
    moved["signals"] = {k: (v * 3.0 if k == "efficiency" else v * 0.5)
                        for k, v in weights["signals"].items()}
    for god in ma.reference_names():
        g = frozen["gods"][god]
        for mode in ("Joust", "Arena"):
            with ma.pricing(weights):
                a = recommend.build_suggested_entries(g, frozen["items"], {"builds": []},
                                                      weights, tags_map, mode)
            with ma.pricing(moved):
                b = recommend.build_suggested_entries(g, frozen["items"], {"builds": []},
                                                      moved, tags_map, mode)
            assert a == b, (god, mode)


def test_the_mode_rules_do_change_builds(snapshot):
    """The control for the test above: with the rules in, modes differ."""
    moved = sum(snapshot[g]["Conquest"]["builds"]["core"] != snapshot[g]["Joust"]["builds"]["core"]
                for g in snapshot)
    assert moved >= 3


def test_the_conquest_model_build_prices_adjustments_at_qualitys_scale(frozen, weights, tags_map,
                                                                        monkeypatch):
    """`model` ranks by `quality` = (eff·e + fit·f)/(eff + fit), so efficiency
    enters it at eff/(eff + fit) — 0.70 in Conquest — and the conversion bonus
    and cap-overflow charge, both on the efficiency scale, must enter at that
    weight too. Until 2026-11-04 both were weighted at the blended total's 0.35
    in Conquest: half (STATE.md §5, the PR #97 leak one archetype over). In
    Joust and Arena eff + fit = 1.0, so the two scales agree."""
    from smite import assemble
    seen = []
    real = assemble.assemble_core_converged

    def spy(rows, items_by_name, **kw):
        if kw.get("score_key") == "quality":
            seen.append(kw)
        return real(rows, items_by_name, **kw)

    monkeypatch.setattr(assemble, "assemble_core_converged", spy)
    god = frozen["gods"][ma.reference_names()[0]]
    for mode in ("Conquest", "Joust", "Arena"):
        seen.clear()
        with ma.pricing(weights):
            recommend.build_suggested_entries(god, frozen["items"], {"builds": []},
                                              weights, tags_map, mode)
        sig = scoring.resolve_profile(weights, mode, None)["signals"]
        # `quality_efficiency_share` (0.50 since 2026-12-14, STATE.md §4.35)
        # when set, else the signals' own ratio.
        expect = scoring.quality_efficiency_share({**weights, "signals": sig})
        assert seen, mode
        for kw in seen:
            assert kw["conversion"]["weight"] == pytest.approx(expect), mode
            assert kw["cap_overflow"]["weight"] == pytest.approx(
                float(weights["cap_overflow"]) * expect), mode
    assert weights["signals"]["efficiency"] / (
        weights["signals"]["efficiency"] + weights["signals"]["fit"]) == pytest.approx(0.70)


def test_the_conquest_model_build_depends_only_on_the_eff_fit_ratio(frozen, weights, tags_map):
    """`quality` is invariant to scaling efficiency and fit together, so the
    `model` build must be too. With the adjustments at the blended total's
    scale it was not: doubling both doubled the converter's pull and nothing
    else's."""
    moved = copy.deepcopy(weights)
    moved["signals"] = dict(weights["signals"],
                            efficiency=weights["signals"]["efficiency"] * 2,
                            fit=weights["signals"]["fit"] * 2)
    for god in ma.reference_names():
        g = frozen["gods"][god]
        with ma.pricing(weights):
            a = recommend.build_suggested_entries(g, frozen["items"], {"builds": []},
                                                  weights, tags_map, "Conquest")
        with ma.pricing(moved):
            b = recommend.build_suggested_entries(g, frozen["items"], {"builds": []},
                                                  moved, tags_map, "Conquest")
        pick = lambda es: [e["slot_order"] for e in es if e["archetype"] == "model"]
        assert pick(a) == pick(b), god


def test_every_mana_stack_build_holds_a_converter(snapshot):
    """The flavor's defining item is in the CORE, not only in the pool
    (`require.any_item`, 2026-11-04). On the shipped data 111 of 219
    mana-stack builds held neither converter just before it, and 9 of these 27."""
    converters = {"Transcendence", "Book of Thoth"}
    seen = 0
    for god in ma.reference_names():
        for mode in ma.MODES:
            for name, six in snapshot[god][mode]["builds"].items():
                if name.startswith("mana-stack"):
                    seen += 1
                    assert converters & set(six), (god, mode, name, six)
    assert seen > 10


def test_the_heldout_check_says_plainly_when_it_cannot_score_a_change():
    """Joust and Arena have no community outcome data, and `validate` assembles
    Conquest's base-kit `core` alone, so the held-out delta is zero by
    construction for a change that moves anything else (PR #97's mode-weight
    fix read +0.0000 that way). The command must say so in words rather than
    print a PASS that reads like a measurement."""
    none = {ma.SCORED: 4, "Conquest": 0, "Joust": 0, "Arena": 0}
    assert ma.blind_spot_note(none) is None
    only = ma.blind_spot_note({ma.SCORED: 0, "Conquest": 0, "Joust": 3, "Arena": 2})
    assert only.startswith("NOT SCORED") and "3 Joust, 2 Arena" in only
    assert "reference" in only and "no community record" in only
    model_only = ma.blind_spot_note({ma.SCORED: 0, "Conquest": 5, "Joust": 0, "Arena": 0})
    assert model_only.startswith("NOT SCORED") and "5 Conquest" in model_only
    both = ma.blind_spot_note({ma.SCORED: 1, "Conquest": 0, "Joust": 3, "Arena": 0})
    assert both.startswith("PARTLY SCORED") and "core part only" in both


def test_reference_changes_are_counted_per_mode(snapshot):
    """Only Conquest's `core` is in the scored bucket; a Conquest model line,
    a Joust core line and an Arena verdict are all unscored."""
    moved = copy.deepcopy(snapshot)
    god = ma.reference_names()[0]
    moved[god]["Joust"]["builds"]["core"] = list(reversed(moved[god]["Joust"]["builds"]["core"]))
    moved[god]["Arena"]["verdict"] = "something else"
    moved[god]["Conquest"]["builds"]["model"] = ["X"] + moved[god]["Conquest"]["builds"]["model"][1:]
    zero = {ma.SCORED: 0, **{m: 0 for m in ma.MODES}}
    assert ma.reference_changes_by_mode(snapshot, snapshot) == zero
    assert ma.reference_changes_by_mode(snapshot, moved) == dict(zero, Conquest=1, Joust=1, Arena=1)
    moved[god]["Conquest"]["builds"]["core"] = ["X"] + moved[god]["Conquest"]["builds"]["core"][1:]
    assert ma.reference_changes_by_mode(snapshot, moved)[ma.SCORED] == 1

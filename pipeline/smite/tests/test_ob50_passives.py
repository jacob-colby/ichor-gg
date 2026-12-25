"""Eight passive rules re-read against the Open Beta 50 item text (2026-12-25).

The item text moved after `data/_passive_values.yaml` was measured (2026-11-08)
and the rules below still ran the old numbers: Kinetic Cuirass charged on 3
attacks (the item says 4), Riptalon added a "+10% damage above 50% health"
clause the item no longer has, and six more. The text each test reads is
frozen in `fixtures/frozen/ob50_passives/items.json` on 2026-12-25 from the
live item notes. **Never regenerate that fixture to make a test pass**: if the
wiki moves, re-read the simulator. The tests these replace read the Open Beta
46 fixture and its numbers; they are in git history.
"""
import json
from pathlib import Path

import pytest

from smite import passive_sim as ps, side_by_side as sbs
from smite.tests.test_fight import armed
from smite.tests.test_side_by_side import item, target, toy_ability, toy_god

FROZEN = Path(__file__).resolve().parent / "fixtures" / "frozen" / "ob50_passives"


def text(name):
    items = {it["name"]: it for it in json.loads((FROZEN / "items.json").read_text(encoding="utf-8"))}
    return items[name]["passive"]


def live(name, stats=None):
    return item(name, stats, passive=text(name))


def test_every_rule_here_is_simulated_on_its_open_beta_50_text():
    for name in ("Kinetic Cuirass", "Demon Blade", "Riptalon", "Qin's Blade", "Soul Reaver",
                 "Doom Orb", "Contagion", "Oath-Sworn Spear"):
        assert ps.lookup(live(name)).status == ps.SIMULATED, name


def test_kinetic_cuirass_charges_on_every_fourth_attack_taken():
    assert "Damaged by 4 Attacks from gods: Gain Kinetic. Stacks up to 2 times." in text("Kinetic Cuirass")
    items = {"Kinetic Cuirass": live("Kinetic Cuirass", {"Max Health": "300"})}
    # Attacks taken every 0.5s from t=0. Charges after the 4th, 8th ... 20th:
    # t = 1.5, 3.5, 5.5, 7.5, 9.5 (the enemy's hit lands after our swing at the
    # same instant). Our swings at whole seconds spend one each: 2, 4, 6, 8;
    # the charge at 9.5 has no swing left in the window. Four of 40 + 4% x 2300.
    t = armed(target(base_health=1e6), phys_dps=30.0, attack_every=0.5)
    s = sbs.Sim(toy_god(), ["Kinetic Cuirass"], items, t, enemy="both")
    s.run_window()
    assert ps.KINETIC_HITS == 4
    assert s.by_item["Kinetic Cuirass"] == pytest.approx(4 * ps.kinetic_shockwave(2300.0))


def test_demon_blade_is_thirty_five_percent_attack_speed():
    assert "Critically Strike: +35% Attack Speed for 3s." in text("Demon Blade")
    assert ps.DEMON_BLADE_AS == 35.0
    s = sbs.Sim(toy_god(), ["Demon Blade"], {"Demon Blade": live("Demon Blade", {"Critical Chance": "100%"})},
                target())
    s.state["Demon Blade"] = {"times": [0.0]}
    s.t = 1.0
    assert ps._demon_bonus(s, "Attack Speed %", 0.0) == pytest.approx(35.0)


def test_riptalon_no_longer_adds_damage_at_full_health_and_keeps_its_low_health_lifesteal():
    assert "Above 50%" not in text("Riptalon")
    assert "While Below 50% Health: Attacks gain +25% Damage +7.5% Lifesteal" in text("Riptalon")
    assert ps.REGISTRY["Riptalon"].on_attack is None
    s = sbs.Sim(toy_god(), ["Riptalon"], {"Riptalon": live("Riptalon", {"Strength": "0"})}, target())
    assert ps._riptalon_bonus(s, "Lifesteal %", 0.0) == 0.0
    s.hp = 0.4 * s.max_health
    assert ps._riptalon_bonus(s, "Lifesteal %", 0.0) == pytest.approx(7.5)


def test_qins_blade_item_health_share_grows_one_percent_per_sixty_item_strength():
    assert "+5% Target Item Health (+1% for every 60 Attack Damage and Strength from your items)" in text("Qin's Blade")
    assert ps.qins_item_health_share(0.0) == pytest.approx(0.05)
    assert ps.qins_item_health_share(120.0) == pytest.approx(0.07)
    items = {"Qin's Blade": live("Qin's Blade", {"Strength": "60"})}
    t = target(base_health=2000.0, item_health=1000.0)
    s = sbs.Sim(toy_god(), ["Qin's Blade"], items, t, window=1.0)
    s.run_window()
    assert s.by_item["Qin's Blade"] == pytest.approx(0.02 * 2000 + 0.06 * 1000)   # one swing, no protection


def test_soul_reaver_item_health_share_grows_half_a_percent_per_eighty_item_intelligence():
    assert "+3% Target Item Health (+0.5% for every 80 Intelligence from your items)" in text("Soul Reaver")
    god = toy_god([toy_ability(cooldown=4)])
    items = {"Soul Reaver": live("Soul Reaver", {"Intelligence": "160"})}
    t = target(base_health=2000.0, item_health=500.0)
    s = sbs.Sim(god, ["Soul Reaver"], items, t)
    s.run_window()
    assert ps.soul_reaver_item_health_share(160.0) == pytest.approx(0.04)
    assert s.by_item["Soul Reaver"] == pytest.approx(4 * (0.012 * 2000 + 0.04 * 500))


def test_doom_orb_stacks_last_fifteen_seconds():
    assert "Stacks last 15s" in text("Doom Orb")
    items = {"Doom Orb": live("Doom Orb", {"Intelligence": "70"})}
    s = sbs.Sim(toy_god(), ["Doom Orb"], items, target())
    s._takedown("assist")
    assert s.stat("Intelligence") == 110.0
    s.t = 10.0
    assert s.stat("Intelligence") == 110.0
    s.t = 15.0
    assert s.stat("Intelligence") == 102.0


def test_contagion_is_seven_tenths_of_a_percent_per_stack_with_eight_at_most():
    assert "Deal Magical Damage = 0.7% Max Health per stack" in text("Contagion")
    assert "Apply +4 Stacks Maximum 8 Stacks" in text("Contagion")
    s = sbs.Sim(toy_god(), ["Contagion"], {"Contagion": live("Contagion", {"Max Health": "0"})}, target())
    hit = {"raw": 1.0, "dtype": "physical", "kind": "attack"}
    s.target_healed = 150.0
    ps._contagion_taken(s, hit)
    assert s.state["Contagion"]["stacks"] == 1 + 4          # one whole hundred
    ps._contagion_taken(s, hit)
    assert s.state["Contagion"]["stacks"] == 6              # the same 150 is not re-counted
    for _ in range(5):
        ps._contagion_taken(s, hit)
    assert s.state["Contagion"]["stacks"] == 8              # the cap
    ev = sbs.Event(0.0, "attack", "Basic Attack", 0.0)
    ps._contagion_attack(s, ev)
    assert ev.procs[0][0] == pytest.approx(8 * 0.007 * 2000.0)
    assert s.state["Contagion"]["stacks"] == 0


def test_oath_sworn_spear_runs_the_open_beta_49_numbers_and_refuses_the_old_text():
    assert "Physical Protection is reduced by 6 for 4s" in text("Oath-Sworn Spear")
    assert "This effect increases by 2 Physical Protection" in text("Oath-Sworn Spear")
    god = toy_god([toy_ability(damage=100, cooldown=20, scaling="0% Strength")])
    items = {"Oath-Sworn Spear": live("Oath-Sworn Spear", {"Strength": "0"})}
    s = sbs.Sim(god, ["Oath-Sworn Spear"], items, target(prot=100.0))
    s.run_window()
    assert s.flat_shred_at(1.0, "physical") == pytest.approx(6.0)
    assert s.flat_shred_at(5.0, "physical") == pytest.approx(0.0)
    for _ in range(40):
        ps._oath_sworn_takedown(s, "assist")
    assert s.state["Oath-Sworn Spear"]["points"] == pytest.approx(20.0)
    ob46 = ("Ability Hit: Target's Physical Protection is reduced by 5 for 4s. On God Kill or "
            "Assist: This effect increases by 1 Physical Protection. This effect caps at 20 "
            "total Physical Protection reduction.")
    pv = ps.lookup(item("Oath-Sworn Spear", passive=ob46))
    assert pv.status == ps.NOT_SIMULATED
    assert "changed since the simulator was written" in pv.assumptions[0]

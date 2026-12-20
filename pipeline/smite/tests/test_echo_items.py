"""The Cosmic Horror and Eye of the Storm, simulated as an EXPECTED count of
Echoes (2026-12-20).

They were refused because `combat.echo_multiplier` carries Echo as an
expectation, so there is no Echo event to count. That is still true, and
`test_passive_sim_coverage.test_echo_really_is_an_expected_multiplier_with_no_countable_instance`
still holds it. What changed is the reading of what follows: the multiplier is
`1 + chance x share`, so a landed ability earns `chance` Echoes in expectation,
and an item that pays out on every Nth Echo pays `chance / N` of its payload
per landed ability in the steady state. The arithmetic below is hand-computed
off the TOY god (`test_side_by_side.toy_god`) and the Open Beta 50 text frozen
in `fixtures/frozen/echo_items/items.json` on 2026-12-20. **Never regenerate
that fixture to make a test pass**: if the wiki moves, re-read the simulator.
"""
import json
from pathlib import Path

import pytest

from smite import combat, passive_sim as ps, side_by_side as sbs
from smite.tests.test_side_by_side import item, target, toy_ability, toy_god

FROZEN = Path(__file__).resolve().parent / "fixtures" / "frozen" / "echo_items"


def frozen():
    return {it["name"]: it for it in json.loads((FROZEN / "items.json").read_text(encoding="utf-8"))}


def run(name, stats, cooldown=2.0, window=4.5):
    """A zero-damage ability on the toy god, so the item's proc is all there is."""
    god = toy_god([toy_ability(damage=0, cooldown=cooldown, scaling="0% Strength")])
    items = {name: item(name, stats, passive=frozen()[name]["passive"])}
    s = sbs.Sim(god, [name], items, target(base_health=1e9), window=window)
    s.run_window()
    return s


def test_both_items_are_simulated_on_ability_hits():
    for name in ("The Cosmic Horror", "Eye of the Storm"):
        p = ps.REGISTRY[name]
        assert p.status == ps.SIMULATED
        assert p.on_ability is not None
        assert any("echo_multiplier" in a for a in p.assumptions)
        assert any("no expiry" in a for a in p.assumptions)


def test_the_clauses_read_are_in_the_text():
    ch = frozen()["The Cosmic Horror"]["passive"]
    for clause in ("Each time you Echo: +1 Stack", "At 3 Stacks: Next time you Echo",
                   "Bonus Magical Damage (20 + 30% Intelligence)",
                   "Tentacles can spawn once every second"):
        assert clause in ch
    eye = frozen()["Eye of the Storm"]["passive"]
    for clause in ("Each time you Echo: Gain +1 Stack", "At 10 Stacks Next time you Echo",
                   "dealing Physical Damage every .5s for 3s", "Damage = 10 + 15% of your Strength"):
        assert clause in eye
    assert ps.COSMIC_HORROR_CYCLE == 3 + 1
    assert ps.EYE_OF_THE_STORM_CYCLE == 10 + 1
    assert ps.EYE_OF_THE_STORM_TICKS == 3.0 / 0.5


def test_the_echo_count_reads_the_same_chance_as_the_multiplier():
    """One landed ability earns Echo/100 Echoes, clipped as the multiplier clips."""
    for echo in (0.0, 20.0, 30.0, 100.0, 140.0):
        s = run("Eye of the Storm", {"Echo": str(echo)})
        share = combat.echo_multiplier(echo) - 1.0
        assert ps.echoes_per_ability_hit(s) == pytest.approx(share / combat.ECHO_ABILITY_SHARE)


def test_cosmic_horror_pays_a_quarter_tentacle_per_expected_echo():
    # Casts at 0, 2, 4. Intelligence 55, Echo 20: tentacle 20 + 16.5 = 36.5,
    # 0.20 / 4 of it per hit, three hits, no protection.
    s = run("The Cosmic Horror", {"Intelligence": "55", "Echo": "20"})
    assert s.by_item["The Cosmic Horror"] == pytest.approx(3 * 0.20 / 4 * 36.5)


def test_eye_of_the_storm_pays_an_eleventh_storm_per_expected_echo():
    # Strength 50, Echo 30: a storm is 6 x (10 + 7.5) = 105, 0.30 / 11 per hit.
    s = run("Eye of the Storm", {"Strength": "50", "Echo": "30"})
    assert s.by_item["Eye of the Storm"] == pytest.approx(3 * 0.30 / 11 * 105)


def test_at_100_echo_the_expectation_is_the_literal_count():
    """Every ability Echoes at 100, so the stack text can be counted by hand:
    20 casts are 20 Echoes, five tentacles and one storm and 9/11 of the next."""
    s = run("The Cosmic Horror", {"Intelligence": "0", "Echo": "100"}, window=39.0)
    assert len(s.casts) == 20
    assert s.by_item["The Cosmic Horror"] == pytest.approx(5 * 20.0)
    s = run("Eye of the Storm", {"Strength": "0", "Echo": "100"}, window=39.0)
    assert s.by_item["Eye of the Storm"] == pytest.approx(20 / 11 * 6 * 10.0)


def test_cosmic_horror_never_books_more_than_one_tentacle_in_a_second():
    # Casts every 0.2s from 0 to 0.8: five hits inside one second at 100 Echo
    # would be 1.25 tentacles; the text allows one.
    s = run("The Cosmic Horror", {"Intelligence": "0", "Echo": "100"}, cooldown=0.2, window=0.9)
    assert len(s.casts) == 5
    assert s.by_item["The Cosmic Horror"] == pytest.approx(1.0 * 20.0)


def test_the_payload_types_are_the_texts():
    s = run("The Cosmic Horror", {"Intelligence": "100", "Echo": "40"})
    s2 = sbs.Sim(toy_god([toy_ability(damage=0, cooldown=2, scaling="0% Strength")]), ["The Cosmic Horror"],
                 {"The Cosmic Horror": item("The Cosmic Horror", {"Intelligence": "100", "Echo": "40"})},
                 target(base_health=1e9, magical_prot=100.0), window=4.5)
    s2.run_window()
    assert s2.by_item["The Cosmic Horror"] == pytest.approx(s.by_item["The Cosmic Horror"] * combat.mitigation(100.0))

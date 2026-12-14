import json
from pathlib import Path

import pytest
from bs4 import BeautifulSoup

from smite import smitebrain_parser

FIXTURES = Path(__file__).parent / "fixtures"


def _chiron_build_html():
    return (FIXTURES / "chiron_smitebrain.html").read_text(encoding="utf-8")


def test_parse_build_page_extracts_top_pick_per_core_slot_in_order():
    result = smitebrain_parser.parse_build_page(_chiron_build_html())

    top = [{"name": i["name"], "pick_rate": i["pick_rate"], "win_rate": i["win_rate"]} for i in result["items"]]
    assert top == [
        {"name": "Transcendence", "pick_rate": 0.61, "win_rate": 0.49},
        {"name": "Ninja Tabi", "pick_rate": 0.58, "win_rate": 0.50},
        {"name": "Devourer's Gauntlet", "pick_rate": 0.55, "win_rate": 0.52},
    ]


def test_parse_build_page_excludes_relics_and_starters():
    result = smitebrain_parser.parse_build_page(_chiron_build_html())

    names = [item["name"] for item in result["items"]]
    assert "Purification Beads" not in names
    assert "Bluestone Brooch" not in names


def test_parse_build_page_excludes_lower_pick_rate_core_alternatives():
    result = smitebrain_parser.parse_build_page(_chiron_build_html())

    names = [item["name"] for item in result["items"]]
    assert "Jotunn's Revenge" not in names
    assert "Red Dragon Proxy" not in names


def test_parse_build_page_extracts_aspects_separately_from_items():
    result = smitebrain_parser.parse_build_page(_chiron_build_html())

    assert {"name": "Aspect of the Heroic Tutor", "pick_rate": 0.91, "win_rate": 0.53} in result["aspects"]
    assert {"name": "Aspect of the Other Thing", "pick_rate": 0.09, "win_rate": 0.45} in result["aspects"]
    assert not any(a["name"].startswith("Aspect") for a in result["items"])
    assert len(result["aspects"]) == 2


def test_parse_build_page_survives_extra_flex_wrapper_around_icon():
    """Regression test: an icon-centering wrapper div around the <img> that
    also happens to carry class="flex" (an ordinary Tailwind pattern) must
    not cause the tile to be silently dropped. Walking up from the <img> via
    find_parent("div", class_="flex") would incorrectly land on this inner
    wrapper instead of the true tile container, whose stat div would then be
    unreachable. Exercised here against an Aspect tile, since _parse_aspects
    is the function that anchors off the stat div and walks upward — the
    same shape of risk the original (pre-rewrite) parser guarded against."""
    html = """
    <div class="flex gap-1">
      <div class="flex shrink-0 flex-col items-center gap-2">
        <div class="flex items-center justify-center rounded border">
          <a href="/items/aspect-of-the-heroic-tutor">
            <img alt="Aspect of the Heroic Tutor" src="https://images.smitebrain.com/images/items/icons/aspect-of-the-heroic-tutor"/>
          </a>
        </div>
        <div class="text-xs text-gray-400">91% pick<br/> 53% win</div>
      </div>
    </div>
    """

    result = smitebrain_parser.parse_build_page(html)

    assert {"name": "Aspect of the Heroic Tutor", "pick_rate": 0.91, "win_rate": 0.53} in result["aspects"]
    assert len(result["aspects"]) == 1
    assert result["items"] == []


def test_parse_build_page_stops_scanning_core_slots_at_the_next_heading():
    """Regression test for the <h2> boundary stop in
    _parse_core_recommended_build. On the real page Core is currently the
    last section, so nothing else exercises this line — without this test,
    a later page layout change (e.g. a "Matchups" section added after Core)
    with its own digit-labeled, font-semibold div could be silently mistaken
    for a 4th Core slot, exactly the "scans too much of the page" bug class
    this whole fix round exists to prevent."""
    html = """
    <div class="border-neutral bg-base-300 flex w-full min-w-0 flex-col gap-3 border p-3">
      <div class="flex items-center justify-between">
        <h2 class="border-accent border-l-2 pl-2 text-xl font-semibold text-white">Core</h2>
        <label class="label cursor-pointer gap-2 text-sm text-gray-400">Split by Slot</label>
      </div>
      <div class="flex items-start gap-2">
        <div class="mt-5 flex min-h-4 min-w-4 shrink-0 items-center justify-center font-semibold">1</div>
        <div class="flex gap-1 overflow-x-auto overscroll-x-contain pb-2">
          <div class="flex shrink-0 flex-col items-center gap-2 font-medium">
            <a href="/items/transcendence"><img alt="Transcendence" src="x"/></a>
            <div class="text-xs text-gray-400">61% pick<br/> 49% win</div>
          </div>
        </div>
      </div>
    </div>

    <h2 class="border-accent border-l-2 pl-2 text-xl font-semibold text-white">Matchups</h2>
    <div class="flex items-start gap-2">
      <div class="mt-5 flex min-h-4 min-w-4 shrink-0 items-center justify-center font-semibold">1</div>
      <div class="flex gap-1 overflow-x-auto overscroll-x-contain pb-2">
        <div class="flex shrink-0 flex-col items-center gap-2 font-medium">
          <a href="/items/decoy-item"><img alt="Decoy Item" src="x"/></a>
          <div class="text-xs text-gray-400">99% pick<br/> 99% win</div>
        </div>
      </div>
    </div>
    """

    result = smitebrain_parser.parse_build_page(html)

    assert result["items"] == [{"name": "Transcendence", "pick_rate": 0.61, "win_rate": 0.49}]
    assert "Decoy Item" not in [item["name"] for item in result["items"]]


def test_core_build_dedups_via_next_best_alternative():
    # Slot 1 and slot 2 both top-pick Titan's Bane; slot 2 must fall to its
    # next-best alternative so the build has no duplicate item.
    html = """
    <h2>Core</h2>
    <div class="font-semibold">1</div>
    <div>
      <div class="flex"><img alt="Titan's Bane"><div class="text-xs">40% pick 58% win</div></div>
      <div class="flex"><img alt="Deathbringer"><div class="text-xs">30% pick 55% win</div></div>
    </div>
    <div class="font-semibold">2</div>
    <div>
      <div class="flex"><img alt="Titan's Bane"><div class="text-xs">27% pick 52% win</div></div>
      <div class="flex"><img alt="The Crusher"><div class="text-xs">26% pick 67% win</div></div>
    </div>
    """
    from smite import smitebrain_parser
    result = smitebrain_parser.parse_build_page(html)
    names = [e["name"] for e in result["items"]]
    assert names == ["Titan's Bane", "The Crusher"]   # no duplicate


def test_parse_build_page_captures_per_slot_alternates():
    result = smitebrain_parser.parse_build_page(_chiron_build_html())
    # at least one slot should carry alternates (the lower-pick tiles we used to drop)
    with_alts = [it for it in result["items"] if it.get("alternates")]
    assert with_alts, "expected some slots to have alternates"
    alt = with_alts[0]["alternates"][0]
    assert "name" in alt and "pick_rate" in alt and "win_rate" in alt


# ---------------------------------------------------------------------------
# parse_god_index
#
# The index is a SvelteKit `devalue` payload: one flat array where every value
# inside an object is an INDEX into that array. Decoding it by matching on key
# names works until a real integer collides with a valid index, so the parser
# dereferences properly and these tests pin that.
# ---------------------------------------------------------------------------

def _god_index_fixture():
    path = Path(__file__).parent / "fixtures" / "smitebrain_god_index.json"
    return json.loads(path.read_text(encoding="utf-8"))


def test_parse_god_index_returns_every_god_with_a_denominator():
    rows = smitebrain_parser.parse_god_index(_god_index_fixture())
    assert len(rows) == 87
    assert len({r["god"] for r in rows}) == 87
    assert all(r["matches_played"] > 0 for r in rows)


def test_parse_god_index_dereferences_values_rather_than_returning_pointers():
    rows = smitebrain_parser.parse_god_index(_god_index_fixture())
    hades = next(r for r in rows if r["god"] == "Hades")
    # Wins and losses are the point; a pointer would surface as a small int
    # that happens to look like a plausible count, so check the arithmetic.
    assert hades["matches_won"] == 445
    assert hades["matches_played"] == 703
    assert hades["win_rate"] == pytest.approx(445 / 703, abs=1e-6)
    # Type-tagged scalars are unwrapped, not left as ["Date", "..."].
    assert hades["start_time"].startswith("2026-")


def test_parse_god_index_rows_are_god_level_not_aspect_level():
    rows = smitebrain_parser.parse_god_index(_god_index_fixture())
    assert {r["aspect"] for r in rows} == {"None"}


def test_parse_god_index_survives_a_payload_with_no_data():
    assert smitebrain_parser.parse_god_index({}) == []
    assert smitebrain_parser.parse_god_index({"nodes": [None]}) == []
    assert smitebrain_parser.parse_god_index({"nodes": [{"data": "not-a-list"}]}) == []


# ---------------------------------------------------------------------------
# Starters
#
# Scraped now, having been skipped since the first parser — "Relics and
# Starters are alternatives, not a build order". True of the ORDER, but it
# left the app with no community starter at all: the one it showed came from a
# role rule, so every Carry got the same opener regardless of what Carry
# players actually bought.
# ---------------------------------------------------------------------------

def _tile(name, pick, win):
    return (f'<div class="flex"><img alt="{name}">'
            f'<div class="text-xs">{pick}% pick {win}% win</div></div>')


def _page(starter_tiles, core_tiles=""):
    return (
        '<div class="border-neutral bg-base-300 flex"><h2>Starters</h2>'
        + starter_tiles +
        '</div>'
        '<div><div class="flex items-center justify-between"><h2>Core</h2></div>'
        '<div class="font-semibold">1</div><div>' + core_tiles + '</div></div>'
    )


def test_starters_are_ranked_by_pick_rate_and_capped():
    html = _page(_tile("Gilded Arrow", 14, 27)
                 + _tile("Sharpshooter's Arrow", 40, 57)
                 + _tile("Hunter's Cowl", 21, 57)
                 + _tile("Death's Embrace", 11, 59))
    out = smitebrain_parser.parse_build_page(html)["starters"]
    assert [s["name"] for s in out] == ["Sharpshooter's Arrow", "Hunter's Cowl", "Gilded Arrow"]
    assert out[0] == {"name": "Sharpshooter's Arrow", "pick_rate": 0.40, "win_rate": 0.57}


def test_starters_never_reach_into_the_core_section():
    """A forward walk from the heading runs straight into Core — its `h2` sits
    in a different wrapper, so a `break` on the next heading never fires, and
    Tyrfing and Jotunn's Revenge were being reported as starters."""
    html = _page(_tile("Conduit Gem", 25, 50),
                 core_tiles=_tile("Tyrfing", 55, 60) + _tile("Jotunn's Revenge", 44, 58))
    out = smitebrain_parser.parse_build_page(html)["starters"]
    assert [s["name"] for s in out] == ["Conduit Gem"]


def test_starters_dedupe_a_tile_nested_in_its_own_wrapper():
    # The markup nests a tile inside a wrapper that also matches `.flex`, so a
    # naive walk counts each starter twice.
    dup = '<div class="flex">' + _tile("Conduit Gem", 25, 50) + '</div>'
    out = smitebrain_parser.parse_build_page(_page(dup))["starters"]
    assert len(out) == 1 and out[0]["name"] == "Conduit Gem"


def test_starters_absent_section_is_empty_not_an_error():
    html = '<div><div class="flex items-center justify-between"><h2>Core</h2></div></div>'
    assert smitebrain_parser.parse_build_page(html)["starters"] == []


# ── Relics, and rates under 1% (2026-11-08) ─────────────────────────────
#
# The Relics section was skipped like Starters once was, so the app could not
# say which relic a god's players take. And every tile under 1% was read ten
# times too high: "0.7% pick" matched as "7%".


def _ra_relics_and_starters():
    """Ra's live page at ob47, 2026-11-08: the Relics and Starters section
    containers verbatim. Real markup, unlike the Chiron fixture, whose h2s are
    siblings under <body> and so cannot show that a section is scoped."""
    return (FIXTURES / "ra_smitebrain_relics_starters.html").read_text(encoding="utf-8")


def test_relics_are_read_from_their_own_section_on_the_live_markup():
    out = smitebrain_parser.parse_build_page(_ra_relics_and_starters())["relics"]
    # "Aegis of Acceleration " carries a trailing space in its alt text.
    assert out == [
        {"name": "Purification Beads", "pick_rate": 0.52, "win_rate": 0.46},
        {"name": "Aegis of Acceleration", "pick_rate": 0.46, "win_rate": 0.54},
        {"name": "Phantom Shell", "pick_rate": 0.02, "win_rate": 0.88},
        {"name": "Blink Rune", "pick_rate": 0.002, "win_rate": 1.0},
    ]


def test_starters_on_the_live_markup_stay_out_of_the_relics_section():
    parsed = smitebrain_parser.parse_build_page(_ra_relics_and_starters())
    assert [s["name"] for s in parsed["starters"]] == [
        "Pendulum of The Ages", "Archmage's Gem", "Sands of Time"]
    assert not {s["name"] for s in parsed["relics"]} & {"Pendulum of The Ages", "Conduit Gem"}


def test_a_rate_under_one_percent_keeps_its_decimal():
    """The old pattern matched "0.7% pick" as "7%": it cannot match at the "0",
    so the search slid one character. Measured over 95 gods: the wrong third
    starter on 10 (Cu Chulainn's "Sundering Axe 7%" is 0.7%)."""
    html = _page(_tile("Bluestone Brooch", 58, 57) + _tile("Bluestone Pendant", 30, 42)
                 + _tile("Sundering Axe", "0.7", 50) + _tile("Death's Embrace", 3, 63))
    out = smitebrain_parser.parse_build_page(html)["starters"]
    assert [s["name"] for s in out] == ["Bluestone Brooch", "Bluestone Pendant", "Death's Embrace"]
    tile = '<div class="flex"><img alt="X"><div class="text-xs">0.7% pick 100% win</div></div>'
    entry = smitebrain_parser._tile_entry(BeautifulSoup(tile, "html.parser").div)
    assert entry["pick_rate"] == 0.007 and entry["win_rate"] == 1.0


def test_integer_rates_store_exactly_as_before():
    tile = '<div class="flex"><img alt="X"><div class="text-xs">41% pick 53% win</div></div>'
    entry = smitebrain_parser._tile_entry(BeautifulSoup(tile, "html.parser").div)
    assert (entry["pick_rate"], entry["win_rate"]) == (0.41, 0.53)


def test_relics_are_uncapped_for_the_caller_to_filter():
    tiles = "".join(_tile(n, p, 50) for n, p in [
        ("Purification Beads", 60), ("Aegis of Acceleration", 38), ("Gauntlet of Thebes", "0.4"),
        ("Blink Rune", "0.3")])
    html = ('<div class="flex"><h2>Relics</h2>' + tiles + '</div>' + _page(_tile("Conduit Gem", 50, 50)))
    out = smitebrain_parser.parse_build_page(html)["relics"]
    assert [r["name"] for r in out] == ["Purification Beads", "Aegis of Acceleration",
                                        "Gauntlet of Thebes", "Blink Rune"]


def test_relics_absent_section_is_empty_not_an_error():
    assert smitebrain_parser.parse_build_page(_page(_tile("Conduit Gem", 25, 50)))["relics"] == []


# ── The match window (2026-11-05) ────────────────────────────────────────
#
# SmiteBrain's pages default to the NEWEST patch, and that window opens the
# hour the patch lands. The 2026-11-04 refresh read a one-day Open Beta 47
# window — 529 matches over 86 gods — and committed it: 24 of 94 gods lost
# their community record outright, 24 more were truncated, and `side_by_side`
# deleted 55 live comparison pages. `refresh.choose_community_window` picks the
# window now; this is the reading it depends on.


def _thin_window_html():
    """Achilles' live page on the default window, frozen 2026-11-05. Open
    Beta 47 was one day old; SmiteBrain publishes no Core section at all at
    that sample size, which is the whole mechanism."""
    return (FIXTURES / "achilles_smitebrain_thin_window.html").read_text(encoding="utf-8")


def test_patch_windows_are_read_off_the_page_newest_first():
    windows = smitebrain_parser.patch_windows(_thin_window_html())
    assert windows[:3] == ["ob47", "ob46", "ob45"]
    assert windows == sorted(windows, key=lambda v: int(v[2:]), reverse=True)
    assert len(set(windows)) == len(windows)


def test_the_rolling_ranges_are_left_out_on_purpose():
    """`1w`, `2w` and `1m` are offered beside the patch ids and must not be
    returned: they straddle patches, and `validate`'s Spearman floor is
    calibrated on the window resetting at each one."""
    html = _thin_window_html()
    assert 'value="1m"' in html and 'value="2w"' in html      # the page does offer them
    assert not {"1w", "2w", "1m"} & set(smitebrain_parser.patch_windows(html))


def test_patch_windows_is_empty_when_the_page_offers_no_selector():
    assert smitebrain_parser.patch_windows("<html><body>nothing</body></html>") == []


def test_a_one_day_window_parses_to_nothing_at_all():
    """Why a thin window is not a small error. The page is 36 KB with no Core
    section, so items, aspects, starters and relics all read empty — and
    `notes.merge_build_note` REPLACES the community entry, so committing this
    overwrites the only copy of a complete record."""
    parsed = smitebrain_parser.parse_build_page(_thin_window_html())
    assert parsed == {"items": [], "aspects": [], "starters": [], "starter_sightings": [],
                      "relics": []}


# ── The inline-JS selector (2026-11-30) ──────────────────────────────────
#
# SmiteBrain stopped rendering the range selector as a <select>; the patch list
# is now SvelteKit's inline `availablePatches`, with the newest entries hoisted
# into variables. Shape frozen from the live Achilles page.

INLINE_SELECTOR = (
    '<script>data: [null,(function(a,b){a.value="ob48";a.label="Open Beta 48";'
    'a.startsAt="2026-11-17T11:30:00.000Z";b.value="ob47";b.label="Open Beta 47";'
    'b.startsAt="2026-11-03T11:30:00.000Z";return {type:"data",data:{availablePatches:'
    '[a,b,{value:"ob46",label:"Open Beta 46",startsAt:"2026-10-20T11:30:00.000Z"},'
    '{value:"ob9",label:"Open Beta 9",startsAt:"2025-01-01T00:00:00.000Z"}],'
    'scope:{resolvedTime:"ob48"}}}})</script>'
)


def test_patch_windows_reads_the_inline_js_markup_including_hoisted_ids():
    assert smitebrain_parser.patch_windows(INLINE_SELECTOR) == ["ob48", "ob47", "ob46", "ob9"]


def test_a_next_patch_is_picked_up_without_a_code_change():
    """Run this against the real page on the Tuesday a patch lands: the new id
    must lead the list in whichever form the serialiser picks for it."""
    hoisted = INLINE_SELECTOR.replace('(function(a,b){', '(function(a,b,c){a.value="ob49";', 1)
    assert smitebrain_parser.patch_windows(hoisted)[0] == "ob49"
    literal = INLINE_SELECTOR.replace('availablePatches:[', 'availablePatches:[{value:"ob49",label:"x"},')
    assert smitebrain_parser.patch_windows(literal)[0] == "ob49"


def test_inline_markup_ignores_rolling_ranges_and_unrelated_values():
    html = INLINE_SELECTOR + '<script>{value:"1w"},{value:"2w"},{value:"1m"},{value:"obsidian"}</script>'
    assert not {"1w", "2w", "1m", "obsidian"} & set(smitebrain_parser.patch_windows(html))


# ── The 2026-12 shape (SmiteBrain's redesign) ────────────────────────────
#
# Real responses saved 2026-12-09: the god and item indexes on ob49 and
# Achilles' god-page data on ob48. Every run from 2026-11-30 to 12-09 read
# ZERO gods, items and build sections off these shapes and reported it as
# "0 failure(s)". See `smitebrain_parser`, "The 2026-12 shape".

def _fixture_json(name):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def test_the_2026_12_god_index_reads_every_god_past_the_layout_node():
    payload = _fixture_json("smitebrain_god_index_2026-12.json")
    # The break itself: the first data node is now the range selector's
    # layout, so the old first-node scan sees no row at all.
    assert smitebrain_parser._parse_stat_index(payload, ("god", "win_rate", "matches_played")) == []
    rows = smitebrain_parser.parse_god_index(payload)
    assert len(rows) == 97 and len({r["god"] for r in rows}) == 97
    assert {r["aspect"] for r in rows} == {"None"}
    assert {"Kumbhakarna", "Heimdallr"} <= {r["god"] for r in rows}


def test_the_2026_12_god_index_derives_wins_and_matches_the_sources_own_raw_row():
    """`matches_won` is no longer served per row; the `freshness` block is one
    raw snake_case row and says Cupid won 701 of 1,183."""
    rows = smitebrain_parser.parse_god_index(_fixture_json("smitebrain_god_index_2026-12.json"))
    cupid = next(r for r in rows if r["god"] == "Cupid")
    assert (cupid["matches_won"], cupid["matches_played"]) == (701, 1183)
    assert cupid["matches_analyzed"] == 13207
    assert cupid["start_time"] == "2026-12-01T11:30:00.000Z"
    assert cupid["end_time"].startswith("2026-12-10")


def test_the_2026_12_index_states_the_window_it_answered():
    assert smitebrain_parser.index_scope(
        _fixture_json("smitebrain_god_index_2026-12.json"))["time"] == "ob49"
    assert smitebrain_parser.index_scope(
        _fixture_json("smitebrain_item_index_2026-12.json"))["time"] == "ob49"
    assert smitebrain_parser.index_scope(_god_index_fixture()) == {}


def test_the_2026_12_item_index_reads_every_item():
    rows = smitebrain_parser.parse_item_index(_fixture_json("smitebrain_item_index_2026-12.json"))
    assert len(rows) == 241
    axe = next(r for r in rows if r["display_name"] == "Battle Axe")
    assert (axe["matches_played"], axe["matches_won"]) == (133, 65)
    assert axe["use_rate"] == pytest.approx(0.001749, abs=1e-6)


def test_the_2026_12_god_data_reads_a_six_slot_core_on_the_printed_grid():
    parsed = smitebrain_parser.parse_god_data(_fixture_json("smitebrain_achilles_data_2026-12.json"))
    assert [s["name"] for s in parsed["items"]] == [
        "Shifter's Shield", "Genji's Guard", "Freya's Tears", "Kinetic Cuirass",
        "Heartseeker", "Veve Charm"]
    first = parsed["items"][0]
    # 193 of 733 matches = 26.3%, stored on the page's whole-percent grid.
    assert (first["pick_rate"], first["win_rate"]) == (0.26, 0.49)
    assert [a["name"] for a in first["alternates"]] == ["Runeforged Hammer", "Jotunn's Revenge"]


def test_the_2026_12_aspect_rate_is_the_gods_share_not_the_windows():
    """The JSON's aspect `pickRate` is a share of every match in the window
    (0.0038); the page printed, and the notes store, the god's (106 / 733)."""
    parsed = smitebrain_parser.parse_god_data(_fixture_json("smitebrain_achilles_data_2026-12.json"))
    assert parsed["aspects"] == [{"name": "Aspect of Prowess", "pick_rate": 0.14, "win_rate": 0.49}]


def test_the_2026_12_starters_and_relics_rank_like_the_old_sections():
    parsed = smitebrain_parser.parse_god_data(_fixture_json("smitebrain_achilles_data_2026-12.json"))
    assert [s["name"] for s in parsed["starters"]] == [
        "Sundering Axe", "Bluestone Pendant", "Bluestone Brooch"]
    assert len(parsed["starter_sightings"]) == 21
    assert [r["name"] for r in parsed["relics"]][:2] == ["Sundering Arc", "Phantom Shell"]
    # Under 1% keeps one decimal, as the page printed it: 1 of 733 is 0.1%.
    assert parsed["relics"][-1] == {"name": "Shifter's Shield", "pick_rate": 0.001,
                                    "win_rate": 0.0}


def test_parse_god_page_reads_either_form():
    data = (FIXTURES / "smitebrain_achilles_data_2026-12.json").read_text(encoding="utf-8")
    assert len(smitebrain_parser.parse_god_page(data)["items"]) == 6
    assert len(smitebrain_parser.parse_god_page(_chiron_build_html())["items"]) == 3


def test_an_empty_page_is_told_apart_from_a_parsed_one():
    data = _fixture_json("smitebrain_achilles_data_2026-12.json")
    assert not smitebrain_parser.parsed_nothing(smitebrain_parser.parse_god_data(data))
    assert smitebrain_parser.parsed_nothing(smitebrain_parser.parse_god_data({}))
    assert smitebrain_parser.parsed_nothing(
        smitebrain_parser.parse_build_page(_thin_window_html()))
    # The HTML page as served since 2026-12 renders no build section: the
    # exact read that wrote nothing for 95 gods and reported no failure.
    assert smitebrain_parser.parsed_nothing(
        smitebrain_parser.parse_build_page("<html><h2>Community</h2></html>"))

"""The per-aspect community record: the feed parser, its all-or-nothing guard,
the store, and the build-note entry. Evidence for every rule is in
`smite/aspect_matches.py`'s docstring.

The parser fixtures are real responses of SmiteBrain's 2026-12 feed, saved
2026-12-10: Tsukuyomi's Aspect of Mangetsu in OB48 (the builds page's
`__data.json` and the `/data/builds` page its cursor leads to), his no-aspect
page in OB49, and Vulcan's Aspect of Fortification in OB49 (the one inventory
wider than six)."""
import base64
import copy
import json
import re
from pathlib import Path
from urllib.parse import parse_qsl, urlparse

import pytest

from smite import notes, refresh
from smite import aspect_matches as am

FIXTURES = Path(__file__).parent / "fixtures"
MANGETSU = {"name": "Aspect of Mangetsu", "value": "aspect-of-mangetsu"}
FORTIFICATION = {"name": "Aspect of Fortification", "value": "aspect-of-fortification"}
FIRST = "aspect_builds_tsukuyomi_mangetsu_ob48.json"
MORE = "aspect_builds_tsukuyomi_mangetsu_ob48_more.json"
NONE = "aspect_builds_tsukuyomi_none_ob49.json"
VULCAN = "aspect_builds_vulcan_fortification_ob49.json"


def _page(name):
    return (FIXTURES / name).read_text(encoding="utf-8")


def _doc(name):
    return json.loads(_page(name))


def _builds(name):
    doc = _doc(name)
    return doc["builds"] if "builds" in doc else am._page_view(doc, "fixture")[0]["page"]["builds"]


def _raw(name=MORE, i=0):
    return copy.deepcopy(_builds(name)[i])


def _first_cursor():
    return am.parse_page(_page(FIRST), "Tsukuyomi", "tsukuyomi", MANGETSU, "ob48")["next_cursor"]


def _more(builds, aspects=(MANGETSU,), cursor=None):
    return json.dumps({"builds": builds, "availableAspects": list(aspects),
                       "nextCursor": cursor, "exhausted": cursor is None})


# -- the parser ----------------------------------------------------------------

def test_a_recorded_first_page_parses_into_the_stored_shape():
    page = am.parse_page(_page(FIRST), "Tsukuyomi", "tsukuyomi", MANGETSU, "ob48")
    records = page["records"]
    assert len(records) == 10
    assert page["available"] == [MANGETSU]
    assert page["feed_windows"] == ["ob49", "ob48"]       # buildLabPatches, newest first
    assert page["exhausted"] is False
    assert am.cursor_scope(page["next_cursor"]) == [
        "tsukuyomi", "obsidian", "all", "aspect-of-mangetsu", "", "ob48"]
    for r in records:
        assert tuple(r) == am.RECORD_KEYS
        assert re.fullmatch(r"[0-9a-f]{16}", r["m"])
        assert r["aspect"] == "aspect-of-mangetsu"
        assert r["placement"] in (1, 2)
        assert len(r["items"]) == 6
        assert all(s is None or re.fullmatch(r"[a-z0-9-]+", s) for s in r["items"])
        assert not set(r["items"]) & am.TRINKETS
    first = records[0]
    assert first["t"] == "2026-12-01T05:21:48.000Z"
    assert first["items"] == ["book-of-thoth", "chronos-pendant", "polynomicon", "obsidian-shard",
                              "talisman-of-purification", None]
    assert first["starter"] == "archmages-gem" and first["relic"] == "aegis-of-acceleration"
    assert first["enemies"] == ["hua-mulan", "kuzenbo", "medusa", "sol", "thor"]


def test_the_page_the_cursor_leads_to_continues_the_walk():
    cursor = _first_cursor()
    first = am.parse_page(_page(FIRST), "Tsukuyomi", "tsukuyomi", MANGETSU, "ob48")["records"]
    page = am.parse_page(_page(MORE), "Tsukuyomi", "tsukuyomi", MANGETSU, "ob48", cursor=cursor)
    assert len(page["records"]) == 10 and page["feed_windows"] is None
    assert page["records"][0]["t"] < first[-1]["t"]                 # strictly older
    assert not {r["m"] for r in page["records"]} & {r["m"] for r in first}


def test_a_no_aspect_record_has_a_null_aspect():
    raw = _raw(NONE)
    assert raw["aspect"] is None
    assert am.parse_record(raw, "Tsukuyomi", None, "ob49")["aspect"] is None


def test_the_ward_slot_is_left_out_and_vulcans_mods_are_kept():
    """Every sampled record carries a ward item in its last `additional`
    slot, which the tRPC feed never reported; Fortification's mods sit in
    the `additional` slots before it and are inventory, as they were."""
    raw = _raw(VULCAN)
    assert [(a["slot"], a["item"]["slug"]) for a in raw["additional"]] == [
        (7, "shrapnel-mod"), (8, "masterwork-mod"), (9, "bifrost-shard")]
    rec = am.parse_record(raw, "Vulcan", FORTIFICATION, "ob49")
    assert rec["items"][6:] == ["shrapnel-mod", "masterwork-mod"] and len(rec["items"]) == 8
    tsukuyomi = _raw(MORE)
    assert [a["item"]["slug"] for a in tsukuyomi["additional"]][-1] in am.TRINKETS
    assert len(am.parse_record(tsukuyomi, "Tsukuyomi", MANGETSU, "ob48")["items"]) == 6


def test_no_player_name_and_no_raw_guid_reach_a_record():
    raw = _raw()
    line = am._record_line(am.parse_record(raw, "Tsukuyomi", MANGETSU, "ob48"))
    assert raw["playerName"] not in line and raw["profileSlug"] not in line
    assert raw["matchGuid"] not in line
    assert raw["matchGuid"][:8] not in line
    assert json.loads(line)["m"] == am.match_key(raw["matchGuid"])


def test_the_same_match_hashes_the_same_in_every_gods_file():
    guid = "491a8e18-8141-4125-a7c1-8dffc96e66fe"
    assert am.match_key(guid) == am.match_key(guid.upper()) == am.match_key(f" {guid} ")


def test_an_item_without_a_slug_is_slugged_from_its_name():
    raw = _raw()
    raw["core"][2] = {"name": "Brawler's Ruin", "slug": None, "empty": False}
    assert am.parse_record(raw, "Tsukuyomi", MANGETSU, "ob48")["items"][2] == "brawlers-ruin"


def test_a_slug_that_is_not_an_item_slug_is_refused():
    raw = _raw()
    raw["core"][2] = {"name": "Divine Ruin", "slug": "/gods/zeus", "empty": False}
    with pytest.raises(am.FeedCollapse, match="not an item slug"):
        am.parse_record(raw, "Tsukuyomi", MANGETSU, "ob48")


def test_an_empty_slot_is_kept_in_place_as_null():
    raw = _raw()
    raw["core"][5] = {"name": "Empty", "slug": None, "empty": True}
    assert am.parse_record(raw, "Tsukuyomi", MANGETSU, "ob48")["items"][5] is None


@pytest.mark.parametrize("core, additional", [
    (5, []),                                              # fewer than six slots
    (6, [{"slot": 6, "item": None}]),                     # overlaps core
    (6, [{"slot": 8, "item": None}, {"slot": 7, "item": None}]),   # out of order
    (6, [{"item": None}]),                                # no slot number
])
def test_an_inventory_that_is_not_slots_one_to_k_is_refused(core, additional):
    raw = _raw()
    raw["core"] = raw["core"][:1] * core
    raw["additional"] = additional
    with pytest.raises(am.FeedCollapse, match="slots|additional"):
        am.parse_record(raw, "Tsukuyomi", MANGETSU, "ob48")


def test_an_ignored_aspect_filter_is_refused():
    raw = _raw(NONE)                                      # a no-aspect record
    with pytest.raises(am.FeedCollapse, match="aspect filter was ignored"):
        am.parse_record(raw, "Tsukuyomi", MANGETSU, "ob49")


def test_an_ignored_none_filter_is_refused():
    with pytest.raises(am.FeedCollapse, match="aspect=none was ignored"):
        am.parse_record(_raw(), "Tsukuyomi", None, "ob48")


def test_an_ignored_time_filter_is_refused():
    with pytest.raises(am.FeedCollapse, match="time filter was ignored"):
        am.parse_record(_raw(), "Tsukuyomi", MANGETSU, "ob49")     # an OB48 match


def test_an_ignored_god_filter_is_refused_on_the_first_page():
    with pytest.raises(am.FeedCollapse, match="filter did not take effect"):
        am.parse_page(_page(FIRST), "Izanami", "izanami", MANGETSU, "ob48")


def test_a_cursor_scoped_to_another_god_is_refused():
    other = am.parse_page(_page(FIRST), "Tsukuyomi", "tsukuyomi", MANGETSU, "ob48")["next_cursor"]
    body = json.loads(base64.urlsafe_b64decode(other.split(".", 1)[1] + "=="))
    body["scope"][0] = "izanami"
    forged = "v2." + base64.urlsafe_b64encode(json.dumps(body).encode()).decode().rstrip("=")
    with pytest.raises(am.FeedCollapse, match="cursor is scoped to"):
        am.parse_page(_more(_builds(MORE), cursor=forged), "Tsukuyomi", "tsukuyomi", MANGETSU,
                      "ob48", cursor=other)


@pytest.mark.parametrize("cursor", ["opaque", "v3.e30", "v2.!!!", "v2.eyJzY29wZSI6IDF9"])
def test_a_cursor_of_an_unknown_shape_is_refused(cursor):
    with pytest.raises(am.FeedCollapse, match="v2 scope cursor"):
        am.cursor_scope(cursor)


@pytest.mark.parametrize("field, value", [("matchGuid", None), ("matchGuid", "abc"),
                                          ("playedAt", "yesterday"), ("result", "draw"),
                                          ("role", "Jungler"), ("core", None),
                                          ("patch", "Season 1"), ("rank", "high")])
def test_a_record_missing_a_hard_field_is_refused(field, value):
    raw = _raw()
    raw[field] = value
    with pytest.raises(am.FeedCollapse):
        am.parse_record(raw, "Tsukuyomi", MANGETSU, "ob48")


@pytest.mark.parametrize("text, cursor", [
    ("<html>", None), ("{}", None), ('{"type": "redirect", "location": "/gods"}', None),
    ('{"status": 400, "message": "This build page URL isn\'t valid."}', "c"),
    ('{"builds": {}}', "c"), ("[]", None)])
def test_a_response_that_is_not_a_page_is_refused(text, cursor):
    with pytest.raises(am.FeedCollapse):
        am.parse_page(text, "Tsukuyomi", "tsukuyomi", MANGETSU, "ob48",
                      cursor=_first_cursor() if cursor else None)


def test_a_page_out_of_order_is_refused():
    builds = list(reversed(_builds(MORE)))
    with pytest.raises(am.FeedCollapse, match="newest-first"):
        am.parse_page(_more(builds), "Tsukuyomi", "tsukuyomi", MANGETSU, "ob48",
                      cursor=_first_cursor())


def test_timestamps_are_normalised_to_one_spelling():
    assert am._norm_ts("2026-11-07T05:44:58.7Z") == "2026-11-07T05:44:58.700Z"
    assert am._norm_ts("2026-11-07T05:44:58Z") == "2026-11-07T05:44:58.000Z"


def test_the_god_slug_is_the_rule_the_community_refresh_uses():
    for god in am.conquest_gods():
        assert refresh.community_url(god) == f"{refresh.SMITEBRAIN_BASE}{am.god_slug(god)}/"


def test_feed_urls_are_the_sites_own():
    """The first page's query in the canonical order (any other is answered
    with a redirect); later pages in the order the site's own call sends."""
    assert am.feed_url("tsukuyomi", "aspect-of-mangetsu", "ob48") == (
        "https://smitebrain.com/gods/tsukuyomi/builds/__data.json"
        "?division=obsidian&time=ob48&aspect=aspect-of-mangetsu")
    assert am.feed_url("tsukuyomi", "none", "ob49", cursor="v2.abc") == (
        "https://smitebrain.com/data/builds?god=tsukuyomi&role=all&division=obsidian"
        "&aspect=none&cursor=v2.abc&time=ob49")


# -- the walk, the store, and the guard ----------------------------------------

def _rec(t, aspect="aspect-of-mangetsu", role="Mid", placement=1, items=None, m=None,
         starter="archmages-gem", relic="purification-beads"):
    return {"m": m or am.match_key(f"00000000-0000-0000-0000-{abs(hash(t)) % 10**12:012d}"),
            "t": t, "aspect": aspect, "role": role, "rank": 5000, "placement": placement,
            "items": items or ["rod-of-tahuti", "book-of-thoth", None, None, None, None],
            "starter": starter, "relic": relic, "enemies": []}


META = {"division": "obsidian",
        "windows": {"ob46": {"start": "2026-10-20T11:48:48.610Z", "end": "2026-11-03T11:28:02.357Z"},
                    "ob47": {"start": "2026-11-03T11:30:13.083Z", "end": "2026-11-08T16:24:43.807Z"}},
        "aspects": {}}


def test_records_land_in_the_window_whose_start_precedes_them(tmp_path):
    recs = [_rec("2026-11-03T11:29:00.000Z"), _rec("2026-11-03T11:31:00.000Z")]
    added = am.store_records(tmp_path, "tsukuyomi", recs, META)
    assert added == {"ob46": 1, "ob47": 1}
    with pytest.raises(am.FeedCollapse, match="predates every known window"):
        am.store_records(tmp_path, "tsukuyomi", [_rec("2026-10-01T00:00:00.000Z")], META)


def test_the_store_is_append_only_and_deduplicated(tmp_path):
    a, b = _rec("2026-11-04T00:00:00.000Z"), _rec("2026-11-05T00:00:00.000Z")
    am.store_records(tmp_path, "tsukuyomi", [b], META)
    changed = dict(b, role="Jungle")             # the same match seen again
    assert am.store_records(tmp_path, "tsukuyomi", [a, changed], META) == {"ob47": 1}
    stored = am.load_god(tmp_path, "tsukuyomi")["ob47"]
    assert [r["t"] for r in stored] == [a["t"], b["t"]]           # oldest first
    assert stored[1]["role"] == "Mid"                              # stored copy wins


def _devalue_encode(obj):
    """The inverse of `smitebrain_parser._devalue`, enough for a fake page."""
    flat = []

    def enc(v):
        i = len(flat)
        flat.append(None)
        if isinstance(v, dict):
            flat[i] = {k: enc(x) for k, x in v.items()}
        elif isinstance(v, list):
            flat[i] = [enc(x) for x in v]
        else:
            flat[i] = v
        return i
    enc(obj)
    return flat


def _cursor(scope, guid):
    body = json.dumps({"v": 2, "scope": scope, "t": 0, "m": guid, "s": 0}).encode()
    return "v2." + base64.urlsafe_b64encode(body).decode().rstrip("=")


class FakeFeed:
    """Serves the 2026-12 feed from an in-memory one, newest first: a
    window's first page as a builds-page `__data.json`, every later page as
    `/data/builds` JSON behind a scope cursor. Like the real source it is
    filtered by window, and a match belongs to the window the FAKE's own
    windows file it in (start-based, `am.window_of`) — the source's view, so
    a lagging selector or a boundary run past the patch replays as it did."""

    def __init__(self, gods, broken=None, windows=None, feed_windows=None):
        self.gods = gods                    # {slug: {"aspects", "feeds": {aspect|"none": [raw]}}}
        self.broken = broken or set()
        self.windows = windows or META["windows"]   # what the split index answers, per window
        self.feed_windows = feed_windows or sorted(
            self.windows, key=lambda w: self.windows[w]["start"], reverse=True)
        self.urls = []

    def __call__(self, url):
        self.urls.append(url)
        if url.startswith(am.INDEX_URL):
            window = re.search(r"time=(ob\d+)", url).group(1)
            w = self.windows[window]
            return json.dumps(_index_payload(window, w["start"], w["end"]))
        parsed = urlparse(url)
        q = dict(parse_qsl(parsed.query))
        if url.startswith(am.BUILDS_MORE_URL):
            slug, cursor = q["god"], q["cursor"]
        elif parsed.path.endswith("/builds/__data.json"):
            slug, cursor = parsed.path.split("/")[2], None
        else:
            # The range selector: every window the index answers for, newest first.
            options = "".join(f'<option value="{w}">{w}</option>'
                              for w in sorted(self.windows, key=lambda w: self.windows[w]["start"],
                                              reverse=True))
            return f'<select><option value="1w">1w</option>{options}</select>'
        aspect, window = q["aspect"], q["time"]
        god = self.gods[slug]
        if (slug, aspect) in self.broken:
            return '{"error": "boom"}'
        rows = [dict(b, patch=f"Open Beta {window[2:]}") for b in god["feeds"].get(aspect, [])
                if am.window_of(am._norm_ts(b["playedAt"]), {"windows": self.windows}) == window]
        if cursor:
            after = am.cursor_scope(cursor) and json.loads(
                base64.urlsafe_b64decode(cursor[3:] + "=" * (-len(cursor[3:]) % 4)))["m"]
            rows = rows[[b["matchGuid"] for b in rows].index(after) + 1:]
        chunk, more = rows[:am.PAGE_SIZE], len(rows) > am.PAGE_SIZE
        scope = [slug, am.DIVISION, "all", aspect, "", window]
        page = {"builds": chunk, "availableAspects": god["aspects"],
                "nextCursor": _cursor(scope, chunk[-1]["matchGuid"]) if more else None,
                "exhausted": not more}
        if cursor:
            return json.dumps(page)
        layout = {"availablePatches": self.feed_windows,
                  "buildLabPatches": [{"value": w, "label": f"Open Beta {w[2:]}", "startsAt": None}
                                      for w in self.feed_windows]}
        view = {"god": {"displayName": slug.title(), "slug": slug}, "page": page,
                "scope": {"role": "all", "division": am.DIVISION, "time": window,
                          "aspect": aspect, "vs": None}, "time": window}
        return json.dumps({"type": "data", "nodes": [
            None, {"type": "data", "data": _devalue_encode(layout)},
            {"type": "data", "data": _devalue_encode(view)}]})


def _index_payload(window, start, end):
    flat = [{"snapshot": 1, "selectedTime": 3}, [2],
            {"god": 4, "win_rate": 5, "matches_played": 6, "matches_won": 7, "aspect": 8,
             "start_time": 9, "end_time": 10}, window, "Tsukuyomi", 0.5, 10, 5, "None",
            ["Date", start], ["Date", end]]
    return {"type": "data", "nodes": [{"type": "data", "data": flat}]}


def _raw_at(base, t, aspect_name=None, guid_n=0):
    raw = copy.deepcopy(base)
    raw["playedAt"] = t
    raw["matchGuid"] = f"00000000-0000-0000-0000-{guid_n:012d}"
    raw["aspect"] = {"name": aspect_name, "slug": None, "empty": False} if aspect_name else None
    return raw


def _feed(n, start_hour, aspect_name, offset):
    base = _raw()
    return [_raw_at(base, f"2026-11-0{5 + (h // 24)}T{h % 24:02d}:00:00.000Z", aspect_name, offset + h)
            for h in range(start_hour + n - 1, start_hour - 1, -1)]


def _fake(mangetsu_n=25, broken=None):
    return FakeFeed({"tsukuyomi": {"aspects": [MANGETSU],
                                   "feeds": {"aspect-of-mangetsu": _feed(mangetsu_n, 0, "Aspect of Mangetsu", 0),
                                             "none": _feed(12, 0, None, 1000)}}},
                    broken=broken)


def test_an_empty_store_walks_back_to_the_newest_window_and_writes_everything(tmp_path):
    fake = _fake()
    am.refresh(fake, ["Tsukuyomi"], tmp_path, window_ids=["ob47", "ob46"], log=lambda *_: None)
    stored = am.load_god(tmp_path, "tsukuyomi")["ob47"]
    assert sum(r["aspect"] == "aspect-of-mangetsu" for r in stored) == 25
    assert sum(r["aspect"] is None for r in stored) == am.PAGE_SIZE   # the census starts on page one
    meta = am.load_meta(tmp_path)
    assert meta["aspects"]["tsukuyomi"] == [MANGETSU]
    assert set(meta["windows"]) == {"ob46", "ob47"}
    assert set(am.load_aggregate(tmp_path)) == {"ob46", "ob47"}


def test_a_second_run_stops_at_the_stored_data(tmp_path):
    am.refresh(_fake(), ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=lambda *_: None)
    fake = _fake()
    am.refresh(fake, ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=lambda *_: None)
    walked = [u for u in fake.urls if "aspect-of-mangetsu" in u]
    assert len(walked) == 1                 # the newest page already reaches the store


def test_a_broken_page_anywhere_writes_nothing(tmp_path):
    am.refresh(_fake(10), ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=lambda *_: None)
    before = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    with pytest.raises(am.FeedCollapse):
        am.refresh(_fake(25, broken={("tsukuyomi", "aspect-of-mangetsu")}), ["Tsukuyomi"],
                   tmp_path, window_ids=["ob47"], log=lambda *_: None)
    after = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    assert after == before


SHINGETSU = {"name": "Aspect of Shingetsu", "value": "aspect-of-shingetsu"}


def _two_aspects():
    return FakeFeed({"tsukuyomi": {"aspects": [MANGETSU, SHINGETSU], "feeds": {
        "aspect-of-mangetsu": _feed(25, 0, "Aspect of Mangetsu", 0),
        "aspect-of-shingetsu": _feed(25, 0, "Aspect of Shingetsu", 500),
        "none": _feed(12, 0, None, 1000)}}})


def _count(root, aspect):
    return sum(r["aspect"] == aspect for recs in am.load_god(root, "tsukuyomi").values() for r in recs)


def test_a_run_past_its_budget_defers_whole_feeds_and_the_next_run_walks_them_first(tmp_path):
    """A RUN'S BUDGET: a feed is walked whole or not at all, the furthest
    behind first. Two requests (index, no-aspect page) come before any walk;
    a budget of 3 lets exactly one feed start, and it finishes."""
    logged = []
    first = am.refresh(_two_aspects(), ["Tsukuyomi"], tmp_path, window_ids=["ob47"],
                       log=logged.append, budget=3)
    assert first["deferred"] == ["tsukuyomi/aspect-of-shingetsu"]
    assert _count(tmp_path, "aspect-of-mangetsu") == 25 and _count(tmp_path, "aspect-of-shingetsu") == 0
    assert any(line.startswith("::warning::aspect feed: 1 of 2 aspect feeds deferred")
               for line in logged)
    # Shingetsu's floor is now the oldest, so it goes first and Mangetsu waits.
    second = am.refresh(_two_aspects(), ["Tsukuyomi"], tmp_path, window_ids=["ob47"],
                        log=lambda *_: None, budget=3)
    assert second["deferred"] == ["tsukuyomi/aspect-of-mangetsu"]
    assert _count(tmp_path, "aspect-of-shingetsu") == 25 and _count(tmp_path, "aspect-of-mangetsu") == 25
    third = am.refresh(_two_aspects(), ["Tsukuyomi"], tmp_path, window_ids=["ob47"],
                       log=lambda *_: None)
    assert third["deferred"] == [] and _count(tmp_path, "aspect-of-mangetsu") == 25


# -- the no-aspect census and retention ---------------------------------------

def _none_urls(fake):
    return [u for u in fake.urls if "aspect=none" in u]


def _none_count(root, slug="tsukuyomi"):
    return sum(r["aspect"] is None for recs in am.load_god(root, slug).values() for r in recs)


def _census_fake(mangetsu_n=25, none_n=12):
    return FakeFeed({"tsukuyomi": {"aspects": [MANGETSU], "feeds": {
        "aspect-of-mangetsu": _feed(mangetsu_n, 0, "Aspect of Mangetsu", 0),
        "none": _feed(none_n, 0, None, 1000)}}})


def test_a_census_starts_on_the_first_page_it_already_fetched(tmp_path):
    """No request beyond the page every run fetches anyway: from the oldest
    match on it, the god's no-aspect matches are all stored."""
    fake = _census_fake()
    out = am.refresh(fake, ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=lambda *_: None)
    assert len(_none_urls(fake)) == 1
    assert _none_count(tmp_path) == 10                 # hours 2..11 of 0..11
    assert am.load_meta(tmp_path)["census_from"] == {"tsukuyomi": "2026-11-05T02:00:00.000Z"}
    assert out["census"] == {"tsukuyomi/none": 10}


def test_a_census_start_walks_down_past_the_hold_back_line(tmp_path):
    """Measured on the first live run (2026-12-10): ob49's `end` lagged the
    feed, and 67 of 95 gods' first pages were ALL later than it, so a start on
    page one alone stored nothing and claimed nothing. A start walks on to the
    first match the run may file, and claims from there."""
    windows = dict(META["windows"], ob47={**META["windows"]["ob47"],
                                          "end": "2026-11-05T05:30:00.000Z"})
    gods = {"tsukuyomi": {"aspects": [], "feeds": {"none": _feed(25, 0, None, 1000)}}}
    fake = FakeFeed(gods, windows=windows)
    out = am.refresh(fake, ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=lambda *_: None)
    assert len(_none_urls(fake)) == 2                  # hours 24..15 all held; 14..5 crosses
    assert am.load_meta(tmp_path)["census_from"] == {"tsukuyomi": "2026-11-05T05:00:00.000Z"}
    assert _none_count(tmp_path) == 1 and out["held"] == 19
    deferred = am.refresh(FakeFeed(gods, windows=windows), ["Tsukuyomi"], tmp_path / "tight",
                          window_ids=["ob47"], log=lambda *_: None, budget=0)
    assert deferred["census_deferred"] == ["tsukuyomi/none"]
    assert "tsukuyomi" not in am.load_meta(tmp_path / "tight").get("census_from", {})


def test_the_next_census_run_walks_whole_down_to_the_newest_census_match(tmp_path):
    am.refresh(_census_fake(), ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=lambda *_: None)
    fake = _census_fake(none_n=37)                     # 25 more, hours 12..36
    am.refresh(fake, ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=lambda *_: None)
    assert len(_none_urls(fake)) == 3                  # page one reused, two cursor pages
    stored = sorted(r["t"] for recs in am.load_god(tmp_path, "tsukuyomi").values()
                    for r in recs if r["aspect"] is None)
    assert len(stored) == 35 and stored[0] == "2026-11-05T02:00:00.000Z"
    assert am.load_meta(tmp_path)["census_from"] == {"tsukuyomi": "2026-11-05T02:00:00.000Z"}


def test_the_census_goes_after_every_aspect_feed_and_a_deferred_census_stores_nothing(tmp_path):
    """The census must not starve the aspect feeds: it spends only what they
    leave. Deferred, it stores not even its first page — that would leave a
    gap below the newest census match — and the next run closes it whole."""
    quiet = lambda *_: None
    am.refresh(_census_fake(), ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=quiet)
    logged = []
    out = am.refresh(_census_fake(mangetsu_n=40, none_n=37), ["Tsukuyomi"], tmp_path,
                     window_ids=["ob47"], log=logged.append, budget=3)
    assert out["deferred"] == [] and out["feeds"] == {"tsukuyomi/aspect-of-mangetsu": 20}
    assert out["census_deferred"] == ["tsukuyomi/none"]
    assert _none_count(tmp_path) == 10
    assert any(line.startswith("::notice::no-aspect census: 1 of 1 gods deferred") for line in logged)
    am.refresh(_census_fake(mangetsu_n=40, none_n=37), ["Tsukuyomi"], tmp_path,
               window_ids=["ob47"], log=quiet)
    assert _none_count(tmp_path) == 35


def test_a_census_that_needs_no_request_is_never_deferred(tmp_path):
    am.refresh(_census_fake(), ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=lambda *_: None)
    out = am.refresh(_census_fake(none_n=14), ["Tsukuyomi"], tmp_path, window_ids=["ob47"],
                     log=lambda *_: None, budget=0)
    assert out["census_deferred"] == [] and _none_count(tmp_path) == 12


def test_a_god_with_no_aspect_is_stored_by_the_census_and_skipped_without_it(tmp_path):
    """14 of 95 gods have no aspect. #129 stored nothing for them; the census
    is about base-kit matches, and theirs are all base-kit."""
    quiet = lambda *_: None
    gods = {"tsukuyomi": {"aspects": [], "feeds": {"none": _feed(12, 0, None, 1000)}}}
    am.refresh(FakeFeed(gods), ["Tsukuyomi"], tmp_path / "off", window_ids=["ob47"], log=quiet,
               census=False)
    assert not any((tmp_path / "off").rglob("*.jsonl"))
    am.refresh(FakeFeed(gods), ["Tsukuyomi"], tmp_path / "on", window_ids=["ob47"], log=quiet)
    assert _none_count(tmp_path / "on") == 10


def test_with_the_census_off_the_no_aspect_feed_is_one_sampled_page(tmp_path):
    """#129's behaviour, kept behind the switch: ten newest, and no claim that
    the god's no-aspect matches are whole."""
    am.refresh(_census_fake(), ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=lambda *_: None,
               census=False)
    assert _none_count(tmp_path) == am.NONE_PAGES * am.PAGE_SIZE
    assert "census_from" not in am.load_meta(tmp_path)


def test_a_census_whose_gap_reaches_a_window_no_longer_served_restarts(tmp_path):
    """The gap cannot be closed, so the claim starts over on the first page
    rather than walking every served window whole or claiming a gap."""
    old = _rec("2026-10-25T00:00:00.000Z", aspect=None)
    am.save_json(tmp_path / am.META_FILE, {**copy.deepcopy(META),
                                           "census_from": {"tsukuyomi": old["t"]}})
    am.store_records(tmp_path, "tsukuyomi", [old], META)
    fake = _census_fake()
    fake.feed_windows = ["ob47"]                                    # ob46 has aged out
    out = am.refresh(fake, ["Tsukuyomi"], tmp_path, window_ids=["ob47", "ob46"],
                     log=lambda *_: None)
    assert out["census_restarted"] == ["tsukuyomi"]
    assert len(_none_urls(fake)) == 1
    assert am.load_meta(tmp_path)["census_from"] == {"tsukuyomi": "2026-11-05T02:00:00.000Z"}


FOUR = {"ob44": {"start": "2026-09-22T11:33:41.157Z", "end": "2026-10-06T10:55:52.910Z",
                 "partial_from": "2026-09-24T23:09:08.323Z"},
        "ob45": {"start": "2026-10-06T12:26:45.817Z", "end": "2026-10-20T10:57:38.887Z"},
        **META["windows"]}


def _four_window_store(root):
    meta = {**copy.deepcopy(META), "windows": copy.deepcopy(FOUR),
            "complete_from": "2026-09-24T23:09:08.323Z"}
    recs = [_rec("2026-09-30T00:00:00.000Z"), _rec("2026-10-10T00:00:00.000Z"),
            _rec("2026-10-25T00:00:00.000Z"), _rec("2026-11-04T00:00:00.000Z")]
    am.store_records(root, "tsukuyomi", recs, meta)
    am.save_json(root / am.META_FILE, meta)
    am.save_json(root / am.AGGREGATE_FILE, {w: {"start": s["start"], "end": s["end"], "rows": []}
                                            for w, s in FOUR.items()})


def test_retention_keeps_the_current_patch_and_the_three_before_it():
    """Jacob, 2026-12-23: "current plus three" (was plus two, issue 180)."""
    assert am.RETAINED_WINDOWS == 4
    assert am.retention_drops({"windows": copy.deepcopy(FOUR)}) == []
    assert am.retention_drops({"windows": copy.deepcopy(META["windows"])}) == []
    five = {**FOUR, "ob48": {"start": "2026-11-17T11:30:00.000Z", "end": None}}
    assert am.retention_drops({"windows": five}) == ["ob44"]
    assert am.retention_drops({"windows": five}, keep=3) == ["ob44", "ob45"]


def test_a_new_patch_drops_the_oldest_window_and_nothing_claims_it_after(tmp_path, monkeypatch):
    monkeypatch.setattr(am, "RETAINED_WINDOWS", 3)              # so the four-window store is one over
    _four_window_store(tmp_path)
    logged = []
    out = am.refresh(_census_fake(), ["Tsukuyomi"], tmp_path, window_ids=["ob47"],
                     log=logged.append)
    assert out["dropped"] == {"ob44": 1}
    assert not (tmp_path / "ob44").exists()
    meta = am.load_meta(tmp_path)
    assert set(meta["windows"]) == {"ob45", "ob46", "ob47"}
    assert set(am.load_aggregate(tmp_path)) == {"ob45", "ob46", "ob47"}
    assert meta["complete_from"] == FOUR["ob45"]["start"]       # the backfill floor moves up
    assert set(am.load_god(tmp_path, "tsukuyomi")) == {"ob45", "ob46", "ob47"}
    assert am.misfiled(tmp_path, meta) == []
    assert any(line.startswith("::notice::aspect matches: retention dropped ob44 (1 matches)")
               for line in logged)
    again = am.refresh(_census_fake(), ["Tsukuyomi"], tmp_path, window_ids=["ob47"],
                       log=lambda *_: None)
    assert again["dropped"] == {}


def test_retention_moves_a_census_claim_up_to_the_oldest_window_kept(tmp_path):
    _four_window_store(tmp_path)
    meta, aggregate = am.load_meta(tmp_path), am.load_aggregate(tmp_path)
    meta["census_from"] = {"a": "2026-09-30T00:00:00.000Z", "b": "2026-11-04T00:00:00.000Z"}
    am.apply_retention(tmp_path, meta, aggregate, am.retention_drops(meta, keep=3))
    assert meta["census_from"] == {"a": FOUR["ob45"]["start"], "b": "2026-11-04T00:00:00.000Z"}


def test_a_refused_run_drops_no_window(tmp_path, monkeypatch):
    monkeypatch.setattr(am, "RETAINED_WINDOWS", 3)
    _four_window_store(tmp_path)
    before = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    with pytest.raises(am.FeedCollapse):
        am.refresh(_fake(broken={("tsukuyomi", "aspect-of-mangetsu")}), ["Tsukuyomi"], tmp_path,
                   window_ids=["ob47"], log=lambda *_: None)
    assert {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()} == before


def test_retention_never_drops_a_window_the_run_walks(tmp_path, monkeypatch):
    monkeypatch.setattr(am, "RETAINED_WINDOWS", 1)
    with pytest.raises(am.FeedCollapse, match="retention would drop"):
        am.refresh(_census_fake(), ["Tsukuyomi"], tmp_path, window_ids=["ob47", "ob46"],
                   log=lambda *_: None)
    assert not any(tmp_path.rglob("*.jsonl"))


def test_a_walk_crosses_into_the_older_window_only_as_far_as_the_store():
    """The 2026-12 cursor is scoped to one window: a floor in the older window
    is reached by walking the newer one to its end first."""
    windows = {"ob46": META["windows"]["ob46"],
               "ob47": {"start": "2026-11-05T12:00:00.000Z", "end": "2026-11-06T00:00:00.000Z"}}
    fake = FakeFeed({"tsukuyomi": {"aspects": [MANGETSU], "feeds": {
        "aspect-of-mangetsu": _feed(24, 0, "Aspect of Mangetsu", 0)}}}, windows=windows)
    got = am.walk_feed(fake, "tsukuyomi", "Tsukuyomi", MANGETSU, "2026-11-05T05:00:00.000Z",
                       ["ob47", "ob46"])
    assert [parse_qsl(urlparse(u).query)[1:] for u in fake.urls][:1] == [[("time", "ob47"),
                                                                          ("aspect", "aspect-of-mangetsu")]]
    assert {r["t"] for r in got} >= {f"2026-11-05T{h:02d}:00:00.000Z" for h in range(5, 24)}
    assert sum("time=ob46" in u for u in fake.urls) == 1              # one page reaches the floor


def test_only_the_windows_the_feed_serves_are_walked(tmp_path):
    fake = _fake()
    fake.feed_windows = ["ob47"]                    # buildLabPatches: ob46 has aged out
    am.refresh(fake, ["Tsukuyomi"], tmp_path, window_ids=["ob47", "ob46"], log=lambda *_: None)
    assert not any("time=ob46" in u and "builds" in u for u in fake.urls)
    fake = _fake()
    fake.feed_windows = ["ob49"]
    with pytest.raises(am.FeedCollapse, match="none of the windows read"):
        am.refresh(fake, ["Tsukuyomi"], tmp_path, window_ids=["ob47", "ob46"], log=lambda *_: None)


def test_a_source_serving_no_matches_at_all_is_refused(tmp_path):
    fake = FakeFeed({"tsukuyomi": {"aspects": [MANGETSU], "feeds": {}}})
    with pytest.raises(am.FeedCollapse, match="returned no matches at all"):
        am.refresh(fake, ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=lambda *_: None)
    assert not any(tmp_path.rglob("*.jsonl"))


def test_the_cli_exits_non_zero_on_a_refusal(monkeypatch, capsys):
    def boom(*a, **k):
        raise am.FeedCollapse("shape changed")
    monkeypatch.setattr(am, "refresh", boom)
    monkeypatch.setattr(am, "PoliteFetcher", lambda: type("F", (), {"requests": 0})())
    assert am.main(["refresh"]) == 1
    assert "::error::aspect feed refused" in capsys.readouterr().out


def test_a_refused_refile_exits_2_because_it_repeats_every_run(monkeypatch, capsys):
    def boom(*a, **k):
        raise am.RefileRefused("would refile 3 stored matches")
    monkeypatch.setattr(am, "refresh", boom)
    monkeypatch.setattr(am, "PoliteFetcher", lambda: type("F", (), {"requests": 0})())
    assert am.main(["refresh"]) == 2
    assert "repeats every run" in capsys.readouterr().out


# -- a network failure is retried, and is not a refusal ------------------------

class _Resp:
    def __init__(self, status=200, text="ok"):
        self.status_code, self.text = status, text

    def raise_for_status(self):
        import requests
        if self.status_code >= 400:
            raise requests.HTTPError(f"{self.status_code}", response=self)


class _Session:
    """Answers each GET with the next scripted outcome: an exception is raised,
    a `_Resp` is returned."""
    def __init__(self, outcomes):
        self.outcomes, self.calls = list(outcomes), 0

    def get(self, url, timeout):
        self.calls += 1
        out = self.outcomes.pop(0)
        if isinstance(out, BaseException):
            raise out
        return out


def _fetcher(outcomes):
    slept, lines = [], []
    session = _Session(outcomes)
    # The clock advances only by what was slept, so a politeness wait would show.
    fetch = am.PoliteFetcher(session=session, sleep=slept.append, clock=lambda: 1e9 + sum(slept),
                             log=lines.append)
    return fetch, session, slept, lines


def test_a_dropped_connection_is_retried_with_backoff_and_recovers():
    import requests
    fetch, session, slept, lines = _fetcher([
        requests.ConnectionError("RemoteDisconnected"), requests.Timeout("read timed out"),
        _Resp(200, "page")])
    assert fetch("https://x/feed") == "page"
    assert session.calls == 3 and fetch.requests == 3 and fetch.retries == 2
    # The backoff, never a wall-clock sleep, and never under the politeness floor.
    assert slept == [10, 30] and all(d >= am.MIN_INTERVAL for d in slept)
    assert len(lines) == 2 and "retry 1/3 in 10s" in lines[0] and "retry 2/3 in 30s" in lines[1]


def test_a_5xx_is_retried_like_a_dropped_connection():
    fetch, session, slept, _ = _fetcher([_Resp(502), _Resp(200, "page")])
    assert fetch("https://x/feed") == "page" and slept == [10]


def test_retries_that_run_out_raise_feed_unreachable_not_a_refusal():
    import requests
    fetch, session, slept, lines = _fetcher(
        [requests.ConnectionError("RemoteDisconnected")] * 4)
    with pytest.raises(am.FeedUnreachable, match="after 3 retries") as caught:
        fetch("https://x/feed")
    assert not isinstance(caught.value, am.FeedCollapse)
    assert session.calls == 4 and slept == list(am.RETRY_DELAYS) and len(lines) == 3


def test_a_404_is_not_retried():
    import requests
    fetch, session, slept, lines = _fetcher([_Resp(404), _Resp(200, "never read")])
    with pytest.raises(requests.HTTPError):
        fetch("https://x/feed")
    assert session.calls == 1 and slept == [] and lines == [] and fetch.retries == 0


def test_a_page_that_arrives_and_fails_validation_is_not_retried(tmp_path):
    """Retrying lives in the fetcher; a refusal is raised AFTER the text
    arrived, so it fails the run once, exactly as before."""
    fetch, session, slept, _ = _fetcher([_Resp(200, "{}"), _Resp(200, "never read")])
    with pytest.raises(am.FeedCollapse):
        am.refresh(fetch, ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=lambda *_: None)
    assert session.calls == 1 and slept == []


def test_the_cli_exits_3_when_the_network_fails_and_does_not_say_refused(monkeypatch, capsys):
    def boom(*a, **k):
        raise am.FeedUnreachable("ConnectionError on request 184 after 3 retries")
    monkeypatch.setattr(am, "refresh", boom)
    monkeypatch.setattr(am, "PoliteFetcher", lambda: type("F", (), {"requests": 184})())
    assert am.main(["refresh"]) == 3
    out = capsys.readouterr().out
    assert "network failure, recovers on the next run" in out and "refused" not in out


# -- a patch boundary the range selector has not caught up with ----------------
#
# The feed is not filtered by window: it is the newest matches, whatever patch
# they were played on. The window a record is FILED in comes from the range
# selector's windows (`window_of`), and the store is append-only. So a match
# played after a new patch opens, fetched on a run whose selector does not list
# that patch yet, must not be filed in the old window: once the new window is
# listed, `window_of` names it, and the committed store's own test
# (`test_aspect_store.test_every_committed_record_sits_in_its_own_window`)
# goes red with nothing to move the record. Modelled on OB47's real boundary
# (ob46 ends 11-03 11:28:02Z, ob47 starts 11:30:13Z; the 11-03 17:30Z refresh
# still read ob46, ending 11-02).

OB47 = {"start": "2026-11-03T11:30:13.083Z", "end": "2026-11-17T11:28:00.000Z"}
OB48_START = "2026-11-17T11:31:00.000Z"
#: Day N, 2026-11-17 17:30Z: the selector still lists ob47 (and ob46) only.
DAY_N = {"ob46": META["windows"]["ob46"], "ob47": OB47}
#: Day N+1: ob48 is listed; ob47's end is final.
DAY_N1 = {**DAY_N, "ob48": {"start": OB48_START, "end": "2026-11-18T17:00:00.000Z"}}


def _hours(day, hours):
    return [f"2026-11-{day:02d}T{h:02d}:00:00.000Z" for h in hours]


#: Mangetsu: 15 ob47 matches (the last at 11-17 10:00, before the boundary), 8
#: ob48 matches played on day N, and 7 more played after day N's run.
OB47_TIMES = _hours(3, [12, 14, 16, 18, 20]) + _hours(9, [12, 14, 16, 18, 20]) \
    + _hours(17, [6, 7, 8, 9, 10])
OB48_DAY_N = _hours(17, [12, 13, 14, 15, 16]) + ["2026-11-17T11:31:00.000Z",
                                                 "2026-11-17T11:45:00.000Z",
                                                 "2026-11-17T17:00:00.000Z"]
OB48_AFTER = _hours(18, [1, 3, 5, 7, 9, 11, 13])
NONE_OB47 = _hours(17, [5, 6, 7, 8])
NONE_OB48 = _hours(17, [12, 13, 14, 15, 16, 17]) + _hours(18, [2, 4, 6])


def _raws(times, aspect_name, offset):
    base = _raw()
    ordered = sorted(times, reverse=True)                     # the feed is newest first
    return [_raw_at(base, t, aspect_name, offset + sorted(times).index(t)) for t in ordered]


def _boundary_feed(day_n1=False):
    mangetsu = OB47_TIMES + OB48_DAY_N + (OB48_AFTER if day_n1 else [])
    none = NONE_OB47 + [t for t in NONE_OB48 if day_n1 or t <= "2026-11-17T17:30:00.000Z"]
    return FakeFeed({"tsukuyomi": {"aspects": [MANGETSU],
                                   "feeds": {"aspect-of-mangetsu": _raws(mangetsu, "Aspect of Mangetsu", 0),
                                             "none": _raws(none, None, 1000)}}},
                    windows=DAY_N1 if day_n1 else DAY_N)


def _committed_store_problems(root):
    """`test_aspect_store.test_every_committed_record_sits_in_its_own_window`,
    word for word, run on a store under `root` instead of the committed one."""
    meta, problems = am.load_meta(root), []
    for path in sorted(root.glob("*/*.jsonl")):
        times = []
        for line in path.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if am.window_of(r["t"], meta) != path.parent.name:
                problems.append((path.parent.name, path.stem, r["t"], am.window_of(r["t"], meta)))
            times.append((r["t"], r["m"]))
        if not (times == sorted(times) and len({m for _, m in times}) == len(times)):
            problems.append((path.parent.name, path.stem, "order or duplicate"))
    return problems


def _times(root, window, aspect="aspect-of-mangetsu"):
    return sorted(r["t"] for r in am.load_god(root, "tsukuyomi").get(window, [])
                  if r["aspect"] == aspect)


def test_a_boundary_the_selector_has_not_listed_strands_nothing(tmp_path):
    """The replay: day N, the selector lacks ob48 while ob48 matches are in the
    feed; day N+1, it lists ob48. The store is green after both runs, and every
    ob48 match held back on day N is in ob48 after day N+1."""
    quiet = lambda *_: None
    day_n = am.refresh(_boundary_feed(), ["Tsukuyomi"], tmp_path, log=quiet)
    assert set(am.load_meta(tmp_path)["windows"]) == {"ob46", "ob47"}
    assert _committed_store_problems(tmp_path) == []
    assert _times(tmp_path, "ob47") == sorted(OB47_TIMES)          # nothing past ob47's end
    assert "ob48" not in am.load_god(tmp_path, "tsukuyomi")
    assert day_n["held"] == len(OB48_DAY_N) + 6                    # 6: no-aspect, newest page

    day_n1 = am.refresh(_boundary_feed(day_n1=True), ["Tsukuyomi"], tmp_path, log=quiet)
    assert set(am.load_meta(tmp_path)["windows"]) == {"ob46", "ob47", "ob48"}
    assert _committed_store_problems(tmp_path) == []
    assert _times(tmp_path, "ob47") == sorted(OB47_TIMES)
    assert _times(tmp_path, "ob48") == sorted(OB48_DAY_N + OB48_AFTER)   # day N's held ones too
    assert day_n1["held"] == 0


def test_on_the_old_rule_day_n_files_ob48_matches_in_ob47(tmp_path):
    """What the hold-back prevents, pinned so it cannot quietly come back: the
    day-N feed holds matches later than every listed window's end, and
    `window_of` alone would file them in ob47."""
    meta = {"windows": DAY_N}
    assert {am.window_of(t, meta) for t in OB48_DAY_N} == {"ob47"}
    assert all(t > OB47["end"] for t in OB48_DAY_N)
    assert {am.window_of(t, {"windows": DAY_N1}) for t in OB48_DAY_N} == {"ob48"}


def test_a_match_newer_than_the_newest_windows_end_waits_for_the_next_run(tmp_path):
    """Inside one patch too: a match the feed has and the split index has not
    counted yet is held, and the next run's walk, which starts above the
    newest stored match, fetches it again."""
    quiet = lambda *_: None
    early = dict(META["windows"], ob47={**META["windows"]["ob47"], "end": "2026-11-05T09:00:00.000Z"})
    feeds = {"aspect-of-mangetsu": _feed(25, 0, "Aspect of Mangetsu", 0), "none": _feed(12, 0, None, 1000)}
    gods = {"tsukuyomi": {"aspects": [MANGETSU], "feeds": feeds}}
    first = am.refresh(FakeFeed(gods, windows=early), ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=quiet)
    assert max(_times(tmp_path, "ob47")) == "2026-11-05T09:00:00.000Z"
    assert first["held"] == 15 + 2                 # 10:00 .. 24:00 Mangetsu; the sample's 10:00, 11:00
    second = am.refresh(FakeFeed(gods), ["Tsukuyomi"], tmp_path, window_ids=["ob47"], log=quiet)
    assert len(_times(tmp_path, "ob47")) == 25 and second["held"] == 0


def test_a_newest_window_with_no_end_vouches_for_nothing_after_its_start(tmp_path):
    no_end = dict(META["windows"], ob47={**META["windows"]["ob47"], "end": None})
    assert am.known_extent({"windows": no_end}) == no_end["ob47"]["start"]
    assert am.known_extent({"windows": DAY_N}) == OB47["end"]
    assert am.known_extent({"windows": {}}) is None


def test_a_window_end_run_past_the_boundary_is_refiled_on_the_next_run(tmp_path):
    """The day the hold-back's premise failed (2026-11-17): SmiteBrain's old
    window's end ran PAST the boundary while its selector lagged, so day N
    filed ob48 matches in ob47 under that end; day N+1 draws ob48's start
    under them. The run refiles them to ob48 — the window the source names —
    and the store ends exactly where a correct day N would have left it."""
    quiet = lambda *_: None
    overlapping = {**DAY_N, "ob47": {**OB47, "end": "2026-11-17T17:00:00.000Z"}}
    am.refresh(FakeFeed(_boundary_feed().gods, windows=overlapping), ["Tsukuyomi"], tmp_path, log=quiet)
    assert "2026-11-17T12:00:00.000Z" in _times(tmp_path, "ob47")     # filed under the overlap
    stored = {r["m"] for recs in am.load_god(tmp_path, "tsukuyomi").values() for r in recs}

    day_n1 = am.refresh(_boundary_feed(day_n1=True), ["Tsukuyomi"], tmp_path, log=quiet, today="2026-11-18")
    assert _committed_store_problems(tmp_path) == []
    assert _times(tmp_path, "ob47") == sorted(OB47_TIMES)
    assert _times(tmp_path, "ob48") == sorted(OB48_DAY_N + OB48_AFTER)
    after = [r["m"] for recs in am.load_god(tmp_path, "tsukuyomi").values() for r in recs]
    assert len(after) == len(set(after)) and stored <= set(after)     # nothing lost, nothing twice
    assert day_n1["refiled"] == sum(e["matches"] for e in am.load_meta(tmp_path)["refiled"])


# The 2026-11-17 redraw as it is in the committed store (diagnosed 11-21): the
# 11-17 run stored ob47 with SmiteBrain's end of the day, 18:01:01.607Z; from
# 11-19 SmiteBrain answers ob47 -> 11:29:23.093Z and ob48 from 11:32:50.007Z.
# 275 stored records, 11:40:30.500Z .. 17:57:57.330Z, across 72 gods and 94
# games, 63 aspect and 212 from the no-aspect sample, sit in between.
REDRAW_STORED = {"ob46": META["windows"]["ob46"],
                 "ob47": {"start": "2026-11-03T11:30:13.083Z", "end": "2026-11-17T18:01:01.607Z"}}
REDRAW_SOURCE = {"ob47": {"start": "2026-11-03T11:30:13.083Z", "end": "2026-11-17T11:29:23.093Z"},
                 "ob48": {"start": "2026-11-17T11:32:50.007Z", "end": "2026-11-21T12:31:28.127Z"}}


def _redraw_store(root):
    """72 gods; each keeps two genuine ob47 matches and holds 3 or 4 of the
    275, which share 94 games between them."""
    gods = [f"god-{i:02d}" for i in range(72)]
    first, last = "2026-11-17T11:40:30.500Z", "2026-11-17T17:57:57.330Z"
    span = 25077 - 2430                        # seconds after 11:00, 11:40:30 .. 17:57:57
    games = [am.match_key(f"redraw-{g}") for g in range(94)]
    n = 0
    for i, slug in enumerate(gods):
        recs = [_rec(f"2026-11-1{i % 5}T09:00:{i % 60:02d}.000Z", m=am.match_key(f"{slug}-old-{k}"))
                for k in range(2)]
        for k in range(4 if i < 59 else 3):    # 59 * 4 + 13 * 3 = 275
            secs = 2430 + (n * span) // 274
            t = (first if n == 0 else last if n == 274 else
                 f"2026-11-17T{11 + secs // 3600:02d}:{secs // 60 % 60:02d}:{secs % 60:02d}.000Z")
            recs.append(_rec(t, aspect="aspect-of-x" if n < 63 else None, m=games[n % 94]))
            n += 1
        am.store_records(root, slug, recs, {"windows": REDRAW_STORED})
    am.save_json(root / am.META_FILE, {"division": "obsidian", "windows": REDRAW_STORED, "aspects": {}})
    return gods


def _layout(root):
    return {(p.parent.name, p.stem, r["m"]) for p in root.glob("*/*.jsonl")
            for r in map(json.loads, p.read_text(encoding="utf-8").splitlines())}


def test_the_2026_11_17_redraw_refiles_275_records_to_the_match(tmp_path):
    gods = _redraw_store(tmp_path)
    before = _layout(tmp_path)
    assert len(before) == 72 * 2 + 275
    assert len(am.misfiled(tmp_path, {"windows": {**REDRAW_STORED, **REDRAW_SOURCE}})) == 275
    logged = []
    out = am.refresh(FakeFeed({}, windows=REDRAW_SOURCE), [], tmp_path, window_ids=["ob48", "ob47"],
                     log=logged.append, today="2026-11-21")
    after = _layout(tmp_path)
    assert out["refiled"] == 275 and len(after) == len(before)
    assert {(g, m) for _, g, m in after} == {(g, m) for _, g, m in before}    # same matches, once each
    moved = {(g, m) for w, g, m in after if w == "ob48"}
    assert len(moved) == 275 and {(g, m) for w, g, m in before if w == "ob47"} >= moved
    assert len({m for _, m in moved}) == 94 and len({g for g, _ in moved}) == len(gods)
    assert _committed_store_problems(tmp_path) == []
    meta = am.load_meta(tmp_path)
    assert meta["refiled"] == [{
        "on": "2026-11-21", "from": "ob47", "to": "ob48", "matches": 275, "aspect": 63, "no_aspect": 212,
        "stored_boundary": {"ob47_end": "2026-11-17T18:01:01.607Z", "ob48_start": None},
        "source_boundary": {"ob47_end": "2026-11-17T11:29:23.093Z", "ob48_start": "2026-11-17T11:32:50.007Z"}}]
    assert any("refiled 275 stored matches ob47 -> ob48" in line for line in logged)
    # A second run finds nothing to move and writes no second audit entry.
    again = am.refresh(FakeFeed({}, windows=REDRAW_SOURCE), [], tmp_path, window_ids=["ob48", "ob47"],
                       log=lambda *_: None, today="2026-11-22")
    assert again["refiled"] == 0 and len(am.load_meta(tmp_path)["refiled"]) == 1
    assert _layout(tmp_path) == after


def _bytes(root):
    return {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}


def test_a_refile_that_would_hold_a_match_twice_is_refused_and_writes_nothing(tmp_path):
    """A god whose match already sits in two windows: the refile would have to
    pick one copy, which is the store deciding which match to drop. Refused."""
    _redraw_store(tmp_path)
    twin = am.load_god(tmp_path, "god-00")["ob47"][-1]
    am._write_text(tmp_path / "ob46" / "god-00.jsonl",
                   am._record_line(dict(twin, t="2026-11-01T00:00:00.000Z")) + "\n")
    before = _bytes(tmp_path)
    with pytest.raises(am.RefileRefused, match="would refile 275 .*sits in two windows"):
        am.refresh(FakeFeed({}, windows=REDRAW_SOURCE), [], tmp_path, window_ids=["ob48", "ob47"],
                   log=lambda *_: None)
    assert _bytes(tmp_path) == before


def test_a_refile_into_no_window_is_refused_and_writes_nothing(tmp_path):
    """Redrawn windows that start AFTER a stored match file it nowhere."""
    _redraw_store(tmp_path)
    meta = am.load_meta(tmp_path)
    meta["windows"] = {"ob47": meta["windows"]["ob47"]}           # ob46 gone from the registry
    am.save_json(tmp_path / am.META_FILE, meta)
    am.store_records(tmp_path, "god-00", [_rec("2026-11-03T11:31:00.000Z", m=am.match_key("early"))], meta)
    late = {"ob47": {**REDRAW_SOURCE["ob47"], "start": "2026-11-04T00:00:00.000Z"},
            "ob48": REDRAW_SOURCE["ob48"]}
    before = _bytes(tmp_path)
    with pytest.raises(am.RefileRefused, match="file it nowhere"):
        am.refresh(FakeFeed({}, windows=late), [], tmp_path, window_ids=["ob48", "ob47"],
                   log=lambda *_: None)
    assert _bytes(tmp_path) == before


def test_a_refile_waits_for_the_whole_run_and_a_broken_feed_writes_nothing(tmp_path):
    """The refile is planned before any feed is walked and written only with
    the rest of the run, so a broken page leaves the store as it was."""
    quiet = lambda *_: None
    overlapping = {**DAY_N, "ob47": {**OB47, "end": "2026-11-17T17:00:00.000Z"}}
    am.refresh(FakeFeed(_boundary_feed().gods, windows=overlapping), ["Tsukuyomi"], tmp_path, log=quiet)
    before = _bytes(tmp_path)
    broken = _boundary_feed(day_n1=True)
    broken.broken = {("tsukuyomi", "aspect-of-mangetsu")}
    with pytest.raises(am.FeedCollapse):
        am.refresh(broken, ["Tsukuyomi"], tmp_path, log=quiet)
    assert _bytes(tmp_path) == before


# -- the build-note entry ------------------------------------------------------

WINDOWS4 = ["ob47", "ob46", "ob45", "ob44"]


@pytest.mark.parametrize("counts, expected", [
    # The two branches #129 shipped, unchanged: one window, never pooled.
    ({"ob47": 30, "ob46": 99}, (["ob47"], "newest")),
    ({"ob47": 29, "ob46": 30}, (["ob46"], "last closed")),
    ({"ob47": 19, "ob46": 200, "ob45": 382}, (["ob46"], "last closed")),   # Hou Yi: not pooled
    # Below both: the newest and the last closed together first...
    ({"ob47": 5, "ob46": 25}, (["ob47", "ob46"], "pooled back")),
    # ...then one closed window at a time, and no further than needed.
    ({"ob47": 6, "ob46": 21, "ob45": 30, "ob44": 17},
     (["ob47", "ob46", "ob45"], "pooled back")),                            # Tsukuyomi, 57
    ({"ob47": 3, "ob46": 8, "ob45": 13, "ob44": 14},
     (["ob47", "ob46", "ob45", "ob44"], "pooled back")),                    # Da Ji, 38
    ({"ob47": 10, "ob46": 24, "ob45": 104}, (["ob47", "ob46"], "pooled back")),  # Jormungandr
    # Every stored window together still short: a stated stub.
    ({"ob47": 4, "ob46": 13, "ob45": 6, "ob44": 5}, ([], "below minimum")),       # Geb, 28
    ({}, ([], "below minimum")),
])
def test_the_window_rule(counts, expected):
    assert am.choose_windows(counts, WINDOWS4) == expected


def test_a_store_of_one_window_never_pools():
    assert am.choose_windows({"ob47": 29}, ["ob47"]) == ([], "below minimum")
    assert am.choose_windows({"ob47": 30}, ["ob47"]) == (["ob47"], "newest")


def test_a_pool_is_labelled_by_the_patches_it_reads():
    assert am.patch_label(["ob47"]) == "OB47"
    assert am.patch_label(["ob45", "ob46", "ob47"]) == "OB45–OB47"
    assert am.window_patch("ob47") == 47 and am.window_patch("all") is None


def test_the_minimum_is_the_tier_lists_floor():
    from smite import tierlist
    assert am.MIN_MATCHES == tierlist.MIN_MATCHES == 30


def _entry(roles, base_role="Jungle", n_items=None):
    recs = []
    t = 0
    for role, k in roles.items():
        for _ in range(k):
            t += 1
            recs.append(_rec(f"2026-11-0{4 + t // 24}T{t % 24:02d}:00:00.000Z", role=role,
                             placement=1 if t % 2 else 2))
    return am.aspect_entry("Tsukuyomi", base_role, MANGETSU, {"ob47": recs}, META, {},
                           {"rod-of-tahuti": "Rod of Tahuti", "book-of-thoth": "Book of Thoth"})


def test_a_role_shift_is_named_when_the_base_role_is_a_clear_minority():
    entry = _entry({"Mid": 18, "Jungle": 6, "Solo": 6})
    assert entry["status"] == "shown" and entry["windows"] == ["ob47"]
    assert entry["patches"] == "OB47" and entry["window_rule"] == "newest"
    assert entry["base_role_share"] == 0.2
    assert entry["role_shift"]["role"] == "Mid"
    assert "do not play Jungle" in entry["role_shift"]["says"]


def test_no_role_shift_when_the_base_role_could_still_be_half():
    # 13 of 30 is 43%; the Wilson upper bound is above one half.
    assert _entry({"Mid": 17, "Jungle": 13})["role_shift"] is None


def test_no_role_shift_when_the_base_role_leads():
    assert _entry({"Jungle": 12, "Mid": 9, "Solo": 9})["role_shift"] is None


def test_a_two_role_god_is_not_shifted_into_one_of_his_own_roles():
    """Achilles is "Solo Jungle"; his Prowess players are 94% Jungle."""
    entry = _entry({"Jungle": 29, "Mid": 1}, base_role="Solo Jungle")
    assert entry["role_shift"] is None
    assert entry["base_role_share"] == 0.97


def test_a_two_role_god_shifted_out_of_both_is_named():
    entry = _entry({"Mid": 24, "Solo": 3, "Support": 3}, base_role="Solo Support")
    assert entry["base_role_share"] == 0.2
    assert entry["role_shift"]["role"] == "Mid"
    assert "do not play Solo/Support" in entry["role_shift"]["says"]


def test_entry_items_are_shares_of_matches_with_our_spellings():
    entry = _entry({"Mid": 30})
    assert entry["items"] == [{"name": "Book of Thoth", "share": 1.0},
                              {"name": "Rod of Tahuti", "share": 1.0}]
    assert entry["matches"] == 30 and entry["wins"] == 15 and entry["win_share"] == 0.5
    assert entry["unmapped_slugs"] == ["archmages-gem", "purification-beads"]


def test_a_thin_aspect_gets_a_stated_stub_and_claims_nothing():
    entry = _entry({"Mid": 5})
    assert entry == {"aspect": "Aspect of Mangetsu", "status": "below minimum",
                     "matches_by_window": {"ob47": 5}}


def test_item_slugs_map_to_our_note_spellings():
    names = am.item_name_lookup()
    assert names["spear-of-the-magus"] == "Spear of the Magus"
    assert names["chronos-pendant"] == "Chronos' Pendant"
    assert names["brawlers-beat-stick"] == "Brawler’s Beat Stick"     # curly in our note


# -- reaching back, and the items that changed since ----------------------------

META4 = {"division": "obsidian", "aspects": {},
         "windows": {"ob44": {"start": "2026-09-22T11:33:41.157Z", "end": "2026-10-06T10:55:52.910Z"},
                     "ob45": {"start": "2026-10-06T12:26:45.817Z", "end": "2026-10-20T10:57:38.887Z"},
                     "ob46": {"start": "2026-10-20T11:48:48.610Z", "end": "2026-11-03T11:28:02.357Z"},
                     "ob47": {"start": "2026-11-03T11:30:13.083Z", "end": "2026-11-08T20:22:04.330Z"}}}
NAMES = {"rod-of-tahuti": "Rod of Tahuti", "book-of-thoth": "Book of Thoth",
         "war-flag": "War Flag", "archmages-gem": "Archmage's Gem",
         "purification-beads": "Purification Beads"}


def _pooled(counts, changes, starter="archmages-gem", relic="purification-beads"):
    by_window = {w: [_rec(f"{w}-{i}", starter=starter, relic=relic) for i in range(k)]
                 for w, k in counts.items()}
    return am.aspect_entry("Tsukuyomi", "Mid", MANGETSU, by_window, META4, {}, NAMES, changes)


def _change(slug, after, through):
    return {"slug": slug, "name": slug, "after": after, "through": through}


def _flag(entry, name, field="items"):
    return next(i for i in entry[field] if i["name"] == name).get("changed")


def test_an_item_changed_between_pooled_windows_is_flagged_with_how_many_buys_are_older():
    entry = _pooled({"ob47": 10, "ob46": 25}, [_change("rod-of-tahuti", 46, 47)])
    assert entry["windows"] == ["ob46", "ob47"] and entry["patches"] == "OB46–OB47"
    assert entry["window_rule"] == "pooled back" and entry["matches"] == 35
    assert _flag(entry, "Rod of Tahuti") == {
        "patch": "OB47", "exact": True, "older_matches": 25, "matches": 35,
        "says": "changed in OB47; 25 of the 35 matches that bought it are older"}
    assert _flag(entry, "Book of Thoth") is None


def test_a_change_at_or_before_the_oldest_window_read_is_not_flagged():
    """OB46's records already bought the OB46 version: no pooled match is older."""
    entry = _pooled({"ob47": 10, "ob46": 25},
                    [_change("rod-of-tahuti", 45, 46), _change("book-of-thoth", 40, 46)])
    assert _flag(entry, "Rod of Tahuti") is None and _flag(entry, "Book of Thoth") is None


def test_a_change_the_snapshots_cannot_place_carries_its_whole_span():
    """No item data was scraped between OB40 and OB46: the change is at one of
    OB41-OB46, so the older share is an upper bound and the flag says so."""
    entry = _pooled({"ob47": 6, "ob46": 21, "ob45": 30}, [_change("rod-of-tahuti", 40, 46)])
    flag = _flag(entry, "Rod of Tahuti")
    assert flag["patch"] == "OB41–OB46" and flag["exact"] is False
    assert (flag["older_matches"], flag["matches"]) == (30, 57)
    assert "at a patch not recorded; up to 30 of the 57" in flag["says"]


def test_a_change_inside_one_patch_is_a_lower_bound():
    entry = _pooled({"ob47": 10, "ob46": 25}, [_change("rod-of-tahuti", 47, 47)])
    flag = _flag(entry, "Rod of Tahuti")
    assert flag["patch"] == "OB47" and flag["exact"] is False
    assert flag["says"] == ("its stats moved during OB47; at least 25 of the 35 matches "
                            "that bought it are older")


def test_a_last_closed_entry_is_flagged_too():
    """Cabrakan and Osiris on 2026-11-09: one window, no pooling, and Ancient
    Signet changed after it. The flag is not a pooling rule."""
    entry = _pooled({"ob47": 5, "ob46": 40}, [_change("rod-of-tahuti", 46, 47)])
    assert entry["windows"] == ["ob46"] and entry["window_rule"] == "last closed"
    assert _flag(entry, "Rod of Tahuti")["says"] == (
        "changed in OB47; 40 of the 40 matches that bought it are older")


def test_the_newest_window_is_not_flagged_by_a_change_it_already_saw():
    entry = _pooled({"ob47": 30, "ob46": 99}, [_change("rod-of-tahuti", 46, 47)])
    assert _flag(entry, "Rod of Tahuti") is None


def test_a_changed_item_never_stops_the_walk():
    """Flag, don't stop (agreed 2026-11-09): a stop rule made visibility hinge
    on the quality of the change data, and hid Chronos' 35 matches over the
    7 that bought War Flag."""
    entry = _pooled({"ob47": 6, "ob46": 21, "ob45": 30, "ob44": 17},
                    [_change("rod-of-tahuti", 45, 46), _change("book-of-thoth", 46, 47)])
    assert entry["status"] == "shown" and entry["windows"] == ["ob45", "ob46", "ob47"]
    assert _flag(entry, "Rod of Tahuti")["older_matches"] == 30
    assert _flag(entry, "Book of Thoth")["older_matches"] == 51


def test_the_latest_change_after_the_pool_is_the_one_named():
    entry = _pooled({"ob47": 6, "ob46": 21, "ob45": 30},
                    [_change("rod-of-tahuti", 45, 46), _change("rod-of-tahuti", 46, 47)])
    flag = _flag(entry, "Rod of Tahuti")
    assert flag["patch"] == "OB47" and flag["older_matches"] == 51


def test_a_starter_and_a_relic_are_flagged_on_their_own_field():
    entry = _pooled({"ob47": 10, "ob46": 25},
                    [_change("war-flag", 46, 47), _change("purification-beads", 46, 47)],
                    starter="war-flag")
    assert _flag(entry, "War Flag", "starters")["older_matches"] == 25
    assert _flag(entry, "Purification Beads", "relics")["matches"] == 35
    assert _flag(entry, "Rod of Tahuti") is None


def _snapshot(d, day, items):
    (d / f"{day}.json").write_text(json.dumps(
        {name: {"cost": cost, "tier": 3, "stats": stats} for name, (cost, stats) in items.items()}),
        encoding="utf-8")


def test_item_changes_attributes_each_snapshot_period_by_item_data(tmp_path):
    snaps = tmp_path / "snapshots"
    snaps.mkdir()
    base = {"Rod of Tahuti": (2800, {"Intelligence": "80"}),
            "Chronos' Pendant": (2700, {"Intelligence": "60"}),
            "Brawler’s Beat Stick": (2550, {"Strength": "30"})}
    pendant = {"Chronos' Pendant": (2650, {"Intelligence": "60"})}
    _snapshot(snaps, "2026-08-01", base)
    _snapshot(snaps, "2026-08-29", {**base, **pendant, "Ancient Signet": (2600, {})})
    _snapshot(snaps, "2026-11-02", {**base, **pendant, "Ancient Signet": (2600, {}),
                                    "Rod of Tahuti": (2800, {"Intelligence": "85"})})
    _snapshot(snaps, "2026-11-03", {**base, **pendant,
                                    "Ancient Signet": (2600, {"Mana Regen": "5"}),
                                    "Rod of Tahuti": (2800, {"Intelligence": "85"}),
                                    "Brawler’s Beat Stick": (2500, {"Strength": "30"})})
    history = tmp_path / "_patch_history.json"
    history.write_text(json.dumps(
        [{"patch": "Open Beta 40", "first_seen": "2026-08-01", "data_from": "2026-08-01"}]
        + [{"patch": f"Open Beta {n}", "first_seen": f"2026-{d}", "source": "manual"}
           for n, d in ((41, "08-11"), (42, "08-25"), (43, "09-08"), (44, "09-22"), (45, "10-06"))]
        + [{"patch": "Open Beta 46", "first_seen": "2026-10-20", "source": "manual",
            "data_from": "2026-11-02"},
           {"patch": "Open Beta 47", "first_seen": "2026-11-03", "data_from": "2026-11-03",
            "source": "wiki"}]), encoding="utf-8")
    rows = am.item_changes(snaps, history)
    # A correction inside OB40 is "during" it; OB40 -> OB46 is one span with
    # five patches inside it; an ADDED item (Ancient Signet on 08-29) is not a
    # change; names are slugged the way the store slugs them.
    assert rows == [
        {"slug": "chronos-pendant", "name": "Chronos' Pendant", "after": 40, "through": 40},
        {"slug": "rod-of-tahuti", "name": "Rod of Tahuti", "after": 40, "through": 46},
        {"slug": "ancient-signet", "name": "Ancient Signet", "after": 46, "through": 47},
        {"slug": "brawlers-beat-stick", "name": "Brawler’s Beat Stick", "after": 46, "through": 47},
    ]


# -- Tsukuyomi, the acceptance case, on a frozen copy of his store --------------

TSUKUYOMI_STORE = FIXTURES / "aspect_store_tsukuyomi"


def _committed_changes_through_ob47(tmp_path):
    """The item changes the committed snapshots record up to OB47. Copied
    out so a later patch's snapshot cannot move this test: these three files
    are history and are never rewritten."""
    import shutil
    from smite import snapshots
    snaps = tmp_path / "snapshots"
    snaps.mkdir()
    for day in ("2026-08-29", "2026-11-02", "2026-11-03"):
        shutil.copy(snapshots.SNAPSHOTS_DIR / f"{day}.json", snaps)
    return am.item_changes(snaps, snapshots.PATCH_HISTORY_PATH)


def _tsukuyomi_entry(tmp_path):
    block = am.note_block("Tsukuyomi", "Jungle", TSUKUYOMI_STORE, am.load_meta(TSUKUYOMI_STORE),
                          am.load_aggregate(TSUKUYOMI_STORE), am.item_name_lookup(),
                          _committed_changes_through_ob47(tmp_path))
    (entry,) = block["aspects"]
    return entry


def test_tsukuyomi_mangetsu_pools_ob45_to_ob47_and_reads_as_a_mid_mage(tmp_path):
    """His store as it stood on 2026-11-09 (`fixtures/aspect_store_tsukuyomi`):
    OB47 6, OB46 21, OB45 30, OB44 17. Below 30 on the two-window read (27),
    so the rule reaches back to OB45 and stops there, at 57."""
    entry = _tsukuyomi_entry(tmp_path)
    assert entry["matches_by_window"] == {"ob47": 6, "ob46": 21, "ob45": 30, "ob44": 17}
    assert entry["status"] == "shown" and entry["window_rule"] == "pooled back"
    assert entry["windows"] == ["ob45", "ob46", "ob47"] and entry["patches"] == "OB45–OB47"
    assert (entry["window_start"], entry["matches"], entry["wins"]) == ("2026-10-06", 57, 32)
    assert entry["roles"][:2] == [{"role": "Mid", "matches": 32, "share": 0.56},
                                  {"role": "Jungle", "matches": 15, "share": 0.26}]
    assert entry["base_role"] == "Jungle" and entry["role_shift"]["role"] == "Mid"
    assert [(i["name"], i["share"]) for i in entry["items"][:6]] == [
        ("Rod of Tahuti", 0.86), ("Book of Thoth", 0.79), ("Chronos' Pendant", 0.72),
        ("Obsidian Shard", 0.63), ("Polynomicon", 0.33), ("Spear of Desolation", 0.23)]
    assert entry["starters"][0] == {"name": "Bluestone Brooch", "share": 0.42}
    assert entry["relics"][0] == {"name": "Purification Beads", "share": 0.6}
    # The split index summed over the same three windows, not one of them.
    assert entry["aggregate"]["aspect_matches"] == 71


def test_tsukuyomi_mangetsu_flags_what_the_snapshots_cannot_place(tmp_path):
    """Four listed items moved between Ichor's OB40 and OB46 item data, and
    nothing in the repo says at which patch. The wiki's patch notes date two
    of them (Obsidian Shard, Polynomicon) to OB44, before this pool, and name
    Rod of Tahuti's +5 Intelligence nowhere; the rule does not read the wiki,
    so all four carry the span. Nothing OB47 changed is in his build."""
    entry = _tsukuyomi_entry(tmp_path)
    flags = {i["name"]: i["changed"] for i in entry["items"] if "changed" in i}
    assert sorted(flags) == ["Obsidian Shard", "Polynomicon", "Rod of Tahuti", "Spear of the Magus"]
    assert flags["Rod of Tahuti"] == {
        "patch": "OB41–OB46", "exact": False, "older_matches": 27, "matches": 49,
        "says": "its stats moved between Ichor's OB40 and OB46 item data, at a patch not "
                "recorded; up to 27 of the 49 matches that bought it are older"}
    assert not any("changed" in i for i in entry["starters"] + entry["relics"])


# -- the god in its own node (2026-12-18) ---------------------------------------

SPLIT_GOD = "aspect_builds_achilles_none_ob50_split_god.json"


def test_a_page_whose_god_sits_in_its_own_node_parses():
    # SmiteBrain moved `god` out of the page node on 2026-12-18 (recorded off
    # the live site 2026-12-20, player names replaced). The page node carries
    # no `god`; the god-level node beside it does.
    doc = _doc(SPLIT_GOD)
    page_roots = [n["data"][0] for n in doc["nodes"]
                  if n and isinstance(n.get("data"), list) and "page" in n["data"][0]]
    assert page_roots and all("god" not in r for r in page_roots)
    page = am.parse_page(_page(SPLIT_GOD), "Achilles", "achilles", None, "ob50")
    assert page["records"] and page["feed_windows"][0] == "ob50"


def test_a_split_god_node_still_refuses_the_wrong_god():
    with pytest.raises(am.FeedCollapse, match="a filter did not take effect"):
        am.parse_page(_page(SPLIT_GOD), "Agni", "agni", None, "ob50")


def test_two_nodes_naming_different_gods_are_refused():
    doc = _doc(SPLIT_GOD)
    page_node = next(n for n in doc["nodes"]
                     if n and isinstance(n.get("data"), list) and "page" in n["data"][0])
    flat = page_node["data"]
    flat.append({"slug": len(flat) + 1, "displayName": len(flat) + 1})
    flat.append("agni")
    flat[0] = {**flat[0], "god": len(flat) - 2}
    with pytest.raises(am.FeedCollapse, match="more than one god"):
        am.parse_page(json.dumps(doc), "Achilles", "achilles", None, "ob50")

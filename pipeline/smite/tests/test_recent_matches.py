import json

from smite import aspect_matches as am
from smite import recent_matches as rm

ITEMS = {"rod-of-tahuti": "Rod of Tahuti", "conduit-gem": "Conduit Gem", "blink-rune": "Blink Rune"}


def _rec(m, t, **over):
    return {"m": m, "t": t, "aspect": None, "role": "Mid", "rank": 4568, "placement": 1,
            "items": ["rod-of-tahuti", None], "starter": "conduit-gem", "relic": "blink-rune",
            "enemies": ["ymir"], **over}


def _store(root, windows=("ob49", "ob50")):
    starts = {"ob49": "2026-12-01T11:30:00.000Z", "ob50": "2026-12-15T11:30:00.000Z"}
    am.save_json(root / am.META_FILE, {
        "division": "obsidian", "windows": {w: {"start": starts[w], "end": None} for w in windows},
        "aspects": {"ra": [{"name": "Aspect of Thermotherapy", "value": "aspect-of-thermotherapy"}]},
        "census_from": {"ra": "2026-12-10T13:11:05.000Z"}})
    am.store_records(root, "ra", [
        _rec("a", "2026-12-02T00:00:00.000Z"),
        _rec("b", "2026-12-16T00:00:00.000Z", placement=2, aspect="aspect-of-thermotherapy"),
        _rec("c", "2026-12-17T00:00:00.000Z", items=["efficiency-mod", "bifrost-shard"]),
    ], am.load_meta(root))


def _write(tmp_path):
    return rm.write(tmp_path / "store", tmp_path / "out", ["Ra", "Ymir"], ITEMS)


def test_a_game_round_trips_through_the_file(tmp_path):
    _store(tmp_path / "store")
    _write(tmp_path)
    f = json.loads((tmp_path / "out/ob50/ra.json").read_text(encoding="utf-8"))
    assert f["columns"] == rm.COLUMNS
    t, aspect, role, rank, won, items, starter, relic, enemies = f["games"][0]
    assert t == 1797379200 and rank == 4568 and won == 0        # placement 2 is the loss
    assert f["aspects"][aspect] == "Aspect of Thermotherapy" and f["roles"][role] == "Mid"
    assert [f["items"][i] if i >= 0 else None for i in items] == ["Rod of Tahuti", None]
    assert (f["items"][starter], f["items"][relic]) == ("Conduit Gem", "Blink Rune")
    assert [f["gods"][g] for g in enemies] == ["Ymir"]


def test_a_ward_is_left_out_and_an_unknown_item_keeps_its_words(tmp_path):
    _store(tmp_path / "store")
    _write(tmp_path)
    f = json.loads((tmp_path / "out/ob50/ra.json").read_text(encoding="utf-8"))
    last = f["games"][-1]
    assert last[1] == -1 and last[4] == 1
    assert [f["items"][i] for i in last[5]] == ["Efficiency Mod"]


def test_meta_lists_patches_newest_first_and_only_gods_with_games(tmp_path):
    _store(tmp_path / "store")
    meta = _write(tmp_path)
    assert [w["patch"] for w in meta["windows"]] == ["OB50", "OB49"]
    assert meta["gods"] == {"Ra": {"games": {"ob50": 2, "ob49": 1},
                                   "census_from": "2026-12-10T13:11:05.000Z"}}


def test_a_patch_the_store_dropped_leaves_the_site_too(tmp_path):
    _store(tmp_path / "store")
    _write(tmp_path)
    meta, aggregate = am.load_meta(tmp_path / "store"), {}
    am.apply_retention(tmp_path / "store", meta, aggregate, ["ob49"])
    am.save_json(tmp_path / "store" / am.META_FILE, meta)
    _write(tmp_path)
    assert not (tmp_path / "out/ob49").exists()
    assert (tmp_path / "out/ob50/ra.json").exists()


def test_the_committed_files_match_the_committed_store():
    store = {}
    for path in am.STORE_ROOT.glob("ob*/*.jsonl"):
        n = sum(1 for line in path.read_text(encoding="utf-8").splitlines() if line.strip())
        store[(path.parent.name, path.stem)] = n
    site = {(p.parent.name, p.stem): len(json.loads(p.read_text(encoding="utf-8"))["games"])
            for p in rm.OUT_DIR.glob("ob*/*.json")}
    assert site == {k: n for k, n in store.items() if n}, "run python -m smite.recent_matches"

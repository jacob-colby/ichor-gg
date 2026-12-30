import json

import pytest

from smite import source_status as ss


def test_a_source_taken_today_records_today():
    out = ss.update(None, "2026-12-20", set())
    assert out == {"stats": {"held": False, "last_ok": "2026-12-20"},
                   "aspect_feed": {"held": False, "last_ok": "2026-12-20"}}
    assert ss.held_sources(out) == []


def test_a_hold_keeps_the_last_good_day_and_the_day_it_started():
    day1 = ss.update(None, "2026-12-15", set())
    day2 = ss.update(day1, "2026-12-16", {"stats"})
    day3 = ss.update(day2, "2026-12-17", {"stats"})
    assert day3["stats"] == {"held": True, "since": "2026-12-16", "last_ok": "2026-12-15"}
    assert day3["aspect_feed"] == {"held": False, "last_ok": "2026-12-17"}
    assert ss.held_sources(day3) == [{"source": "stats", "label": "Item and god stats",
                                     "since": "2026-12-16", "last_ok": "2026-12-15"}]
    assert ss.update(day3, "2026-12-20", set())["stats"] == {"held": False, "last_ok": "2026-12-20"}


def test_a_hold_with_no_earlier_file_has_no_last_good_day():
    out = ss.update(None, "2026-12-18", {"aspect_feed"})
    assert out["aspect_feed"] == {"held": True, "since": "2026-12-18"}


def test_an_unknown_source_is_refused():
    with pytest.raises(ValueError):
        ss.update(None, "2026-12-18", {"wiki"})


def test_record_writes_the_file_and_reads_it_back(tmp_path):
    path = tmp_path / "_source_status.json"
    ss.record(set(), "2026-12-17", path)
    ss.record({"aspect_feed"}, "2026-12-18", path)
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["aspect_feed"] == {"held": True, "since": "2026-12-18", "last_ok": "2026-12-17"}


def test_a_broken_file_reads_as_no_history(tmp_path):
    path = tmp_path / "_source_status.json"
    path.write_text("{not json", encoding="utf-8")
    assert ss.load(path) is None


def test_the_rows_name_only_the_held_source(tmp_path):
    (tmp_path / "_source_status.json").write_text(json.dumps(
        ss.update(None, "2026-12-18", {"stats"})), encoding="utf-8")
    rows = ss.held_sources(ss.load(tmp_path / "_source_status.json"))
    assert [r["source"] for r in rows] == ["stats"]

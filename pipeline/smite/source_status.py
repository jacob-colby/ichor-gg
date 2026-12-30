"""Which daily source the refresh kept from an earlier day, so the site can say so.

THE REFRESH ALREADY DEGRADES ONE SOURCE AT A TIME. A stats refresh that the
test gate rejects puts the old item and god stats back and the day's community
data still commits (`stats_gate`); a refused per-aspect feed leaves the match
store as it was and the rest still commits (`aspect_matches`). Both then turn
the run red at its last step. None of that loosens a check, and none of it is
changed here.

WHAT WAS MISSING IS THE SITE SAYING SO. From 2026-12-16 to 12-19 the Open Beta
50 stats were rejected four nights running (Bowl Drum's new passive, Totem of
Death's, Soul Reap's test constant; PR #200), and from 12-18 the aspect feed
was refused too (SmiteBrain moved the god into its own node; same PR). Every
one of those mornings the home page read "Updated today · Open Beta 49": true
of the community numbers, silent about the two sources that were a patch or
two days behind. A reader had no way to know, and nothing on the page pointed
Jacob at the red run either.

So the daily job records, per source, whether today's update was kept or held
(`record`), and `build_index` puts the held ones in the index for the home
page. A held source keeps the date it was last taken and the date it was first
held, so a hold that lasts a week says so rather than reading as one bad day.
The file is written only from the gates' own outputs; it decides nothing.

    python -m smite.source_status record [--held stats] [--held aspect_feed]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path

DATA_ROOT = Path(__file__).resolve().parents[2] / "data"
STATUS_PATH = DATA_ROOT / "_source_status.json"

#: The sources a gate can hold back while the rest of the day lands, with the
#: words the site uses for each.
SOURCES = {
    "stats": "Item and god stats",
    "aspect_feed": "Aspect match records",
}


def update(previous: dict | None, today: str, held: set[str]) -> dict:
    """Today's status from yesterday's file. A source taken today records
    today as `last_ok`; a held one keeps its `last_ok` and the day it was
    first held (`since`), so a hold that runs several nights keeps its start."""
    unknown = held - set(SOURCES)
    if unknown:
        raise ValueError(f"unknown source(s): {sorted(unknown)}")
    previous = previous or {}
    out = {}
    for key in SOURCES:
        before = previous.get(key) or {}
        if key in held:
            entry = {"held": True,
                     "since": before.get("since") if before.get("held") else today}
            if before.get("last_ok"):
                entry["last_ok"] = before["last_ok"]
        else:
            entry = {"held": False, "last_ok": today}
        out[key] = entry
    return out


def held_sources(status: dict | None) -> list[dict]:
    """The index's `held_sources`: one row per held source, in SOURCES order;
    empty when everything was taken."""
    rows = []
    for key, label in SOURCES.items():
        entry = (status or {}).get(key) or {}
        if entry.get("held"):
            row = {"source": key, "label": label, "since": entry.get("since")}
            if entry.get("last_ok"):
                row["last_ok"] = entry["last_ok"]
            rows.append(row)
    return rows


def load(path: Path = STATUS_PATH) -> dict | None:
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def record(held: set[str], today: str | None = None, path: Path = STATUS_PATH) -> dict:
    today = today or dt.datetime.now(dt.timezone.utc).date().isoformat()
    status = update(load(path), today, held)
    path.write_text(json.dumps(status, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return status


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m smite.source_status")
    sub = ap.add_subparsers(dest="cmd", required=True)
    rec = sub.add_parser("record", help="write today's status from the gates' outputs")
    rec.add_argument("--held", action="append", default=[], choices=sorted(SOURCES))
    rec.add_argument("--date", help="ISO date to record (default: today, UTC)")
    args = ap.parse_args(argv)
    status = record(set(args.held), args.date)
    for row in held_sources(status):
        print(f"[source status] held: {row['label']} since {row['since']}"
              f" (last taken {row.get('last_ok', 'never')})")
    if not held_sources(status):
        print("[source status] every source taken today")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

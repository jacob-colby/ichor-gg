"""The god page's "Recent matches": the match store, reshaped for the viewer.
DATA, not model — nothing here reaches a score, and nothing is fetched.

`aspect_matches` keeps every stored game (`data/Analysis/aspect_matches`). This
writes the same games to `viewer/public/matches/<window>/<god>.json`, plus
`_meta.json`, which says which patches exist and how many games each god has.

WHY ONE FILE PER GOD PER PATCH. The page loads the current patch when the
section is opened and an older one only when that is opened too. A closed
patch's file stops changing, so the daily commit carries only the open one.

THE FORMAT. Names are listed once per file, in the order they first appear, and
a game refers to them by position; -1 is "none" (an empty slot, no aspect). A
game is one line, oldest first, so a day's games append and the diff is those
lines. Columns are `COLUMNS`; `t` is epoch seconds, `won` is 1 or 0. Changing
the columns means changing `viewer/src/lib/recentMatches.ts` with them.

WHAT IT DOES NOT CLAIM. The list is not a win rate. No-aspect games were a daily
sample until each god's census began (`aspect_matches`, THE NO-ASPECT CENSUS);
`census_from` is passed through per god so the page can say so.

WARDS ARE LEFT OUT. A few stored games hold a ward in an item slot
(`aspect_matches.TRINKETS`); it is not part of a build. An item with no note
(Vulcan's mods, the acorns) keeps its slug's words as its name.
"""
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

from smite import aspect_matches as am

OUT_DIR = Path(__file__).resolve().parents[2] / "viewer" / "public" / "matches"
#: Master+ on the source's rank number; Obsidian is everything stored below it.
MASTER_RANK = 4400
COLUMNS = ["t", "aspect", "role", "rank", "won", "items", "starter", "relic", "enemies"]


def words(slug: str) -> str:
    """"efficiency-mod" -> "Efficiency Mod", for a slug with no note."""
    return " ".join(w[:1].upper() + w[1:] for w in slug.split("-"))


class _Names:
    """First-seen order, so a day's new games never renumber the old ones."""

    def __init__(self, label):
        self.label, self.at, self.names = label, {}, []

    def __call__(self, slug) -> int:
        if slug is None:
            return -1
        if slug not in self.at:
            self.at[slug] = len(self.names)
            self.names.append(self.label(slug))
        return self.at[slug]


def god_file(records: list, items: dict, gods: dict, aspects: dict) -> str:
    """One god's games in one patch, as the text of its file."""
    item = _Names(lambda s: items.get(s) or words(s))
    enemy = _Names(lambda s: gods.get(s) or words(s))
    aspect = _Names(lambda s: aspects.get(s) or words(s))
    role = _Names(str)
    rows = []
    for r in records:
        held = [s for s in r["items"] if s not in am.TRINKETS]
        t = int(datetime.fromisoformat(r["t"].replace("Z", "+00:00")).timestamp())
        rows.append([t, aspect(r["aspect"]), role(r["role"]), r["rank"], int(r["placement"] == 1),
                     [item(s) for s in held], item(r["starter"]), item(r["relic"]),
                     [enemy(s) for s in r["enemies"]]])

    def dump(x):
        return json.dumps(x, separators=(",", ":"), ensure_ascii=False)
    head = {"columns": COLUMNS, "aspects": aspect.names, "roles": role.names,
            "items": item.names, "gods": enemy.names}
    return ("{" + ",\n".join(f"{dump(k)}:{dump(v)}" for k, v in head.items())
            + ',\n"games":[\n' + ",\n".join(dump(r) for r in rows) + "\n]}\n")


def write(root: Path = am.STORE_ROOT, out: Path = OUT_DIR, god_names: list = None,
          items: dict = None) -> dict:
    """Write every god's files and `_meta.json`, and delete files the store no
    longer backs (a patch retention dropped). Returns the meta."""
    store = am.load_meta(root)
    names = am.conquest_gods() if god_names is None else god_names
    items = am.item_name_lookup() if items is None else items
    gods = {am.god_slug(n): n for n in names}
    windows = am.ordered_windows(store)
    keep, counts = {out / "_meta.json"}, {}
    for slug, name in sorted(gods.items()):
        aspects = {a["value"]: a["name"] for a in store.get("aspects", {}).get(slug, [])}
        by_window = am.load_god(root, slug)
        entry = {"games": {}, "census_from": (store.get("census_from") or {}).get(slug)}
        for w in windows:
            if not by_window.get(w):
                continue
            path = out / w / f"{slug}.json"
            am._write_text(path, god_file(by_window[w], items, gods, aspects))
            keep.add(path)
            entry["games"][w] = len(by_window[w])
        if entry["games"]:
            counts[name] = entry
    meta = {"division": store.get("division", am.DIVISION), "master_rank": MASTER_RANK,
            "windows": [{"id": w, "patch": w.upper(), "start": store["windows"][w]["start"]}
                        for w in windows], "gods": counts}
    am.save_json(out / "_meta.json", meta)
    for path in out.rglob("*.json"):
        if path not in keep:
            path.unlink()
    for d in [p for p in out.iterdir() if p.is_dir() and not any(p.iterdir())]:
        d.rmdir()
    return meta


def main(argv=None) -> int:
    argparse.ArgumentParser(prog="python -m smite.recent_matches",
                            description="Write the god pages' recent matches from the store."
                            ).parse_args(argv)
    meta = write()
    total = sum(sum(g["games"].values()) for g in meta["gods"].values())
    print(f"recent matches: {total:,} games, {len(meta['gods'])} gods, "
          f"{', '.join(w['patch'] for w in meta['windows'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

/** Recent matches: the shape `pipeline/smite/recent_matches.py` writes to
 *  `/matches/<window>/<god>.json`, decoded, and the filters over it. */

export interface MatchesMeta {
  master_rank: number;
  /** Newest first; the first is the current patch. */
  windows: { id: string; patch: string; start: string }[];
  gods: Record<string, { games: Record<string, number>; census_from: string | null }>;
}

/** Names once, games by position; -1 is "none". Column order is `COLUMNS` in
 *  the writer. */
export interface MatchesFile {
  aspects: string[]; roles: string[]; items: string[]; gods: string[];
  games: [number, number, number, number, number, number[], number, number, number[]][];
}

export interface Match {
  /** "2026-12-22", UTC, as the source records it. */
  day: string;
  at: number;
  aspect: string | null;
  role: string;
  rank: number;
  won: boolean;
  /** Inventory slots, not a buy order; null is an empty slot. */
  items: (string | null)[];
  starter: string | null;
  relic: string | null;
  enemies: string[];
}

/** Newest first. A file that isn't the expected shape is no games, not a crash. */
export function decodeMatches(file: MatchesFile | null | undefined): Match[] {
  if (!Array.isArray(file?.games)) return [];
  const { aspects, roles, items, gods, games } = file;
  return games.map(([t, aspect, role, rank, won, held, starter, relic, enemies]) => ({
    day: new Date(t * 1000).toISOString().slice(0, 10),
    at: t,
    aspect: aspects[aspect] ?? null,
    role: roles[role] ?? "Unknown",
    rank,
    won: won === 1,
    items: held.map((i) => items[i] ?? null),
    starter: items[starter] ?? null,
    relic: items[relic] ?? null,
    enemies: enemies.map((g) => gods[g]).filter(Boolean),
  })).reverse();
}

export const ROLES = ["Solo", "Jungle", "Mid", "Support", "Carry"] as const;

export interface MatchFilters {
  role?: string;
  rank?: "obsidian" | "master";
  aspect?: "on" | "none";
  result?: "win" | "loss";
  /** A window id ("ob49"); absent is every patch. */
  patch?: string;
}

const oneOf = <T extends string>(v: string | null, all: readonly T[]) => all.find((x) => x === v);

/** Prefixed, because the page already owns `aspect` and `mode`. */
export const decodeMatchFilters = (p: URLSearchParams): MatchFilters => ({
  role: oneOf(p.get("mrole"), ROLES),
  rank: oneOf(p.get("mrank"), ["obsidian", "master"] as const),
  aspect: oneOf(p.get("maspect"), ["on", "none"] as const),
  result: oneOf(p.get("mresult"), ["win", "loss"] as const),
  patch: /^ob\d+$/.test(p.get("mpatch") ?? "") ? p.get("mpatch")! : undefined,
});
export const encodeMatchFilters = (f: MatchFilters) => ({
  mrole: f.role, mrank: f.rank, maspect: f.aspect, mresult: f.result, mpatch: f.patch,
});

export const anyFilter = (f: MatchFilters) => Object.values(f).some(Boolean);

/** Every filter but the patch, which picks the file rather than the game. */
export const filterMatches = (matches: Match[], f: MatchFilters, masterRank: number) => matches.filter((m) =>
  (!f.role || m.role === f.role)
  && (!f.rank || (f.rank === "master") === (m.rank >= masterRank))
  && (!f.aspect || (f.aspect === "on") === (m.aspect !== null))
  && (!f.result || (f.result === "win") === m.won));

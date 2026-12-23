/** Recent matches: the games players actually played on this god, newest
 *  first, one tap under the build.
 *
 * Data, not the model, so nothing here is violet but the controls' own focus.
 * The current patch is the list; older patches sit under their own heading,
 * closed, because most patches barely change how a god is built and an old
 * game is still worth reading once you know it is old (Jacob, 2026-12-23).
 * Each patch is its own file, read only when it is opened.
 *
 * No win rate is printed. Games without an aspect were only sampled before the
 * god's census began, so a share over this list would be wrong, and a note
 * says so on any patch that began earlier
 * (`pipeline/smite/recent_matches.py`). The slots are what the game ended
 * holding, not a buy order. */
import { useMemo, useState, type ReactNode, type UIEvent } from "react";
import { iconSlug } from "../../lib/builds";
import {
  anyFilter, decodeMatches, filterMatches, ROLES,
  type Match, type MatchesFile, type MatchesMeta, type MatchFilters,
} from "../../lib/recentMatches";
import { Art, AspectHex, ChevronGlyph } from "./art";
import { selectCls } from "./controls";
import { Disclosure } from "./Disclosure";
import { shortDate } from "./shortDate";
import { useJson } from "./useComparison";
import type { Mode } from "./verdict";

/** Games drawn at first, and added each time the list nears its end. */
const PAGE = 20;
const count = (n: number) => `${n.toLocaleString("en-US")} ${n === 1 ? "game" : "games"}`;
const shortAspect = (a: string) => a.replace(/^Aspect of /i, "").replace(/^the /i, "");

/** One icon with its name for a pointer and a screen reader. An empty slot is
 *  an outline, and says so. */
function Piece({ name, kind = "item", size }: { name: string | null; kind?: "item" | "head"; size: string }) {
  return (
    <li title={name ?? "Empty slot"} className="flex-none">
      {name ? <Art name={name} kind={kind} className={`${size} rounded-[7px]`} />
        : <span aria-hidden="true" className={`block ${size} rounded-[7px] border border-dashed border-line-strong`} />}
      <span className="sr-only">{name ?? "Empty slot"}</span>
    </li>
  );
}

function MatchRow({ m, masterRank }: { m: Match; masterRank: number }) {
  return (
    <li data-testid="match-row" className="rounded-[12px] bg-surface p-2.5">
      <p className="flex flex-wrap items-baseline gap-x-2 text-note text-muted">
        <span className={`font-cond text-[20px] font-extrabold uppercase leading-none ${m.won ? "text-positive" : "text-negative"}`}>
          {m.won ? "Win" : "Loss"}
        </span>
        <span className="font-semibold text-ink">{m.role}</span>
        <span className="num">{m.rank.toLocaleString("en-US")} {m.rank >= masterRank ? "Master+" : "Obsidian"}</span>
        <span className="num ml-auto text-cap text-quiet">{shortDate(m.day)}</span>
      </p>
      {m.aspect && (
        <p className="mt-1 flex items-center gap-1.5 text-note text-ink-soft">
          <AspectHex on className="h-4 w-4" /><span className="sr-only">Aspect: </span>{shortAspect(m.aspect)}
        </p>
      )}
      <div className="mt-2 flex flex-wrap items-center gap-x-3 gap-y-1.5">
        <ul aria-label="Items" className="flex flex-wrap gap-1">
          {m.items.map((name, i) => <Piece key={i} name={name} size="h-9 w-9" />)}
        </ul>
        {(m.starter || m.relic) && (
          <ul aria-label="Starter and relic" className="flex gap-1 border-l border-line pl-3">
            {[m.starter, m.relic].map((name, i) => name && <Piece key={i} name={name} size="h-9 w-9" />)}
          </ul>
        )}
      </div>
      <div className="mt-2 flex items-center gap-2">
        <span className="text-cap text-quiet">Enemies</span>
        <ul aria-label="Enemies" className="flex flex-wrap gap-1">
          {m.enemies.map((name) => <Piece key={name} name={name} kind="head" size="h-7 w-7" />)}
        </ul>
      </div>
    </li>
  );
}

function MatchList({ matches, masterRank, label }: { matches: Match[]; masterRank: number; label: string }) {
  const [shown, setShown] = useState(PAGE);
  const more = () => setShown((n) => Math.min(n + PAGE, matches.length));
  const onScroll = (e: UIEvent<HTMLDivElement>) => {
    const el = e.currentTarget;
    if (shown < matches.length && el.scrollHeight - el.scrollTop - el.clientHeight < 300) more();
  };
  return (
    <div role="region" aria-label={label} tabIndex={0} onScroll={onScroll} data-testid="match-list"
      className="mt-2 max-h-[560px] overflow-y-auto rounded-[12px]">
      <ol className="space-y-1.5">
        {matches.slice(0, shown).map((m, i) => <MatchRow key={`${m.at}-${i}`} m={m} masterRank={masterRank} />)}
      </ol>
      {/* Scrolling adds games by itself; this is for a keyboard or a screen reader. */}
      {shown < matches.length && (
        <button type="button" onClick={more}
          className="press mt-1.5 h-11 w-full rounded-[10px] border border-line font-cond text-[17px] font-bold uppercase text-muted hover:text-ink">
          Show more
        </button>
      )}
    </div>
  );
}

/** One patch's games. Mounted only once the reader has opened it, which is
 *  what fetches its file. */
function PatchGames({ god, id, patch, filters, masterRank, sampledUntil, onClear }: {
  god: string; id: string; patch: string; filters: MatchFilters; masterRank: number;
  /** Set when some of this patch's games predate the no-aspect census. */
  sampledUntil: string | null;
  onClear: () => void;
}) {
  const file = useJson<MatchesFile>(`/matches/${id}/${iconSlug(god)}.json`);
  const all = useMemo(() => decodeMatches(file.state === "ready" ? file.value : null), [file]);
  const { role, rank, aspect, result } = filters;
  const matches = useMemo(() => filterMatches(all, { role, rank, aspect, result }, masterRank),
    [all, role, rank, aspect, result, masterRank]);

  if (file.state === "loading") return <p className="py-3 text-note text-muted" aria-busy="true">Loading {patch} games…</p>;
  if (!all.length) return <p className="py-3 text-note text-muted">{patch} games couldn&rsquo;t be loaded. Reload the page to try again.</p>;
  return (
    <>
      <p className="text-note text-muted" aria-live="polite" data-testid="match-count">
        {matches.length === all.length ? count(all.length) : `${matches.length.toLocaleString("en-US")} of ${count(all.length)}`}, newest first.
        {sampledUntil && ` Before ${sampledUntil}, only some games without an aspect were recorded.`}
      </p>
      {matches.length ? (
        // Keyed by the filters, so a new filter starts back at the top.
        <MatchList key={[role, rank, aspect, result].join()} matches={matches} masterRank={masterRank} label={`${patch} matches`} />
      ) : (
        <p className="mt-2 rounded-[12px] border border-dashed border-line p-4 text-copy text-muted">
          No {patch} games match these filters.{" "}
          <button type="button" onClick={onClear} className="min-h-11 font-semibold text-ink underline underline-offset-4">Clear filters</button>
        </p>
      )}
    </>
  );
}

function Pick({ label, value, onChange, children }: {
  label: string; value: string | undefined; onChange: (v: string | undefined) => void; children: ReactNode;
}) {
  return (
    <label className="block min-w-0">
      <span className="font-cond text-[16px] font-bold uppercase text-muted">{label}</span>
      <select value={value ?? ""} onChange={(e) => onChange(e.target.value || undefined)} className={`mt-1 ${selectCls}`}>
        <option value="">All</option>
        {children}
      </select>
    </label>
  );
}

/** An older patch, closed until it is opened. */
function OlderPatch({ patch, games, children }: { patch: string; games: number; children: ReactNode }) {
  const [opened, setOpened] = useState(false);
  return (
    <details className="disclosure border-t border-line" data-testid="older-patch"
      onToggle={(e) => { if (e.currentTarget.open) setOpened(true); }}>
      <summary className="press flex min-h-12 cursor-pointer items-center gap-3">
        <span className="flex-1 font-cond text-[19px] font-bold text-ink">{patch}</span>
        <span className="num text-note text-quiet">{count(games)}</span>
        <ChevronGlyph size={18} className="chev text-muted" />
      </summary>
      <div className="pb-4">{opened && children}</div>
    </details>
  );
}

export function RecentMatches({ god, mode, aspect, filters: asked, onChange }: {
  god: string; mode: Mode;
  /** The god's aspect, or null when it has none: then there is no aspect filter. */
  aspect: string | null;
  filters: MatchFilters; onChange: (f: MatchFilters) => void;
}) {
  // A shared link that names a filter opens on the list it describes.
  const [startOpen] = useState(() => anyFilter(asked));
  const [opened, setOpened] = useState(startOpen);
  const load = useJson<MatchesMeta>("/matches/_meta.json");
  const meta = load.state === "ready" && Array.isArray(load.value?.windows) ? load.value : null;
  const entry = meta?.gods?.[god];
  if (!meta || !entry) return null;

  // Filters carried from another god or an old link: one this god can't
  // answer is ignored, and its control reads "All".
  const known = (id?: string) => meta.windows.some((w) => w.id === id && entry.games[w.id]);
  const filters: MatchFilters = {
    ...asked, aspect: aspect ? asked.aspect : undefined, patch: known(asked.patch) ? asked.patch : undefined,
  };
  const set = (p: MatchFilters) => onChange({ ...filters, ...p });
  const [current, ...rest] = meta.windows;
  const older = rest.filter((w) => entry.games[w.id]);
  const picked = older.find((w) => w.id === filters.patch);
  const games = (w: MatchesMeta["windows"][number]) => (
    <PatchGames key={w.id} god={god} id={w.id} patch={w.patch} filters={filters} masterRank={meta.master_rank}
      sampledUntil={entry.census_from && entry.census_from > w.start ? shortDate(entry.census_from.slice(0, 10)) : null}
      onClear={() => onChange({ patch: filters.patch })} />
  );
  const head = "font-cond text-[19px] font-bold uppercase text-ink";
  const now = entry.games[current.id] ?? 0;

  return (
    <Disclosure title="Recent matches" testId="recent-matches" defaultOpen={startOpen}
      hint={`${count(now)} in ${current.patch}${mode === "conquest" ? "" : ", Conquest only"}`}
      onToggle={(open) => { if (open) setOpened(true); }}>
      {opened && (
        <>
          <p className="text-note text-muted">
            Conquest games at Obsidian and above, from SmiteBrain. Items are what the game ended with, not the buy order.
          </p>
          <div role="group" aria-label="Filter matches" className="mt-3 grid grid-cols-2 gap-x-3 gap-y-2 sm:grid-cols-3">
            <Pick label="Role" value={filters.role} onChange={(role) => set({ role })}>
              {ROLES.map((r) => <option key={r} value={r}>{r}</option>)}
            </Pick>
            <Pick label="Rank" value={filters.rank} onChange={(rank) => set({ rank: rank as MatchFilters["rank"] })}>
              <option value="obsidian">Obsidian</option>
              <option value="master">Master+</option>
            </Pick>
            {aspect && (
              <Pick label="Aspect" value={filters.aspect} onChange={(a) => set({ aspect: a as MatchFilters["aspect"] })}>
                <option value="on">With aspect</option>
                <option value="none">No aspect</option>
              </Pick>
            )}
            <Pick label="Result" value={filters.result} onChange={(result) => set({ result: result as MatchFilters["result"] })}>
              <option value="win">Wins</option>
              <option value="loss">Losses</option>
            </Pick>
            <Pick label="Patch" value={filters.patch} onChange={(patch) => set({ patch })}>
              {meta.windows.filter((w) => entry.games[w.id]).map((w) => <option key={w.id} value={w.id}>{w.patch}</option>)}
            </Pick>
          </div>

          {!picked && (
            <section aria-label="Current patch" className="mt-4" data-testid="current-patch">
              <h3 className={head}>{current.patch} · current patch</h3>
              {now ? games(current) : <p className="mt-1 text-note text-muted">No {current.patch} games recorded yet.</p>}
            </section>
          )}
          {picked ? (
            <section aria-label="Older patch" className="mt-4" data-testid="picked-patch">
              <h3 className={head}>{picked.patch} · older patch</h3>
              {games(picked)}
            </section>
          ) : !filters.patch && older.length > 0 && (
            <section aria-label="Older patches" className="mt-5" data-testid="older-patches">
              <h3 className={`mb-1 ${head}`}>Older patches</h3>
              {older.map((w) => <OlderPatch key={w.id} patch={w.patch} games={entry.games[w.id]}>{games(w)}</OlderPatch>)}
            </section>
          )}
        </>
      )}
    </Disclosure>
  );
}

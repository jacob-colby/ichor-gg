/** Done criterion 2 on the god page: Ichor's build beside the community's,
 * both run through the combat model with item passives SIMULATED.
 *
 * The numbers are the pipeline's (`python -m smite.side_by_side --json`); this
 * only draws them. One small file per god, fetched when the section mounts, so
 * the index does not carry ~1 MB nobody opened.
 *
 * Principle 3 is the shape of the section: a passive the model cannot simulate
 * is NAMED, with its reason, beside the build it sits in — "not simulated" and
 * "worth nothing" must never render the same way. */
import { useEffect, useState, type ReactNode } from "react";
import { iconSlug } from "../lib/builds";
import { ItemIcon } from "./ItemIcon";

type Metric = "sustained_squishy" | "sustained_tank" | "burst_squishy" | "burst_tank"
  | "ehp_physical" | "ehp_magical";

interface PassiveNote { item?: string; status: string; summary: string; assumptions: string[];
  worth?: Record<Metric, number> }

interface Side extends Record<Metric, number> {
  items: string[]; gold: number;
  mean_cooldown: number | null; ultimate_cooldown: number | null;
  crit_chance: number; crit_multiplier: number; crit_ev: number;
  passives: (PassiveNote & { item: string })[];
  breakpoints: Record<string, Record<Metric, number>>;
}

interface Diff {
  item: string; side: "community" | "ichor"; gold: number;
  community: { pick_rate: number; win_rate: number | null; where: string };
  passive: PassiveNote;
  model: { text: string };
  best_swap?: { replaces: string; damage_axis: number; survival_axis: number };
  /** Community side, Conquest only: the record's label (`item_evidence.py`).
   * Explains why players buy it; never feeds the build. */
  evidence?: ItemEvidence;
}

export interface ItemEvidence {
  label: "too few matches" | "below this god's average" | "above average, not confidently"
    | "confidently above average" | "no community record";
  pick_rate: number | null; win_rate: number | null; god_win_rate: number | null;
  /** pick rate x god matches: an estimate, never a count. */
  matches: number | null; matches_estimated: boolean; confidence: number | null;
}

export interface SideBySideData {
  god: string; verdict: string; damage_axis: number; survival_axis: number;
  shared: string[]; ichor: Side; community: Side; diffs: Diff[];
  substitutions: { dropped: string; used: string | null; note?: string }[];
  /** Which kit the comparison is on. Absent in files written before
   *  2026-11-02's aspect matching; read as the base kit. */
  kit?: Kit;
  /** Which community record the six came from (`side_by_side.noaspect_record`).
   *  Absent before 2026-12-25: the pooled record. */
  community_source?: CommunitySource | null;
  /** The record behind that six when it is not the build note's pooled one:
   *  the base kit's no-aspect players. The god page's buy-order lines quote
   *  it, so they and `diffs` give one number. Absent before 2026-12-30. */
  community_record?: { name: string; pick_rate: number; win_rate: number | null;
    alternates?: { name: string; pick_rate: number; win_rate: number | null }[] }[] | null;
  /** Share of each build's gold the combat clock models fully, and whether
   *  the verdict cleared the coverage rule. Absent before 2026-11-02's
   *  fairness pass. */
  coverage?: { ichor: number; community: number; gap: number; ok: boolean; reason: string | null;
    /** Each six's items the clock does not fully run, most gold first
     *  (`side_by_side.unpriced_items`). Absent before 2026-12-09. */
    unpriced?: Record<"ichor" | "community", Unpriced[]> };
  /** Why there is no verdict, naming the items or the aspect; null with a
   *  verdict. Absent before 2026-12-09. */
  withheld_reason?: string | null;
  /** A shown verdict that counted a stated zero: items whose whole passive
   *  is movement, crowd control, an ally or wards, which the duel reads as
   *  zero for both builds (`side_by_side.damage_only`). The page labels the
   *  call "damage-only verdict". Empty or absent otherwise. */
  damage_only?: { item: string; outside: string[] }[];
  /** The verdict the rule gives before coverage withholds it. */
  verdict_unwithheld?: string;
  /** Sentences about items in the community six that Ichor's SCORING cannot
   *  price (`side_by_side.SCORING_GAP_NOTES`). Absent before 2026-11-03. */
  notes?: string[];
  /** Damage and survival axes weighted over the 2-, 4- and 6-item points. */
  weighted_axes?: [number, number];
  /** The mode compared in (2026-11-03). Absent before: Conquest. */
  mode?: Mode;
  /** Joust and Arena have no community record: their "community" six is
   *  Conquest's, and the page must say so every time. */
  community_borrowed_from?: string | null;
  /** Joust/Arena: Ichor's Conquest build under the same mode rules. */
  reference?: Reference | null;
}

export interface Unpriced { item: string; gold: number; status: "not simulated" | "partial"; missing: string }

export type Mode = "Conquest" | "Joust" | "Arena";
export const MODES: Mode[] = ["Conquest", "Joust", "Arena"];

interface Reference {
  items: string[]; same_as_mode_build: boolean; available: boolean;
  mode_over_conquest: [number, number];
  verdict_vs_community: string; verdict_vs_community_unwithheld?: string;
}

interface CommunitySource { kind: "pooled" | "no aspect"; aspect: string | null;
  aspect_pick_rate: number | null; window?: string | null; role?: string | null;
  matches?: number; reason: string | null }

interface Kit { kit: string; aspect: string | null; pick_rate: number | null;
  win_rate: number | null; simulated: boolean }

const ASPECT_NOT_SIMULATED = "aspect not simulated";
const NOT_ENOUGH_SIMULATED = "not enough simulated";

const VERDICT_LABEL: Record<string, string> = {
  "Ichor better": "Ichor better", "community better": "Community better",
  "trade-off": "A real trade-off", "level": "Level",
  "early-game build": "Ichor: early-game build", "late-game build": "Ichor: late-game build",
  [ASPECT_NOT_SIMULATED]: "No verdict", [NOT_ENOUGH_SIMULATED]: "Not enough simulated",
};

/** How much of each build the clock actually models, beside the verdict. */
function CoverageLine({ c }: { c?: SideBySideData["coverage"] }) {
  if (!c) return null;
  const p = (x: number) => `${Math.round(x * 100)}%`;
  return (
    <p className="mt-1 font-mono text-label text-faint" data-testid="coverage">
      Simulated: {p(c.ichor)} of Ichor&rsquo;s gold · {p(c.community)} of the community&rsquo;s
      {!c.ok && c.reason ? ` — ${c.reason}` : ""}
    </p>
  );
}

/** The kit line every comparison carries: which kit, and how often the
 *  community plays the aspect. */
function KitLine({ kit }: { kit?: Kit }) {
  const played = kit?.aspect && kit.pick_rate != null
    ? `${kit.aspect} in ${Math.round(kit.pick_rate * 100)}% of games` : null;
  const text = !kit || kit.kit === "base"
    ? `Base kit${played ? ` — the community plays ${played}` : ""}`
    : `${kit.aspect} — the community plays it in ${Math.round((kit.pick_rate ?? 0) * 100)}% of games`;
  return <p className="mt-1 font-mono text-label text-faint" data-testid="kit">Kit: {text}</p>;
}

/** Shown only when the community six is rebuilt from no-aspect games: the
 *  pooled record is the default and needs no line. */
function SourceLine({ src }: { src?: CommunitySource | null }) {
  if (!src || src.kind !== "no aspect") return null;
  return (
    <p className="mt-1 font-mono text-label text-faint" data-testid="community-source">
      Community: no-aspect {src.role} players, {String(src.window ?? "").toUpperCase()},{" "}
      {(src.matches ?? 0).toLocaleString("en-US")} games (the pooled record mixes in{" "}
      {src.aspect} builds)
    </p>
  );
}

interface Meta { data: string; level: number; window: number; band: number;
  mode?: Mode; enemies?: number; kill_time?: number; minutes_per_item?: number;
  targets: Record<"squishy" | "tank", { role: string; n: number; max_health: number;
    physical_prot: number; magical_prot: number }> }

type Load<T> = { state: "loading" } | { state: "none" } | { state: "ready"; value: T };

function useJson<T>(url: string): Load<T> {
  const [out, setOut] = useState<Load<T>>({ state: "loading" });
  useEffect(() => {
    let live = true;
    setOut({ state: "loading" });
    fetch(url, { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : null))
      .then((v) => live && setOut(v ? { state: "ready", value: v as T } : { state: "none" }))
      .catch(() => live && setOut({ state: "none" }));
    return () => { live = false; };
  }, [url]);
  return out;
}

const fmtS = (v: number) => `${Number.isInteger(v) ? v : v.toFixed(1)}s`;
const pct = (r: number) => `${r >= 1 ? "+" : "−"}${Math.abs((r - 1) * 100).toFixed(1)}%`;
const n0 = (v: number) => Math.round(v).toLocaleString("en-US");
const secs = (v: number | null) => (v == null ? "—" : `${v.toFixed(1)}s`);
const signed = (v: number) => `${v >= 0 ? "+" : "−"}${n0(Math.abs(v))}`;

/** Tone of a ratio from Ichor's side, inside the verdict band = neutral. */
function tone(r: number, band: number) {
  if (r > 1 + band) return "text-under";
  if (r < 1 - band) return "text-premium";
  return "text-muted";
}

const VERDICT_TONE: Record<string, string> = {
  "Ichor better": "border-under/50 text-under",
  "community better": "border-premium/50 text-premium",
  "trade-off": "border-line-strong text-ink-soft",
  "level": "border-line-strong text-muted",
  "early-game build": "border-line-strong text-ink-soft",
  "late-game build": "border-line-strong text-ink-soft",
  [ASPECT_NOT_SIMULATED]: "border-dashed border-line-strong text-muted",
  [NOT_ENOUGH_SIMULATED]: "border-dashed border-line-strong text-muted",
};

const ROWS: { key: Metric; label: string }[] = [
  { key: "burst_squishy", label: "Burst combo · squishy" },
  { key: "burst_tank", label: "Burst combo · tank" },
  { key: "sustained_squishy", label: "10s sustained · squishy" },
  { key: "sustained_tank", label: "10s sustained · tank" },
  { key: "ehp_physical", label: "Effective health · physical" },
  { key: "ehp_magical", label: "Effective health · magical" },
];

const head = "font-mono text-label uppercase tracking-[0.1em] text-faint";

function BuildColumn({ label, side, shared, accent }: {
  label: string; side: Side; shared: Set<string>; accent: boolean }) {
  return (
    <div className="min-w-0">
      <div className="flex items-baseline justify-between gap-2">
        <h3 className={`font-display text-body font-semibold ${accent ? "text-gold" : "text-ink"}`}>{label}</h3>
        <span className="font-mono text-label text-faint">{n0(side.gold)}g</span>
      </div>
      <ol className="mt-2 flex flex-col gap-1">
        {side.items.map((name, i) => {
          const same = shared.has(name);
          return (
            <li key={name} className={`flex items-center gap-2 rounded-md px-1.5 py-1 ${same ? "opacity-60" : "bg-bg2"}`}>
              <span className="w-3 flex-none text-right font-mono text-micro text-faint">{i + 1}</span>
              <ItemIcon name={name} className="h-6 w-6" />
              <span className="truncate text-small text-ink-soft">{name}</span>
              {same && <span className="ml-auto flex-none text-micro text-faint">both</span>}
            </li>
          );
        })}
      </ol>
    </div>
  );
}

function MetricTable({ d, band }: { d: SideBySideData; band: number }) {
  const { ichor: a, community: b } = d;
  const row = (label: string, x: string, y: string, delta?: string, cls = "text-muted") => (
    <tr key={label} className="border-t border-line">
      <th scope="row" className="py-1.5 pr-2 text-left text-small font-normal text-muted">{label}</th>
      <td className="py-1.5 pl-2 text-right font-mono text-small tabular-nums text-ink">{x}</td>
      <td className="py-1.5 pl-2 text-right font-mono text-small tabular-nums text-ink-soft">{y}</td>
      <td className={`py-1.5 pl-2 text-right font-mono text-small tabular-nums ${cls}`}>{delta ?? ""}</td>
    </tr>
  );
  return (
    <table className="mt-4 w-full max-w-[40rem] border-collapse">
      <caption className="sr-only">Ichor against the community, passives simulated</caption>
      <thead>
        <tr>
          <th scope="col" className={`pb-1 text-left ${head}`}>Level 20</th>
          <th scope="col" className={`pb-1 text-right ${head}`}>Ichor</th>
          <th scope="col" className={`pb-1 text-right ${head}`}>Comm.</th>
          <th scope="col" className={`pb-1 text-right ${head}`}>Δ</th>
        </tr>
      </thead>
      <tbody>
        {ROWS.map(({ key, label }) => {
          const r = b[key] ? a[key] / b[key] : 1;
          return row(label, n0(a[key]), n0(b[key]), pct(r), tone(r, band));
        })}
        {row("Mean ability cooldown", secs(a.mean_cooldown), secs(b.mean_cooldown))}
        {row("Ultimate cooldown", secs(a.ultimate_cooldown), secs(b.ultimate_cooldown))}
        {row("Crit expected value", `×${a.crit_ev.toFixed(2)}`, `×${b.crit_ev.toFixed(2)}`)}
        {["2", "4", "6"].map((k) => {
          const x = a.breakpoints[k]?.sustained_squishy ?? 0;
          const y = b.breakpoints[k]?.sustained_squishy ?? 0;
          const r = y ? x / y : 1;
          return row(`${k} items · 10s vs squishy`, n0(x), n0(y), pct(r), tone(r, band));
        })}
      </tbody>
    </table>
  );
}

function DiffItem({ d }: { d: Diff }) {
  const c = d.community;
  const w = d.passive.worth;
  const rates = c.win_rate == null
    ? "not in this god's community record"
    : `${Math.round(c.pick_rate * 100)}% pick · ${Math.round(c.win_rate * 100)}% win · ${c.where}`;
  const notSim = d.passive.status === "not simulated";
  return (
    <li className="rounded-md border border-line bg-bg1 p-3">
      <div className="flex items-start gap-2.5">
        <ItemIcon name={d.item} className="h-8 w-8" />
        <div className="min-w-0 flex-1">
          <div className="flex flex-wrap items-baseline gap-x-2">
            <span className="font-medium text-ink">{d.item}</span>
            <span className={`text-micro uppercase tracking-[0.06em] ${d.side === "ichor" ? "text-gold" : "text-ink-soft"}`}>
              {d.side === "ichor" ? "Ichor only" : "Community only"}
            </span>
            <span className="font-mono text-micro text-faint">{n0(d.gold)}g</span>
          </div>
          <p className="mt-0.5 font-mono text-label text-faint">{rates}</p>
        </div>
      </div>
      <dl className="mt-2 grid gap-1.5 text-small leading-relaxed">
        <div>
          <dt className="inline text-faint">Passive </dt>
          <dd className="inline text-ink-soft">
            {d.passive.summary || "none"}
            {notSim && <span className="ml-1 text-muted">— not simulated{d.passive.assumptions[0] ? `: ${d.passive.assumptions[0]}` : ""}</span>}
            {w && (
              <span className="mt-0.5 block font-mono text-label text-muted">
                worth {signed(w.sustained_squishy)} dmg in 10s · {signed(w.burst_squishy)} burst
                {(w.ehp_physical || w.ehp_magical) ? ` · ${signed(w.ehp_physical)} EHP phys` : ""}
                {d.passive.status === "partial" ? " · partly simulated" : ""}
              </span>
            )}
          </dd>
        </div>
        <div>
          <dt className="inline text-faint">Ichor&rsquo;s score </dt>
          <dd className="inline text-muted">{d.model.text.replace(/^model /, "")}</dd>
        </div>
        {d.best_swap && (
          <div>
            <dt className="inline text-faint">In Ichor&rsquo;s build </dt>
            <dd className="inline text-muted">
              for {d.best_swap.replaces}: damage{" "}
              <span className="font-mono text-ink-soft">{pct(d.best_swap.damage_axis)}</span>, survival{" "}
              <span className="font-mono text-ink-soft">{pct(d.best_swap.survival_axis)}</span>
            </dd>
          </div>
        )}
      </dl>
    </li>
  );
}

/** Ichor's Conquest build beside its mode build: what the mode profile
 *  changed, and whether the change helped against the same borrowed six. */
function ReferenceBlock({ d, band }: { d: SideBySideData; band: number }) {
  const r = d.reference;
  if (!r) return null;
  const [dmg, surv] = r.mode_over_conquest;
  return (
    <div className="mt-4 rounded-md border border-line bg-bg1 p-3 text-small" data-testid="reference">
      <h3 className="font-display text-body font-semibold text-ink">Second reference: Ichor&rsquo;s Conquest build</h3>
      <p className="mt-1 text-muted">
        {r.items.join(" · ")}
        {r.same_as_mode_build ? " — the same six as the " + d.mode + " build." : "."}
        {!r.available && " It holds an item " + d.mode + "\u2019s shop does not sell."}
      </p>
      {!r.same_as_mode_build && (
        <p className="mt-1 text-muted">
          The {d.mode} build against it: damage{" "}
          <span className={`font-mono ${tone(dmg, band)}`}>{pct(dmg)}</span>, survival{" "}
          <span className={`font-mono ${tone(surv, band)}`}>{pct(surv)}</span>.
          {" "}Its own verdict against the same Conquest six:{" "}
          <span className="text-ink-soft">{VERDICT_LABEL[r.verdict_vs_community] ?? r.verdict_vs_community}</span>.
        </p>
      )}
    </div>
  );
}

export function SideBySideView({ d, meta, flush = false }: { d: SideBySideData; meta: Meta | null; flush?: boolean }) {
  const band = meta?.band ?? 0.05;
  const borrowed = d.community_borrowed_from;
  const mode = d.mode ?? "Conquest";
  const [dmg, surv] = d.weighted_axes ?? [d.damage_axis, d.survival_axis];
  const shared = new Set(d.shared);
  const gaps = new Map<string, string>();
  for (const p of [...d.ichor.passives, ...d.community.passives]) {
    if (p.status === "not simulated" || p.status === "partial") {
      gaps.set(p.item, `${p.status}: ${p.assumptions.join("; ") || p.summary}`);
    }
  }
  return (
    <section className={flush ? "mt-3" : "mt-7 border-t border-line pt-5"} data-testid="side-by-side">
      <div className="flex flex-wrap items-center justify-between gap-x-4 gap-y-2">
        <h2 className="font-display text-title font-semibold text-ink">
          {borrowed ? `Ichor’s ${mode} build vs the ${borrowed} community` : "Ichor vs the community"}
        </h2>
        <span className={`rounded-full border px-2.5 py-0.5 text-small font-semibold ${VERDICT_TONE[d.verdict] ?? "border-line text-muted"}`}
          data-testid="verdict">
          {VERDICT_LABEL[d.verdict] ?? d.verdict}
        </span>
      </div>
      {borrowed && (
        <p className="mt-2 max-w-[70ch] rounded-md border border-dashed border-line-strong bg-bg1 p-3 text-small leading-relaxed text-ink-soft"
          data-testid="borrowed">
          {mode} has no community record of its own — the only published builds are {borrowed}&rsquo;s.
          So this is Ichor&rsquo;s {mode} build against what {borrowed} players build, run under
          {" "}{mode}&rsquo;s rules{meta?.enemies ? ` (${meta.enemies} enemies, a ${meta.window.toFixed(1)}s fight)` : ""}.
          It says how the mode profile changes the build, not what {mode} players actually buy.
        </p>
      )}
      <KitLine kit={d.kit} />
      <SourceLine src={d.community_source} />
      <CoverageLine c={d.coverage} />
      {d.verdict === ASPECT_NOT_SIMULATED ? (
        <p className="mt-2 max-w-[70ch] rounded-md border border-dashed border-line-strong bg-bg1 p-3 text-small leading-relaxed text-ink-soft"
          data-testid="aspect-not-simulated">
          Most of this god&rsquo;s players run {d.kit?.aspect}, and the combat model can&rsquo;t
          play an aspect&rsquo;s kit yet. The community build was made for that kit, so the
          numbers below — on the base kit — are not a fair comparison and carry no verdict.
        </p>
      ) : (
        <p className="mt-1.5 max-w-[70ch] text-small leading-relaxed text-muted">
          Both builds run through the combat model with item passives simulated, not priced.
          {d.weighted_axes ? " Weighing the 2-, 4- and 6-item points equally, " : " "}
          Ichor&rsquo;s damage is{" "}
          <span className={`font-mono ${tone(dmg, band)}`}>{pct(dmg)}</span> and its
          survival{" "}
          <span className={`font-mono ${tone(surv, band)}`}>{pct(surv)}</span> against
          the community&rsquo;s; within ±{Math.round(band * 100)}% counts as level.
          {d.verdict === NOT_ENOUGH_SIMULATED && (
            <> Too much of these builds is passives the model can&rsquo;t simulate yet, so this
              {d.verdict_unwithheld ? ` (it would read “${VERDICT_LABEL[d.verdict_unwithheld] ?? d.verdict_unwithheld}”)` : ""}
              {" "}is not a verdict.</>
          )}
        </p>
      )}

      <div className="mt-4 grid gap-4 sm:grid-cols-2">
        <BuildColumn label="Ichor" side={d.ichor} shared={shared} accent />
        <BuildColumn label={borrowed ? `Community (${borrowed})` : "Community"} side={d.community}
          shared={shared} accent={false} />
      </div>
      {(d.notes ?? []).map((n) => (
        <p key={n} className="mt-2 max-w-[74ch] text-label leading-relaxed text-muted" data-testid="scoring-note">{n}</p>
      ))}
      {d.substitutions.some((s) => s.used) && (
        <p className="mt-2 text-label text-faint">
          Community six cleaned:{" "}
          {d.substitutions.filter((s) => s.used).map((s) => `${s.dropped} → ${s.used}`).join(", ")}
          {" "}(components and statless relics dropped, then the six filled from the community&rsquo;s
          own next finished picks, added at the end).
        </p>
      )}

      <MetricTable d={d} band={band} />
      <ReferenceBlock d={d} band={band} />

      {d.diffs.length > 0 && (
        <>
          <h3 className="mt-6 font-display text-body font-semibold text-ink">Where the builds differ, and why</h3>
          <ul className="mt-2 grid gap-2 lg:grid-cols-2">
            {d.diffs.map((x) => <DiffItem key={`${x.side}-${x.item}`} d={x} />)}
          </ul>
        </>
      )}

      {gaps.size > 0 && (
        <details className="mt-4 rounded-md border border-line bg-bg1 p-3 text-small" data-testid="not-simulated">
          <summary className="cursor-pointer text-ink-soft">
            Not simulated in these builds ({gaps.size}) — their value is missing from the numbers above
          </summary>
          <ul className="mt-2 grid gap-1 text-muted">
            {[...gaps].map(([item, why]) => (
              <li key={item}><span className="text-ink-soft">{item}</span> — {why}</li>
            ))}
          </ul>
        </details>
      )}

      {meta && (
        <p className="mt-3 max-w-[74ch] text-label leading-relaxed text-faint">
          Level {meta.level}, one target in range for {meta.window}s, no cast times, no crowd control.
          Squishy = median {meta.targets.squishy.role} in its community build
          ({n0(meta.targets.squishy.max_health)} HP, {n0(meta.targets.squishy.physical_prot)}/{n0(meta.targets.squishy.magical_prot)} prot);
          tank = median {meta.targets.tank.role}
          ({n0(meta.targets.tank.max_health)} HP, {n0(meta.targets.tank.physical_prot)}/{n0(meta.targets.tank.magical_prot)} prot).
          One kill per {fmtS(meta.window)} fight when the target&rsquo;s health runs out, one assist every {fmtS(meta.window)};
          {" "}an enemy{meta.enemies ? ` team of ${meta.enemies}` : ""} hits back, killing the squishy in {fmtS(meta.kill_time ?? meta.window)};
          {" "}both sides lifesteal and heal, and anti-heal cuts it; actives pressed on cooldown. Stacking items fill over game time
          (an item every {(meta.minutes_per_item ?? 5).toFixed(1)} minutes, full 10 minutes after purchase). Data: {meta.data}.
        </p>
      )}
    </section>
  );
}

/** Where a mode's files live: Conquest at the root (its URLs predate the
 *  modes), Joust and Arena in their own folder. */
export function modeDir(mode: Mode) {
  return mode === "Conquest" ? "/side_by_side" : `/side_by_side/${mode.toLowerCase()}`;
}

/** The comparison's own mode switch. Starts on the page's mode. */
function ModeSwitch({ mode, onChange }: { mode: Mode; onChange: (m: Mode) => void }) {
  return (
    <div role="radiogroup" aria-label="Comparison mode" className="flex gap-1" data-testid="sbs-mode">
      {MODES.map((m) => (
        <button key={m} type="button" role="radio" aria-checked={m === mode} onClick={() => onChange(m)}
          className={`rounded-full border px-2.5 py-0.5 text-small ${m === mode
            ? "border-line-strong bg-bg1 font-semibold text-ink" : "border-line text-muted hover:text-ink-soft"}`}>
          {m}
        </button>
      ))}
    </div>
  );
}

/** The section as the god page mounts it. Renders nothing when this god has
 *  no comparison in any mode (an empty heading would claim a measurement that
 *  is not there). */
export function SideBySide({ god, mode: pageMode = "Conquest" }: { god: string; mode?: Mode }) {
  const [mode, setMode] = useState<Mode>(pageMode);
  useEffect(() => setMode(pageMode), [pageMode]);
  const dir = modeDir(mode);
  const one = useJson<SideBySideData>(`${dir}/${iconSlug(god)}.json`);
  const meta = useJson<Meta>(`${dir}/_meta.json`);
  const wrap = (body: ReactNode) => (
    <div className="mt-7 border-t border-line pt-5">
      <ModeSwitch mode={mode} onChange={setMode} />
      {body}
    </div>
  );
  if (one.state === "loading") {
    return wrap(<div className="mt-3 h-24 animate-pulse rounded-md bg-bg1" aria-busy="true" aria-label="Loading comparison" />);
  }
  if (one.state === "none") {
    return mode === pageMode && mode === "Conquest" ? null
      : wrap(<p className="mt-3 text-small text-muted" data-testid="sbs-none">No {mode} comparison for {god}.</p>);
  }
  return wrap(<SideBySideView d={one.value} meta={meta.state === "ready" ? meta.value : null} flush />);
}

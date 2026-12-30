/** Non-component state for the god page: what the URL query holds, which
 *  build is "the" build, and the aspect line. The god you were last on is the
 *  first of the recent gods (`command/recents.ts`), which the app records. */
import type { Mode } from "./verdict";
import type { Whose } from "./WhoseSwitch";
import { decodeMatchFilters, encodeMatchFilters, type MatchFilters } from "../../lib/recentMatches";

/** The god page's lead build, and the one the draft board opens on: `core`,
 *  the blend of gold value and kit fit with players' win and pick rates.
 *  Jacob, 2026-12-25: against 240 pro builds (SmiteSource Open, OB48) it
 *  holds 35% of the pros' finished items where the model's own build holds
 *  27%, and a random same-role god's build 25%. In Joust and Arena the two
 *  are the same six (both modes zero `win` and `pick`). */
export const MAIN_ARCHETYPE = "core";

/** The build `/side_by_side` measures (`side_by_side.ARCHETYPE`): the lead
 *  build itself, since 2026-12-27 (Jacob, "Switch the verdict"). Until then it
 *  was `model`, shown below the lead as Experimental, so every verdict spoke
 *  for a build the reader did not see first. */
export const MEASURED_ARCHETYPE = MAIN_ARCHETYPE;

/** The model's own answer, no win or pick rate in it: the Experimental chip.
 *  The head-to-head does not measure it. */
export const EXPERIMENTAL_ARCHETYPE = "model";

export interface PageQuery {
  mode: Mode; aspect: boolean; build: string;
  /** Whose build is on screen. In the link, so a shared page opens on the
   *  side it was shared from; a bare god link opens on Ichor's, the same way
   *  it opens on Conquest. Switching mode keeps it. `build` is kept under
   *  Community too, so switching back returns to the focus you had. */
  whose: Whose;
  /** Enemies named by the link (`vs=Hecate,Ymir`), or null when the link
   *  names none — then the page shows whatever the shared draft holds. */
  vs: string[] | null;
  /** The recent-matches filters, in the link so a filtered list can be shared. */
  matches: MatchFilters;
}

/** `#/god/Ra?mode=joust&aspect=1&build=burst&whose=community&vs=Hecate,Ymir` — defaults leave a clean URL. */
export const decodePageQuery = (p: URLSearchParams): PageQuery => {
  const m = p.get("mode");
  return {
    mode: m === "joust" || m === "arena" ? m : "conquest",
    aspect: p.get("aspect") === "1",
    build: p.get("build") || MAIN_ARCHETYPE,
    whose: p.get("whose") === "community" ? "community" : "ichor",
    vs: p.get("vs") ? p.get("vs")!.split(",").map((s) => s.trim()).filter(Boolean) : null,
    matches: decodeMatchFilters(p),
  };
};
export const encodePageQuery = (q: PageQuery) => ({
  mode: q.mode === "conquest" ? undefined : q.mode,
  aspect: q.aspect ? "1" : undefined,
  build: q.build === MAIN_ARCHETYPE ? undefined : q.build,
  whose: q.whose === "community" ? "community" : undefined,
  vs: q.vs?.length ? q.vs.join(",") : undefined,
  ...encodeMatchFilters(q.matches),
});

/** The one line under the header when the aspect is on. */
export function aspectNote(aspect: string, changesBuild: boolean, god: string): string {
  return changesBuild
    ? `Built for ${aspect}. ${god}'s six changes with it.`
    : `${aspect} plays differently, but it doesn't change ${god}'s six — same build either way.`;
}

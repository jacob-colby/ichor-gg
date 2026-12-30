import { describe, it, expect } from "vitest";
import raw from "../../../public/index.json?raw";
import { itemReason, playerShare, reasonRecord } from "./itemReason";
import type { SideBySideData } from "../SideBySide";
import type { CommunityBuildEntry, IndexData } from "../../types";

const index = JSON.parse(raw) as IndexData;
const files = import.meta.glob("../../../public/side_by_side/*.json", { query: "?raw", import: "default", eager: true }) as Record<string, string>;
const comparisons = Object.entries(files).filter(([p]) => !p.endsWith("_meta.json"))
  .map(([, body]) => JSON.parse(body) as SideBySideData & { god: string });
const communityOf = (god: string) => index.builds.find((b) => b.god === god && b.mode === "Conquest")
  ?.builds.find((b) => b.source === "community") as CommunityBuildEntry | undefined;
const pct = (r: number) => Math.round(r * 100);

// Dec 29 (#217's preview): Nox's buy order said "Nox's players don't buy
// this" for Ancient Signet and Soul Gem while the comparison details said 17%
// and 8% buy them. The lines read the note's pooled record; the comparison read
// the no-aspect players the lead build was built from.
describe("the buy order and the comparison details quote one record", () => {
  it("has comparison files to check", () => {
    expect(comparisons.length).toBeGreaterThan(80);
    expect(comparisons.some((d) => d.community_record)).toBe(true);
  });

  it("every item only one side buys reads the same share in both places, for every god", () => {
    const wrong: string[] = [];
    for (const d of comparisons) {
      const entry = reasonRecord(communityOf(d.god), d);
      if (!entry) continue;
      for (const x of d.diffs) {
        const line = itemReason(x.item, { god: d.god, mode: "conquest", community: entry }).text;
        const share = pct(playerShare(x.item, entry).rate);
        // The comparison's own figure, from the record it measured.
        if (x.community.pick_rate && share !== pct(x.community.pick_rate))
          wrong.push(`${d.god} ${x.item}: ${share}% vs ${pct(x.community.pick_rate)}%`);
        if (share >= 1 ? !line.includes(`${share}%`) : !line.includes("don't buy this"))
          wrong.push(`${d.god} ${x.item}: "${line}" vs ${share}%`);
      }
    }
    expect(wrong).toEqual([]);
  });
});

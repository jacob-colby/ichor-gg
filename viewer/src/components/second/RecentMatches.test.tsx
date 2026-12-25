import { useState } from "react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { cleanup, fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import { decodeMatchFilters, encodeMatchFilters, type MatchFilters } from "../../lib/recentMatches";
import { queryString } from "../../lib/urlState";
import { RecentMatches } from "./RecentMatches";

const META = {
  master_rank: 4400,
  windows: [{ id: "ob50", patch: "OB50", start: "2026-12-15T11:30:00.000Z" }, { id: "ob49", patch: "OB49", start: "2026-12-01T11:30:00.000Z" }],
  gods: {
    Ra: { games: { ob50: 45, ob49: 1 }, census_from: "2026-12-10T13:11:05.000Z" },
    Ymir: { games: { ob50: 1 }, census_from: null },
  },
};
const names = { aspects: ["Aspect of Thermotherapy"], roles: ["Mid", "Solo"], items: ["Rod of Tahuti", "Conduit Gem", "Blink Rune"], gods: ["Ymir"] };
// Oldest first, as the writer leaves them. Index 0: Solo, 4400, with the aspect, a loss. The rest: Mid, 3900, no aspect, wins.
const ob50 = { ...names, games: Array.from({ length: 45 }, (_, i) =>
  [1797379200 + i * 3600, i ? -1 : 0, i ? 0 : 1, i ? 3900 : 4400, i ? 1 : 0, [0, -1], 1, 2, [0]]) };
const ob49 = { ...names, games: [[1796169600, -1, 0, 3800, 1, [0], 1, 2, [0]]] };

let fetched: string[] = [];
beforeEach(() => {
  fetched = [];
  vi.stubGlobal("fetch", vi.fn((url: string) => {
    fetched.push(url);
    const body = url.includes("_meta") ? META : url.includes("/ob50/") ? ob50 : url.includes("/ob49/") ? ob49 : null;
    return Promise.resolve({ ok: !!body, json: () => Promise.resolve(body) });
  }));
});
afterEach(() => { cleanup(); vi.unstubAllGlobals(); });

function Page({ start = {}, god = "Ra", aspect = "Aspect of Thermotherapy" as string | null }: { start?: MatchFilters; god?: string; aspect?: string | null }) {
  const [f, setF] = useState<MatchFilters>(start);
  return <RecentMatches god={god} mode="conquest" aspect={aspect} filters={f} onChange={setF} />;
}
const openIt = (el: HTMLElement) => { (el as HTMLDetailsElement).open = true; fireEvent(el, new Event("toggle")); };
const open = async (p: Parameters<typeof Page>[0] = {}) => {
  render(<Page {...p} />);
  openIt(await screen.findByTestId("recent-matches"));
  await screen.findAllByTestId("match-row");
};
const pick = (label: string, value: string) => fireEvent.change(screen.getByLabelText(label), { target: { value } });
const counted = (text: RegExp) => waitFor(() => expect(screen.getByTestId("match-count")).toHaveTextContent(text));

describe("Recent matches", () => {
  it("reads no games until it is opened, and older patches only when they are", async () => {
    render(<Page />);
    const section = await screen.findByTestId("recent-matches");
    expect(section).toHaveTextContent("45 games in OB50");
    expect(fetched).toEqual(["/matches/_meta.json"]);
    openIt(section);
    await screen.findAllByTestId("match-row");
    expect(fetched.some((u) => u.includes("ob49"))).toBe(false);
    openIt(screen.getByTestId("older-patch"));
    const older = screen.getByTestId("older-patches");
    expect(await within(older).findAllByTestId("match-row")).toHaveLength(1);
    expect(older).toHaveTextContent("Before 10 Dec, only some games without an aspect were recorded.");
    expect(screen.getByTestId("current-patch")).not.toHaveTextContent("Before 10 Dec");
  });

  it("shows the newest game first with its result, role, rank, date and build", async () => {
    await open();
    const row = screen.getAllByTestId("match-row")[0];
    expect(row).toHaveTextContent("Win");
    expect(row).toHaveTextContent("Mid");
    expect(row).toHaveTextContent("3,900 Obsidian");
    expect(row).toHaveTextContent("17 Dec");
    expect(within(row).getByRole("list", { name: "Items" })).toHaveTextContent("Rod of TahutiEmpty slot");
    expect(within(row).getByRole("list", { name: "Starter and relic" })).toHaveTextContent("Conduit GemBlink Rune");
    expect(within(row).getByRole("list", { name: "Enemies" })).toHaveTextContent("Ymir");
  });

  it("adds games as the list is scrolled, up to all of them", async () => {
    await open();
    expect(screen.getAllByTestId("match-row")).toHaveLength(20);
    fireEvent.scroll(screen.getByTestId("match-list"));
    expect(screen.getAllByTestId("match-row")).toHaveLength(40);
    fireEvent.click(screen.getByRole("button", { name: "Show more" }));
    expect(screen.getAllByTestId("match-row")).toHaveLength(45);
    expect(screen.queryByRole("button", { name: "Show more" })).toBeNull();
  });

  it.each([["Role", "Solo", /^1 of 45/], ["Rank", "master", /^1 of 45/], ["Rank", "obsidian", /^44 of 45/],
    ["Aspect", "on", /^1 of 45/], ["Aspect", "none", /^44 of 45/], ["Result", "loss", /^1 of 45/], ["Result", "win", /^44 of 45/],
  ])("filters by %s: %s", async (label, value, text) => {
    await open();
    pick(label, value);
    await counted(text);
  });

  it("combines filters, and clearing an empty result brings the games back", async () => {
    await open();
    pick("Role", "Solo"); pick("Rank", "master"); pick("Result", "loss");
    await counted(/^1 of 45/);
    pick("Aspect", "none");
    expect(screen.getByText(/No OB50 games match these filters/)).toBeInTheDocument();
    fireEvent.click(screen.getByRole("button", { name: "Clear filters" }));
    await counted(/^45 games/);
  });

  it("shows only the picked patch, named as older", async () => {
    await open();
    pick("Patch", "ob49");
    expect(await screen.findByTestId("picked-patch")).toHaveTextContent("OB49 · older patch");
    expect(screen.queryByTestId("current-patch")).toBeNull();
    pick("Patch", "ob50");
    expect(await screen.findByTestId("current-patch")).toBeInTheDocument();
    expect(screen.queryByTestId("older-patches")).toBeNull();
  });

  it("opens by itself on a link that names a filter", async () => {
    render(<Page start={{ result: "loss" }} />);
    await counted(/^1 of 45/);
  });

  it("drops a filter this god can't answer", async () => {
    render(<Page god="Ymir" aspect={null} start={{ aspect: "on", patch: "ob49" }} />);
    await counted(/^45 games/);
    expect(screen.queryByLabelText("Aspect")).toBeNull();
    expect(screen.getByLabelText("Patch")).toHaveValue("");
  });

  it("round-trips its filters through the link and ignores junk", () => {
    const f: MatchFilters = { role: "Solo", rank: "master", aspect: "none", result: "win", patch: "ob49" };
    expect(decodeMatchFilters(new URLSearchParams(queryString(encodeMatchFilters(f))))).toEqual(f);
    expect(queryString(encodeMatchFilters(decodeMatchFilters(new URLSearchParams("mrole=x&mpatch=../a"))))).toBe("");
  });
});

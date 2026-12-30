"""What aspect PLAYERS buy: a per-aspect community record, from SmiteBrain's
per-match build feed. DATA, not model — nothing here reaches a score.

WHY THIS EXISTS (2026-11-08). Ichor ships an aspect build for seven gods, all
hand-typed stat overlays (`_weights.yaml` `aspects:`), and STATE.md §4.33
showed the wiki cannot do better: it carries aspect TEXT, almost never aspect
NUMBERS. This reads a different source — what the players who pick an aspect
actually buy, and which ROLE they take it into — which needs no numbers at all.
Tsukuyomi is the case that motivated it: his Aspect of Mangetsu is a magical
Mid build on a physical Jungler, and no stat overlay can say that.

THE SOURCE UNTIL 2026-11-22 — the tRPC feed the store was built on. GONE:
`builds.getBuilds` answers 404 since SmiteBrain's redesign, the run of
2026-11-23 was the first to fail on it, and THE 2026-12 SOURCE (next section)
replaced it on 2026-12-10. Kept because every stored record before 11-23
came from it. Every claim measured 2026-11-08 by hand before this was written:

  * `GET /api/trpc/builds.getBuilds?input={godSlug, role, division, aspect,
    lastEvaluatedBuildDate}` — the call behind the builds page's "More Builds"
    button (read out of the site's JS bundle). Plain tRPC, no transformer. A
    page is the 10 newest matches before the cursor, newest first; the cursor
    is the last record's `hz_match_start_timestamp` and is EXCLUSIVE (319
    distinct Tsukuyomi matches walked with no duplicate at a page edge). The
    `__data.json` page only ever shows the first 10 — `page=` and `offset=` are
    ignored — which is why this was first thought to be a 10-match feed.
  * `player_placement` is the TEAM OUTCOME and 1 is the WIN. Three ways:
      - mirror: six Tsukuyomi matches looked up in their enemies' feeds; 14 of
        14 records found carry the opposite placement and list Tsukuyomi as an
        enemy, and within a team all five agree (two matches mirrored 5 of 5);
      - the site paints `player_placement===1` green and anything else red;
      - against the aggregate's `matches_won` (OB47, Obsidian+), the feed's
        placement-1 share tracks win rate on both sides of 50%: Jing Wei
        .461 vs .446, Atlas .491 vs .456, Aladdin .618 vs .620, Mordred .644
        vs .626. Read as 1 = loss, those would run the wrong way.
  * The feed is a SUBSET of the aggregate: 81-96% of its matches (Tsukuyomi
    319 of 377 in OB47). A win share off the feed is close to the aggregate's
    and not equal to it, so the aspect-vs-no-aspect WIN RATES are taken from
    the aggregate (`splitByAspect=true`, one request for every god), and the
    feed is used for what only it has: items, starter, relic, role.
  * Retention is a ROLLING 45 days. Two readings, six hours apart: no record
    predated 2026-09-24 17:09Z at the first probe, and none predated
    2026-09-24 23:09Z at 23:24Z after the backfill (a busy feed walked to a
    short page). Each is 45.0 days before its reading, and both sit two days
    INTO OB44's window, so the floor is not a patch boundary. Anything not in
    this store is gone after 45 days, which is why the store is in git.
  * `division` is nested (`obsidian` ⊇ `master` ⊇ `deity`: master's 72
    Mangetsu matches are all among obsidian's 73). `role=` is a strict subset
    of `role=all` and multiplies nothing. `aspect=none` and `aspect=<slug>`
    both take effect; the god page's aggregate IGNORES `aspect=`.
  * tRPC OMITS a null key (`aspect` is absent on a no-aspect record) where
    `__data.json` sends `null`. Item names drift in case and spacing ("Spear
    Of The Magus", "Aegis of Acceleration "), so items are keyed on the slug
    in `detail_href`, never on the name. 27% of records hold an "Empty" slot.
    Slot numbers are inventory slots, NOT a confirmed buy order.

THE 2026-12 SOURCE (`feed_url`, `parse_page`; measured 2026-12-10 on live
responses, saved as the test fixtures):

  * TWO URLS PER WALK. A window's first page is the builds page's own
    `/gods/<slug>/builds/__data.json?division=&time=&aspect=` — query in
    that order; any other order is answered with a redirect, not data. Every
    later page is `/data/builds?god=&role=all&division=&aspect=&cursor=
    &time=`, the call behind "More Builds" (read out of the route's JS bundle:
    `fetch("/data/builds?" + {god, role, division, aspect, vs?, cursor},
    time)`). `/data/builds` without a cursor answers 400. A page is still the
    10 newest before the cursor, newest first, with `nextCursor` and
    `exhausted`; the brief's "only the newest 10" was the first page alone.
  * THE CURSOR IS SCOPED TO ONE PATCH WINDOW. `v2.<base64url JSON>`, holding
    `scope: [god, division, role, aspect, vs, window]` and the last match's
    time and GUID; a cursor without the matching `time=` answers 400. So a
    walk is per window: the newer window to its end, then the older one down
    to the store. Records name no god, so the scope is the god filter's only
    evidence on a cursor page; it is checked on every cursor handed on, and
    an unreadable cursor is refused (`cursor_scope`). Every record's `patch`
    ("Open Beta 48") must name the window asked for.
  * ONLY THE NEWEST TWO WINDOWS ARE SERVED. The layout node's
    `buildLabPatches` was `[ob49, ob48]` on 12-10; `time=ob47` redirects to
    the default window. Within those two, everything: Tsukuyomi's Mangetsu
    walked OB48 back to 11-18 02:58Z, its first match after OB48 opened, in 7
    pages. The tRPC feed's rolling 45 days are now "the current and the last
    patch", 2 to 4 weeks. So the gap since 11-22 IS recoverable — all of it,
    since OB48 began 11-17 — and anything older than the last patch is gone
    at the source once the next one opens.
  * THE POPULATION WIDENED. The split index's `division=obsidian` aggregate
    for CLOSED OB47 now counts 157,177 matches (29,581 with an aspect); the
    stored aggregate of the same window, read before the redesign, counted
    69,976 (13,559) — 2.2x. On the feed: Tsukuyomi's Mangetsu has 25 OB48
    matches before 11-22 16:39Z where the store holds 3; 10 of those 25 are
    rank >= 4400, so it is not only a lower rank floor. Nothing tells which
    of SmiteBrain's changes this is. The store is NOT re-walked for it:
    records before the last tRPC run (11-22 16:21Z) are the old population,
    records after it the new, and OB48 holds both. `rank` is on every record.
  * THE WINDOWS ARE ROUNDED. The index now answers schedule boundaries
    (OB48 11-17 11:30:00.000Z to 12-01 11:30:00.000Z), not first and last
    matches; so OB48's stored start moves from 11:32:50.007Z to 11:30:00Z on
    the first run, with no stored match between them.
  * RECORD FIELDS, mapped onto the stored shape unchanged: `matchGuid` -> `m`
    (hashed as before), `playedAt` -> `t` (WHOLE SECONDS now: the 3 OB48
    matches both feeds carry read 14:19:09.823Z then 14:19:09.000Z; the
    dedupe is on `m`, so a match fetched by both is stored once, the stored
    copy winning), `result` win/loss -> `placement` 1/2, `role`, `rank`,
    `core` + `additional` -> `items`, `starter`, `relic` (each `{name, slug,
    empty}`; items keyed on `slug`), `enemies` (now alphabetical, the tRPC
    feed's were in team order). The same 3 matches agree on items, starter,
    relic, role, rank, placement and the enemy set.
  * THE WARD SLOT IS NEW and is left out (`TRINKETS`): every sampled record
    carries Bifrost Shard, Gjallarflare or Heimdallr's Sight in its last
    `additional` slot, none of the 52,471 tRPC records did, and none is in
    `data/Items`. Vulcan's Fortification mods come back in `additional` 7-8
    ahead of it, as the tRPC feed's slots "7" and "8" did, and are kept.
  * DEPTH PER RUN: everything since the store's newest match, per aspect.
    Measured cost is in the run log (`aspect feed: walked N of M ... K
    requests`); A RUN'S BUDGET below caps it.

WHAT IS STORED, and what is not. `data/Analysis/aspect_matches/<window>/
<god-slug>.jsonl`, one match per line, oldest first, deduplicated per god on
`m`. Each line: `m` (first 16 hex of SHA-256 of the match GUID), `t`, `aspect`
(slug or null), `role`, `rank`, `placement`, `items` (one slug per inventory
slot, null for an empty one — six slots, except Vulcan's Aspect of
Fortification, which returns 7 or 8), `starter`, `relic`, `enemies` (god
slugs). NOT stored: the player's name, and the raw GUID — it is a link to a
public tracker.gg page that names all ten players, and the hash still dedupes
and still joins the same game across gods' files. `_meta.json` holds the
window registry (SmiteBrain's own start/end per patch window), each god's
aspect list, and `complete_from`: the instant from which EVERY aspect feed is
in the store whole. A window that starts before it is either absent from the
registry or carries `partial_from` equal to it — the source's retention cut
its start — and the note entry names it, so no window is silently short.
`census_from` is the same claim per god for the no-aspect feed (THE NO-ASPECT
CENSUS). `_aggregate.json` holds the split index's aspect / no-aspect rows per window.
Records are assigned to the newest window whose start is not after them, and
none later than the newest window's end is stored (next section).

A PATCH BOUNDARY (`known_extent`, `misfiled`; 2026-11-09). The feed is the
newest matches whatever patch they were played on; the window a record is
FILED in comes from the range selector's windows (`window_of`), and the store
is append-only. So a match played after a new patch opens, fetched on a run
whose selector does not list that patch yet, would be filed in the old window,
and from the day the selector lists the new one `window_of` names it —
`test_aspect_store`'s committed-store test red on every run after, with
nothing to move the record, and "Pipeline suite" blocking every daily data PR
(#139 reported it; `test_aspect_matches` replays it: 14 matches stranded in
ob47 by day N+1 on the old rule). The selector does lag a patch, measured on
the community record, which read the newest LISTED window before 11-05, fresh
on each scheduled run (`data/_cache` is not kept between runs): the 11-03 run
(started 16:59Z, 61754eb0) still read ob46, at least 5.5 hours after ob47's
first match (11:30:13Z), and the 09-22 run (started 14:01Z, 900bf284) still
read the 09-08 window, at least 2h27m after ob44's first (11:33:41Z).

  * HOLD BACK, don't refuse. A run files nothing later than the newest
    window's `end` — SmiteBrain's newest match in it: on 11-09 ob47's end,
    18:17:55.767Z, was exactly the newest stored record — and holds the rest
    for the next run. Nothing is lost: a held match is newer than every stored
    one, and each walk runs down to the newest stored match, so the next run
    fetches it again (inside retention; the walk's 800-page cap is ~76 days of
    the busiest feed). The no-aspect CENSUS is walked the same way, down to
    its newest stored match, so its held matches come back too (THE NO-ASPECT
    CENSUS; with the census off, the sample's are not fetched again). A newest window with no
    `end` vouches for nothing after its start. Refusing the run instead would
    lose the whole day to one match the index had not counted yet, and every
    day of a lag; the store would gain nothing by it.
  * WHY `end` IS A SAFE EXTENT. All 38,433 stored records (11-09) sit inside
    `[start, end]` of their own window; the three boundaries on record leave
    gaps (ob44 -> ob45 1h31m, ob45 -> ob46 51m, ob46 -> ob47 2m11s), never an
    overlap; and during the 11-03 lag ob46's end read 11-02, BEHIND the
    boundary, not past it. One lag observed at day precision is not proof
    that SmiteBrain never extends an old window into the new patch, so:
  * THE DAY IT IS NOT came on 2026-11-17, and the guard written for it is
    the next section.

A BOUNDARY REDRAWN AFTER STORAGE (`plan_refile`, `apply_refile`; 2026-11-21).
The 11-17 run stored ob47 with SmiteBrain's end of that day, 18:01:01.607Z;
its selector did not list OB48 yet. From 11-19 SmiteBrain answers ob47 ->
11-17 11:29:23.093Z and ob48 from 11:32:50.007Z (a 3m27s gap, the shape of
every earlier boundary). So during that lag the old window's end ran PAST the
patch, and 275 stored records sat between the two answers: 11-17
11:40:30.500Z .. 17:57:57.330Z, 72 gods, 94 games, 63 aspect and 212 from
the no-aspect sample, none inside the 3-minute gap, no ob48 file yet. The
old guard refused the run on that, every day (runs 44585350365 on 11-19 and
44786199852 on 11-20, the same 275 both days), and a store that refuses
every run fetches nothing while the 45-day feed ages out under it.

  * REFILE, WITH A GUARD (Jacob, 2026-11-21: "Refile, with guard"). When the
    windows a run reads would file stored records elsewhere, the run moves
    them to the window the source now names — the patch they were played on
    — provided the move loses and duplicates nothing: every such record
    lands in a known window, no god's match hash sits in two windows before
    or after, and each god's record count and hash set are unchanged. Each
    move appends an audit entry to `_meta.json` `refiled`: date, from, to,
    matches (aspect / no-aspect), and both the stored and the source's
    boundary. Anything else is refused exactly as before.
  * WHEN. Planned (and refused) before any feed is walked; written only
    with the rest of the run, so a broken feed leaves the refile undone and
    the store as committed. A refiled match is never fetched again into a
    second window: each walk starts above the newest stored match, and
    `merge` dedupes within the window it lands in.
  * MEASURED on a scratch copy of the 11-20 store: 48,032 records before
    and after, 0 misfiled after. Readers: no build reads this store; of 91
    aspect entries most change only because ob48 joins the registry (rule
    `newest` -> `last closed`, which any fix does), and the refile itself
    takes 1-7 matches off some ob47 counts (Sol 178 -> 171).
  * WHY NOT KEEP THE STORED BOUNDARY. It would leave 63 OB48 matches on the
    OB47 label for good, need an exception list in the committed-store test,
    and file any of them that was fetched again as a second copy in ob48:
    `merge` dedupes within one window, not across them.

THE BACKFILL (2026-11-08) walked all 86 aspect feeds to the end of retention,
in two passes: OB46 and OB47 first (1,636 requests), then OB45 and the
retained part of OB44 (2,130 more; 3,766 in all, no retries). Every feed
ended on a short page. The retention floor was measured AFTER the last feed
was walked, and the floor only moves forward, so every feed walked earlier
saw at least that far back. `complete_from` is that floor, 2026-09-24
23:09:08Z; the 69 older records that the earliest feeds still reached were
dropped, so every feed is cut at the same instant. OB44 therefore carries
`partial_from`: its first 2.5 days are gone at the source and cannot be
fetched again. 36,947 matches: OB44 9,336 (71% of the aggregate's aspect
matches, the 2.5 missing days), OB45 11,912 (85%), OB46 10,711 (85%), OB47
4,178 plus the 810-match no-aspect sample (85%).

WHAT ONE RUN FETCHES (`refresh`). Until 11-22, about 217 requests at 2.5 s
(~9 min) for 2026-11-08's volumes; since the 2026-12 source the population is
~2.2x and each window starts its own walk, so more (the run log counts them).
On top of the ~100 the community refresh already sends:
  * the newest two windows' split index (start/end + aspect aggregates);
  * one `aspect=none` page per god, in the newest window: its
    `availableAspects`, the windows the feed serves (`buildLabPatches`), and
    the first page of the no-aspect census (until 2026-12-10 the 10 newest
    no-aspect matches as a SAMPLE, which `NONE_CENSUS = False` restores);
  * every aspect feed walked back to the newest match already stored, or, for
    a feed with nothing stored, to the start of the newest window, through
    each window the feed still serves. A missed day costs nothing while its
    window is served: the next run walks further back. So does a held-back
    match (A PATCH BOUNDARY above);
  * then, on what is left of the budget, every god's no-aspect feed walked
    back to its newest census match (THE NO-ASPECT CENSUS).

A RUN'S BUDGET (`MAX_REQUESTS_PER_RUN`, 2026-12-10). The 11-22 -> 12-10 gap
is ~18 days of a population 2.2x the old one: the split index counts 29,675
OB48 aspect matches, so ~19k after 11-22 and ~19k more in OB49's first nine
days (pro rata, REASONED, not measured), ~4,000 pages — nearly three hours at
2.5 s, past the job's 120-minute timeout. So a run stops STARTING aspect
walks after `MAX_REQUESTS_PER_RUN` requests, and logs a `::warning::` naming
how many it deferred. A feed is walked whole or not at all, so a deferred one
is exactly a missed day: its floor does not move and the next run walks it.
Feeds go furthest-behind first, so a deferred feed is first in line next run
and none is starved. The catch-up takes a few nights; a deferral is not a
refusal and does not turn the run red. The one way it loses data is a feed
still deferred when its window ages out of `buildLabPatches` (a new patch
opens): keep the budget well above a day's volume.

THE NO-ASPECT CENSUS (`NONE_CENSUS`, `meta["census_from"]`; 2026-12-10,
lever 1 of docs/accuracy-levers-2026-11-11.md, ported from #158). Until
2026-12-10 the no-aspect feed was stored as a SAMPLE, the ten newest matches
per god per run, so the store was mostly aspect players and a god with no
aspect (14 of 95) had no file at all. The builds this repo ships are
base-kit builds, and the one question the store can answer that nothing else
here can — does a match holding more of a build win more (`build_outcomes`) —
needs base-kit matches whole. So every god's no-aspect feed is walked like an
aspect feed.
  * `census_from[slug]` is the instant from which ALL of that god's
    no-aspect matches are stored. The stored samples below it have gaps, so
    the walk floors on the newest stored no-aspect match AT OR AFTER it, and
    a god without one STARTS: it walks from the top of the feed down to the
    first match the run may file (`known_extent`), reusing the first page
    every run fetches anyway, and claims from the oldest match it keeps.
    #158's OB47 backfill, from the tRPC feed, never reached main, and the
    source no longer serves OB47, so the census starts now rather than
    backfilling: a backfill of OB49 alone would be ~7,000 requests
    (REASONED: ~108k no-aspect matches a window at the widened population).
  * WHY A START WALKS TO THE HOLD-BACK LINE, measured on the first live run
    (2026-12-10, budget 400): OB49's `end` read 01:22:44Z, hours behind the
    feed, and 831 of the 950 first-page matches were later than it; a start
    on page one alone claimed nothing for 67 of 95 gods, and would have
    claimed nothing on every run for any god busier than the index's lag.
    A second run with the fix, on the 14 gods with no aspect (budget 150):
    40 requests, 12 censuses started (24 requests past the first pages), 2
    walked to their floor, 370 matches fetched, 299 of them still held (the
    index's `end` had not moved), 67 stored.
  * THE ORDER: AFTER EVERY ASPECT FEED. Aspect feeds feed a shipped entry
    (`community_aspects`, the god page) and were 18 days behind on
    2026-12-10; the census feeds a diagnostic. Starts first (most are one
    free page), then the furthest-behind. A census is walked whole or not at
    all, and a deferred one stores nothing, not even its first page: that
    would leave a gap below the newest census match. It is a `::notice::`,
    not the aspect feeds' `::warning::`, because it is expected while the
    aspect feeds catch up.
  * A RESTART: a census whose newest match lies before the oldest window the
    source still serves cannot close its gap, so it starts over and
    `census_from` moves up; the matches below stay stored and unclaimed.
  * WHAT IT COSTS, REASONED, not yet measured over a day: at the 2026-12
    population, ~7,700 feed no-aspect matches a day (2.2x #158's measured
    3,300), so ~770 requests and ~32 minutes a day at `MIN_INTERVAL`, plus
    re-fetching what the index's lag holds back. With the aspect feeds'
    ~300-400 and the ~97 first pages and indexes, a steady day is near the
    1,400 budget. If it does not fit, the census defers and restarts; it
    never pushes an aspect feed out. `NONE_CENSUS = False` restores the
    sample.
  * Nothing in the notes reads it: `community_aspects` reads aspect records
    and the aggregate, never a no-aspect record.

RETENTION (`RETAINED_WINDOWS`, `retention_drops`, `apply_retention`). FOUR
windows since 2026-12-23 (Jacob: "Let's do current plus three"), so the god
page's recent matches (`recent_matches`) reach three patches back; three before
that (Jacob, issue 180, 2026-11-27: "a rolling window, keeping the current
patch window plus the two before it, and dropping the oldest window when a new
patch lands"). A run that registers a fifth window drops the oldest: its files, its
registry entry and its aggregate rows, and moves `complete_from` and every
`census_from` up to the oldest window kept, so nothing claims an instant the
store no longer holds. It happens at write time, after every page validated,
so a refused run drops nothing; and never to a window the run walks. git
history keeps what is dropped; the source does not (THE 2026-12 SOURCE).
  * THE FIRST DROP, on a local run 2026-12-10 (the first to register OB49):
    OB44 9,336, OB45 11,912, OB46 10,713 matches. Shown `community_aspects`
    entries went 80 -> 75 of ~90: lost Amaterasu, Chronos, Cupid, Da Ji and
    Horus, which pooled back past OB47 (the reach-back measured 2026-11-09
    under THE BUILD-NOTE ENTRY); gained Hercules on OB49's matches; Tsukuyomi
    stays shown on 52 matches. That run deferred 62 of 90 aspect feeds, so
    some of the five may return as OB48 and OB49 fill.
  * WHY IT ALSO BOUNDS THE CENSUS: the census is ~5x the aspect records a
    day, so without it the store's git cost grows without end.

ALL OR NOTHING (`FeedCollapse`). Every page is validated before anything is
written — the feed's shape, every record's hard fields, that the god, aspect
and window filters took effect (the first page's view and scope, every
cursor's scope, every record's aspect and patch), that the cursor moved. One failure refuses the
whole run and the store is left exactly as it was, the contract
`refresh.ParseCollapse` gives the community records. The store is append-only
(a refresh never deletes a match), so a refused run loses a day at most, and
the next run's walk recovers it.

A NETWORK FAILURE IS NOT A REFUSAL (`FeedUnreachable`, exit 3). A run is
hundreds of requests, and SmiteBrain occasionally drops one: read timeouts on
2026-11-18, and on 2026-11-23 (run 45267854788) request 184 closed without a response
(`ConnectionError` wrapping `RemoteDisconnected`). One unretried request failed
the whole run each time, with nothing wrong with the feed's shape. So
`PoliteFetcher` retries a connection error, a timeout or an HTTP 5xx after
`RETRY_DELAYS` (10s, 30s, 90s, each at least `MIN_INTERVAL`), one log line per
retry. A 4xx is the request's fault and is never retried, and nothing
retries a page that ARRIVED and failed validation: that is `FeedCollapse`,
unchanged. If the retries run out the CLI exits 3, not 1, and the workflow
reports a network failure that recovers on the next run, so two blips in a
row are not read as a source that changed shape. The store is untouched
either way (nothing is written before the last page is fetched).

THE BUILD-NOTE ENTRY (`community_aspects:` in each Conquest note), per aspect:
  * WINDOW RULE (`choose_windows`, reach-back agreed 2026-11-09): the newest
    patch window, unless it holds fewer than `MIN_MATCHES` of this aspect's
    matches; then the last CLOSED one; then the newest windows POOLED — the
    newest and the last closed together, then one more closed window at a
    time — until the pool holds `MIN_MATCHES`; if every stored window together
    is still short the entry says so and claims nothing. The entry names the
    windows it reads (`windows`, oldest first, and `patches`, "OB45–OB47"),
    and which branch chose them. The first two branches are #129's rule
    unchanged, so the 65 entries it showed read the same windows, matches and
    shares now (checked entry by entry on 2026-11-09); only the 21 it left
    below the minimum can move.
  * WHY POOL, AND WHY THIS WAY — measured 2026-11-09 on the store as #129 left
    it (36,947 matches, 86 aspects, 21 below the minimum):

        rule                                   shown  of the 21
        #129 (newest, else last closed)          65        0
        walk back, pooled, flag changed items    78       13   <- shipped
        walk back, STOP at a changed item        69-70    4-5
        the newest single window holding 30      74        9
        every stored window pooled               78       13, but rewrites all 65

    The 13: Amaterasu 36, Atlas 64, Cupid 45, Mordred 74, Nu Wa 75 and
    Tsukuyomi 57 (OB45–OB47); Apollo 43, Cerberus 34, Chronos 35, Ix Chel 34
    and Jormungandr 34 (OB46–OB47); Da Ji 38 and Horus 36 (OB44–OB47). Still
    below: Geb (28 with everything pooled), Rama 23, Hercules 17 and The
    Morrigan's five copied aspects. Pooling from the newest rather than
    reading the deepest single window keeps the entry as recent as the floor
    allows: Jormungandr reads 34 matches from OB46–OB47, not OB45's 104.
  * ITEM CHANGES ARE FLAGGED, NEVER A STOP (`item_changes`, `_change_flag`).
    A pooled match may have bought an item since changed, so every listed
    item, starter and relic whose cost, tier or stats moved at a patch AFTER
    the oldest window read carries `changed`: the patch, and how many of the
    pooled matches that bought it are older. It applies to every shown entry,
    not only pooled ones: #129's last-closed reads already showed Cabrakan's
    and Osiris' OB46 builds holding Ancient Signet, which OB47 changed (9 of 9
    and 11 of 11 buys older), unflagged. A STOP rule was measured and
    refused: visibility then hinges on the quality of the change data (see
    the next point; Tsukuyomi is shown or hidden on one unplaceable +5
    Intelligence), and one peripheral item hides real evidence (Chronos' 35
    matches over the 7 that bought War Flag).
  * THE CHANGE SOURCE IS THE SNAPSHOT STORE, and it has two measured blind
    spots. (1) Item data was scraped under OB40 (2026-08-01, 08-29), OB46
    (11-02) and OB47 (11-03) and never in between, so OB46 -> OB47 is exact
    (Ancient Signet, Selflessness, War Flag) and everything else is ONE
    OB40 -> OB46 diff of 35 items with no patch attached. Such an item is
    flagged with the whole span ("OB41–OB46", `exact: false`, "up to N
    older"). (2) A snapshot holds cost, tier and stats, not passives, so a
    passive change is never flagged. The wiki's OB41–OB47 patch-notes pages
    were read once to size both (2026-11-09, 7 requests, not committed and
    not read by this code): they name OB45 Heartwood Charm, Lotus Sickle,
    Dominance, Gluttonous Grimoire; OB46 Devourer's Gauntlet, Sanguine Lash,
    Eye of the Storm, Eros' Bow, Midgardian Mail, Alchemist Coat, Riptalon,
    Xibalban Effigy; OB47 Ancient Signet, Lifebinder, Soul Locket,
    Selflessness, War Flag. They date Obsidian Shard and Polynomicon to OB44,
    which no pool crosses, so the span over-flags those two; and they name
    five of the 35 stat diffs NOWHERE — Rod of Tahuti (Intelligence 80 -> 85),
    Berserker's Shield, Death Metal, Musashi's Dual Swords, Rage — so neither
    source can date every change. The passive-only changes the snapshots miss
    are the price of reading a source the daily job keeps — the largest is
    Devourer's Gauntlet, changed in OB46 and among the six most-bought items
    of 5 shown builds that read OB45 or older. A hand transcription of the
    notes would be exact today and stale from OB48. From OB47 on, each
    patch's snapshot is exact for stats. The daily job re-derives the entries
    after the snapshot step, so a patch day's flags are that day's.
  * NOT GUARDED: a GOD's or an aspect's own balance changes. Nothing in the
    repo records them per patch. By the same wiki pages, 5 of the 78 entries
    read a window older than a patch that changed the god: Hou Yi and Nut
    (last closed OB46, changed in OB47, both #129 reads), and Cupid, Horus
    and Jormungandr (pooled).
  * THE RULE DEPENDS ON WHAT THE STORE RETAINS. The walk has no depth limit
    of its own: it reaches as far back as the store holds, so the retention
    policy is also its reach-back limit. Measured 2026-11-09: dropping OB44
    hides Da Ji and Horus; dropping OB45 too hides 8 of the 13, Tsukuyomi
    among them. Since 2026-12-23 the store keeps four windows (RETENTION; three from 12-10),
    so a pool reaches back two patches at most.
  * `MIN_MATCHES` IS `tierlist.MIN_MATCHES` (30), imported, not restated — the
    repo's existing floor below which "the interval is so wide the god is
    better described as unmeasured". The entry's claims are binomial shares
    with the same interval, so the same floor applies. It was NOT chosen
    against Tsukuyomi, and it is not lowered for him: pooling is what reaches
    him, and nothing measured here says 30 is wrong.
  * ROLE SHIFT: said when the god's base role (his god note's `role`) is not
    what most of the aspect's players play — the 95% Wilson UPPER bound of the
    base role's share is under 0.5 — and the most-played role is another. A
    bound, not a point share, because a thin aspect's role split is noisy.
  * Matches, not players: a thin aspect can be a few one-tricks. Measured
    once, from the raw feed before names were dropped: Mangetsu's 73
    Obsidian+ matches (09-24 to 11-08) are 28 players, ONE of whom played 22
    (30%), and the top three 49%; his 41 Mid matches are 16 players, one of
    them 15. The store cannot count players without keeping an identifier,
    which it does not, so the entry's `matches` is all it can claim, and a
    reader of a thin aspect's item shares should assume a few people.

TSUKUYOMI, the acceptance case (Obsidian+). 2026-11-08: Mangetsu held 6
matches in OB47 and 21 in OB46, so #129's rule, which falls back one window
only, left him `below minimum` (OB44 17, OB45 30, OB46 21, OB47 6). At about
1.6 matches a day he cannot count on 30 inside one 14-day patch. 2026-11-09,
under the reach-back rule: the two-window read is 27, so the walk adds OB45
and stops at 57 matches, "OB45–OB47". 56% Mid, 26% Jungle, 11% Carry — a role
shift off Jungle (the Wilson upper bound of the Jungle share is 0.39). He
buys Rod of Tahuti 86%, Book of Thoth 79%, Chronos' Pendant 72%, Obsidian
Shard 63%, Polynomicon 33%, Spear of Desolation 23%; starter Bluestone Brooch
42%; relic Purification Beads 60%. Four listed items carry the OB41–OB46 span
(Rod of Tahuti, Obsidian Shard, Polynomicon, Spear of the Magus — blind spot
(1) above); nothing OB47 changed is in his build. Pinned on a frozen copy of
his store in `tests/fixtures/aspect_store_tsukuyomi`. This is the community's
build, not Ichor's: his model build still cannot change role (STATE.md §5).

    python -m smite.aspect_matches refresh    # the daily job's step
    python -m smite.aspect_matches derive     # rewrite the notes from the store
    python -m smite.aspect_matches depth      # gods x windows, aspect matches
"""
import argparse
import base64
import binascii
import hashlib
import json
import math
import re
import sys
import time
import urllib.parse
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from smite import notes, smitebrain_parser, tierlist

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = REPO_ROOT / "data"
BUILDS_ROOT = DATA_ROOT / "builds"
GODS_ROOT = DATA_ROOT / "Gods"
ITEMS_ROOT = DATA_ROOT / "Items"
STORE_ROOT = DATA_ROOT / "Analysis" / "aspect_matches"
META_FILE = "_meta.json"
AGGREGATE_FILE = "_aggregate.json"

#: The feed since SmiteBrain's 2026-12 redesign (THE 2026-12 SOURCE): the
#: builds page's `__data.json` serves a window's first page, `/data/builds`
#: every page after it by cursor. The tRPC route the store was built on
#: (`api/trpc/builds.getBuilds`) answers 404 since 2026-11-23.
BUILDS_PAGE_URL = "https://smitebrain.com/gods/{slug}/builds/__data.json"
BUILDS_MORE_URL = "https://smitebrain.com/data/builds"
INDEX_URL = "https://smitebrain.com/gods/__data.json"
GOD_PAGE_URL = "https://smitebrain.com/gods/{slug}/"
#: Obsidian+, the same band as `refresh.GOD_INDEX_DIVISION`, so the aspect
#: record and the god's community record describe the same players. The
#: narrower bands are recoverable from `rank` (Master+ is rank >= 4400).
DIVISION = "obsidian"
PAGE_SIZE = 10
#: No-aspect pages per god per run when the census is off — the contrast
#: sample #129 stored, deliberately capped.
NONE_PAGES = 1
#: Walk every god's no-aspect feed whole, like an aspect feed, AFTER every
#: aspect feed (THE NO-ASPECT CENSUS). `meta["census_from"][slug]` is the
#: instant from which that god's no-aspect matches are all in the store.
NONE_CENSUS = True
#: Windows the store keeps: the current patch and the three before it; the
#: oldest is dropped when a new patch lands (RETENTION; Jacob, 2026-12-23).
RETAINED_WINDOWS = 4
#: The newest two windows get their split index refreshed each run: the
#: current one is still growing, and the one before is what the fallback reads.
WINDOWS_REFRESHED = 2
#: A walk this long means the cursor stopped moving or the stop never came. The
#: largest aspect on record (Izanami's Sickle, ~105 matches/day) is ~470 pages
#: across the whole 45-day retention.
MAX_PAGES_PER_FEED = 800
#: Requests one run may spend on aspect walks before it defers the rest to the
#: next run (A RUN'S BUDGET). ~58 min at `MIN_INTERVAL`, inside the job's
#: 120-minute timeout with the community and stats steps beside it.
MAX_REQUESTS_PER_RUN = 1400
MIN_INTERVAL = 2.5
#: Waits before each retry of a request the NETWORK failed (connection error,
#: timeout, HTTP 5xx). Three retries, ~2 min in all; see A NETWORK FAILURE.
RETRY_DELAYS = (10, 30, 90)

MIN_MATCHES = tierlist.MIN_MATCHES
WILSON_Z = tierlist.WILSON_Z
ITEMS_SHOWN = 8
#: Every starter seen, not a top 3: a starter is a PATH (base, then its one
#: upgrade), each match holds one end, and a path's share is the two ends
#: summed — a path whose ends sit 3rd and 4th is invisible in a top 3. The
#: viewer's main starter tile learned this first (`lib/starters.ts`).
STARTERS_SHOWN = None
RELICS_SHOWN = 3
MATCH_KEY_LEN = 16

ROLES = ("Solo", "Jungle", "Mid", "Carry", "Support", "Unknown")
RECORD_KEYS = ("m", "t", "aspect", "role", "rank", "placement", "items",
               "starter", "relic", "enemies")
_GUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$", re.I)
_TS_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?Z$")
_SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
_PATCH_RE = re.compile(r"^Open Beta (\d+)$")
MIN_SLOTS = 6
#: The ward slot the 2026-12 feed reports after the inventory: one of these on
#: every record sampled (Tsukuyomi 64 of 64 in OB48, Vulcan 20 of 20 in OB49).
#: The tRPC feed never reported it (0 of 52,471 stored records hold one, and
#: the 3 OB48 matches both feeds carry hold the same six items with it left
#: out), none of the three is in `data/Items`, and it is not an inventory buy.
#: Left out, so a record means what it meant before the redesign.
TRINKETS = frozenset({"bifrost-shard", "gjallarflare", "heimdallrs-sight"})
RESULTS = {"win": 1, "loss": 2}


class FeedCollapse(Exception):
    """The feed came back in a shape this module does not trust. Nothing is
    written; the store keeps yesterday's data."""


class FeedUnreachable(Exception):
    """A request still failed at the network after every retry. NOT a
    FeedCollapse: nothing came back to distrust, the store is untouched, and
    the next run's walk recovers the day. The CLI exits 3."""


class RefileRefused(FeedCollapse):
    """A redrawn boundary moves stored records and the move would lose or
    duplicate one (A BOUNDARY REDRAWN AFTER STORAGE). Unlike every other
    refusal this one does not clear itself: the next run reads the same
    windows over the same store and refuses again, so the CLI exits 2 and the
    workflow says so."""


# -- source --------------------------------------------------------------------

def god_slug(name: str) -> str:
    """SmiteBrain's god slug — the same rule as `refresh.community_url`, which
    reaches all 95 gods every day (a test holds the two together)."""
    return name.lower().replace(" ", "-").replace("'", "")


def feed_url(slug: str, aspect: str, window: str, cursor=None, division=DIVISION) -> str:
    """One page of one god's feed for `aspect` (a slug, or "none") in
    `window`. The first page is the builds page's `__data.json`, its query in
    the site's canonical order (division, time, aspect: any other order is
    answered with a redirect, not data); every later page is `/data/builds`
    with the cursor the page before it returned, in the order the site's own
    "More Builds" call sends it."""
    if cursor is None:
        query = {"division": division, "time": window, "aspect": aspect}
        return BUILDS_PAGE_URL.format(slug=slug) + "?" + urllib.parse.urlencode(query)
    query = {"god": slug, "role": "all", "division": division, "aspect": aspect,
             "cursor": cursor, "time": window}
    return f"{BUILDS_MORE_URL}?" + urllib.parse.urlencode(query)


def cursor_scope(cursor: str) -> list:
    """The scope a 2026-12 cursor was issued for: `[god, division, role,
    aspect, vs, window]`, read out of its `v2.<base64url JSON>` body. Raises
    FeedCollapse on any other shape: the scope is the only evidence a
    cursor page carries that the god filter held (its records name no god)."""
    try:
        version, body = cursor.split(".", 1)
        body += "=" * (-len(body) % 4)
        scope = json.loads(base64.urlsafe_b64decode(body))["scope"]
    except (ValueError, KeyError, TypeError, AttributeError, binascii.Error) as exc:
        raise FeedCollapse(f"cursor {str(cursor)[:40]!r} is not a v2 scope cursor ({exc!r})")
    if version != "v2" or not isinstance(scope, list) or len(scope) != 6:
        raise FeedCollapse(f"cursor {str(cursor)[:40]!r} is not a v2 scope cursor")
    return scope


def index_url(window=None) -> str:
    url = f"{INDEX_URL}?division={DIVISION}&splitByAspect=true"
    return f"{url}&time={window}" if window else url


class PoliteFetcher:
    """Uncached GET at `MIN_INTERVAL`. Uncached on purpose: every cursor page
    is a new URL, so a disk cache would only accumulate files, and a cached
    FIRST page would hide a day's matches until the TTL ran out.

    Retries what the NETWORK failed — a connection error, a timeout, an HTTP
    5xx — after each of `retry_delays`, and raises `FeedUnreachable` when they
    run out. A 4xx raises at once, as before (A NETWORK FAILURE IS NOT A
    REFUSAL). `session`, `sleep` and `clock` are injectable for tests."""

    def __init__(self, min_interval: float = MIN_INTERVAL, retry_delays=RETRY_DELAYS,
                 session=None, sleep=time.sleep, clock=time.time, log=print):
        if session is None:
            import requests
            from smite.cache import USER_AGENT
            session = requests.Session()
            session.headers["User-Agent"] = USER_AGENT
        self._session = session
        self.min_interval = min_interval
        self.retry_delays = tuple(retry_delays)
        self._sleep, self._clock, self._log = sleep, clock, log
        self._last = 0.0
        self.requests = 0
        self.retries = 0

    def _get(self, url: str) -> str:
        wait = self.min_interval - (self._clock() - self._last)
        if wait > 0:
            self._sleep(wait)
        try:
            response = self._session.get(url, timeout=30)
            response.raise_for_status()
            return response.text
        finally:
            self._last = self._clock()
            self.requests += 1

    def __call__(self, url: str) -> str:
        import requests
        for attempt in range(len(self.retry_delays) + 1):
            try:
                return self._get(url)
            except (requests.ConnectionError, requests.Timeout, requests.HTTPError) as exc:
                status = getattr(getattr(exc, "response", None), "status_code", None)
                if isinstance(exc, requests.HTTPError) and not (status and status >= 500):
                    raise
                reason = f"HTTP {status}" if isinstance(exc, requests.HTTPError)                     else type(exc).__name__
                if attempt == len(self.retry_delays):
                    raise FeedUnreachable(
                        f"{reason} on request {self.requests} after "
                        f"{len(self.retry_delays)} retries: {url}") from exc
                delay = max(self.retry_delays[attempt], self.min_interval)
                self.retries += 1
                self._log(f"  aspect feed: {reason} on request {self.requests}, retry "
                          f"{attempt + 1}/{len(self.retry_delays)} in {delay:g}s")
                self._sleep(delay)


def match_key(guid: str) -> str:
    return hashlib.sha256(guid.strip().lower().encode("utf-8")).hexdigest()[:MATCH_KEY_LEN]


def _norm_ts(ts) -> str:
    """One spelling per instant, so string order is time order."""
    m = _TS_RE.match(ts) if isinstance(ts, str) else None
    if not m:
        raise FeedCollapse(f"timestamp {ts!r} is not ISO-8601 UTC")
    try:
        whole = datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S")
    except ValueError:
        raise FeedCollapse(f"timestamp {ts!r} is not a real instant")
    millis = int(((m.group(1) or ".0")[1:] + "000")[:3])
    return whole.strftime("%Y-%m-%dT%H:%M:%S.") + f"{millis:03d}Z"


def _item_slug(entry, where: str):
    """The item's slug, or None for an empty slot / no item.

    The 2026-12 feed sends `{name, slug, empty, ...}`. An entry with no slug
    but a name is slugged from the name by the rule every slug follows (the
    tRPC feed left Brawler's Ruin unlinked on 108 of the first 1,893
    backfilled records), rather than refused: it is a real purchase. A slug
    that is present and not slug-shaped IS refused."""
    if entry is None:
        return None
    if not isinstance(entry, dict) or not isinstance(entry.get("name"), str):
        raise FeedCollapse(f"{where}: item is {entry!r}")
    name = entry["name"].strip()
    if entry.get("empty") is True or name == "Empty":
        return None
    slug = entry.get("slug")
    if not slug:
        if not name:
            raise FeedCollapse(f"{where}: item with neither a name nor a slug")
        return god_slug(_fold(name))
    if not isinstance(slug, str) or not _SLUG_RE.match(slug):
        raise FeedCollapse(f"{where}: {name!r} has slug {slug!r}, not an item slug")
    return slug


def _fold(text) -> str:
    return notes._fold_item_name(text)


def _inventory(raw: dict, where: str):
    """One slug (or None) per inventory slot: `core`'s slots 1..k, k >= 6,
    then `additional`'s numbered slots after them, in slot order, with the
    ward slot (`TRINKETS`) left out. Vulcan's Aspect of Fortification is the
    one inventory wider than six: its mods come back in `additional` slots 7
    and 8 (2026-12-10), where the tRPC feed had slots "7" and "8"."""
    core, extra = raw.get("core"), raw.get("additional")
    if not isinstance(core, list) or len(core) < MIN_SLOTS:
        raise FeedCollapse(f"{where}: core is not {MIN_SLOTS}+ slots "
                           f"({len(core) if isinstance(core, list) else core!r})")
    if extra is None:
        extra = []
    if not isinstance(extra, list) or not all(
            isinstance(a, dict) and isinstance(a.get("slot"), int) for a in extra):
        raise FeedCollapse(f"{where}: additional is {extra!r}")
    slots = [a["slot"] for a in extra]
    if slots != sorted(set(slots)) or (slots and slots[0] <= len(core)):
        raise FeedCollapse(f"{where}: additional slots {slots} do not follow core's {len(core)}")
    items = [_item_slug(e, f"{where} slot {i + 1}") for i, e in enumerate(core)]
    for a in extra:
        slug = _item_slug(a.get("item"), f"{where} slot {a['slot']}")
        if slug is not None and slug not in TRINKETS:
            items.append(slug)
    return items


def parse_record(raw: dict, god_name: str, aspect=None, window=None) -> dict:
    """One feed record -> one stored record. `aspect` is the `{name, value}`
    the feed was filtered on, or None for the no-aspect feed; `window` the
    patch window it was asked for, which every record's `patch` must name.
    Raises FeedCollapse on anything a stored record could not be trusted
    with. The god filter is checked per PAGE (`parse_page`): a 2026-12
    record does not name its own god."""
    if not isinstance(raw, dict):
        raise FeedCollapse(f"record is {type(raw).__name__}, not an object")
    guid = raw.get("matchGuid")
    if not isinstance(guid, str) or not _GUID_RE.match(guid):
        raise FeedCollapse(f"record has no match GUID ({guid!r})")
    where = f"{god_name} {guid[:8]}"
    got = raw.get("aspect")
    if got is not None and not isinstance(got, dict):
        raise FeedCollapse(f"{where}: aspect is {got!r}")
    got_name = (got or {}).get("name")
    if aspect is None and got_name:
        raise FeedCollapse(f"{where}: no-aspect feed returned {got_name!r} — aspect=none was ignored")
    if aspect is not None and _fold(got_name) != _fold(aspect["name"]):
        raise FeedCollapse(f"{where}: {aspect['value']} feed returned {got_name!r} — the aspect "
                           "filter was ignored")
    patch = _PATCH_RE.match(raw.get("patch") or "")
    if window is not None and (not patch or f"ob{patch.group(1)}" != window):
        raise FeedCollapse(f"{where}: {window} feed returned a {raw.get('patch')!r} match — the "
                           "time filter was ignored")
    result = raw.get("result")
    if result is not None and result not in RESULTS:
        raise FeedCollapse(f"{where}: result {result!r}")
    role = raw.get("role")
    if role not in ROLES:
        raise FeedCollapse(f"{where}: role {role!r}")
    rank = raw.get("rank")
    if rank is not None and (isinstance(rank, bool) or not isinstance(rank, (int, float))):
        raise FeedCollapse(f"{where}: rank {rank!r}")
    enemies = []
    for e in raw.get("enemies") or []:
        if e and isinstance(e, dict) and e.get("slug"):
            enemies.append(e["slug"])
    return {
        "m": match_key(guid),
        "t": _norm_ts(raw.get("playedAt")),
        "aspect": aspect["value"] if aspect else None,
        "role": role,
        "rank": int(rank) if rank is not None else None,
        "placement": RESULTS.get(result),
        "items": _inventory(raw, where),
        "starter": _item_slug(raw.get("starter"), f"{where} starter"),
        "relic": _item_slug(raw.get("relic"), f"{where} relic"),
        "enemies": enemies,
    }


def _page_view(payload: dict, god_name: str):
    """`(view, feed windows)` off a builds-page `__data.json`: the page node's
    view model (the node whose root carries `page`) and the layout node's
    `buildLabPatches` — the windows the builds feed serves at all.

    THE GOD MOVED TO ITS OWN NODE (2026-12-18). Until then the page node's
    root carried `god` beside `page` and `scope`. From the Dec 18 refresh
    SmiteBrain serves `god`, `abilities` and `header` in a node of their own
    (a god-level layout node, 4 nodes in all), and the page node carries no
    `god`, so the god filter check read `None` on the first god of the walk
    and refused the whole feed two nights running (runs 50329654080 and
    50501789180, both "Achilles: asked for ('achilles', ...), the builds page
    answered (None, ...)"). The god is read from whichever node carries it;
    a page node that still carries its own `god` keeps it. Two nodes that
    disagree on the god are refused, never guessed between."""
    if payload.get("type") != "data":
        raise FeedCollapse(f"{god_name}: builds page answered {payload.get('type')!r} "
                           f"({str(payload.get('location', ''))[:80]})")
    view, feed_windows, gods = None, None, []
    for node in payload.get("nodes") or []:
        flat = (node or {}).get("data")
        if not (isinstance(flat, list) and flat and isinstance(flat[0], dict)):
            continue
        root = smitebrain_parser._devalue(flat, 0) if ("page" in flat[0] or "god" in flat[0]) else None
        if "page" in flat[0]:
            view = root
        if "god" in flat[0] and isinstance(root, dict):
            gods.append(root.get("god"))
        if "buildLabPatches" in flat[0]:
            feed_windows = smitebrain_parser._devalue(flat, flat[0]["buildLabPatches"])
    if not isinstance(view, dict) or not isinstance(view.get("page"), dict):
        raise FeedCollapse(f"{god_name}: builds page carries no page node")
    slugs = {(g or {}).get("slug") if isinstance(g, dict) else None for g in gods}
    if len(slugs) > 1:
        raise FeedCollapse(f"{god_name}: builds page names more than one god {sorted(map(str, slugs))}")
    if "god" not in view and gods:
        view = {**view, "god": gods[0]}
    if feed_windows is not None:
        # `[{value: "ob49", label, startsAt}, ...]`, newest first (2026-12-10).
        if not isinstance(feed_windows, list) or not all(
                isinstance(w, dict) and isinstance(w.get("value"), str) for w in feed_windows):
            raise FeedCollapse(f"{god_name}: buildLabPatches is {feed_windows!r}")
        feed_windows = [w["value"] for w in feed_windows]
    return view, feed_windows


def parse_page(text: str, god_name: str, slug: str, aspect, window: str, cursor=None) -> dict:
    """One page of the 2026-12 feed -> `{records, available, next_cursor,
    exhausted, feed_windows}`. `aspect` is `{name, value}` or None for the
    no-aspect feed. A first page (no `cursor`) is a builds-page `__data.json`
    whose view names its god and scope; a later page is `/data/builds` JSON,
    and its filters are checked on the cursor it hands on (`cursor_scope`)
    and on every record's aspect and patch."""
    want = aspect["value"] if aspect else "none"
    try:
        payload = json.loads(text)
    except ValueError as exc:
        raise FeedCollapse(f"{god_name}: response is not JSON ({exc!r})")
    if not isinstance(payload, dict):
        raise FeedCollapse(f"{god_name}: response is {type(payload).__name__}, not a page")
    feed_windows = None
    if cursor is None:
        view, feed_windows = _page_view(payload, god_name)
        scope = view.get("scope") or {}
        got = ((view.get("god") or {}).get("slug"), scope.get("division"),
               scope.get("aspect"), view.get("time"))
        if got != (slug, DIVISION, want, window):
            raise FeedCollapse(f"{god_name}: asked for {(slug, DIVISION, want, window)}, the "
                               f"builds page answered {got} — a filter did not take effect")
        page = view["page"]
    else:
        page = payload
    builds = page.get("builds")
    if not isinstance(builds, list) or len(builds) > PAGE_SIZE:
        raise FeedCollapse(f"{god_name}: builds is not a page of at most {PAGE_SIZE}")
    available = page.get("availableAspects")
    if not isinstance(available, list) or not all(
            isinstance(a, dict) and a.get("name") and a.get("value") for a in available):
        raise FeedCollapse(f"{god_name}: availableAspects is {available!r}")
    next_cursor = page.get("nextCursor")
    if next_cursor is not None:
        if not isinstance(next_cursor, str):
            raise FeedCollapse(f"{god_name}: nextCursor is {next_cursor!r}")
        scope = cursor_scope(next_cursor)
        if [scope[0], scope[1], scope[3], scope[5]] != [slug, DIVISION, want, window]:
            raise FeedCollapse(f"{god_name}: the cursor is scoped to {scope}, not "
                               f"{[slug, DIVISION, want, window]} — a filter did not take effect")
    records = [parse_record(b, god_name, aspect, window) for b in builds]
    times = [r["t"] for r in records]
    if times != sorted(times, reverse=True):
        raise FeedCollapse(f"{god_name}: page is not newest-first")
    return {"records": records,
            "available": [{"name": a["name"].strip(), "value": a["value"]} for a in available],
            "next_cursor": next_cursor, "exhausted": page.get("exhausted") is True,
            "feed_windows": feed_windows}


def first_page_reaches(page: dict, floor, windows: list) -> bool:
    """Whether a feed's first page of `windows[0]`, already fetched, is the
    whole walk down to `floor`: it crosses the floor, or it ends the only
    window to walk. Such a walk costs no request (`walk_feed`'s `first`)."""
    records = page["records"]
    if floor and records and records[-1]["t"] <= floor:
        return True
    return len(windows) == 1 and (page["exhausted"] or not page["next_cursor"])


def walk_feed(fetch, slug, god_name, aspect, floor, windows, first=None):
    """Every record of one feed newer than `floor` (plus the page that crosses
    it — the merge dedupes). `aspect` is `{name, value}`, or None for the
    no-aspect feed (THE NO-ASPECT CENSUS). `windows` are the windows to walk,
    newest first: the 2026-12 cursor is scoped to ONE window, so a walk whose
    floor lies in an older window walks the newer one to its end and goes on
    into the next. A window ends where the source says it is exhausted.
    `first` is `windows[0]`'s first page, parsed, when the caller already
    fetched it; it is used in place of fetching it again."""
    value = aspect["value"] if aspect else "none"
    out, seen = [], set()
    for i, window in enumerate(windows):
        cursor = None
        for n in range(MAX_PAGES_PER_FEED):
            if i == 0 and n == 0 and first is not None:
                page = first
            else:
                page = parse_page(fetch(feed_url(slug, value, window, cursor)),
                                  god_name, slug, aspect, window, cursor)
            records = page["records"]
            if any(r["m"] in seen for r in records):
                raise FeedCollapse(f"{god_name} {value} {window}: a page repeated a "
                                   "match — the cursor did not move")
            seen.update(r["m"] for r in records)
            out.extend(records)
            if floor and records and records[-1]["t"] <= floor:
                return out
            if page["exhausted"] or not page["next_cursor"]:
                break
            cursor = page["next_cursor"]
        else:
            raise FeedCollapse(f"{god_name} {value} {window}: {MAX_PAGES_PER_FEED} "
                               "pages without reaching the stored data or the end of the window")
    return out


# -- windows and the aggregate -------------------------------------------------

def parse_split_index(text: str) -> dict:
    """`{window, start, end, rows}` off a `splitByAspect=true` god index."""
    payload = json.loads(text)
    rows = smitebrain_parser.parse_god_index(payload)
    if not rows:
        raise FeedCollapse("split index has no rows")
    first = rows[0]
    start, end = first.get("start_time"), first.get("end_time")
    if not start:
        raise FeedCollapse("split index carries no window start")
    # The window the index ANSWERED: `scope.time` since the 2026-12 shape,
    # `selectedTime` in the layout node before it.
    window = smitebrain_parser.index_scope(payload).get("time")
    for node in payload.get("nodes") or []:
        flat = (node or {}).get("data")
        if isinstance(flat, list) and flat and isinstance(flat[0], dict) \
                and "selectedTime" in flat[0]:
            window = smitebrain_parser._devalue(flat, flat[0]["selectedTime"])
    return {"window": window, "start": _norm_ts(start), "end": _norm_ts(end) if end else None,
            "rows": [{"god": r["god"], "aspect": None if r.get("aspect") in (None, "None") else r["aspect"],
                      "matches_played": r.get("matches_played"), "matches_won": r.get("matches_won")}
                     for r in rows]}


def ordered_windows(meta: dict) -> list:
    """Window ids, newest first, by SmiteBrain's own start time."""
    wins = meta.get("windows") or {}
    return sorted(wins, key=lambda w: wins[w]["start"], reverse=True)


def window_of(ts: str, meta: dict):
    wins = meta.get("windows") or {}
    for w in ordered_windows(meta):
        if wins[w]["start"] <= ts:
            return w
    return None


def known_extent(meta: dict):
    """The latest instant a run may file a match at: the newest window's `end`
    (SmiteBrain's newest match in it), or its start when the index gave no
    end; None with no windows. Anything later is held back (module docstring,
    A PATCH BOUNDARY)."""
    windows = ordered_windows(meta)
    if not windows:
        return None
    span = meta["windows"][windows[0]]
    return span.get("end") or span["start"]


def misfiled(root: Path, meta: dict) -> list:
    """`(window dir, god slug, t, window_of)` for every stored match that
    `meta` would file in another window — what `test_aspect_store`'s
    committed-store test would fail on."""
    out = []
    for path in sorted(root.glob("*/*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                t = json.loads(line)["t"]
                w = window_of(t, meta)
                if w != path.parent.name:
                    out.append((path.parent.name, path.stem, t, w))
    return out


def plan_refile(root: Path, meta: dict) -> dict:
    """What a redrawn boundary moves, checked whole before anything is written.

    `{"layouts": {slug: (windows now on disk, {window: [records]})}, "moves":
    {(from, to): Counter(aspect=, no_aspect=)}}`, empty when nothing is
    misfiled. Raises FeedCollapse — the old refusal — unless the move loses
    and duplicates nothing (module docstring, A BOUNDARY REDRAWN AFTER
    STORAGE): every misfiled record lands in a known window, no god's match
    sits in two windows before or after, and each god's record count and set
    of match hashes are the same after as before."""
    wrong = misfiled(root, meta)
    if not wrong:
        return {"layouts": {}, "moves": {}}
    orphan = next((x for x in wrong if x[3] is None), None)
    if orphan:
        w, slug, t, _ = orphan
        raise FeedCollapse(f"{slug} {t} sits in {w} and the redrawn windows file it nowhere — "
                           "refile refused, nothing written")
    layouts, moves = {}, {}
    for slug in sorted({x[1] for x in wrong}):
        stored = load_god(root, slug)
        before = [r["m"] for recs in stored.values() for r in recs]
        if len(set(before)) != len(before):
            raise FeedCollapse(f"{slug}: a stored match already sits in two windows — "
                               "refile refused, nothing written")
        new = {}
        for w, recs in stored.items():
            for r in recs:
                to = window_of(r["t"], meta)
                new.setdefault(to, []).append(r)
                if to != w:
                    moves.setdefault((w, to), Counter())[
                        "no_aspect" if r["aspect"] is None else "aspect"] += 1
        new = {w: sorted(recs, key=lambda r: (r["t"], r["m"])) for w, recs in new.items()}
        after = [r["m"] for recs in new.values() for r in recs]
        if len(after) != len(before) or set(after) != set(before):
            raise FeedCollapse(f"{slug}: a refile would change the stored matches "
                               f"({len(before)} -> {len(after)}) — refused, nothing written")
        layouts[slug] = (set(stored), new)
    return {"layouts": layouts, "moves": moves}


def apply_refile(root: Path, plan: dict) -> int:
    """Write `plan_refile`'s layouts. A window a god no longer has a record in
    loses its (then empty) file; no record is dropped. Returns records moved."""
    for slug, (had, new) in plan["layouts"].items():
        for w, recs in new.items():
            _write_text(root / w / f"{slug}.jsonl", "".join(_record_line(r) + "\n" for r in recs))
        for w in had - set(new):
            (root / w / f"{slug}.jsonl").unlink()
    return sum(sum(c.values()) for c in plan["moves"].values())


def retention_drops(meta: dict, keep: int = None) -> list:
    """The windows RETENTION drops: every registered window older than the
    newest `keep` (`RETAINED_WINDOWS`), oldest first. Empty until a patch
    beyond `keep` lands."""
    keep = RETAINED_WINDOWS if keep is None else keep
    return ordered_windows(meta)[keep:][::-1]


def apply_retention(root: Path, meta: dict, aggregate: dict, drop: list) -> dict:
    """Drop `drop`'s store files, registry entries and aggregate rows, and
    move `complete_from` and every `census_from` up to the oldest window kept,
    so neither claims an instant the store no longer holds. Returns `{window:
    records dropped}`."""
    dropped = {}
    for w in drop:
        n = 0
        for path in sorted((root / w).glob("*.jsonl")):
            n += sum(1 for line in path.read_text(encoding="utf-8").splitlines() if line.strip())
            path.unlink()
        if (root / w).is_dir() and not any((root / w).iterdir()):
            (root / w).rmdir()
        meta["windows"].pop(w, None)
        aggregate.pop(w, None)
        dropped[w] = n
    kept = ordered_windows(meta)
    if drop and kept:
        oldest = meta["windows"][kept[-1]]["start"]
        if meta.get("complete_from") and meta["complete_from"] < oldest:
            meta["complete_from"] = oldest
        for slug, since in (meta.get("census_from") or {}).items():
            if since < oldest:
                meta["census_from"][slug] = oldest
    return dropped


# -- store ---------------------------------------------------------------------

def _read_json(path: Path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def load_meta(root: Path = STORE_ROOT) -> dict:
    return _read_json(root / META_FILE, {"division": DIVISION, "windows": {}, "aspects": {}})


def load_aggregate(root: Path = STORE_ROOT) -> dict:
    return _read_json(root / AGGREGATE_FILE, {})


def load_god(root: Path, slug: str) -> dict:
    """`{window: [records]}` for one god."""
    out = {}
    for path in sorted(root.glob(f"*/{slug}.jsonl")):
        out[path.parent.name] = [json.loads(line) for line in
                                 path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return out


def merge(existing: list, new: list) -> list:
    """Union on `m`, the stored copy winning; oldest first."""
    by_key = {r["m"]: r for r in new}
    by_key.update({r["m"]: r for r in existing})
    return sorted(by_key.values(), key=lambda r: (r["t"], r["m"]))


def _record_line(r: dict) -> str:
    return json.dumps({k: r[k] for k in RECORD_KEYS}, separators=(",", ":"), ensure_ascii=False)


def _write_text(path: Path, text: str) -> bool:
    """LF on every platform, so a store written on Windows is byte-identical
    to one the Linux runner writes."""
    data = text.encode("utf-8")
    if path.exists() and path.read_bytes() == data:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)
    return True


def store_records(root: Path, slug: str, records: list, meta: dict) -> dict:
    """Merge `records` into one god's files. Returns `{window: added}`."""
    by_window = {}
    for r in records:
        w = window_of(r["t"], meta)
        if w is None:
            raise FeedCollapse(f"{slug}: match at {r['t']} predates every known window")
        by_window.setdefault(w, []).append(r)
    stored = load_god(root, slug)
    added = {}
    for w, recs in by_window.items():
        before = stored.get(w, [])
        merged = merge(before, recs)
        added[w] = len(merged) - len(before)
        _write_text(root / w / f"{slug}.jsonl", "".join(_record_line(r) + "\n" for r in merged))
    return added


def save_json(path: Path, obj) -> bool:
    return _write_text(path, json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False) + "\n")


# -- the daily refresh ---------------------------------------------------------

def conquest_gods(builds_root: Path = BUILDS_ROOT) -> list:
    out = []
    for path in sorted(builds_root.glob("*-Conquest.md")):
        fm, _ = notes.read_note(path)
        if fm.get("god"):
            out.append(fm["god"])
    return out


def refresh(fetch, gods: list, root: Path = STORE_ROOT, window_ids=None, log=print,
            today=None, budget=MAX_REQUESTS_PER_RUN, census=None) -> dict:
    """Fetch, validate, and only then write. See the module docstring."""
    census = NONE_CENSUS if census is None else census
    calls = [0]
    raw_fetch = fetch

    def fetch(url):
        calls[0] += 1
        return raw_fetch(url)

    meta, aggregate = load_meta(root), load_aggregate(root)
    was = {w: dict(span) for w, span in (meta.get("windows") or {}).items()}
    if window_ids is None:
        window_ids = smitebrain_parser.patch_windows(
            fetch(GOD_PAGE_URL.format(slug=god_slug(gods[0]))))[:WINDOWS_REFRESHED]
    if not window_ids:
        raise FeedCollapse("the range selector offered no patch windows")
    for w in window_ids:
        split = parse_split_index(fetch(index_url(w)))
        if split["window"] not in (None, w):
            raise FeedCollapse(f"asked for window {w}, the index answered {split['window']}")
        meta["windows"][w] = {**meta["windows"].get(w, {}),
                              "start": split["start"], "end": split["end"]}
        aggregate[w] = {"start": split["start"], "end": split["end"], "rows": split["rows"]}
    try:
        refile = plan_refile(root, meta)
    except FeedCollapse as exc:
        wrong = misfiled(root, meta)
        w, slug, t, now = wrong[0]
        raise RefileRefused(f"these windows would refile {len(wrong)} stored matches (first: "
                           f"{slug} {t} sits in {w}, would be {now}) — SmiteBrain redrew a "
                           f"boundary under data already stored, and {exc}") from exc
    newest_start = meta["windows"][ordered_windows(meta)[0]]["start"]
    extent = known_extent(meta)

    # The no-aspect page of the newest window, per god: the god's aspect list,
    # the windows the feed serves (its layout node), and the census's first
    # page (THE NO-ASPECT CENSUS) or, with the census off, the sample.
    census_from = dict(meta.get("census_from") or {})
    got, jobs, census_jobs, empty_none_pages, feed_windows = {}, [], [], 0, None
    for god in gods:
        slug = god_slug(god)
        page = parse_page(fetch(feed_url(slug, "none", window_ids[0])), god, slug, None,
                          window_ids[0])
        if page["feed_windows"] is None:
            raise FeedCollapse(f"{god}: builds page names no buildLabPatches")
        if feed_windows is None:
            feed_windows = page["feed_windows"]
        elif page["feed_windows"] != feed_windows:
            raise FeedCollapse(f"{god}: the feed's windows changed mid-run "
                               f"({feed_windows} -> {page['feed_windows']})")
        if not page["records"]:
            empty_none_pages += 1
        meta["aspects"][slug] = page["available"]
        if not page["available"] and not census:
            continue
        stored = [r for recs in load_god(root, slug).values() for r in recs]
        got[slug] = []
        if census:
            since = census_from.get(slug)
            mine = [r["t"] for r in stored if r["aspect"] is None and since and r["t"] >= since]
            census_jobs.append((max(mine) if mine else None, slug, god, page))
        else:
            got[slug] = list(page["records"][: NONE_PAGES * PAGE_SIZE])
        for aspect in page["available"]:
            mine = [r["t"] for r in stored if r["aspect"] == aspect["value"]]
            jobs.append((max(mine) if mine else newest_start, slug, god, aspect))
    if gods and empty_none_pages > len(gods) / 2:
        raise FeedCollapse(f"{empty_none_pages} of {len(gods)} gods returned no matches at all")
    walk_windows = [w for w in window_ids if w in (feed_windows or [])]
    if gods and not walk_windows:
        raise FeedCollapse(f"the feed serves {feed_windows}, none of the windows read "
                           f"({window_ids})")
    drop = retention_drops(meta)
    if set(drop) & set(walk_windows):
        raise FeedCollapse(f"retention would drop {sorted(set(drop) & set(walk_windows))}, "
                           "a window this run walks")

    # A RUN'S BUDGET: each aspect feed is walked whole or not at all, the
    # furthest-behind first, so a deferred feed is first in line next run.
    summary, deferred = {}, []
    for floor, slug, god, aspect in sorted(jobs, key=lambda j: (j[0], j[1], j[3]["value"])):
        if calls[0] >= budget:
            deferred.append(f"{slug}/{aspect['value']}")
            continue
        fresh = walk_feed(fetch, slug, god, aspect, floor, walk_windows)
        got[slug].extend(fresh)
        summary[f"{slug}/{aspect['value']}"] = len(fresh)

    # THE NO-ASPECT CENSUS, on what the aspect feeds left of the budget. A
    # god's census starts at the top of the feed and walks down to the first
    # match the run may file (the first page already fetched is reused, so a
    # quiet god's start costs nothing), and restarts that way when its gap
    # reaches back into a window the source no longer serves; otherwise it
    # walks whole down to the newest census match. Whole or not at all, starts
    # first, then the furthest-behind.
    census_summary, census_deferred, started, restarted = {}, [], {}, []
    first_walked = bool(walk_windows) and walk_windows[0] == window_ids[0]
    oldest_served = meta["windows"][walk_windows[-1]]["start"] if walk_windows else None
    for floor, slug, god, page in sorted(census_jobs, key=lambda j: (j[0] is not None,
                                                                     j[0] or "", j[1])):
        if floor is not None and floor < oldest_served:
            restarted.append(slug)
            floor = None
        # A start walks down to the hold-back line (`extent`): a start whose
        # matches were all held would claim nothing, run after run, for a
        # god busier than the index's lag (2026-12-10: 67 of 95 gods).
        target = extent if floor is None else floor
        if floor is None and not first_walked:
            started[slug] = []
            continue
        if calls[0] >= budget and not (first_walked
                                       and first_page_reaches(page, target, walk_windows)):
            census_deferred.append(f"{slug}/none")
            if floor is None:
                census_from.pop(slug, None)      # a restart: the old claim has a gap
            continue
        fresh = walk_feed(fetch, slug, god, None, target, walk_windows,
                          first=page if first_walked else None)
        if floor is None:
            started[slug] = fresh
        got[slug].extend(fresh)
        census_summary[f"{slug}/none"] = len(fresh)

    pending, held = {}, 0
    for slug, records in got.items():
        kept = [r for r in records if r["t"] <= extent]
        held += len(records) - len(kept)
        pending[slug] = kept
    for slug, fresh in started.items():
        # From the oldest match kept on, every no-aspect match of this god up
        # to the hold-back line is stored: the walk is the feed's newest, whole.
        census_from.pop(slug, None)
        kept = [r["t"] for r in fresh if r["t"] <= extent]
        if kept:
            census_from[slug] = min(kept)

    moved = apply_refile(root, refile)
    for (frm, to), kinds in sorted(refile["moves"].items()):
        meta.setdefault("refiled", []).append({
            "on": today or datetime.now(timezone.utc).date().isoformat(),
            "from": frm, "to": to, "matches": sum(kinds.values()),
            "aspect": kinds["aspect"], "no_aspect": kinds["no_aspect"],
            "stored_boundary": {f"{frm}_end": (was.get(frm) or {}).get("end"),
                                f"{to}_start": (was.get(to) or {}).get("start")},
            "source_boundary": {f"{frm}_end": meta["windows"][frm].get("end"),
                                f"{to}_start": meta["windows"][to]["start"]}})
        log(f"  aspect matches: refiled {sum(kinds.values())} stored matches {frm} -> {to} "
            f"(SmiteBrain redrew the boundary; audit entry in {META_FILE})")
    added = {}
    for slug, records in pending.items():
        for w, n in store_records(root, slug, records, meta).items():
            added[w] = added.get(w, 0) + n
    if census:
        meta["census_from"] = census_from
    dropped = apply_retention(root, meta, aggregate, drop)
    save_json(root / META_FILE, meta)
    save_json(root / AGGREGATE_FILE, aggregate)
    log(f"  aspect matches: {sum(added.values())} new across {len(pending)} gods "
        f"({', '.join(f'{w} +{n}' for w, n in sorted(added.items()))})"
        + (f"; {held} later than {ordered_windows(meta)[0]}'s end ({extent}) held for "
           "the next run" if held else ""))
    log(f"  aspect feed: walked {len(summary)} of {len(jobs)} aspect feeds over "
        f"{', '.join(walk_windows) or 'no window'} (the source serves {feed_windows}); "
        f"{calls[0]} requests")
    if census:
        log(f"  no-aspect census: {len(census_summary)} of {len(census_jobs)} gods, "
            f"{sum(census_summary.values())} matches fetched; {len(started)} started (walked from the top "
            f"to the hold-back line)" + (f" ({len(restarted)} restarted: their gap reached a window no "
                             f"longer served)" if restarted else ""))
    if deferred:
        log(f"::warning::aspect feed: {len(deferred)} of {len(jobs)} aspect feeds deferred to "
            f"the next run — this run reached its {budget}-request budget. Nothing is lost "
            f"while a deferred feed's window is still served ({', '.join(walk_windows)}); "
            f"the furthest-behind are walked first next run. First deferred: {deferred[0]}")
    if census_deferred:
        log(f"::notice::no-aspect census: {len(census_deferred)} of {len(census_jobs)} gods "
            f"deferred to the next run — the aspect feeds go first and took the budget. A "
            f"deferred census loses nothing while its window is served, and restarts if it "
            f"is not. First deferred: {census_deferred[0]}")
    if dropped:
        log("::notice::aspect matches: retention dropped "
            + ", ".join(f"{w} ({n} matches)" for w, n in dropped.items())
            + f"; the store keeps {', '.join(ordered_windows(meta))} (RETENTION)")
    return {"added": added, "feeds": summary, "held": held, "refiled": moved,
            "deferred": deferred, "requests": calls[0], "census": census_summary,
            "census_deferred": census_deferred, "census_restarted": restarted,
            "dropped": dropped}


# -- the build-note entry ------------------------------------------------------

def _wilson(k: int, n: int, z: float = WILSON_Z):
    if n <= 0:
        return None, None
    p = k / n
    denom = 1 + z * z / n
    centre = p + z * z / (2 * n)
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre - margin) / denom, (centre + margin) / denom


def item_name_lookup(items_root: Path = ITEMS_ROOT) -> dict:
    """slug -> our item-note spelling. Folded the way `notes.canonical_item_name`
    folds, then slugged the way SmiteBrain slugs."""
    out = {}
    for path in sorted(items_root.glob("*.md")):
        name = (notes.read_note(path)[0] or {}).get("name") or path.stem
        out[god_slug(_fold(name))] = name
    return out


def _share_list(counter: Counter, n: int, names: dict, limit: int, flag=None) -> list:
    """The `limit` most-bought, as shares of matches. `flag(slug)` adds a
    `changed` key to an item whose stats moved after the oldest pooled window."""
    ranked = sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))[:limit]
    out = []
    for slug, c in ranked:
        row = {"name": names.get(slug, slug), "share": round(c / n, 2)}
        changed = flag(slug) if flag else None
        if changed:
            row["changed"] = changed
        out.append(row)
    return out


def choose_windows(counts: dict, windows: list):
    """`(pool, rule)`: the windows an entry reads, NEWEST FIRST, and which
    branch of the rule chose them. `windows` is the store's, newest first.

      newest       the newest window alone, when it holds MIN_MATCHES;
      last closed  else the last closed window alone, when it does;
      pooled back  else the newest windows together — the newest and the last
                   closed, then one more closed window at a time — until the
                   pool holds MIN_MATCHES;
      below minimum when every stored window together is still short.

    The first two branches are the rule as #129 shipped it, unchanged, so an
    entry that showed before reads the same windows now. The walk has no depth
    limit: it reaches as far back as the store holds, so a retention policy is
    also this rule's reach-back limit (module docstring)."""
    if windows and counts.get(windows[0], 0) >= MIN_MATCHES:
        return [windows[0]], "newest"
    if len(windows) > 1 and counts.get(windows[1], 0) >= MIN_MATCHES:
        return [windows[1]], "last closed"
    total = 0
    for i, w in enumerate(windows):
        total += counts.get(w, 0)
        if i and total >= MIN_MATCHES:
            return list(windows[: i + 1]), "pooled back"
    return [], "below minimum"


def window_patch(window: str):
    """47 from "ob47": SmiteBrain names its patch windows after the patch."""
    m = re.fullmatch(r"ob(\d+)", str(window or ""))
    return int(m.group(1)) if m else None


def patch_label(windows: list) -> str:
    """"OB47", or "OB45–OB47" for a pool. `windows` oldest first."""
    first, last = windows[0].upper(), windows[-1].upper()
    return first if first == last else f"{first}–{last}"


# -- which items changed since a window ----------------------------------------

def item_changes(snapshots_dir: Path = None, history_path: Path = None) -> list:
    """Every item whose cost, tier or stats moved between two consecutive
    item-stat snapshots: `[{slug, name, after, through}]`, where the change
    happened at a patch in `(after, through]` — or DURING `through` when the
    two are equal (a wiki correction or a hotfix inside one patch). Patches
    are attributed the way the patch-notes page attributes them, by when ITEM
    DATA was scraped under each label (`snapshots.data_history`), and `after`
    is None when the older snapshot predates every label.

    This is the only per-patch record of item changes the repo keeps, and it
    has two blind spots, both measured 2026-11-09 (module docstring): it holds
    no item data between OB40 and OB46, so a change in that span carries the
    whole span; and a snapshot holds cost, tier and stats only, so a PASSIVE
    change is never seen. Imported here: `snapshots` pulls in the scoring
    stack, and the daily refresh step needs none of it."""
    from smite import snapshots
    history = snapshots.data_history(snapshots.load_patch_history(
        history_path or snapshots.PATCH_HISTORY_PATH))
    paths = sorted(Path(snapshots_dir or snapshots.SNAPSHOTS_DIR).glob("*.json"),
                   key=lambda p: p.stem)
    out = []
    for old, new in zip(paths, paths[1:]):
        diff = snapshots.diff_snapshots(snapshots.load_snapshot(old), snapshots.load_snapshot(new))
        after = snapshots.patch_number(snapshots.patch_at(history, old.stem))
        through = snapshots.patch_number(snapshots.patch_at(history, new.stem))
        if through is None:
            continue
        for entry in diff["changed"]:
            out.append({"slug": god_slug(_fold(entry["name"])), "name": entry["name"],
                        "after": after, "through": through})
    return out


def _change_flag(slug: str, recs_by_w: dict, pool: list, changes: list, bought):
    """The flag for one listed item, or None: its LATEST change at a patch
    after the oldest pooled window, and how many of the pooled matches that
    bought it are older than that patch. `pool` newest first; `bought(record)`
    says whether a record bought the item."""
    oldest = window_patch(pool[-1])
    hits = [c for c in changes if c["slug"] == slug and c["through"] > oldest]
    if not hits:
        return None
    c = max(hits, key=lambda c: (c["through"], c["after"] or -1))
    exact = c["after"] is not None and c["after"] + 1 == c["through"]
    mine = [w for w in pool for r in recs_by_w[w] if bought(r)]
    # Matches in a window before `through` predate the change if it came at
    # `through`, the latest patch it can have come at; so for a range this is
    # an upper bound, and for a change during one patch a lower one.
    older = sum(window_patch(w) < c["through"] for w in mine)
    of = f"{older} of the {len(mine)} matches that bought it are older"
    through = f"OB{c['through']}"
    if exact:
        patch, says = through, f"changed in {through}; {of}"
    elif c["after"] == c["through"]:
        patch, says = through, f"its stats moved during {through}; at least {of}"
    elif c["after"] is None:
        patch = f"{through} or earlier"
        says = f"its stats moved at {through} or earlier, at a patch not recorded; up to {of}"
    else:
        patch = f"OB{c['after'] + 1}–{through}"
        says = (f"its stats moved between Ichor's OB{c['after']} and {through} item data, "
                f"at a patch not recorded; up to {of}")
    return {"patch": patch, "exact": exact, "older_matches": older,
            "matches": len(mine), "says": says}


def _aggregate_row(aggregate: dict, window: str, god: str, aspect_name):
    for r in (aggregate.get(window) or {}).get("rows") or []:
        if _fold(r["god"]) == _fold(god) and _fold(r["aspect"] or "") == _fold(aspect_name or ""):
            return r
    return None


def _pooled_aggregate(aggregate: dict, pool: list, god: str, aspect_name):
    """`(matches, win_rate)` summed over the pooled windows' split index rows,
    or `(None, None)` when any pooled window has no row: a sum over part of the
    pool would describe different windows from the record beside it."""
    rows = [_aggregate_row(aggregate, w, god, aspect_name) for w in pool]
    if not rows or any(r is None for r in rows):
        return None, None
    played = sum(r["matches_played"] or 0 for r in rows)
    won = sum(r["matches_won"] or 0 for r in rows)
    return played, (round(won / played, 3) if played else None)


def aspect_entry(god: str, base_role: str, aspect: dict, by_window: dict,
                 meta: dict, aggregate: dict, names: dict, changes=()) -> dict:
    windows = ordered_windows(meta)
    recs_by_w = {w: [r for r in by_window.get(w, []) if r["aspect"] == aspect["value"]]
                 for w in windows}
    counts = {w: len(v) for w, v in recs_by_w.items() if v}
    pool, rule = choose_windows(counts, windows)
    entry = {"aspect": aspect["name"], "status": "shown" if pool else "below minimum"}
    if not pool:
        entry["matches_by_window"] = counts
        return entry
    recs = [r for w in pool for r in recs_by_w[w]]
    n = len(recs)
    decided = [r for r in recs if r["placement"] in (1, 2)]
    wins = sum(r["placement"] == 1 for r in decided)
    roles = Counter(r["role"] for r in recs)
    # A note's role can name two ("Solo Jungle"); `scoring.fit_map` reads
    # each token as a role, so the base is the SET and its share is summed.
    base_roles = str(base_role or "").split()
    in_base = sum(roles.get(r, 0) for r in base_roles)
    base_share = in_base / n
    _, base_hi = _wilson(in_base, n)
    top_role, top_n = sorted(roles.items(), key=lambda kv: (-kv[1], kv[0]))[0]
    shift = None
    if base_roles and top_role not in base_roles and base_hi < 0.5:
        named = "/".join(base_roles)
        shift = {"role": top_role, "share": round(top_n / n, 2),
                 "says": f"most {aspect['name']} players do not play {named}: "
                         f"{top_role} {top_n / n:.0%}, {named} {base_share:.0%}"}
    items = Counter(s for r in recs for s in set(r["items"]) if s)
    starters = Counter(r["starter"] for r in recs if r["starter"])
    relics = Counter(r["relic"] for r in recs if r["relic"])

    def flag(field):
        test = ((lambda slug: lambda r: slug in r["items"]) if field == "items"
                else (lambda slug: lambda r: r[field] == slug))
        return lambda slug: _change_flag(slug, recs_by_w, pool, changes, test(slug))

    agg_n, agg_rate = _pooled_aggregate(aggregate, pool, god, aspect["name"])
    none_n, none_rate = _pooled_aggregate(aggregate, pool, god, None)
    oldest_first = pool[::-1]
    entry.update({
        "windows": oldest_first,
        "patches": patch_label(oldest_first),
        "window_rule": rule,
        "window_start": meta["windows"][pool[-1]]["start"][:10],
        "window_end": (meta["windows"][pool[0]].get("end") or "")[:10] or None,
        "matches": n,
        "wins": wins,
        "win_share": round(wins / len(decided), 2) if decided else None,
        "aggregate": {
            "aspect_matches": agg_n,
            "aspect_win_rate": agg_rate,
            "no_aspect_matches": none_n,
            "no_aspect_win_rate": none_rate,
        },
        "roles": [{"role": r, "matches": c, "share": round(c / n, 2)}
                  for r, c in sorted(roles.items(), key=lambda kv: (-kv[1], kv[0]))],
        "base_role": base_role,
        "base_role_share": round(base_share, 2),
        "role_shift": shift,
        "items": _share_list(items, n, names, ITEMS_SHOWN, flag("items")),
        "starters": _share_list(starters, n, names, STARTERS_SHOWN, flag("starter")),
        "relics": _share_list(relics, n, names, RELICS_SHOWN, flag("relic")),
        "matches_by_window": counts,
    })
    unmapped = sorted({s for c in (items, starters, relics) for s in c if s not in names})
    if unmapped:
        entry["unmapped_slugs"] = unmapped
    return entry


def note_block(god: str, base_role: str, root: Path, meta: dict, aggregate: dict, names: dict,
               changes=()):
    """The `community_aspects` value for one god's Conquest note, or None.
    `changes` is `item_changes()`: what flags a listed item."""
    aspects = meta.get("aspects", {}).get(god_slug(god)) or []
    if not aspects:
        return None
    by_window = load_god(root, god_slug(god))
    partial = {w: span["partial_from"][:10] for w, span in (meta.get("windows") or {}).items()
               if span.get("partial_from")}
    return {
        "source": f"SmiteBrain per-match feed, {meta.get('division', DIVISION)}+ "
                  f"(data/Analysis/aspect_matches)",
        **({"complete_from": meta["complete_from"][:10]} if meta.get("complete_from") else {}),
        **({"partial_windows": dict(sorted(partial.items()))} if partial else {}),
        "minimum_matches": MIN_MATCHES,
        "window_rule": "the newest patch window; else the last closed one; else the newest "
                       "windows pooled, reaching back one closed window at a time, until "
                       "they hold minimum_matches of the aspect's matches",
        "item_changes": "an item is flagged when its cost, tier or stats moved at a patch "
                        "after the oldest window read (data/Analysis/snapshots); a passive "
                        "change is not recorded there and is never flagged",
        "aspects": [aspect_entry(god, base_role, a, by_window, meta, aggregate, names, changes)
                    for a in aspects],
    }


def base_role_of(god: str, gods_root: Path = GODS_ROOT):
    fm, _ = notes.read_note(gods_root / f"{god}.md")
    return fm.get("role")


def write_notes(root: Path = STORE_ROOT, builds_root: Path = BUILDS_ROOT,
                gods_root: Path = GODS_ROOT, items_root: Path = ITEMS_ROOT) -> int:
    """Rewrite `community_aspects` in every Conquest note. Returns notes changed."""
    meta, aggregate, names = load_meta(root), load_aggregate(root), item_name_lookup(items_root)
    changes = item_changes()
    changed = 0
    for path in sorted(builds_root.glob("*-Conquest.md")):
        fm, body = notes.read_note(path)
        god = fm.get("god")
        if not god:
            continue
        block = note_block(god, base_role_of(god, gods_root), root, meta, aggregate, names,
                           changes)
        if fm.get("community_aspects") == block:
            continue
        if block is None:
            fm.pop("community_aspects", None)
        else:
            fm["community_aspects"] = block
        notes.write_note(path, fm, body)
        changed += 1
    return changed


# -- depth report --------------------------------------------------------------

def depth_rows(root: Path = STORE_ROOT) -> list:
    meta = load_meta(root)
    windows = ordered_windows(meta)
    rows = []
    for slug, aspects in sorted(meta.get("aspects", {}).items()):
        stored = load_god(root, slug)
        for a in aspects:
            counts = {w: sum(r["aspect"] == a["value"] for r in stored.get(w, [])) for w in windows}
            pool, rule = choose_windows(counts, windows)
            rows.append({"god": slug, "aspect": a["name"], "counts": counts,
                         "windows": pool[::-1], "rule": rule,
                         "matches": sum(counts.get(w, 0) for w in pool)})
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m smite.aspect_matches")
    ap.add_argument("command", choices=("refresh", "derive", "depth"))
    ap.add_argument("--budget", type=int, default=MAX_REQUESTS_PER_RUN,
                    help="requests the aspect walks may spend before deferring the rest "
                         "(A RUN'S BUDGET)")
    args = ap.parse_args(argv)
    if args.command == "refresh":
        fetch = PoliteFetcher()
        try:
            refresh(fetch, conquest_gods(), budget=args.budget)
        except RefileRefused as exc:
            print(f"::error::aspect feed refused, store unchanged, and this repeats every run "
                  f"until the store is moved by hand: {exc}")
            return 2
        except FeedCollapse as exc:
            print(f"::error::aspect feed refused, store unchanged: {exc}")
            return 1
        except FeedUnreachable as exc:
            print(f"::error::aspect feed unreachable (network failure, recovers on the next "
                  f"run), store unchanged: {exc}")
            return 3
        finally:
            print(f"  aspect feed: {fetch.requests} requests, "
                  f"{getattr(fetch, 'retries', 0)} retries")
        print(f"  aspect entries: {write_notes()} Conquest notes changed")
        return 0
    if args.command == "derive":
        print(f"aspect entries: {write_notes()} Conquest notes changed")
        return 0
    rows = depth_rows()
    windows = ordered_windows(load_meta())
    print(f"{'god':16} {'aspect':34} " + " ".join(f"{w:>5}" for w in windows) + "  entry")
    for r in sorted(rows, key=lambda r: -sum(r["counts"].values())):
        print(f"{r['god']:16} {r['aspect'][:34]:34} "
              + " ".join(f"{r['counts'].get(w, 0):5}" for w in windows)
              + (f"  {patch_label(r['windows'])} {r['matches']} ({r['rule']})" if r["windows"]
                 else f"  - ({r['rule']})"))
    return 0



# ── The no-aspect record (side_by_side WHICH COMMUNITY; recommend's lead) ──
#: A base-kit god whose aspect is still played in at least this share of games
#: is read from its no-aspect players. One game in five: Nox's 46% is the case
#: that showed the pooled six is a blend, and below a fifth the pool is mostly
#: no-aspect games already.
NOASPECT_ASPECT_SHARE = 0.20
#: More than this share of a god's games on one aspect and the record's kit
#: IS that aspect (`side_by_side` module docstring, the fair kit).
ASPECT_MAJORITY = 0.5
#: Fewer no-aspect games in the role than this keeps the pooled record. The
#: same floor the god page's item evidence counts as a record
#: (`tierlist.MIN_MATCHES`).
NOASPECT_MIN_MATCHES = 100


def record_kit(build_note):
    """`{kit, aspect, pick_rate, win_rate}` from the community entry's own
    aspect pick rate: `kit` is "base" or the aspect's name."""
    entry = next((b for b in (build_note or {}).get("builds") or [] if b.get("source") == "community"), {})
    aspect, rate = entry.get("aspect"), entry.get("aspect_pick_rate")
    on_aspect = bool(aspect) and rate is not None and rate > ASPECT_MAJORITY
    return {"kit": aspect if on_aspect else "base", "aspect": aspect,
            "pick_rate": rate, "win_rate": entry.get("aspect_win_rate")}


def with_noaspect_record(god_name, build_note, items_by_name, root=STORE_ROOT):
    """`(build_note, source)`: the note with its community entry's slots and
    god win rate replaced by the no-aspect record where `noaspect_record`
    builds one, else the note unchanged. Everything else on the entry (aspect,
    starter, relics) is kept."""
    rebuilt, source = noaspect_record(god_name, record_kit(build_note), items_by_name, root)
    if not rebuilt:
        return build_note, source
    builds = [dict(b, slot_order=rebuilt["slot_order"], god_win_rate=rebuilt["god_win_rate"],
                   god_matches_played=rebuilt["god_matches_played"])
              if b.get("source") == "community" else b for b in build_note.get("builds") or []]
    return dict(build_note, builds=builds), source


def noaspect_record(god_name, kit, items_by_name, root):
    """`(entry, source)` for one god: a community entry rebuilt from the
    store's newest window, no-aspect games only, in the role those games play
    most, or None and why the pooled record stands. `kit` is
    `side_by_side.kit_for`'s `{kit, aspect, pick_rate}`.

    `entry` has the shape of a build note's community entry: each of six
    slots is the most bought shop item at that position, with its pick rate
    (over every game read) and win rate, and the next three as alternates;
    `god_win_rate` and `god_matches_played` are those games'. Read by
    `side_by_side.compare` (the comparison's community six) and by
    `recommend.kit_record` (the god page's lead build, Jacob
    2026-12-26), so the two never read different players."""
    share = kit.get("pick_rate") or 0.0
    pooled = {"kind": "pooled", "aspect": kit.get("aspect"), "aspect_pick_rate": kit.get("pick_rate")}
    if kit["kit"] != "base":
        return None, dict(pooled, reason="the aspect is the kit")
    if not kit.get("aspect"):
        return None, dict(pooled, reason="no aspect in the record")
    if share < NOASPECT_ASPECT_SHARE:
        return None, dict(pooled, reason=f"aspect under {NOASPECT_ASPECT_SHARE:.0%} of games")
    if root is None:
        return None, dict(pooled, reason="no match store read")
    slug_ = god_slug(god_name)
    windows = ordered_windows(load_meta(root))
    games = load_god(root, slug_).get(windows[0], []) if windows else []
    games = [g for g in games if g.get("aspect") is None]
    roles = {}
    for g in games:
        roles[g.get("role")] = roles.get(g.get("role"), 0) + 1
    role = max(roles, key=lambda r: (roles[r], str(r))) if roles else None
    games = [g for g in games if g.get("role") == role]
    where = {"window": windows[0] if windows else None, "role": role, "matches": len(games)}
    if len(games) < NOASPECT_MIN_MATCHES:
        return None, dict(pooled, **where, reason=f"{len(games)} no-aspect games, under "
                          f"{NOASPECT_MIN_MATCHES}")
    by_slug = {god_slug(_fold(n)): n for n in items_by_name}
    n = len(games)
    slots = []
    for i in range(6):
        bought, won = {}, {}
        for g in games:
            items = g.get("items") or []
            name = by_slug.get(items[i]) if i < len(items) and items[i] else None
            if name:
                bought[name] = bought.get(name, 0) + 1
                won[name] = won.get(name, 0) + (g.get("placement") == 1)
        ranked = sorted(bought, key=lambda k: (-bought[k], k))[:4]
        if not ranked:
            continue
        rate = lambda k: {"name": k, "pick_rate": round(bought[k] / n, 3),
                          "win_rate": round(won[k] / bought[k], 3)}
        slots.append(dict(rate(ranked[0]), alternates=[rate(k) for k in ranked[1:]]))
    wins = sum(g.get("placement") == 1 for g in games)
    entry = {"source": "community", "slot_order": slots, "god_win_rate": round(wins / n, 3),
             "god_matches_played": n}
    return entry, dict(pooled, **where, kind="no aspect", reason=None)

if __name__ == "__main__":
    sys.exit(main())

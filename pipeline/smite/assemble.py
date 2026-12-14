"""Turn scored item rows into a suggested build: a constrained core plus a
situational-swap table. Greedy-with-rules, not optimization — transparent and
debuggable. vs_tag values match the viewer's archetype taxonomy so the existing
chip-highlighting works unchanged."""
from smite import scoring
from smite.efficiency import parse_stat_value, stat_key


def _amount(raw):
    """A stat's magnitude, percent sign or not. 0 when unparseable, so a
    malformed value can't silently look like a cap-filling contribution."""
    return parse_stat_value(raw) or 0.0


def _is_boots(item):
    return "Movement Speed" in (item.get("stats") or {})


def _is_sustain_item(item, tags):
    """Does this item count against the `max_lifesteal` cap?

    IT IS A SUSTAIN CAP, NOT A LIFESTEAL CAP, and the config key's name is the
    only thing here that says otherwise. Measured 2026-08-19: of 21 buildable
    items tagged `sustain`, THIRTEEN carry no Lifesteal stat at all — Sphere of
    Negation is a shield, Spirit Robe a heal-over-time, Chandra's Grace a regen
    aura. So the cap has always been counting them, on purpose: `assemble_core`
    documents "at most `max_lifesteal` lifesteal/sustain items" and
    `_weights.yaml` says "caps sustain items".

    Recorded because the name reads as a bug and is not one. Narrowing this to
    the Lifesteal stat would let a core stack three overlapping stay-alive
    items, which is the thing the cap exists to stop. The key itself is left
    named `max_lifesteal`: renaming it is ~50 mechanical sites across the
    weights, four modules and two test files, which is churn, not a fix.

    The live consequence is that a `sustain` TAG edit is a build change even
    when it is not a scoring change — adding the tag to Yogi's Necklace and
    Ethereal Staff moved 3 of 89 Conquest cores while moving coverage 0.0pp."""
    stats = item.get("stats") or {}
    return "sustain" in (tags or []) or any("Lifesteal" in s for s in stats)


def coherence_multiplier(item, core_totals, stat_reference, strength):
    """How much of this item's stat line is still worth buying, given what the
    core already holds. 1.0 = nothing here is duplicated; lower = more of it is.

    This is the only place the recommender scores a build rather than an item.
    Every other signal — efficiency, win, pick, fit — is computed for one item
    against one god and knows nothing about the other five slots, so the core
    was six independent arg-maxes and the sixth pick could not tell that the
    first five had already bought its whole stat line. Measured on the shipped
    builds: Anubis's core carried Penetration on 6 slots of 6 where his own
    playerbase carries it on 4, and Cernunnos — whose community build is a
    basic-attack carry, Attack Speed on 5 slots — was handed 4 Penetration
    items and one Attack Speed.

    Diminishing returns, not a cap. `stat_caps` in `assemble_core` is the hard
    version of this idea and it was measured to change 0 of 261 cores, because
    a hard cap only fires when a stat is *completely* wasted and no real build
    gets there. The soft version fires where the waste actually happens: the
    third Penetration item is not worthless, it is just worth less than the
    first, and that is enough to lose a slot to an item bringing something new.

    Each stat is measured in typical rolls of itself — `scoring.stat_reference`
    gives the pool median, so 250 Health and 40 Strength are commensurable —
    and weighted by how much of the item that stat IS, so a token 5 Strength
    on a protection item cannot drag the whole item's verdict. `strength` 0
    makes this a no-op, which is what keeps it tunable rather than baked in."""
    stats = item.get("stats") or {}
    weighted, total = 0.0, 0.0
    for stat, raw in stats.items():
        amount = _amount(raw)
        if not amount:
            continue
        # A stat with no reference is one no other item carries; treat this
        # item as its own yardstick rather than skipping it, so a unique stat
        # counts as exactly one roll instead of silently weighing nothing.
        ref = stat_reference.get(stat) or amount
        share = amount / ref
        held = core_totals.get(stat, 0.0) / ref
        weighted += share * (1.0 / (1.0 + held))
        total += share
    if not total:
        return 1.0
    return (1.0 - strength) + strength * (weighted / total)


def time_value_multiplier(item_cost, gold_before, economy):
    """How much of the match's SCORING WINDOW this item is actually active for.

    The recommender builds one shape of core for every mode. Measured across the
    shipped builds it costs 15,545g in Arena, 15,452g in Joust and 15,472g in
    Conquest - the same build for a 17-minute ticket race and a 35-minute Titan
    push. This is the term that tells them apart.

    IT IS NOT ABOUT AFFORDING THE ITEMS. That was the obvious theory and the
    numbers refute it: gold income scales with match length, so the FRACTION of
    the match spent at each item count is near-identical everywhere (62% / 62%
    / 61% of the match at three items or fewer). Arena's documented 15 gold/sec
    spooling alone funds the entire core by ~16 minutes of a 15-20 minute match,
    before a single kill. You finish six items in every mode.

    IT IS ABOUT WHEN THE GAME IS SCORED.

      Arena  500 tickets falling from 0:00. Every kill and every minion pushed
             scores immediately, so value accrues UNIFORMLY across the match.
             A sixth item bought at minute 16 of 17 is present for almost none
             of the scoring.
      Joust  a Titan, like Conquest - the win happens at the end, so late items
             keep most of their worth. Faster than Conquest, and its income is
             only 90% spooled (the rest is farm, so a losing player may never
             reach six), which is why it decays a little rather than not at all.
      Conquest  the Titan cannot fall early. The sixth item is present for the
             fight that ends the game and is worth full value. No decay.

    `uniformity` is that axis, 0 = purely endgame, 1 = purely uniform. The
    weight is item-specific through COST: an expensive item completes later, so
    it is active for less of the window. That produces a preference for earlier
    power without ever asserting "cheap is good", which the economy data does
    not support.

    Every number lives in `modes.<mode>.economy` in _weights.yaml with its
    source and evidence tier. Returns 1.0 - a no-op - when a mode has no
    economy block, so a mode nobody has researched is left alone.
    """
    if not economy:
        return 1.0
    gpm = economy.get("gold_per_min") or 0
    minutes = economy.get("match_minutes") or 0
    uniformity = economy.get("uniformity", 0.0)
    if gpm <= 0 or minutes <= 0 or uniformity <= 0:
        return 1.0
    finish_gold = gold_before + (item_cost or 0)
    completed_at = max(0.0, (finish_gold - economy.get("start_gold", 0)) / gpm)
    active = max(0.0, 1.0 - completed_at / minutes)
    return (1.0 - uniformity) + uniformity * active


def conversion_score_bonus(item, core_totals, reference, gold_values, span):
    """Score delta for a converter, given what the core ACTUALLY feeds it.

    `price_conversions` values these items against a typical build, which is
    one pass and has no fixed point to converge — see
    `passives.conversion_grants`. The cost of that safety is that a build which
    is NOT typical is priced as if it were: Transcendence gets 3% of a median
    500 mana where Ullr's own community build carries 1,550, and Book of Thoth
    reaches 0 model cores against 22 community builds.

    This is the correction, applied against the core being assembled. It does
    NOT refit the gold model: prices are a property of the game, not of one
    god's build, so the fitted values stand and only the item's own residual
    moves. `efficiency_scores` carries `span` for exactly this — score is
    `(hi - residual) / span`, so a gold delta divides straight into a score
    delta.

    Symmetric on purpose. A converter in a build that feeds it LESS than the
    reference is marked down, not merely left alone; otherwise this is a
    one-way ratchet that only ever argues for more converters.
    """
    from smite import passives
    if not reference or not gold_values or not span:
        return 0.0
    # Asked for EVERY candidate at every slot of every pass, and 222 of the 226
    # items convert nothing — so the cheap cached lookup comes first and the two
    # dict comprehensions below only run for the four that matter. Without this
    # `calibrate` spent most of its time building stat maps to multiply by zero.
    rules = passives.stat_conversions(item)
    if not rules:
        return 0.0
    carried = {stat_key(name, raw) for name, raw in (item.get("stats") or {}).items()
               if parse_stat_value(raw) is not None}
    own = {k: parse_stat_value(v) or 0.0 for k, v in (item.get("stats") or {}).items()}
    delta_gold = 0.0
    for source, rate, per_unit in rules:
        # The item is not in the core yet, so its own contribution to the
        # source stat is added — you own it the moment you buy it.
        actual = core_totals.get(source, 0.0) + own.get(source, 0.0)
        extra = (actual - reference.get(source, 0.0)) * rate
        for stat, per in per_unit.items():
            # Same amplify-only rule the reference pricing uses; see
            # `passives.conversion_grants`.
            if stat not in carried:
                continue
            delta_gold += extra * per * gold_values.get(stat, 0.0)
    # A negative residual is a bargain, so a POSITIVE gold delta raises score.
    return delta_gold / span


def cap_overflow_penalty(item, capped_totals, stat_caps, gold_values, span):
    """Score charged for the part of this item's stat line the cap will eat.

    THE HALF `stat_caps` CANNOT EXPRESS. `_capped_out` is a reject rule, so it
    can only say "this whole item is dead weight" — and no penetration item in
    the pool is pure penetration, so it never fires on the one cap real builds
    actually reach. Measured 2026-08-21 over 2423 suggested build entries:
    percentage penetration overshoots its cap in 47 of them and sits exactly on
    it in 59 more, peaking at 45% against a cap of 40, while Tenacity (15 of
    50), Plating (25 of 35), Dampening (5 of 35) and flat Penetration (40 of
    50) are nowhere near theirs. Widening the reject rule to fire on partial
    waste would throw away the Intelligence to save the penetration, which is
    the worse error; see `assemble_core`.

    So the waste is PRICED instead. For each capped stat the candidate carries,
    only the points past the remaining headroom are charged, at the same gold
    the regression already pays for that stat, converted to a score delta by
    `span` exactly as `conversion_score_bonus` does. Everything else about the
    item is untouched: an uncapped stat is never read here, so an item whose
    penetration is dead keeps every gold of its Intelligence.

    IT IS DELIBERATELY NOT PRECISE IN THE CAP VALUE. `stat_caps` records 40%/50
    as INFERRED and the weakest pair of numbers in _weights.yaml — no SMITE 2
    source states either, and they trace to pre-2023 SMITE 1 material that
    SMITE 1 itself superseded (40% -> 32%). The charge is
    `max(0, amount - headroom) x price`, piecewise-linear and CONTINUOUS in the
    cap, so a wrong cap moves a kink rather than switching a mechanism on or
    off. A reject rule is a step function of the same number and would not
    degrade that way.

    It is also charged only against the STAT LINE. Titan's Bane, Obsidian Shard
    and Dominance carry "This effect ignores the Penetration cap", but that
    exempts the +20% their PASSIVE grants on cast or on hit, not the 20% in
    `stats` — which is cap-bound like any other, and is the only half this
    model prices at all (`efficiency.PRICE_PASSIVES` is off).

    Keys are `efficiency.stat_key`, so `Penetration %` and `Penetration` hold
    separate budgets and separate prices — 52.6 and 33.2 gold a point on the
    shipped fit, which is most of why summing them would be a units error
    rather than a rounding one.

    WHAT IT ACTUALLY DID, at the shipped strength of 1.0: over-cap builds 47 ->
    29 of 2423, leakage-free coverage **identical to control on both splits**
    (37.7% at eff 0.70, 38.4% at eff 0.45, against a 5.7% random-core
    baseline), and 19 cores changed. Sixteen of the nineteen are `anti-tank`,
    the flavor that stacks penetration, and the dominant swap is Spear of the
    Magus -> Doom Orb — trading 10 PERCENTAGE penetration the cap would eat for
    10 FLAT penetration whose own cap is at 40 of 50. It keeps the penetration
    and buys the kind that still works, which is the behaviour a reject rule
    could not have produced. Symptom A's lift is untouched: 4-stat items take
    53.0% -> 53.2% of all build slots, so the saturation charge does not
    amplify the multi-stat preference the way a general concave curve would
    (STATE.md 4.11). The sweep, and what happens if the cap is 32 instead of
    40, are under `cap_overflow` in _weights.yaml.

    Returns a non-negative score to SUBTRACT, and 0.0 whenever any of the caps,
    the prices or the span are missing — a charge computed against a guessed
    span is worse than no charge.
    """
    if not stat_caps or not gold_values or not span:
        return 0.0
    wasted_gold = 0.0
    for stat, raw in (item.get("stats") or {}).items():
        key = stat_key(stat, raw)
        cap = stat_caps.get(key)
        if cap is None:
            continue
        amount = _amount(raw)
        if not amount:
            continue
        headroom = max(0.0, cap - capped_totals.get(key, 0.0))
        wasted = max(0.0, amount - headroom)
        wasted_gold += wasted * gold_values.get(key, 0.0)
    return wasted_gold / span


def assemble_core(rows, items_by_name, n=6, max_lifesteal=1, require=None,
                  stat_caps=None, coherence=0.0, stat_reference=None, economy=None,
                  conversion=None, cap_overflow=None, seed_totals=None,
                  score_key="total"):
    """Highest-total items filling n slots: at most one boots, at most
    `max_lifesteal` lifesteal/sustain items, no duplicates. rows must be
    pre-sorted by -total (score_god_items already does). When `require`
    {stat, min} is given, the core is seeded with the top-scored items carrying
    that stat (up to `min`, honoring the same rules) before filling by score.
    `require.any_item` [names] seeds the top-scored ONE of those items first,
    and it counts toward `min` if it carries `stat`.

    `stat_caps` {stat: cap} refuses an item whose only contribution is a stat
    the core has already capped out. Keys carry the same unit-aware identity as
    `efficiency.stat_key`, so `Penetration %` and `Penetration` hold separate
    budgets — see `_capped_out`. The gold model can't see any of this: no
    single item comes close to a cap, so pricing a point linearly is right at
    the item level and only wrong once they stack.

    Deliberately narrow: it fires only when the whole contribution is wasted.
    An item that would take Tenacity from 45 to 60 still buys the 5 points
    that fit, and refusing it would be a worse error than allowing the overflow.

    IT STILL CHANGES NOTHING, AND THE REASON IS NOT THE ONE PREVIOUSLY RECORDED
    HERE. Re-measured 2026-08-21 with the full cap list from the SMITE 2 wiki
    (`stat_caps` in _weights.yaml carries the sources and tiers), rebuilding
    every god x mode x flavor entry with the caps on and off: **0 of 2237
    cores differ**, the same answer the three-stat list gave. But the two
    halves of that null are different facts and only one of them was true
    before:

      stat            cap   peak reached   cores over cap   (of 2423)
      Tenacity         50            15                 0
      Plating          35            25                 0
      Dampening        35             5                 0
      Penetration      50            40                 0
      Penetration %    40            45                47

    For the first four the original conclusion holds — real cores are nowhere
    near those caps, and the rule is a guard against a future patch. For
    PERCENTAGE PENETRATION it does not: 47 cores overshoot the cap today and
    59 more sit exactly on it, so the waste is real and present. The rule
    cannot touch it, because `_capped_out` requires that EVERY stat an item
    carries be capped, and no penetration item in the pool is pure penetration
    — the worst case (Agni, arena, anti-tank, 45%) is four items each carrying
    Intelligence, Health, Mana or Lifesteal alongside their penetration.

    So a pure reject rule is structurally incapable of expressing the mechanic
    it exists for: "this item's penetration is wasted, its Intelligence is
    not". `cap_overflow` is the shape that can, and it is the one that ships
    for percentage penetration; see `cap_overflow_penalty` for its numbers.
    This rule is kept underneath it as the degenerate guard — it still answers
    the case where an item is ENTIRELY dead weight, which a charge can only
    make expensive and never refuse. Do not read it as load-bearing.
    """
    core, used = [], set()
    have_boots = [False]
    lifesteal_count = [0]
    capped_totals = {}
    # Every stat the core holds so far, for `coherence_multiplier`. Separate
    # from `capped_totals`, which only tracks the handful of stats with real
    # in-game caps.
    core_totals = {}
    # Gold committed so far, so `time_value_multiplier` knows when the next
    # purchase actually completes.
    spent = [0]
    _row_tags = {r["item"]: r.get("tags") for r in rows}
    stat_reference = stat_reference or {}

    def _capped_out(item):
        """True when the item has nothing left to offer: every stat it carries
        is a capped one, and all of them are already maxed.

        The "every stat" half matters. An item bringing maxed Tenacity *and*
        40 Strength is not dead weight — the Tenacity is wasted but the item
        is not, and rejecting it would lose the Strength to save nothing. It is
        also the reason this guard never fires on penetration; see
        `assemble_core` for that measurement.

        Stats are keyed by `stat_key`, not by name. `Penetration: 20%` and
        `Penetration: 10` arrive under one key and `_amount` strips the sign
        that told them apart, so a shared budget would mix a percentage with a
        flat amount — against a 300-protection target those are worth 30 and
        10. The gold regression already separates them for exactly this
        reason; the caps have to agree or the two halves of the model disagree
        about what an item sells."""
        stats = item.get("stats") or {}
        if not stats or not stat_caps:
            return False
        keys = [stat_key(s, raw) for s, raw in stats.items()]
        if any(k not in stat_caps for k in keys):
            return False                      # carries something uncapped
        return all(capped_totals.get(k, 0.0) >= stat_caps[k] for k in keys)

    def _try_add(name):
        if name in used or len(core) >= n:
            return False
        item = items_by_name.get(name, {})
        if _is_boots(item):
            if have_boots[0]:
                return False
        is_ls = _is_sustain_item(item, _row_tags.get(name))
        if is_ls and lifesteal_count[0] >= max_lifesteal:
            return False
        if _capped_out(item):
            return False
        # Every guard has passed — only now record the item's effects, so a
        # rejected candidate can't leave the boots flag or a stat total set.
        if _is_boots(item):
            have_boots[0] = True
        if is_ls:
            lifesteal_count[0] += 1
        # Walk the ITEM's stats rather than the cap keys: a cap on
        # `Penetration %` is never found by `stats.get("Penetration %")`,
        # because the unit lives in the value, not the name.
        if stat_caps:
            for stat, raw in (item.get("stats") or {}).items():
                key = stat_key(stat, raw)
                if key in stat_caps and raw:
                    capped_totals[key] = capped_totals.get(key, 0.0) + _amount(raw)
        for stat, raw in (item.get("stats") or {}).items():
            core_totals[stat] = core_totals.get(stat, 0.0) + _amount(raw)
        spent[0] += item.get("cost") or 0
        core.append(name)
        used.add(name)
        return True

    if require and require.get("any_item"):
        # The flavor's DEFINING item: a mana-stack build is a converter plus the
        # mana it converts, and without one it is a pile of mana that turns
        # into nothing. `scoring.eligible_flavors`' `requires_item` only gates
        # the god's POOL, so until 2026-11-04 111 of 219 mana-stack builds
        # shipped holding neither Transcendence nor Book of Thoth (STATE.md §5
        # recorded 109 before this PR's other two changes)
        # — the gold model under-prices stacking items, so the converter lost
        # on score. Seed the best-ranked one the god can buy, first.
        wanted = set(require["any_item"])
        for r in rows:
            if r["item"] in wanted and _try_add(r["item"]):
                break

    if require and require.get("stat"):
        stat, need = require.get("stat"), require.get("min", 0)
        # An item already seeded above counts toward the stat's minimum.
        seeded = sum(1 for name in core
                     if stat in (items_by_name.get(name, {}).get("stats") or {}))
        for r in rows:
            if seeded >= need:
                break
            item = items_by_name.get(r["item"], {})
            if stat in (item.get("stats") or {}) and _try_add(r["item"]):
                seeded += 1

    # Stat totals carried in from a previous pass, so a converter can be
    # valued against the build it will actually end up in rather than only
    # against what happens to precede it in this pass's greedy order.
    if seed_totals:
        core_totals.update(seed_totals)

    if not coherence and not economy and not conversion and not cap_overflow:
        # The original path, kept exactly: rows arrive pre-sorted, so walking
        # them once IS picking the best remaining item every time.
        for r in rows:
            if len(core) >= n:
                break
            _try_add(r["item"])
        return core

    # With coherence, a mode economy or a cap charge on, an item's worth
    # depends on what is already in the core — its stat overlap, the gold
    # already committed ahead of it, the cap headroom it has left — so the
    # ranking is no longer fixed and has to be recomputed each slot. Ties fall back to the row order, which is the score order, so
    # this degrades to the loop above as the multipliers flatten.
    remaining = [r for r in rows if r["item"] not in used]
    while len(core) < n and remaining:
        best_index = None
        best_score = None
        for index, r in enumerate(remaining):
            item = items_by_name.get(r["item"], {})
            # `score_key`, not always "total". The `model` archetype hands in
            # rows sorted by QUALITY — efficiency and fit only, the build the
            # model would pick if it had never seen a win rate — and the walk
            # path honours that ordering for free because it never re-ranks.
            # This path does re-rank, so reading "total" here put win and pick
            # straight back into the one build whose entire point is that they
            # are absent. It shipped that way for Joust and Arena the moment
            # `economy` turned this path on, and stayed invisible only because
            # those modes zero win and pick anyway.
            score = r.get(score_key, r["total"])
            if coherence:
                score *= coherence_multiplier(item, core_totals, stat_reference,
                                              coherence)
            if economy:
                score *= time_value_multiplier(item.get("cost"), spent[0], economy)
            if conversion:
                score += conversion["weight"] * conversion_score_bonus(
                    item, core_totals, conversion["reference"],
                    conversion["gold_values"], conversion["span"])
            if cap_overflow:
                # Subtracted, and read against `capped_totals` rather than
                # `core_totals`: the budget is per unit-aware cap key, which is
                # the distinction `Penetration %` and `Penetration` need and
                # the plain stat totals have already thrown away.
                score -= cap_overflow["weight"] * cap_overflow_penalty(
                    item, capped_totals, stat_caps, cap_overflow["gold_values"],
                    cap_overflow["span"])
            if best_score is None or score > best_score:
                best_index, best_score = index, score
        r = remaining.pop(best_index)
        # A rejected candidate is dropped, not retried: every guard here is
        # monotone (boots taken, lifesteal spent, stat capped), so nothing that
        # fails now can start passing once the core has grown.
        _try_add(r["item"])
    return core


def assemble_core_converged(rows, items_by_name, passes=2, **kwargs):
    """`assemble_core`, re-run until the core it produces stops changing.

    Only meaningful with `conversion`. Pass one prices a converter against a
    TYPICAL build; every pass after prices it against the core pass one
    actually produced, which is the whole point — Transcendence is worth 3% of
    500 mana in the abstract and 3% of 1,550 in the build its own players run.

    IT MAY NOT CONVERGE, and that is why this is a loop with a cap rather than
    a recursion. Adding Transcendence raises the value of mana, which pulls in
    more mana items, which raises Transcendence again; the fixed point can be a
    two-cycle instead of a point. Every core seen is remembered, so a repeat is
    detected as an oscillation and the FIRST core is returned — the
    conservative one, priced against a typical build, which is the answer that
    does not depend on which half of the cycle the loop happened to stop on.

    Returns (core, info) where info records passes run and whether it settled,
    so a caller can report the oscillation instead of hiding it.
    """
    core = assemble_core(rows, items_by_name, **kwargs)
    if not kwargs.get("conversion") or passes < 2:
        return core, {"passes": 1, "converged": True, "oscillated": False}

    first = list(core)
    seen = [frozenset(core)]
    for index in range(2, passes + 1):
        totals = {}
        for name in core:
            for stat, raw in (items_by_name.get(name, {}).get("stats") or {}).items():
                totals[stat] = totals.get(stat, 0.0) + _amount(raw)
        nxt = assemble_core(rows, items_by_name, seed_totals=totals, **kwargs)
        key = frozenset(nxt)
        if key == seen[-1]:
            return nxt, {"passes": index, "converged": True, "oscillated": False}
        if key in seen:
            return first, {"passes": index, "converged": False, "oscillated": True}
        seen.append(key)
        core = nxt
    return first, {"passes": passes, "converged": False, "oscillated": False}


def build_order(core, items_by_name, tags_map, weights, positions=None):
    """Recommended purchase order for a core.

    TWO SIGNALS, AND ONLY ONE OF THEM IS EVIDENCE. The heuristic is
    `default_stage + sum(tag_stage for the item's tags) + cost*cost_weight`,
    sorted ascending (ties: cost, then name) — that is where this function
    started and it is still the whole answer for any item the community has no
    positional record of. `positions` is `scoring.slot_positions` for THIS
    build group's own community record: `{item -> (centroid_slot, mass)}`,
    slot-reach corrected, i.e. which slot this god's players actually buy the
    item in.

    THE DOCSTRING THIS REPLACES SAID "we have no real build-path data" AND
    THAT WAS FALSE for as long as the scrape has returned per-slot
    distributions. It is worth saying plainly, because the sentence is why
    nobody looked: the data was in `slot_order` the whole time and
    `build_index.popular_items` flattened it away before anything downstream
    could see it.

    THE BLEND. Both quantities are already on the same clock — "which of the
    six slots" — so the heuristic's own RANK is what the community's centroid
    is mixed with, and no scale constant is invented:

        key = (1 - w) * heuristic_rank + w * centroid,
        w   = community_weight * min(1.0, mass)

    The `min(1.0, mass)` damping is the confidence and is not a free
    parameter: an item three players tried carries mass ~0.05 and moves
    essentially nothing, an item the community reliably buys carries mass near
    or above 1.0 and moves to its own centroid. The clamp is `lookup_rates`'
    convention, for `lookup_rates`' reason.

    AT `community_weight: 0.0` THIS IS EXACTLY THE OLD FUNCTION, by returning
    the heuristic list itself rather than by arithmetic that happens to agree
    (§4.10 in docs/STATE.md is what happens when a strength is applied where
    nothing reads it). `positions=None` — which is every Joust and Arena build,
    because neither mode has a community record and Conquest's is evidence
    about a different game — is the same path.

    WHAT THIS DOES NOT CLAIM. Ordering by the community's record is agreement
    with observed play, never a claim about outcomes: no instrument in this
    repo can say a buy order is good (`calibrate` measures membership and is
    blind to order; `build_quality` evaluates a finished six-item build at
    level 20 and is blind to order). `smite.order_agreement` is the
    measurement that ships with it and says so on every path out."""
    cfg = (weights or {}).get("build_order") or {}
    default_stage = cfg.get("default_stage", 0)
    cost_weight = cfg.get("cost_weight", 0)
    tag_stage = cfg.get("tag_stage") or {}

    def stage(name):
        item = items_by_name.get(name, {})
        tags = tags_map.get(name) or []
        s = default_stage + sum(tag_stage.get(t, 0) for t in tags)
        cost = item.get("cost") or 0
        return (s + cost * cost_weight, cost, name)

    heuristic = sorted(core, key=stage)
    strength = cfg.get("community_weight", 0.0)
    if not strength or not positions:
        return heuristic

    rank = {name: index for index, name in enumerate(heuristic, start=1)}

    def key(name):
        centroid, mass = positions.get(name, (None, 0.0))
        if centroid is None:
            return (rank[name], rank[name])
        share = strength * min(1.0, mass)
        return ((1 - share) * rank[name] + share * centroid, rank[name])

    return sorted(heuristic, key=key)


def community_ordered(core, positions, weights=None):
    """The subset of `core` whose position `build_order` actually took from the
    community record rather than from the heuristic — stamped on the build so
    the page can say how many of the six are evidence-backed instead of
    letting the reader assume all six are. Empty for every Joust and Arena
    build, which is the honest answer there and not a missing feature.

    It reads the same `community_weight` `build_order` does, so at 0.0 it is
    empty even where a record exists: the claim is "this position came from
    the record", and at 0.0 no position did. Without that gate the flag's
    no-op would stop being one — the order would be unchanged and the build
    would still carry a provenance list naming items nothing had used."""
    if not (weights or {}).get("build_order", {}).get("community_weight", 0.0):
        return []
    return [name for name in core if name in (positions or {})]


def flex_slots(core, rows, count=2):
    """The `count` least-essential core items — the lowest-scored ones (rows are
    score-descending, so the core's score order is its order in `rows`). Returns
    a subset of `core`."""
    order = [r["item"] for r in rows if r["item"] in set(core)]
    n = min(count, len(order))
    return order[-n:] if n else []


# (vs_tag, needed_tag, protection_stat, human label). protection_stat is used
# instead of a tag for the burst situations (protections are a stat, not a
# passive effect).
_SITUATIONS = [
    ("heavy_cc", "cc-immunity", None, "CC-immunity / cleanse"),
    ("magic_heavy", None, "Magical Protection", "magical protection"),
    ("physical_heavy", None, "Physical Protection", "physical protection"),
    ("sustain", "anti-heal", None, "anti-heal"),
]


def _item_qualifies(name, items_by_name, tags_map, needed_tag, prot_stat, row_tags=None):
    item = items_by_name.get(name, {})
    item_tags = tags_map.get(name) or row_tags or []
    if needed_tag and needed_tag in item_tags:
        return True
    if prot_stat and parse_stat_value((item.get("stats") or {}).get(prot_stat)) is not None:
        return True
    return False


def situational_swaps(rows, items_by_name, tags_map, core=None):
    """For each matchup situation, the best item to bring IN that isn't already
    in the core (and isn't already claimed by an earlier situation, so the four
    rows don't all collapse to the same item). A swap you already build isn't a
    swap — if the core already contains a qualifying item, the row says so
    instead of telling you to add what you have; if the pool has none at all,
    the row says that. vs_tag values match the viewer's archetype taxonomy."""
    core = list(core or [])
    core_set = set(core)
    chosen = set()
    table = []
    for vs_tag, needed_tag, prot_stat, label in _SITUATIONS:
        pick = None
        for r in rows:
            name = r["item"]
            if name in core_set or name in chosen:
                continue
            if _item_qualifies(name, items_by_name, tags_map, needed_tag, prot_stat, r.get("tags")):
                pick = name
                break
        if pick:
            chosen.add(pick)
            table.append({"vs_tag": vs_tag, "swap": f"{pick} — {label}", "swap_item": pick})
            continue
        covered = next((n for n in core
                        if _item_qualifies(n, items_by_name, tags_map, needed_tag, prot_stat)), None)
        if covered:
            table.append({"vs_tag": vs_tag, "swap": f"core already covers {label} ({covered})", "swap_item": None})
        else:
            table.append({"vs_tag": vs_tag, "swap": f"(no {label} available in pool)", "swap_item": None})
    return table

def conversion_args(weights, eff_scores, gold_values, *, signals):
    """The `conversion` context for `assemble_core`, or {} when off.

    Built in one place so every caller values a converter identically. The
    weight is the EFFICIENCY signal's own weight: this adjusts an item's
    efficiency score, so it enters the blended total exactly as efficiency
    does, rather than as a free-floating bonus with its own scale.

    `signals` is the RESOLVED profile's (`scoring.resolve_profile(...)
    ["signals"]`), required and keyword-only. Until 2026-11-04 this read
    `weights["signals"]` — the base, i.e. Conquest's 0.35 — so Joust and Arena,
    whose modes set efficiency to 0.5, priced conversions and cap overflow at
    Conquest's scale. The model audit's sensitivity sweep found it (PR #96,
    finding 4): 11 base-kit builds, 4 verdicts. Nothing defaults, so a caller
    that forgets the profile fails instead of leaking."""
    w = weights or {}
    if not (w.get("price_conversions") and w.get("conversion_passes", 1) > 1):
        return {}
    span = next((v.get("span") for v in eff_scores.values() if v.get("span")), None)
    if not span:
        return {}
    return {"conversion": {
        "reference": dict(w.get("conversion_reference") or {}),
        "gold_values": gold_values,
        "span": span,
        "weight": float(signals["efficiency"]),
    }}


def quality_signals(signals, share=None):
    """The signal weights `quality` actually applies, for the `model` path.

    `scoring.signal_score` computes `quality` as (eff·e + fit·f)/(eff + fit),
    so efficiency enters the model's ranking at eff/(eff + fit), not at eff.
    `conversion_args` and `overflow_args` add an adjustment ON THE EFFICIENCY
    SCALE, so the model path must hand them THIS, or the adjustment enters at
    the wrong scale against everything it competes with.

    In Joust and Arena eff + fit = 1.0 and this is the identity. In Conquest
    (0.35 / 0.15) efficiency enters `quality` at 0.70, and until 2026-11-04 the
    model build's conversion bonus and cap-overflow charge were weighted 0.35:
    half. The same leak PR #97 fixed for Joust and Arena (`signals=` on those
    two helpers), one archetype over — STATE.md §5.

    `share`, when given, is `scoring.quality_efficiency_share(weights)`: the
    split `quality` was actually computed at. Pass it whenever `weights` sets
    `quality_efficiency_share`, or the adjustment and the ranking disagree
    about scale again (2026-12-14)."""
    if share is None:
        eff, fit = float(signals["efficiency"]), float(signals["fit"])
        share = eff / ((eff + fit) or 1.0)
    return {**signals, "efficiency": float(share), "fit": 1.0 - float(share),
            "win": 0.0, "pick": 0.0}


def overflow_args(weights, eff_scores, gold_values, *, signals):
    """The `cap_overflow` context for `assemble_core`, or {} when off.

    Mirrors `conversion_args` deliberately, including the weight: this marks an
    item's EFFICIENCY down for stats it cannot use, so it enters the blended
    total exactly as efficiency does rather than as a free-floating penalty
    with its own scale. `cap_overflow` in _weights.yaml is then a 0-1 strength
    on top of that, and 0 is a true no-op. `signals` is the resolved mode
    profile's, for the reason `conversion_args` gives.

    Returns {} when the pool produced no `span`, so the charge is never divided
    by a guess."""
    w = weights or {}
    strength = float(w.get("cap_overflow") or 0.0)
    if not strength:
        return {}
    span = next((v.get("span") for v in (eff_scores or {}).values() if v.get("span")), None)
    if not span:
        return {}
    return {"cap_overflow": {
        "gold_values": gold_values,
        "span": span,
        "weight": strength * float(signals["efficiency"]),
    }}


def coherence_args(items, weights):
    """The `coherence` / `stat_reference` pair for `assemble.assemble_core`.

    Both callers need them and both must agree: the strength is a single
    tunable in _weights.yaml, and the reference magnitudes must be measured
    over the SAME item pool every time or the same build assembles differently
    depending on who asked for it."""
    strength = (weights or {}).get("coherence", 0.0)
    if not strength:
        return {}
    return {"coherence": strength, "stat_reference": scoring.stat_reference(items)}

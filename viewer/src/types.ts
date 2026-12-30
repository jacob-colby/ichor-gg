export interface StatValue {
  base: number;
  per_level: number;
}

export interface Ability {
  slot: string;
  name: string;
  cooldown?: number[];
  cost?: number[];
  description?: string;
  details?: string[];
}

export interface Aspect {
  name: string;
  kit_changes: string;
}

/** Emitted by pipeline/smite/abilities.py (Task P1) — a derived, not scraped,
 * 20-level upgrade order. Absent for stance gods with no levelable abilities
 * (Artio, Merlin, Ullr) — the UI must hide the section, not placeholder it. */
export interface AbilityOrder {
  order: string[];
  summary: { max_order: string[]; ult_levels: number[] };
}

export interface God {
  type: string;
  name: string;
  pantheon: string;
  role: string;
  specializations: string[];
  damage_type: string;
  release_date: string;
  base_stats: Record<string, StatValue>;
  abilities: Ability[];
  aspects: Aspect[];
  source_url: string;
  last_verified: string;
  ability_order?: AbilityOrder;
  /** Counts of what this god's kit does TO you, read off the ability text by
   *  pipeline/smite/threat_kit.py. Optional: an index built before it shipped
   *  simply falls back to the role labels. */
  threat_kit?: { hard_cc: number; slow: number; heal: number; shield: number; wall: number };
  /** 0..1 — how much this god's own archetype wants protections, from the same
   *  role map that governs fit. Scales the draft's DEFENSIVE stat bonuses so a
   *  magical enemy comp does not answer "become tankier" to a Hunter. */
  defense_affinity?: number;
}

export interface Item {
  type: string;
  name: string;
  tier: number | string;
  cost: number;
  /** The one god who can buy this, for a `God Specific` item — Ratatoskr's
   *  three acorns and Aladdin's Genie's Lamp today.
   *
   *  It has always been in index.json and was never declared here, so the
   *  viewer had no way to say that an item on a build is unbuyable for every
   *  other god in the game. `scoring.is_buildable` enforces exactly that on the
   *  pipeline side; this is the same fact, made sayable on the surface. */
  god?: string;
  stats: Record<string, string>;
  passive: string;
  /** The passive catalogue has not classified this passive yet: the item was
   *  added unattended from the wiki (`smite.new_entities`) and the model values
   *  it on its stat line alone. Absent on every catalogued item. */
  passive_uncatalogued?: boolean;
  builds_from: string[];
  builds_into: string[];
  source_url: string;
  last_verified: string;
  effect_tags?: string[];
  efficiency_tier?: string | null;
  /** The gold-value model's working, not just its verdict. Null for items
   * outside the scored pool: non-numeric cost, tier-1 starters (passive-priced,
   * so they sit out the regression), and statless items, whose "residual" is
   * just their cost against the intercept and means nothing at all.
   * `cost - predicted_cost === residual` holds exactly. */
  efficiency?: {
    /** What the item's stats are worth at the fitted per-stat gold prices. */
    predicted_cost: number;
    /** actual - predicted. Negative = underpriced. */
    residual: number;
    /** Min-max normalised value across the scored set, 1 = best value. */
    score: number;
    /** Whether this price belongs on a ranking against every other item.
     *  False for god-specific items: the number is real, but only one god can
     *  act on it, so it sorts with its own kind rather than heading the board. */
    comparable?: boolean;
    /** `{column: amount}` the fit credits BEYOND the printed stats — an
     *  Adaptive Stat's Strength, a conversion's Intelligence, Deathbringer's
     *  crit as chance, a simulated passive's damage or effective health
     *  (`efficiency.passive_columns`). Priced at the same `item_gold_values`,
     *  so the receipt closes only if it lists these too. Absent when none. */
    priced_passive?: Record<string, number>;
  } | null;
  /** Community record. `matches` is the item's own denominator from the god
   *  index; `gods` is the legacy fallback (a count of builds listing it, not
   *  a sample size). Exactly one of them is present. */
  meta?: { win_avg: number; matches?: number; matches_won?: number; gods?: number };
}

export interface CommunitySlotEntry {
  name: string;
  pick_rate: number;
  win_rate: number;
  alternates?: { name: string; pick_rate: number; win_rate: number }[];
}

export type SlotEntry = string | CommunitySlotEntry;

export interface SituationalSwap {
  vs_tag: string;
  swap: string;
  swap_item?: string | null;
}

/** Emitted by build_index (Task P2) on the community entry — every item this
 * god's playerbase actually buys, deduped across slots (highest pick_rate
 * wins) and sorted pick-rate descending. Distinct from slot_order, which is
 * the ordered build; this is the "what do people buy" list. Absent/empty for
 * gods with no community data. */
export interface PopularItem {
  name: string;
  pick_rate: number;
  win_rate: number;
}

/** The starter stamped on a build: a purchase PATH, base and its one upgrade.
 *
 *  `basis: "community"` is the most-picked path in this god's record
 *  (`scoring.pick_starter`), and carries the WHOLE path's record: `pick_rate`
 *  is the two ends summed — each player is counted once, holding one end — and
 *  `win_rate` their pick-weighted mean. `basis: "rule"` is the role table's
 *  fallback and carries no rates. A pair saved from the build editor, or one
 *  from an index older than the stamp, carries only `base` and `upgrade`; read
 *  the share through `lib/starters.starterShare`, which covers all three. */
export interface StarterStamp {
  base: string;
  upgrade: string;
  basis?: "community" | "rule";
  pick_rate?: number;
  win_rate?: number;
  /** `pick_rate x god_matches_played`, an estimate; null without a match count. */
  matches?: number | null;
  /** The mode whose record this is, when it is not this note's (Joust, Arena). */
  borrowed_from?: string;
}

export interface CommunityBuildEntry {
  source: "community";
  aspect: string | null;
  aspect_pick_rate: number | null;
  aspect_win_rate: number | null;
  slot_order: CommunitySlotEntry[];
  /** What this god's players actually open with, top 3 by pick rate. Distinct
   *  from `starter`, which is a role RULE from _weights.yaml and so gives every
   *  Carry the same opener regardless of what Carry players bought. */
  community_starters?: PopularItem[];
  /** EVERY starter tile in the record, not the top 3: what a path's share is
   *  summed from, since a path whose two ends sit 3rd and 4th is invisible in
   *  a top 3. Absent on an index built before the pipeline shipped it. */
  starter_sightings?: PopularItem[];
  /** What this god's players take as their relic, same shape and source as
   *  `community_starters`. Absent until the pipeline ships it; the god page
   *  renders the relic tile only when it is present, never a stand-in. */
  community_relics?: PopularItem[];
  source_url: string;
  last_verified?: string;
  starter?: StarterStamp;
  popular_items?: PopularItem[];
}

/** Per-item score breakdown stamped by the Python pipeline (2dp).
 *
 * `win` and `pick` are NOT self-describing: an item this god's community entry
 * has no record of arrives here with `pick` at a literal 0 and `win` at the
 * god's own median measured rate (`scoring.god_unknown_win_rate` — not the
 * flat 0.5 this comment used to name). Neither is a measurement, and neither
 * says so. Ask `communityRecordedItems` before rendering either as one. F2. */
export interface SlotScore {
  total: number;
  efficiency: number;
  win: number;
  pick: number;
  fit: number;
}

export interface CuratedBuildEntry {
  source: "pro" | "mine" | "suggested";
  archetype?: string;
  name?: string;
  aspect?: string;
  rationale?: string;
  slot_order: string[];
  flex_slots?: string[];
  situational_swaps?: SituationalSwap[];
  notes?: string;
  starter?: StarterStamp;
  /** Off-class for-fun build — win/pick signals zeroed, not meta-scored. */
  fun?: boolean;
  /** Other archetypes the pipeline computed as this EXACT same build, collapsed
   *  into this entry for presentation by `dedupeIdenticalBuilds`. Set by the
   *  viewer and never by the pipeline: the note on disk still carries each one
   *  separately, because `build_index`, `build_quality` and the side-by-side
   *  comparison all read `core` and `model` by name. */
  aliases?: string[];
  slot_scores?: Record<string, SlotScore>;
  /** Hybrid builds only: where the community's record overrode the model, and
   *  the evidence that earned it. A correction that can't say why it fired is
   *  just a third opinion. */
  swaps?: HybridSwap[];
  /** Set when this build's community evidence came from ANOTHER mode. Joust
   *  and Arena have no record of their own, so their Hybrid borrows Conquest's
   *  minus the parts that don't transfer. Disclosed, never passed off. */
  borrowed_from?: string;
  /** Which of the six got their POSITION in `slot_order` from this god's own
   *  community slot record rather than from the tag-and-cost heuristic
   *  (`assemble.build_order`). Absent — never empty — when none did, which is
   *  every Joust and Arena build: those modes have no record of their own and
   *  are deliberately not given a borrowed one for ORDER. The page states the
   *  count, because a buy order that is half evidence and half heuristic
   *  should not read as if all six were either. */
  community_ordered?: string[];
}

export interface HybridSwap {
  added: string;
  removed: string;
  reason: string;
}

export type BuildEntry = CommunityBuildEntry | CuratedBuildEntry;

export interface BuildNote {
  type: string;
  god: string;
  mode: string;
  builds: BuildEntry[];
  last_verified?: string;
  /** What the god's aspect PLAYERS buy, per aspect — Conquest notes only
   *  (`pipeline/smite/aspect_matches.py`). COMMUNITY data, not the model: no
   *  score reads it, and Ichor's own aspect six cannot change role. */
  community_aspects?: CommunityAspects;
}

/** An item whose cost, tier or stats moved at a patch after the oldest
 *  window an aspect entry reads, so some of the games that bought it bought
 *  an older version. `exact` is false when Ichor's item snapshots cannot
 *  place the change in one patch (`patch` is then a span, "OB41–OB46"), or
 *  when it moved during one. A passive change is never flagged: the
 *  snapshots do not record passives. */
export interface AspectItemChange {
  patch: string;
  exact: boolean;
  older_matches: number;
  matches: number;
  says: string;
}

/** One listed item, starter or relic: the share of the entry's games that
 *  hold it at the end. Inventory, not a buy order. */
export interface AspectShare {
  name: string;
  share: number;
  changed?: AspectItemChange;
}

export interface AspectCommunityEntry {
  aspect: string;
  status: "shown" | "below minimum";
  /** Matches per stored patch window, e.g. `{ob47: 6, ob46: 21}`. */
  matches_by_window: Record<string, number>;
  /** Shown entries only, from here down. The windows read, oldest first. */
  windows?: string[];
  /** "OB47", or "OB45–OB47" for a pool. */
  patches?: string;
  /** "newest" | "last closed" | "pooled back": which branch of the rule chose
   *  the windows. A pool means no recent patch alone held the minimum. */
  window_rule?: string;
  matches?: number;
  roles?: { role: string; matches: number; share: number }[];
  base_role?: string;
  base_role_share?: number;
  /** Set when the god's base role is a clear minority among the aspect's
   *  players (a Wilson bound under one half). */
  role_shift?: { role: string; share: number; says: string } | null;
  items?: AspectShare[];
  /** EVERY starter seen, so a base -> upgrade path's share can be summed. */
  starters?: AspectShare[];
  relics?: AspectShare[];
}

export interface CommunityAspects {
  source: string;
  minimum_matches: number;
  complete_from?: string;
  /** Windows the store holds only part of (the source's retention cut them). */
  partial_windows?: Record<string, string>;
  item_changes?: string;
  aspects: AspectCommunityEntry[];
}

export interface RosterGod {
  name: string;
  thumb?: string;
}

/** One subject's standing, measured from real matches.
 *
 * This used to carry two scores — `ours` and `community` — and the site led
 * with the disagreement between them. `ours` for a god was the mean blended
 * score of the six items we picked for it, which measured nothing about the
 * god; against real win rates it correlated +0.28, while the model's own half
 * of it correlated −0.117. See `pipeline/smite/tierlist.py` for the numbers.
 * There is one ranking now, and it comes from outcomes. */
export interface TierEntry {
  name: string;
  /** Wilson lower bound on real wins/matches — the ranking. Null when the
   *  sample is too thin to say anything, which is left unranked rather than
   *  ranked badly. */
  score: number | null;
  /** The raw observed rate, shown next to the bound so a reader can see what
   *  confidence cost. Never ranked on. */
  win_rate?: number | null;
  /** The denominator. 44 matches and 670 read identically without it. */
  matches?: number | null;
  tier_score: "S" | "A" | "B" | "C" | null;
}

export interface GodTierEntry extends TierEntry {
  role?: string;
  damage_type?: string;
  /** This god's share of the analysed matches. Popularity, deliberately kept
   *  apart from performance: they are different questions. */
  play_share?: number | null;
}

/** One god played with one aspect. An aspect rewrites part of a kit and often
 *  the role with it, so this is a different subject from the god, not a
 *  variant of the same row. `name` is the god's, so icons and links resolve. */
export interface AspectTierEntry extends TierEntry {
  god: string;
  aspect: string;
  role?: string;
  damage_type?: string;
  /** Share of the GOD's games played with this aspect — "when Sol is picked,
   *  how often is it this one" — not a share of all games. */
  play_share?: number | null;
}

export interface ItemTierEntry extends TierEntry {
  tier?: number | string;
  efficiency_tier?: string | null;
  /** Normalised gold-efficiency residual — "does it cost less than its stats
   *  are worth". A property of the item, not a competing ranking: ranking on
   *  it put it against win rate, and it correlated −0.267. */
  value?: number | null;
}

export interface PatchDelta {
  name: string;
  cost?: [number | null, number | null];
  stats: Record<string, [string | null, string | null]>;
  verdict: "buff" | "nerf" | "mixed" | "adjusted";
}

/** One of a period's biggest changes, chosen by `snapshots.highlights_for`. */
export interface PatchHighlight {
  name: string;
  /** Only "items" today: gods and systems are not in the snapshot store. */
  group: "items" | "gods" | "systems";
  change: "buff" | "nerf" | "mixed" | "added" | "removed";
  headline: string;
  magnitude?: number;
}

export interface PatchPeriod {
  from: string;
  to: string;
  added: string[];
  removed: string[];
  changed: PatchDelta[];
  /** Game patch label on each end. Absent on an index built before patch
   *  history existed; null before the first recorded label. */
  patch_from?: string | null;
  patch_to?: string | null;
  /** False when both ends are the same patch: the period is Ichor's data
   *  catching up, and its "added" items are not new to the game. */
  crosses_patch?: boolean;
  highlights?: PatchHighlight[];
  /** Hand-verified official notes (data/_patch_links.yaml). */
  official_url?: string;
}

export interface DraftComp {
  allies: string[];
  enemies: string[];
}

export interface ThreatModel {
  magical: number;
  physical: number; // enemy damage-type counts
  healers: number;
  lockdown: number;
  crit: number;
  tanks: number;
  /** Enemies whose kit CREATES a wall (Cabrakan, Odin, Thor, Ymir). No wiki
   *  label describes this, so it exists only because `threat_kit` reads the
   *  ability text; and it is answered by one specific relic rather than by a
   *  stat, so it does not drive the core overlay. */
  walls: number;
  enemyCount: number; // enemies actually entered so far
  /** Slots on the enemy team for this mode (Conquest 5, Joust 3) — the honest
   * denominator. Dividing by `enemyCount` made one known healer a 100% threat
   * and let a 20%-complete draft drive a maximal overlay. */
  rosterSize: number;
  allyCovers: Record<string, boolean>; // effect_tag -> covered by an ally
  allyAllPhysical: boolean;
  /** Allies entered so far, and how many of them are physical. Scaled against
   * `rosterSize` for the same reason enemy threats are: one entered ally is
   * not evidence that "my team is all physical". */
  allyCount: number;
  allyPhysical: number;
}

/** One `lifesteal_caps` rule from _weights.yaml, shipped rather than
 *  reimplemented. A null/absent condition means "any". */
export interface LifestealCap {
  damage_types?: string[] | null;
  match_any?: string[] | null;
  max_lifesteal: number;
}

export interface DraftConfig {
  max_bonus: number;
  per_share: number;
  tag_bonus: Record<string, Record<string, number>>;
  stat_bonus: Record<string, Record<string, number>>;
  /** Threat -> the relic that answers it. Separate from `tag_bonus` because a
   *  relic does not compete for one of the six core slots — the game gives it
   *  its own — so there is no displacement to compute and no bonus to clamp. */
  relics?: Record<string, { item: string; because: string }>;
  /** Stat-bonus keys scaled by the god's `defense_affinity`. Defensive entries
   *  only — Penetration is deliberately absent; see _weights.yaml. */
  archetype_scaled_stats?: string[];
  ally_covered: number;
  ally_gap: number;
  /** Fraction of a draft bonus that survives when the core already covers the
   *  job earning it. Absent on an index built before the rule was shipped, in
   *  which case the client falls back to 1 — the old pay-in-full behaviour. */
  self_covered?: number;
  /** Absent on an index built before the rule was shipped. */
  lifesteal_caps?: LifestealCap[];
  /** Team-level tags (anti-heal, aura): what the static builds assumed about
   *  teammates. Absent on an older index, which leaves the draft as it was. */
  team?: import("./lib/teamTags").TeamConfig;
}

/** The model's own weights, shipped so the method page states what the
 *  pipeline actually used rather than a restatement of it. */
export interface MethodData {
  signals: { efficiency: number; win: number; pick: number; fit: number };
  kit_blend: number;
  underrated: { max_pick?: number; top_quality_frac?: number };
  /** Which passive classes the gold fit prices — the `price_*` switches in
   *  `_weights.yaml`, as `build_index.PRICING_SWITCHES`. Absent on an older
   *  index. */
  pricing?: Record<string, boolean>;
}

export interface TierListModeData {
  gods: GodTierEntry[];
  items: ItemTierEntry[];
  aspects?: AspectTierEntry[];
}

/** Per-mode tier lists (Task R2). `gods`/`items` at the top level mirror
 * Conquest for older consumers; the named keys carry the per-mode slices.
 * Any per-mode key may be absent on an index built before that mode shipped. */
export interface TierListData extends TierListModeData {
  conquest?: TierListModeData;
  joust?: TierListModeData;
  arena?: TierListModeData;
}

/** Provenance for the community figures: which rank band, drawn from how
 *  many matches, over what window. A win rate without these isn't checkable —
 *  "the community" means something different per division, and a window means
 *  something different the week a patch lands. */
export interface CommunitySource {
  division: string;
  window_start?: string | null;
  window_end?: string | null;
  matches_analyzed?: number | null;
}

/** How much of another mode's community record a mode may lean on, from
 *  `modes.<mode>.borrow_community` and `modes.<mode>.excluded_items` in
 *  `_weights.yaml` (`build_index.community_transfer`). Joust and Arena have
 *  no record of their own; these say which parts of Conquest's do not
 *  describe what an item does there. */
export interface CommunityTransfer {
  from?: string;
  /** Effect tags whose Conquest record does not transfer. */
  reject_tags?: string[];
  /** Items this mode's shop does not sell at all. */
  excluded_items?: string[];
}

export interface IndexData {
  gods: God[];
  items: Item[];
  builds: BuildNote[];
  starters?: { base: string; upgrade: string }[];
  roster?: RosterGod[];
  data_updated?: string;
  /** Current game patch label (e.g. "Open Beta 39"), Task R1. Absent on an
   * older index. */
  data_patch?: string;
  /** Sources the daily job kept from an earlier day because the new data
   *  failed its checks (`smite/source_status.py`). Absent when every source
   *  was taken, and on an older index. */
  held_sources?: HeldSource[];
  /** Where the community comparison came from. Absent on an index built
   *  before the god-index scrape existed. */
  community_source?: CommunitySource;
  tierlist?: TierListData;
  patch_notes?: PatchPeriod[];
  /** god -> mode -> item -> blended score. One table per mode: the draft
   *  page's mode toggle used to change only which build note it showed. */
  god_item_scores?: Record<string, Record<string, Record<string, number>>>;
  /** Fitted marginal gold price per stat — what makes a predicted cost
   * auditable rather than asserted. */
  item_gold_values?: Record<string, number>;
  method?: MethodData;
  /** B6: per-god, per-item damage gained against a squishy and against a
   *  tank, each column normalised on its own scale. Absent for gods whose
   *  kit didn't parse — the damage overlay just doesn't fire for them. */
  god_item_damage?: Record<string, Record<string, [number, number]>>;
  /** Mode display order from the pipeline. Absent on an older index. */
  modes?: string[];
  draft?: DraftConfig;
  /** Mode label -> what that mode may borrow from another's community
   *  record. Absent on an older index; the most-picked list then marks
   *  nothing rather than guessing. */
  community_transfer?: Record<string, CommunityTransfer>;
}

export interface HeldSource {
  source: string;
  label: string;
  /** ISO date the hold started. */
  since?: string;
  /** ISO date this source was last taken. */
  last_ok?: string;
}

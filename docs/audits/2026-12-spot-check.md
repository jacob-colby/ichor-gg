# Done criterion 3: the 10-god spot check (rebuilt 2026-12-23, OB50)

A packet for Jacob's sitting: ten Conquest gods, two per role, each with the
side-by-side verdict and the numbers behind it. **Diagnosis only.** Nothing here
changes a model, a weight, a verdict, `COVERAGE_MIN` or `COVERAGE_GAP`.

This replaces the 2026-11-14, 2026-12-14 and 2026-12-21 packets (all in this
file's git history). The 2026-12-21 one was built on OB50's first refresh, when
the community window held 5,565 matches; it now holds 15,515. Ichor's own six
did not change for any god in that packet, but the community builds did, and
four of the ten no longer fit the selection rule, so the rule was re-run
unchanged on the new data.

This is a dated, point-in-time file. It goes stale on the next
`chore(data): daily community refresh`; the live verdicts are on each god's page.

## Inputs and the commands every number came from

Run from `pipeline/` on `6849ef68` (main with the 2026-12-23 refresh), Linux:

| Command | What it gave |
|---|---|
| `python -m smite.calibrate --control` | input fingerprint **`e5c3dbc28ad9`**, random-core baseline 6.0%, eff 0.70 : fit 0.30 gives 41.0% (6.8x chance), eff 0.45 : fit 0.55 gives 37.9% (6.3x). (`_calibration.md` is stamped `047109f54fd7`, a different dataset, not used.) |
| `python -m smite.side_by_side --out <scratch>/sbs.md --json <scratch>/sbs` | every verdict, damage/EHP figure, breakpoint, coverage share, stated zero, diff, model reason and best swap below, and the role counts. Written to scratch, not to `viewer/public/`. |
| `PYTHONPATH=. PYTHONIOENCODING=utf-8 python ../docs/audits/2026-12-spot-check_extract.py <scratch>/sbs` | the selection (rule below) and the per-god sections in this file. It adds the god's own record from `data/builds/<God>-Conquest.md` (`god_matches_played`, `god_matches_won`, `god_win_rate`) and `tierlist.wilson_lower_bound` (z 1.96, `MIN_MATCHES` 30). |

**The scratch run against the committed viewer files:** all 98 Conquest per-god
JSON files are byte-identical to `viewer/public/side_by_side/`, so the god
pages show the numbers below.

## How to read the numbers

- **Axes** are Ichor / community. *Damage* is the geometric mean of four
  ratios (burst and 10s sustained, each vs the median squishy and the median
  tank); *survival* is the geometric mean of effective health vs physical and vs
  magical. Band 5% either way.
- **The verdict is judged on the 2/4/6-item weighted axes** (equal weights), not
  the six-item ones. Both are printed; the "six items only" verdict is the old rule.
- **Readable** = not "not enough simulated" and not "aspect not simulated".
- **Damage-only verdict** (new with #152, Jacob's rule of 2026-12-14): an item
  whose passive is movement, crowd control, ally, ward or (since #195) an enemy
  shield trigger is counted as a zero,
  not as missing, so the comparison can be read. The god page says what was left
  out. The verdict says nothing about that passive's value.
- **Community record per item:** `Pick` and the item's win rate are the god's
  community-build sighting (rounded to 2 places at source).
  `Est. matches = round(pick x god matches)`; wins = `round(win x est)`; the
  Wilson lower bound is on those. Compare the item's win rate with **the god's
  own win rate**, not with 50%. Under 30 estimated matches there is no bound.
  An Ichor item with no community row was never seen in this god's builds.
- **Ichor's reason** is the `model` archetype's own score for that god: rank,
  quality = even blend (since #195) of efficiency (gold value of the stats) and fit (role/kit
  weight), and the score of the weakest item Ichor kept. **Best swap**: the
  damage / survival axes if that community item replaced the named Ichor item.

## The selection rule

Set from the verdicts and labels only, before reading any god's axes, so that
the packet holds at least 3 "community better" gods and at least 2 damage-only
ones (Jacob's ask, 2026-12-14):

1. Readable gods only, Conquest, base kit.
2. In each role, sort readable gods by community matches, most first.
3. **Slot A ("Ichor reads better"):** Nemesis if it is readable and "Ichor
   better"; otherwise the most-played "Ichor better" god. If the role has none,
   the readable god with the highest damage x survival product of the six-item
   axes, and say so.
4. **Slot B ("community reads better"):** Nemesis if it is readable and
   "community better" or "trade-off"; otherwise the most-played "community
   better" god; if the role has none, the most-played "trade-off".
5. "Level" and "early-game" gods are not drawn.
6. Check the quotas after drawing. If either is short, say so here rather than
   swap gods by hand.

**Readable counts this run: 80 of 98**, Carry 20, Jungle 18, Mid 17, Solo 17,
Support 8. Every role has at least two.

**Quotas: met without a swap.** Community better 3 (Ullr, Mercury, Merlin).
Damage-only 6 (Hachiman, Ullr, Mercury, Nox, Athena, Ymir).

**Rule hits worth stating up front:**

- **Nemesis still reads level**, so Jungle's slot A is the most-played "Ichor
  better" god, Ne Zha (Loki now reads level).
- **Solo and Support still have no "community better" god**, so slot B falls
  to the most-played trade-off: Cu Chulainn and Ymir.
- **Kept from the 2026-12-21 packet:** Hachiman, Ullr, Mercury, Merlin, Sun
  Wukong, Ymir. **New:** Ne Zha, Nox, Cu Chulainn, Athena. Out: Loki and Janus
  (now level), Hua Mulan (Sun Wukong now reads Ichor better and is more
  played), Kumbhakarna (now not enough simulated).

## The ten

| Role | God | Slot | Matches | Verdict | Damage-only | Weighted damage / survival | Six-item damage / survival |
|---|---|---|---:|---|---|---|---|
| Carry | Hachiman | A | 2,228 | Ichor better | yes (Tekko-Kagi) | 0.969 / 1.279 | 0.921 / 1.378 |
| Carry | Ullr | B | 1,106 | community better | yes (Tekko-Kagi) | 0.918 / 1.031 | 0.738 / 1.095 |
| Jungle | Ne Zha | A | 1,079 | Ichor better | no | 1.106 / 0.999 | 1.221 / 1.000 |
| Jungle | Mercury | B | 1,233 | community better | yes (Musashi's Dual Swords) | 0.859 / 1.000 | 0.750 / 1.000 |
| Mid | Nox | A | 1,198 | Ichor better | yes (Helm of Darkness) | 1.005 / 1.146 | 0.993 / 1.114 |
| Mid | Merlin | B | 1,309 | community better | no | 1.011 / 0.902 | 1.023 / 1.000 |
| Solo | Sun Wukong | A | 1,439 | Ichor better | no | 1.501 / 1.011 | 1.594 / 1.108 |
| Solo | Cu Chulainn | B (fallback) | 1,351 | trade-off | no | 1.222 / 0.876 | 1.408 / 0.871 |
| Support | Athena | A | 1,375 | Ichor better | yes (Erosion, Stampede) | 1.327 / 1.059 | 1.137 / 1.222 |
| Support | Ymir | B (fallback) | 1,421 | trade-off | yes (Erosion, Hussar's Wings) | 0.851 / 1.158 | 0.768 / 1.044 |

Tally: Ichor better 5, community better 3, trade-off 2. The pages are linked
from the pull request.

### What stands out across the ten (for the sitting, not a finding)

- **The community window is still filling.** 15,515 OB50 matches, and these ten
  have 1,079 to 2,228 each, up from 286 to 893 two days ago. The draw moves
  with it; Ichor's own builds have not.
- **Pairs share a six.** Sun Wukong and Cu Chulainn get the identical six and
  read differently, so that verdict comes from the kit, not the items. Ne Zha
  and Mercury share five, and read opposite ways.
- **Nox, a Mid mage, carries Kinetic Cuirass and Freya's Tears** beside
  Spear of Desolation, Rod of Tahuti and Gluttonous Grimoire, and reads Ichor
  better. It is the place to ask whether
  protection on a Mid is what you would build.
- **Mercury is now community better on six items alone too** (0.750 damage),
  not only through the 2 and 4 item points.
- **Close calls:** Merlin reads level on six items alone; Ymir reads community
  better on six items alone and trade-off weighted.
- **Erosion is still counted as zero** on both Support gods.

## A reviewer's answers (2026-12-24)

A friend of Jacob's who plays the game read five of the ten god pages on
production and answered in his own words. **This is his opinion, recorded as
given.** He says it rests on what other people build. The finding beside each
answer is from the files above and the per-match store
(`data/Analysis/aspect_matches/`), read on main `58d85879`, whose side-by-side
files are identical to this packet's for these five gods. Nothing in the model
was changed.

| God | His answer (quoted) | Which build it fits | Finding |
|---|---|---|---|
| Mercury | "might be a little less than okay since i believe he really relies on crit in his build for damage" | Ichor's | **Supported.** Ichor's six has no crit (crit EV 1.00); the community's is 100% crit at 1.85x and does 46% more 10s sustained damage. Already stated in the community-better reasons (damage style; Pendulum Blade). The ranking puts the crit items 20th to 34th. Repeats the community record; the duel agrees with it independently. |
| Nox | "confusing her aspect v non aspect in the builds. it brings in both of those worlds when it should be one or the other" | Both | **Supported, and a defect.** In the per-match store, Nox players without her aspect play Mid (90%) and build full Intelligence; Aspect of Silent Night players play Support (99%) and build protection (Freya's Tears 72%). Ichor's six mixes the two: no Nox player in either group buys Kinetic Cuirass, Gluttonous Grimoire or Helm of Darkness. Cause on Ichor's side: her role is "Mid Support", and `scoring._role_stat_map` (which `fit_map` reads) takes the larger of the Mid and Support stat weights for every stat, so protections are weighted like a Support's beside a Mid's Intelligence. All five "Mid Support" gods (Nox, Ix Chel, Hel, Aphrodite, Baron Samedi) get this same half-protection six. The community six is also pooled across both groups (Gauntlet of Thebes and Freya's Tears come from aspect players). New: the record shows it only if split by aspect. |
| Ullr | "decent but i think it gets a little too tapped into attack damage/speed. his power is ability based" | Ichor's | **Supported.** Ichor builds basic attacks (Lernaean Bow, Tyrfing, Riptalon, Demon Blade), the community abilities (Transcendence, Hydra's Lament, The Crusher), and Ichor has about half the burst at six. Already stated in the community-better reasons (damage style). Repeats the community record. |
| Hachiman | "taps too much into power rather than attack dmg/speed. but this one is actually not bad, would really benefit from devs gauntlet in current meta" | Ichor's | **Partly.** Ichor does less damage (5 to 12% less) with less crit (15% against 35%), as he says. But its verdict is "Ichor better" on survival (28 to 48% more effective health, mostly The Reaper's heal on the fight's one kill). Devourer's Gauntlet in place of The Reaper gains 4% damage and loses 20% survival. Whether that trade is worth it is the verdict's missing exchange rate between damage and survival, so this one is taste as much as numbers. Not a community-better god, so not in those reasons. Repeats the community record (Devourer's Gauntlet is its first item at 58%). |
| Merlin | "solid but incorporates pen too late into the build imo" | Ichor's | **Partly.** Ichor buys Obsidian Shard sixth where the community buys it fourth, and is 13% behind on burst against the tank at six. But Ichor carries more penetration overall (Spear of the Magus third), and Merlin's verdict comes from survival at 2 and 4 items (Soul Gem second in the community build), not from penetration. A build-order point the community-better reasons do not make. New in that it is about order. |

**Five not yet judged:** Ne Zha, Sun Wukong, Cu Chulainn, Athena, Ymir.

# Per god

## Hachiman (Carry)

Picked by: most-played 'Ichor better'. God record: 1140/2228 won (51.2%). Kit: base.

**Verdict: Ichor better.** Damage axis 0.921, survival axis 1.378 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.969 / 1.279). Without the coverage rule: Ichor better; six items only: trade-off. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Tekko-Kagi (movement).

- Ichor: Tyrfing, The Reaper, Tekko-Kagi, Riptalon, Silverbranch Bow, Demon Blade (15,800 g)
- Community: Devourer's Gauntlet, Dagger of Frenzy, Dominance, Deathbringer, Demon Blade, Silverbranch Bow (15,950 g)
- Shared: Silverbranch Bow, Demon Blade
- Community slot 6: Manchu Bow (unfinished) → Silverbranch Bow

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,201 | 1,276 | 0.941 |
| Burst vs tank | 724 | 793 | 0.913 |
| 10s sustained vs squishy | 10,655 | 11,180 | 0.953 |
| 10s sustained vs tank | 6,476 | 7,377 | 0.878 |
| Effective health vs physical | 6,214 | 4,192 | 1.482 |
| Effective health vs magical | 4,681 | 3,654 | 1.281 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.049 | 1.186 | 2,788 | 2,560 |
| 4 items | 0.941 | 1.279 | 5,193 | 5,584 |
| 6 items | 0.921 | 1.378 | 10,655 | 11,180 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 58% | 1292 | 50% vs 51% (-1.2 pt) | 0.473 | model rank #31, quality 0.357 (efficiency 0.40, fit 0.31); the weakest item Ichor kept scores 0.525, 0.168 short | for The Reaper: 1.042 / 0.800 |
| Dagger of Frenzy | community | 44% | 980 | 50% vs 51% (-1.2 pt) | 0.469 | model rank #22, quality 0.409 (efficiency 0.43, fit 0.38); the weakest item Ichor kept scores 0.525, 0.117 short | for The Reaper: 1.064 / 0.727 |
| Dominance | community | 29% | 646 | 49% vs 51% (-2.2 pt) | 0.452 | model rank #9, quality 0.518 (efficiency 0.47, fit 0.56); the weakest item Ichor kept scores 0.525, 0.007 short | for The Reaper: 1.024 / 0.727 |
| Deathbringer | community | 15% | 334 | 45% vs 51% (-6.2 pt) | 0.397 | model rank #18, quality 0.433 (efficiency 0.41, fit 0.45); the weakest item Ichor kept scores 0.525, 0.092 short | for The Reaper: 1.043 / 0.727 |
| Tyrfing | ichor | 4% | 89 | 48% vs 51% (-3.2 pt) | 0.382 | model rank #1, quality 0.616 (efficiency 0.54, fit 0.69); the weakest item Ichor kept scores 0.525 | — |
| The Reaper | ichor | — | — | not in community record | — | model rank #6, quality 0.525 (efficiency 0.56, fit 0.49); the weakest item Ichor kept scores 0.525 | — |
| Tekko-Kagi | ichor | — | — | not in community record | — | model rank #3, quality 0.559 (efficiency 0.48, fit 0.64); the weakest item Ichor kept scores 0.525 | — |
| Riptalon | ichor | — | — | not in community record | — | model rank #2, quality 0.562 (efficiency 0.45, fit 0.67); the weakest item Ichor kept scores 0.525 | — |


## Ullr (Carry)

Picked by: most-played 'community better'. God record: 572/1106 won (51.7%). Kit: base.

**Verdict: community better.** Damage axis 0.738, survival axis 1.095 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.918 / 1.031). Without the coverage rule: community better; six items only: trade-off. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Tekko-Kagi (movement).

- Ichor: Lernaean Bow, Jotunn's Revenge, Tyrfing, Tekko-Kagi, Riptalon, Demon Blade (15,400 g)
- Community: Transcendence, Hydra's Lament, Jotunn's Revenge, Heartseeker, Titan's Bane, The Crusher (15,850 g)
- Shared: Jotunn's Revenge
- Community slot 6: Blinking Abyss (unscoreable) → The Crusher

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,435 | 2,693 | 0.533 |
| Burst vs tank | 854 | 1,814 | 0.471 |
| 10s sustained vs squishy | 9,854 | 8,693 | 1.134 |
| 10s sustained vs tank | 5,913 | 5,681 | 1.041 |
| Effective health vs physical | 4,573 | 4,148 | 1.103 |
| Effective health vs magical | 3,965 | 3,644 | 1.088 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.148 | 1.000 | 2,745 | 1,994 |
| 4 items | 0.914 | 1.000 | 5,831 | 5,027 |
| 6 items | 0.738 | 1.095 | 9,854 | 8,693 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Transcendence | community | 89% | 984 | 51% vs 52% (-0.7 pt) | 0.479 | model rank #33, quality 0.334 (efficiency 0.50, fit 0.17); the weakest item Ichor kept scores 0.499, 0.165 short | for Tekko-Kagi: 1.039 / 1.000 |
| Hydra's Lament | community | 66% | 730 | 52% vs 52% (+0.3 pt) | 0.484 | model rank #12, quality 0.461 (efficiency 0.55, fit 0.37); the weakest item Ichor kept scores 0.499, 0.038 short | for Riptalon: 0.996 / 0.913 |
| Heartseeker | community | 57% | 630 | 55% vs 52% (+3.3 pt) | 0.510 | model rank #9, quality 0.488 (efficiency 0.45, fit 0.52); the weakest item Ichor kept scores 0.499, 0.011 short | for Riptalon: 1.155 / 0.913 |
| Titan's Bane | community | 25% | 276 | 53% vs 52% (+1.3 pt) | 0.470 | model rank #14, quality 0.453 (efficiency 0.48, fit 0.42); the weakest item Ichor kept scores 0.499, 0.046 short | for Riptalon: 1.088 / 0.913 |
| The Crusher | community | 11% | 122 | 45% vs 52% (-6.7 pt) | 0.365 | model rank #13, quality 0.460 (efficiency 0.50, fit 0.42); the weakest item Ichor kept scores 0.499, 0.040 short | for Riptalon: 1.147 / 0.913 |
| Lernaean Bow | ichor | — | — | not in community record | — | model rank #6, quality 0.499 (efficiency 0.48, fit 0.51); the weakest item Ichor kept scores 0.499 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #1, quality 0.560 (efficiency 0.54, fit 0.58); the weakest item Ichor kept scores 0.499 | — |
| Tekko-Kagi | ichor | — | — | not in community record | — | model rank #4, quality 0.522 (efficiency 0.48, fit 0.56); the weakest item Ichor kept scores 0.499 | — |
| Riptalon | ichor | — | — | not in community record | — | model rank #5, quality 0.500 (efficiency 0.45, fit 0.55); the weakest item Ichor kept scores 0.499 | — |
| Demon Blade | ichor | — | — | not in community record | — | model rank #3, quality 0.523 (efficiency 0.39, fit 0.66); the weakest item Ichor kept scores 0.499 | — |


## Ne Zha (Jungle)

Picked by: most-played 'Ichor better'. God record: 516/1079 won (47.8%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.221, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.106 / 0.999). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Jotunn's Revenge, Eye of the Storm, Pendulum Blade, The Crusher, Titan's Bane, Heartseeker (16,350 g)
- Community: Jotunn's Revenge, Hydra's Lament, Deathbringer, Heartseeker, Titan's Bane, Rage (15,950 g)
- Shared: Jotunn's Revenge, Titan's Bane, Heartseeker
- Community slot 6: Blinking Abyss (unscoreable) → Rage

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 2,217 | 1,660 | 1.336 |
| Burst vs tank | 1,533 | 1,167 | 1.313 |
| 10s sustained vs squishy | 8,687 | 7,763 | 1.119 |
| 10s sustained vs tank | 5,779 | 5,098 | 1.134 |
| Effective health vs physical | 4,268 | 4,268 | 1.000 |
| Effective health vs magical | 3,767 | 3,767 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.068 | 0.998 | 2,880 | 2,675 |
| 4 items | 1.038 | 1.000 | 5,243 | 4,857 |
| 6 items | 1.221 | 1.000 | 8,687 | 7,763 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Hydra's Lament | community | 17% | 183 | 53% vs 48% (+5.2 pt) | 0.458 | model rank #7, quality 0.658 (efficiency 0.55, fit 0.77); the weakest item Ichor kept scores 0.659, 0.001 short | for Pendulum Blade: 0.960 / 1.000 |
| Deathbringer | community | 28% | 302 | 57% vs 48% (+9.2 pt) | 0.513 | model rank #29, quality 0.385 (efficiency 0.33, fit 0.44); the weakest item Ichor kept scores 0.659, 0.275 short | for Pendulum Blade: 0.982 / 0.998 |
| Rage | community | 22% | 237 | 53% vs 48% (+5.2 pt) | 0.468 | model rank #25, quality 0.436 (efficiency 0.43, fit 0.44); the weakest item Ichor kept scores 0.659, 0.223 short | for Pendulum Blade: 0.984 / 0.998 |
| Eye of the Storm | ichor | — | — | not in community record | — | model rank #6, quality 0.659 (efficiency 0.54, fit 0.78); the weakest item Ichor kept scores 0.659 | — |
| Pendulum Blade | ichor | — | — | not in community record | — | model rank #2, quality 0.718 (efficiency 0.44, fit 1.00); the weakest item Ichor kept scores 0.659 | — |
| The Crusher | ichor | — | — | not in community record | — | model rank #4, quality 0.688 (efficiency 0.50, fit 0.88); the weakest item Ichor kept scores 0.659 | — |


## Mercury (Jungle)

Picked by: most-played 'community better'. God record: 709/1233 won (57.5%). Kit: base.

**Verdict: community better.** Damage axis 0.750, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.859 / 1.000). Without the coverage rule: community better; six items only: community better. Simulated share Ichor 100%, community 85%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Musashi's Dual Swords (movement).

- Ichor: Jotunn's Revenge, Tyrfing, Pendulum Blade, The Crusher, Titan's Bane, Heartseeker (16,150 g)
- Community: Rage, Dagger of Frenzy, Deathbringer, Musashi's Dual Swords, Titan's Bane, Avatar's Parashu (16,900 g)
- Shared: Titan's Bane
- Community slot 6: Skeggox (unfinished) → Avatar's Parashu

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,252 | 1,245 | 1.006 |
| Burst vs tank | 881 | 820 | 1.074 |
| 10s sustained vs squishy | 6,180 | 11,411 | 0.542 |
| 10s sustained vs tank | 4,186 | 7,758 | 0.540 |
| Effective health vs physical | 4,117 | 4,117 | 1.000 |
| Effective health vs magical | 3,752 | 3,752 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.003 | 1.000 | 2,603 | 2,529 |
| 4 items | 0.842 | 1.000 | 4,062 | 6,187 |
| 6 items | 0.750 | 1.000 | 6,180 | 11,411 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Rage | community | 70% | 863 | 57% vs 58% (-0.5 pt) | 0.537 | model rank #20, quality 0.466 (efficiency 0.48, fit 0.45); the weakest item Ichor kept scores 0.623, 0.158 short | for Jotunn's Revenge: 1.071 / 1.000 |
| Dagger of Frenzy | community | 60% | 740 | 58% vs 58% (+0.5 pt) | 0.544 | model rank #34, quality 0.345 (efficiency 0.43, fit 0.26); the weakest item Ichor kept scores 0.623, 0.279 short | for Jotunn's Revenge: 1.120 / 1.000 |
| Deathbringer | community | 60% | 740 | 60% vs 58% (+2.5 pt) | 0.564 | model rank #25, quality 0.431 (efficiency 0.41, fit 0.45); the weakest item Ichor kept scores 0.623, 0.192 short | for Jotunn's Revenge: 1.065 / 1.000 |
| Musashi's Dual Swords | community | 16% | 197 | 59% vs 58% (+1.5 pt) | 0.519 | model rank #30, quality 0.400 (efficiency 0.35, fit 0.45); the weakest item Ichor kept scores 0.623, 0.223 short | for Jotunn's Revenge: 1.030 / 1.000 |
| Avatar's Parashu | community | 7% | 86 | 65% vs 58% (+7.5 pt) | 0.546 | model rank #11, quality 0.566 (efficiency 0.47, fit 0.66); the weakest item Ichor kept scores 0.623, 0.057 short | for Pendulum Blade: 1.287 / 1.000 |
| Jotunn's Revenge | ichor | — | — | not in community record | — | model rank #1, quality 0.746 (efficiency 0.65, fit 0.84); the weakest item Ichor kept scores 0.623 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #3, quality 0.639 (efficiency 0.54, fit 0.73); the weakest item Ichor kept scores 0.623 | — |
| Pendulum Blade | ichor | — | — | not in community record | — | model rank #4, quality 0.637 (efficiency 0.44, fit 0.84); the weakest item Ichor kept scores 0.623 | — |
| The Crusher | ichor | — | — | not in community record | — | model rank #5, quality 0.630 (efficiency 0.50, fit 0.76); the weakest item Ichor kept scores 0.623 | — |
| Heartseeker | ichor | — | — | not in community record | — | model rank #2, quality 0.658 (efficiency 0.45, fit 0.86); the weakest item Ichor kept scores 0.623 | — |


## Nox (Mid)

Picked by: most-played 'Ichor better'. God record: 634/1198 won (52.9%). Kit: base.

**Verdict: Ichor better.** Damage axis 0.993, survival axis 1.114 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.005 / 1.146). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Helm of Darkness (movement).

- Ichor: Kinetic Cuirass, Freya's Tears, Gluttonous Grimoire, Spear of Desolation, Rod of Tahuti, Helm of Darkness (15,950 g)
- Community: Gauntlet of Thebes, Spear of Desolation, Rod of Tahuti, Freya's Tears, Obsidian Shard, Book of Thoth (15,650 g)
- Shared: Freya's Tears, Spear of Desolation, Rod of Tahuti
- Community slot 6: Evil Eye (unfinished) → Book of Thoth

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,549 | 1,659 | 0.934 |
| Burst vs tank | 898 | 1,015 | 0.885 |
| 10s sustained vs squishy | 4,413 | 4,036 | 1.093 |
| 10s sustained vs tank | 2,441 | 2,270 | 1.075 |
| Effective health vs physical | 7,971 | 7,159 | 1.113 |
| Effective health vs magical | 7,365 | 6,610 | 1.114 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.970 | 1.348 | 1,928 | 1,685 |
| 4 items | 1.053 | 1.002 | 3,335 | 2,882 |
| 6 items | 0.993 | 1.114 | 4,413 | 4,036 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Gauntlet of Thebes | community | 16% | 192 | 60% vs 53% (+7.1 pt) | 0.528 | model rank #87, quality 0.228 (efficiency 0.31, fit 0.15); the weakest item Ichor kept scores 0.512, 0.284 short | for Helm of Darkness: 0.935 / 0.964 |
| Obsidian Shard | community | 8% | 96 | 47% vs 53% (-5.9 pt) | 0.372 | model rank #13, quality 0.487 (efficiency 0.53, fit 0.44); the weakest item Ichor kept scores 0.512, 0.025 short | for Helm of Darkness: 1.181 / 0.900 |
| Book of Thoth | community | 12% | 144 | 47% vs 53% (-5.9 pt) | 0.392 | model rank #72, quality 0.344 (efficiency 0.49, fit 0.19); the weakest item Ichor kept scores 0.512, 0.168 short | for Kinetic Cuirass: 1.128 / 0.796 |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #3, quality 0.595 (efficiency 0.61, fit 0.58); the weakest item Ichor kept scores 0.512 | — |
| Gluttonous Grimoire | ichor | — | — | not in community record | — | model rank #1, quality 0.627 (efficiency 0.58, fit 0.67); the weakest item Ichor kept scores 0.512 | — |
| Helm of Darkness | ichor | — | — | not in community record | — | model rank #8, quality 0.512 (efficiency 0.50, fit 0.52); the weakest item Ichor kept scores 0.512 | — |


## Merlin (Mid)

Picked by: most-played 'community better'. God record: 631/1309 won (48.2%). Kit: base.

**Verdict: community better.** Damage axis 1.023, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.011 / 0.902). Without the coverage rule: community better; six items only: level. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Spear of Desolation, The Cosmic Horror, Spear of the Magus, Rod of Tahuti, Soul Gem, Obsidian Shard (16,400 g)
- Community: Spear of Desolation, Soul Gem, Rod of Tahuti, Obsidian Shard, Soul Reaver, Book of Thoth (16,300 g)
- Shared: Spear of Desolation, Rod of Tahuti, Soul Gem, Obsidian Shard
- Community slot 6: Evil Eye (unfinished) → Book of Thoth

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 3,356 | 3,280 | 1.023 |
| Burst vs tank | 2,051 | 2,361 | 0.869 |
| 10s sustained vs squishy | 8,836 | 7,702 | 1.147 |
| 10s sustained vs tank | 5,612 | 5,227 | 1.074 |
| Effective health vs physical | 4,666 | 4,666 | 1.000 |
| Effective health vs magical | 3,800 | 3,800 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.020 | 0.856 | 3,539 | 3,425 |
| 4 items | 0.991 | 0.856 | 5,972 | 5,756 |
| 6 items | 1.023 | 1.000 | 8,836 | 7,702 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Soul Reaver | community | 10% | 131 | 52% vs 48% (+3.8 pt) | 0.434 | model rank #16, quality 0.532 (efficiency 0.45, fit 0.62); the weakest item Ichor kept scores 0.673, 0.141 short | for The Cosmic Horror: 1.116 / 1.000 |
| Book of Thoth | community | 19% | 249 | 48% vs 48% (-0.2 pt) | 0.421 | model rank #22, quality 0.456 (efficiency 0.49, fit 0.42); the weakest item Ichor kept scores 0.673, 0.217 short | for The Cosmic Horror: 0.997 / 1.000 |
| The Cosmic Horror | ichor | — | — | not in community record | — | model rank #4, quality 0.758 (efficiency 0.52, fit 1.00); the weakest item Ichor kept scores 0.673 | — |
| Spear of the Magus | ichor | — | — | not in community record | — | model rank #7, quality 0.673 (efficiency 0.56, fit 0.79); the weakest item Ichor kept scores 0.673 | — |


## Sun Wukong (Solo)

Picked by: most-played 'Ichor better'. God record: 745/1439 won (51.8%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.594, survival axis 1.108 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.501 / 1.011). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Golden Blade, Berserker's Shield, Kinetic Cuirass, Shield Splitter, Tyrfing, Amanita Charm (14,400 g)
- Community: Shifter's Shield, Brawler’s Beat Stick, Freya's Tears, Rod of Tahuti, Eye of Erebus, Devourer's Gauntlet (15,950 g)
- Community slot 4: Sundering Echo (unscoreable) → Eye of Erebus
- Community slot 6: Medal of Defense (unfinished) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 799 | 784 | 1.020 |
| Burst vs tank | 538 | 542 | 0.992 |
| 10s sustained vs squishy | 4,966 | 1,916 | 2.592 |
| 10s sustained vs tank | 3,082 | 1,251 | 2.463 |
| Effective health vs physical | 11,192 | 9,348 | 1.197 |
| Effective health vs magical | 8,713 | 8,503 | 1.025 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.069 | 0.918 | 1,862 | 1,487 |
| 4 items | 1.986 | 1.017 | 3,324 | 1,303 |
| 6 items | 1.594 | 1.108 | 4,966 | 1,916 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Shifter's Shield | community | 24% | 345 | 57% vs 52% (+5.2 pt) | 0.518 | model rank #19, quality 0.461 (efficiency 0.50, fit 0.42); the weakest item Ichor kept scores 0.552, 0.091 short | for Amanita Charm: 1.083 / 0.936 |
| Brawler’s Beat Stick | community | 14% | 201 | 54% vs 52% (+2.2 pt) | 0.473 | model rank #68, quality 0.344 (efficiency 0.46, fit 0.23); the weakest item Ichor kept scores 0.552, 0.208 short | for Amanita Charm: 1.093 / 0.838 |
| Freya's Tears | community | 19% | 273 | 55% vs 52% (+3.2 pt) | 0.490 | model rank #30, quality 0.440 (efficiency 0.61, fit 0.27); the weakest item Ichor kept scores 0.552, 0.112 short | for Amanita Charm: 1.019 / 0.908 |
| Rod of Tahuti | community | 3% | 43 | 57% vs 52% (+5.2 pt) | 0.433 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Amanita Charm: 1.056 / 0.756 |
| Eye of Erebus | community | 23% | 331 | 55% vs 52% (+3.2 pt) | 0.496 | model rank #77, quality 0.314 (efficiency 0.55, fit 0.08); the weakest item Ichor kept scores 0.552, 0.238 short | for Amanita Charm: 1.259 / 0.839 |
| Devourer's Gauntlet | community | 16% | 230 | 56% vs 52% (+4.2 pt) | 0.496 | model rank #56, quality 0.386 (efficiency 0.40, fit 0.37); the weakest item Ichor kept scores 0.552, 0.167 short | for Berserker's Shield: 1.109 / 0.983 |
| Golden Blade | ichor | — | — | not in community record | — | model rank #1, quality 0.583 (efficiency 0.52, fit 0.65); the weakest item Ichor kept scores 0.552 | — |
| Berserker's Shield | ichor | — | — | not in community record | — | model rank #2, quality 0.571 (efficiency 0.72, fit 0.42); the weakest item Ichor kept scores 0.552 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #3, quality 0.566 (efficiency 0.61, fit 0.52); the weakest item Ichor kept scores 0.552 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #4, quality 0.566 (efficiency 0.65, fit 0.48); the weakest item Ichor kept scores 0.552 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #6, quality 0.552 (efficiency 0.54, fit 0.56); the weakest item Ichor kept scores 0.552 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #5, quality 0.553 (efficiency 0.69, fit 0.42); the weakest item Ichor kept scores 0.552 | — |


## Cu Chulainn (Solo)

Picked by: no 'community better' god; most-played 'trade-off'. God record: 638/1351 won (47.2%). Kit: base.

**Verdict: trade-off.** Damage axis 1.408, survival axis 0.871 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.222 / 0.876). Without the coverage rule: trade-off; six items only: trade-off. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Golden Blade, Berserker's Shield, Kinetic Cuirass, Shield Splitter, Tyrfing, Amanita Charm (14,400 g)
- Community: Shifter's Shield, Brawler’s Beat Stick, Freya's Tears, Hide of the Nemean Lion, Mystical Mail, Devourer's Gauntlet (15,450 g)
- Community slot 4: Sundering Echo (unscoreable) → Mystical Mail
- Community slot 6: Medal of Defense (unfinished) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,791 | 1,635 | 1.096 |
| Burst vs tank | 1,136 | 986 | 1.152 |
| 10s sustained vs squishy | 5,187 | 2,971 | 1.746 |
| 10s sustained vs tank | 3,215 | 1,803 | 1.784 |
| Effective health vs physical | 11,329 | 13,754 | 0.824 |
| Effective health vs magical | 8,891 | 9,665 | 0.920 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.991 | 0.917 | 2,280 | 2,159 |
| 4 items | 1.308 | 0.842 | 3,702 | 2,485 |
| 6 items | 1.408 | 0.871 | 5,187 | 2,971 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Shifter's Shield | community | 57% | 770 | 49% vs 47% (+1.8 pt) | 0.454 | model rank #32, quality 0.404 (efficiency 0.50, fit 0.31); the weakest item Ichor kept scores 0.497, 0.093 short | for Amanita Charm: 1.049 / 0.937 |
| Brawler’s Beat Stick | community | 23% | 311 | 53% vs 47% (+5.8 pt) | 0.475 | model rank #74, quality 0.317 (efficiency 0.46, fit 0.18); the weakest item Ichor kept scores 0.497, 0.179 short | for Amanita Charm: 1.057 / 0.840 |
| Freya's Tears | community | 29% | 392 | 50% vs 47% (+2.8 pt) | 0.451 | model rank #29, quality 0.409 (efficiency 0.61, fit 0.21); the weakest item Ichor kept scores 0.497, 0.088 short | for Amanita Charm: 0.998 / 0.909 |
| Hide of the Nemean Lion | community | 9% | 122 | 52% vs 47% (+4.8 pt) | 0.429 | model rank #47, quality 0.380 (efficiency 0.54, fit 0.22); the weakest item Ichor kept scores 0.497, 0.117 short | for Amanita Charm: 1.027 / 0.890 |
| Mystical Mail | community | 8% | 108 | 50% vs 47% (+2.8 pt) | 0.407 | model rank #69, quality 0.328 (efficiency 0.44, fit 0.22); the weakest item Ichor kept scores 0.497, 0.169 short | for Amanita Charm: 1.019 / 0.884 |
| Devourer's Gauntlet | community | 8% | 108 | 42% vs 47% (-5.2 pt) | 0.328 | model rank #63, quality 0.349 (efficiency 0.40, fit 0.30); the weakest item Ichor kept scores 0.497, 0.148 short | for Berserker's Shield: 1.073 / 0.990 |
| Golden Blade | ichor | — | — | not in community record | — | model rank #2, quality 0.532 (efficiency 0.52, fit 0.54); the weakest item Ichor kept scores 0.497 | — |
| Berserker's Shield | ichor | — | — | not in community record | — | model rank #1, quality 0.559 (efficiency 0.72, fit 0.39); the weakest item Ichor kept scores 0.497 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #5, quality 0.510 (efficiency 0.61, fit 0.41); the weakest item Ichor kept scores 0.497 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #4, quality 0.517 (efficiency 0.65, fit 0.38); the weakest item Ichor kept scores 0.497 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #3, quality 0.531 (efficiency 0.54, fit 0.52); the weakest item Ichor kept scores 0.497 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #6, quality 0.497 (efficiency 0.69, fit 0.31); the weakest item Ichor kept scores 0.497 | — |


## Athena (Support)

Picked by: most-played 'Ichor better'. God record: 734/1375 won (53.4%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.137, survival axis 1.222 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.327 / 1.059). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 84%, community 83%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Erosion (enemy shields); Stampede (movement).

- Ichor: Kinetic Cuirass, Shield Splitter, Freya's Tears, Draconic Scale, Amanita Charm, Erosion (14,850 g)
- Community: Gauntlet of Thebes, Stampede, Freya's Tears, Genji's Guard, Hide of the Nemean Lion, Jotunn's Revenge (14,500 g)
- Shared: Freya's Tears
- Community slot 6: Medal of Defense (unfinished) → Jotunn's Revenge

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,103 | 982 | 1.122 |
| Burst vs tank | 697 | 560 | 1.244 |
| 10s sustained vs squishy | 3,192 | 2,988 | 1.068 |
| 10s sustained vs tank | 1,947 | 1,739 | 1.119 |
| Effective health vs physical | 15,767 | 12,703 | 1.241 |
| Effective health vs magical | 13,517 | 11,236 | 1.203 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.509 | 1.013 | 3,024 | 1,703 |
| 4 items | 1.364 | 0.960 | 3,093 | 2,148 |
| 6 items | 1.137 | 1.222 | 3,192 | 2,988 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Gauntlet of Thebes | community | 26% | 358 | 50% vs 53% (-3.4 pt) | 0.448 | model rank #128, quality 0.242 (efficiency 0.31, fit 0.17); the weakest item Ichor kept scores 0.564, 0.322 short | for Draconic Scale: 1.015 / 1.054 |
| Stampede | community | 13% | 179 | 51% vs 53% (-2.4 pt) | 0.436 | model rank #35, quality 0.454 (efficiency 0.51, fit 0.39); the weakest item Ichor kept scores 0.564, 0.110 short | for Erosion: 1.000 / 0.970 |
| Genji's Guard | community | 7% | 96 | 53% vs 53% (-0.4 pt) | 0.432 | model rank #12, quality 0.519 (efficiency 0.70, fit 0.33); the weakest item Ichor kept scores 0.564, 0.044 short | for Erosion: 1.058 / 0.943 |
| Hide of the Nemean Lion | community | 4% | 55 | 62% vs 53% (+8.6 pt) | 0.486 | model rank #31, quality 0.468 (efficiency 0.54, fit 0.39); the weakest item Ichor kept scores 0.564, 0.095 short | for Erosion: 1.051 / 1.002 |
| Jotunn's Revenge | community | 9% | 124 | 59% vs 53% (+5.6 pt) | 0.501 | model rank #43, quality 0.438 (efficiency 0.65, fit 0.22); the weakest item Ichor kept scores 0.564, 0.125 short | for Erosion: 1.164 / 0.870 |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #1, quality 0.663 (efficiency 0.61, fit 0.71); the weakest item Ichor kept scores 0.564 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #5, quality 0.571 (efficiency 0.65, fit 0.49); the weakest item Ichor kept scores 0.564 | — |
| Draconic Scale | ichor | — | — | not in community record | — | model rank #4, quality 0.574 (efficiency 0.54, fit 0.61); the weakest item Ichor kept scores 0.564 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #2, quality 0.650 (efficiency 0.69, fit 0.61); the weakest item Ichor kept scores 0.564 | — |
| Erosion | ichor | — | — | not in community record | — | model rank #6, quality 0.564 (efficiency 0.52, fit 0.61); the weakest item Ichor kept scores 0.564 | — |


## Ymir (Support)

Picked by: no 'community better' god; most-played 'trade-off'. God record: 756/1421 won (53.2%). Kit: base.

**Verdict: trade-off.** Damage axis 0.768, survival axis 1.044 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.851 / 1.158). Without the coverage rule: trade-off; six items only: community better. Simulated share Ichor 84%, community 78%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Erosion (enemy shields); Hussar's Wings (movement).

- Ichor: Kinetic Cuirass, Draconic Scale, Freya's Tears, Shifter's Shield, Amanita Charm, Erosion (15,200 g)
- Community: Devourer's Gauntlet, Berserker's Shield, Shogun's Ofuda, Freya's Tears, Kinetic Cuirass, Hussar's Wings (15,900 g)
- Shared: Kinetic Cuirass, Freya's Tears
- Community slot 6: Medal of Defense (unfinished) → Hussar's Wings

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 432 | 491 | 0.881 |
| Burst vs tank | 250 | 280 | 0.893 |
| 10s sustained vs squishy | 2,344 | 3,566 | 0.657 |
| 10s sustained vs tank | 1,398 | 2,080 | 0.672 |
| Effective health vs physical | 17,809 | 16,766 | 1.062 |
| Effective health vs magical | 15,516 | 15,136 | 1.025 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.931 | 1.277 | 1,926 | 1,999 |
| 4 items | 0.862 | 1.165 | 2,246 | 2,717 |
| 6 items | 0.768 | 1.044 | 2,344 | 3,566 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 33% | 469 | 60% vs 53% (+6.8 pt) | 0.554 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Draconic Scale: 1.244 / 1.024 |
| Berserker's Shield | community | 32% | 455 | 59% vs 53% (+5.8 pt) | 0.543 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Erosion: 1.044 / 0.989 |
| Shogun's Ofuda | community | 20% | 284 | 58% vs 53% (+4.8 pt) | 0.523 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Erosion: 1.074 / 0.977 |
| Hussar's Wings | community | 3% | 43 | 54% vs 53% (+0.8 pt) | 0.389 | model rank #11, quality 0.521 (efficiency 0.40, fit 0.64); the weakest item Ichor kept scores 0.573, 0.052 short | for Erosion: 1.009 / 1.090 |
| Draconic Scale | ichor | — | — | not in community record | — | model rank #4, quality 0.589 (efficiency 0.54, fit 0.64); the weakest item Ichor kept scores 0.573 | — |
| Shifter's Shield | ichor | — | — | not in community record | — | model rank #6, quality 0.573 (efficiency 0.50, fit 0.64); the weakest item Ichor kept scores 0.573 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #2, quality 0.665 (efficiency 0.69, fit 0.64); the weakest item Ichor kept scores 0.573 | — |
| Erosion | ichor | — | — | not in community record | — | model rank #5, quality 0.579 (efficiency 0.52, fit 0.64); the weakest item Ichor kept scores 0.573 | — |

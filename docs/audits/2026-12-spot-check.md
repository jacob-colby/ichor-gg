# Done criterion 3: the 10-god spot check (rebuilt 2026-12-21, OB50)

A packet for Jacob's sitting: ten Conquest gods, two per role, each with the
side-by-side verdict and the numbers behind it. **Diagnosis only.** Nothing here
changes a model, a weight, a verdict, `COVERAGE_MIN` or `COVERAGE_GAP`.

This replaces the 2026-11-14 packet and the two 2026-12-14 ones (all in this
file's git history). The last one was built on OB49 data after #195. OB50
(items, gods and the community window) landed on 2026-12-20 and moved enough
verdicts that five of its ten no longer fit the selection rule, so the rule was
re-run unchanged on the new data.

This is a dated, point-in-time file. It goes stale on the next
`chore(data): daily community refresh`; the live verdicts are on each god's page.

## Inputs and the commands every number came from

Run from `pipeline/` on `66cc4ad4` (main with the 2026-12-20 OB50 refresh and
#207's Echo items), Linux:

| Command | What it gave |
|---|---|
| `python -m smite.calibrate --control` | input fingerprint **`166fda4900d5`**, random-core baseline 6.1%, eff 0.70 : fit 0.30 gives 42.8% (7.1x chance), eff 0.45 : fit 0.55 gives 39.0% (6.4x). (`_calibration.md` is stamped `047109f54fd7`, a different dataset, not used.) |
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

**Readable counts this run: 82 of 98**, Carry 20, Jungle 18, Mid 19, Solo 15,
Support 10. Every role has at least two.

**Quotas: met without a swap.** Community better 3 (Ullr, Mercury, Merlin).
Damage-only 5 (Hachiman, Ullr, Mercury, Kumbhakarna, Ymir).

**Rule hits worth stating up front:**

- **Nemesis now reads level**, so the Nemesis rule falls through and Jungle's
  slot A is the most-played "Ichor better" god, Loki.
- **Solo and Support still have no "community better" god**, so slot B falls
  to the most-played trade-off: Sun Wukong and Ymir.
- **Kept from the OB49 packet:** Ullr, Merlin, Sun Wukong, Kumbhakarna, Ymir.
  **New:** Hachiman, Loki, Mercury, Janus, Hua Mulan. Out: Cupid and Nemesis
  (now level), Ravana and Cu Chulainn (no longer drawn), Ra (Janus is now the
  most-played "Ichor better" Mid).

## The ten

| Role | God | Slot | Matches | Verdict | Damage-only | Weighted damage / survival | Six-item damage / survival |
|---|---|---|---:|---|---|---|---|
| Carry | Hachiman | A | 876 | Ichor better | yes (Tekko-Kagi) | 0.968 / 1.312 | 0.922 / 1.374 |
| Carry | Ullr | B | 413 | community better | yes (Tekko-Kagi) | 0.921 / 1.031 | 0.741 / 1.095 |
| Jungle | Loki | A | 620 | Ichor better | no | 1.060 / 0.963 | 1.087 / 0.945 |
| Jungle | Mercury | B | 374 | community better | yes (Musashi's Dual Swords) | 0.948 / 0.988 | 1.008 / 0.963 |
| Mid | Janus | A | 893 | Ichor better | no | 1.055 / 1.037 | 1.027 / 1.114 |
| Mid | Merlin | B | 487 | community better | no | 1.014 / 0.902 | 1.032 / 1.000 |
| Solo | Hua Mulan | A | 286 | Ichor better | no | 1.044 / 1.107 | 1.011 / 1.249 |
| Solo | Sun Wukong | B (fallback) | 540 | trade-off | no | 1.275 / 0.934 | 1.251 / 0.983 |
| Support | Kumbhakarna | A | 584 | Ichor better | yes (Erosion, Stone of Binding, Stampede) | 1.177 / 0.981 | 1.244 / 0.934 |
| Support | Ymir | B (fallback) | 527 | trade-off | yes (Erosion) | 0.841 / 1.198 | 0.739 / 1.166 |

Tally: Ichor better 5, community better 3, trade-off 2. The pages are linked
from the pull request.

### What stands out across the ten (for the sitting, not a finding)

- **The OB50 community window is young.** 5,565 matches in all, and these ten
  have 286 to 893 each, against 769 to 2,142 on OB49. Community item win rates
  and their Wilson bounds below rest on far fewer games than last time.
- **Pairs share a six.** Janus and Merlin get the identical six and read
  opposite ways, so that verdict comes from the kit, not the items. Kumbhakarna
  and Ymir share a six again; Loki and Mercury share five.
- **The Mid template changed.** The Cosmic Horror (simulated since #207) now
  stands where Doom Orb was, on Janus and Merlin alike.
- **Hua Mulan's six is all protection** (Berserker's Shield, Kinetic Cuirass,
  Shield Splitter, Freya's Tears, Draconic Scale, Amanita Charm) and reads
  Ichor better. It is the place to ask whether a Solo with no damage item is
  what you would build.
- **Close calls:** Mercury and Merlin read level on six items alone and are
  community better only through the 2 and 4 item points. Seven of the ten read
  differently on six items alone.
- **Erosion is still counted as zero** on both Support gods.

# Per god

## Hachiman (Carry)

Picked by: most-played 'Ichor better'. God record: 439/876 won (50.1%). Kit: base.

**Verdict: Ichor better.** Damage axis 0.922, survival axis 1.374 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.968 / 1.312). Without the coverage rule: Ichor better; six items only: trade-off. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Tekko-Kagi (movement).

- Ichor: Tyrfing, The Reaper, Tekko-Kagi, Riptalon, Silverbranch Bow, Demon Blade (15,800 g)
- Community: Devourer's Gauntlet, Dagger of Frenzy, Dominance, Deathbringer, Demon Blade, Silverbranch Bow (15,950 g)
- Shared: Silverbranch Bow, Demon Blade
- Community slot 6: Manchu Bow (unfinished) → Silverbranch Bow

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,201 | 1,276 | 0.941 |
| Burst vs tank | 746 | 815 | 0.914 |
| 10s sustained vs squishy | 10,680 | 11,202 | 0.953 |
| 10s sustained vs tank | 6,668 | 7,573 | 0.880 |
| Effective health vs physical | 6,205 | 4,196 | 1.479 |
| Effective health vs magical | 4,654 | 3,643 | 1.277 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.045 | 1.196 | 2,813 | 2,635 |
| 4 items | 0.942 | 1.374 | 5,217 | 5,605 |
| 6 items | 0.922 | 1.374 | 10,680 | 11,202 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 62% | 543 | 48% vs 50% (-2.1 pt) | 0.439 | model rank #31, quality 0.357 (efficiency 0.40, fit 0.31); the weakest item Ichor kept scores 0.525, 0.168 short | for The Reaper: 1.041 / 0.801 |
| Dagger of Frenzy | community | 49% | 429 | 47% vs 50% (-3.1 pt) | 0.424 | model rank #22, quality 0.409 (efficiency 0.43, fit 0.38); the weakest item Ichor kept scores 0.525, 0.117 short | for The Reaper: 1.063 / 0.727 |
| Dominance | community | 32% | 280 | 47% vs 50% (-3.1 pt) | 0.414 | model rank #9, quality 0.518 (efficiency 0.47, fit 0.56); the weakest item Ichor kept scores 0.525, 0.007 short | for The Reaper: 1.023 / 0.727 |
| Deathbringer | community | 16% | 140 | 43% vs 50% (-7.1 pt) | 0.350 | model rank #18, quality 0.433 (efficiency 0.41, fit 0.45); the weakest item Ichor kept scores 0.525, 0.092 short | for The Reaper: 1.042 / 0.727 |
| Tyrfing | ichor | 4% | 35 | 37% vs 50% (-13.1 pt) | 0.232 | model rank #1, quality 0.616 (efficiency 0.54, fit 0.69); the weakest item Ichor kept scores 0.525 | — |
| The Reaper | ichor | — | — | not in community record | — | model rank #6, quality 0.525 (efficiency 0.56, fit 0.49); the weakest item Ichor kept scores 0.525 | — |
| Tekko-Kagi | ichor | — | — | not in community record | — | model rank #3, quality 0.559 (efficiency 0.48, fit 0.64); the weakest item Ichor kept scores 0.525 | — |
| Riptalon | ichor | — | — | not in community record | — | model rank #2, quality 0.562 (efficiency 0.45, fit 0.67); the weakest item Ichor kept scores 0.525 | — |


## Ullr (Carry)

Picked by: most-played 'community better'. God record: 214/413 won (51.8%). Kit: base.

**Verdict: community better.** Damage axis 0.741, survival axis 1.095 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.921 / 1.031). Without the coverage rule: community better; six items only: trade-off. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Tekko-Kagi (movement).

- Ichor: Lernaean Bow, Jotunn's Revenge, Tyrfing, Tekko-Kagi, Riptalon, Demon Blade (15,400 g)
- Community: Transcendence, Hydra's Lament, Jotunn's Revenge, Heartseeker, Titan's Bane, The Crusher (15,850 g)
- Shared: Jotunn's Revenge
- Community slot 6: Blinking Abyss (unscoreable) → The Crusher

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,435 | 2,693 | 0.533 |
| Burst vs tank | 880 | 1,846 | 0.477 |
| 10s sustained vs squishy | 9,877 | 8,716 | 1.133 |
| 10s sustained vs tank | 6,091 | 5,807 | 1.049 |
| Effective health vs physical | 4,581 | 4,148 | 1.104 |
| Effective health vs magical | 3,953 | 3,644 | 1.085 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.147 | 1.000 | 2,767 | 2,017 |
| 4 items | 0.918 | 1.000 | 5,854 | 5,049 |
| 6 items | 0.741 | 1.095 | 9,877 | 8,716 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Transcendence | community | 88% | 363 | 52% vs 52% (+0.2 pt) | 0.469 | model rank #33, quality 0.334 (efficiency 0.50, fit 0.17); the weakest item Ichor kept scores 0.499, 0.165 short | for Tekko-Kagi: 1.039 / 1.000 |
| Hydra's Lament | community | 68% | 281 | 53% vs 52% (+1.2 pt) | 0.472 | model rank #12, quality 0.461 (efficiency 0.55, fit 0.37); the weakest item Ichor kept scores 0.499, 0.038 short | for Riptalon: 0.997 / 0.914 |
| Heartseeker | community | 55% | 227 | 57% vs 52% (+5.2 pt) | 0.503 | model rank #9, quality 0.488 (efficiency 0.45, fit 0.52); the weakest item Ichor kept scores 0.499, 0.011 short | for Riptalon: 1.151 / 0.914 |
| Titan's Bane | community | 23% | 95 | 55% vs 52% (+3.2 pt) | 0.447 | model rank #14, quality 0.453 (efficiency 0.48, fit 0.42); the weakest item Ichor kept scores 0.499, 0.046 short | for Riptalon: 1.087 / 0.914 |
| The Crusher | community | 12% | 50 | 45% vs 52% (-6.8 pt) | 0.312 | model rank #13, quality 0.460 (efficiency 0.50, fit 0.42); the weakest item Ichor kept scores 0.499, 0.040 short | for Riptalon: 1.149 / 0.914 |
| Lernaean Bow | ichor | — | — | not in community record | — | model rank #6, quality 0.499 (efficiency 0.48, fit 0.51); the weakest item Ichor kept scores 0.499 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #1, quality 0.560 (efficiency 0.54, fit 0.58); the weakest item Ichor kept scores 0.499 | — |
| Tekko-Kagi | ichor | — | — | not in community record | — | model rank #4, quality 0.522 (efficiency 0.48, fit 0.56); the weakest item Ichor kept scores 0.499 | — |
| Riptalon | ichor | — | — | not in community record | — | model rank #5, quality 0.500 (efficiency 0.45, fit 0.55); the weakest item Ichor kept scores 0.499 | — |
| Demon Blade | ichor | — | — | not in community record | — | model rank #3, quality 0.523 (efficiency 0.39, fit 0.66); the weakest item Ichor kept scores 0.499 | — |


## Loki (Jungle)

Picked by: most-played 'Ichor better'. God record: 332/620 won (53.5%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.087, survival axis 0.945 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.060 / 0.963). Without the coverage rule: Ichor better; six items only: trade-off. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Jotunn's Revenge, Eye of the Storm, Pendulum Blade, The Crusher, Heartseeker, Titan's Bane (16,350 g)
- Community: Hydra's Lament, Jotunn's Revenge, Barbed Carver, Heartseeker, Titan's Bane, The Crusher (15,950 g)
- Shared: Jotunn's Revenge, The Crusher, Heartseeker, Titan's Bane
- Community slot 6: Lucerne Hammer (unfinished) → The Crusher

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,647 | 1,563 | 1.054 |
| Burst vs tank | 1,203 | 1,123 | 1.072 |
| 10s sustained vs squishy | 5,661 | 5,128 | 1.104 |
| 10s sustained vs tank | 3,980 | 3,550 | 1.121 |
| Effective health vs physical | 4,117 | 4,387 | 0.938 |
| Effective health vs magical | 3,702 | 3,890 | 0.952 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.067 | 1.000 | 1,495 | 1,395 |
| 4 items | 1.026 | 0.945 | 3,114 | 2,794 |
| 6 items | 1.087 | 0.945 | 5,661 | 5,128 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Hydra's Lament | community | 34% | 211 | 56% vs 54% (+2.5 pt) | 0.492 | model rank #11, quality 0.629 (efficiency 0.55, fit 0.71); the weakest item Ichor kept scores 0.718, 0.088 short | for Pendulum Blade: 0.959 / 1.000 |
| Barbed Carver | community | 15% | 93 | 55% vs 54% (+1.5 pt) | 0.447 | model rank #22, quality 0.492 (efficiency 0.36, fit 0.62); the weakest item Ichor kept scores 0.718, 0.226 short | for Eye of the Storm: 0.955 / 1.058 |
| Eye of the Storm | ichor | 10% | 62 | 48% vs 54% (-5.5 pt) | 0.364 | model rank #5, quality 0.726 (efficiency 0.54, fit 0.91); the weakest item Ichor kept scores 0.718 | — |
| Pendulum Blade | ichor | — | — | not in community record | — | model rank #6, quality 0.718 (efficiency 0.44, fit 1.00); the weakest item Ichor kept scores 0.718 | — |


## Mercury (Jungle)

Picked by: most-played 'community better'. God record: 212/374 won (56.7%). Kit: base.

**Verdict: community better.** Damage axis 1.008, survival axis 0.963 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.948 / 0.988). Without the coverage rule: community better; six items only: level. Simulated share Ichor 100%, community 83%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Musashi's Dual Swords (movement).

- Ichor: Jotunn's Revenge, Tyrfing, Pendulum Blade, The Crusher, Titan's Bane, Heartseeker (16,150 g)
- Community: Rage, Dagger of Frenzy, Deathbringer, Musashi's Dual Swords, Dominance, Devourer's Gauntlet (15,450 g)
- Community slot 6: Blinking Abyss (unscoreable) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,252 | 915 | 1.368 |
| Burst vs tank | 896 | 583 | 1.536 |
| 10s sustained vs squishy | 6,202 | 8,986 | 0.690 |
| 10s sustained vs tank | 4,282 | 6,028 | 0.710 |
| Effective health vs physical | 4,117 | 4,291 | 0.960 |
| Effective health vs magical | 3,752 | 3,879 | 0.967 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.004 | 1.000 | 2,626 | 2,552 |
| 4 items | 0.843 | 1.000 | 4,084 | 6,209 |
| 6 items | 1.008 | 0.963 | 6,202 | 8,986 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Rage | community | 68% | 254 | 58% vs 57% (+1.3 pt) | 0.517 | model rank #20, quality 0.466 (efficiency 0.48, fit 0.45); the weakest item Ichor kept scores 0.623, 0.158 short | for Jotunn's Revenge: 1.071 / 1.000 |
| Dagger of Frenzy | community | 62% | 232 | 61% vs 57% (+4.3 pt) | 0.548 | model rank #34, quality 0.345 (efficiency 0.43, fit 0.26); the weakest item Ichor kept scores 0.623, 0.279 short | for Jotunn's Revenge: 1.120 / 1.000 |
| Deathbringer | community | 66% | 247 | 59% vs 57% (+2.3 pt) | 0.529 | model rank #25, quality 0.431 (efficiency 0.41, fit 0.45); the weakest item Ichor kept scores 0.623, 0.192 short | for Jotunn's Revenge: 1.064 / 1.000 |
| Musashi's Dual Swords | community | 18% | 67 | 48% vs 57% (-8.7 pt) | 0.363 | model rank #30, quality 0.400 (efficiency 0.35, fit 0.45); the weakest item Ichor kept scores 0.623, 0.223 short | for Jotunn's Revenge: 1.030 / 1.000 |
| Dominance | community | 10% | 37 | 56% vs 57% (-0.7 pt) | 0.409 | model rank #16, quality 0.518 (efficiency 0.47, fit 0.56); the weakest item Ichor kept scores 0.623, 0.105 short | for Jotunn's Revenge: 1.109 / 1.000 |
| Devourer's Gauntlet | community | 17% | 64 | 53% vs 57% (-3.7 pt) | 0.411 | model rank #31, quality 0.372 (efficiency 0.37, fit 0.38); the weakest item Ichor kept scores 0.623, 0.252 short | for Jotunn's Revenge: 1.099 / 1.106 |
| Jotunn's Revenge | ichor | — | — | not in community record | — | model rank #1, quality 0.746 (efficiency 0.65, fit 0.84); the weakest item Ichor kept scores 0.623 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #3, quality 0.639 (efficiency 0.54, fit 0.73); the weakest item Ichor kept scores 0.623 | — |
| Pendulum Blade | ichor | — | — | not in community record | — | model rank #4, quality 0.637 (efficiency 0.44, fit 0.84); the weakest item Ichor kept scores 0.623 | — |
| The Crusher | ichor | — | — | not in community record | — | model rank #5, quality 0.630 (efficiency 0.50, fit 0.76); the weakest item Ichor kept scores 0.623 | — |
| Titan's Bane | ichor | 9% | 34 | 50% vs 57% (-6.7 pt) | 0.341 | model rank #6, quality 0.623 (efficiency 0.48, fit 0.76); the weakest item Ichor kept scores 0.623 | — |
| Heartseeker | ichor | — | — | not in community record | — | model rank #2, quality 0.658 (efficiency 0.45, fit 0.86); the weakest item Ichor kept scores 0.623 | — |


## Janus (Mid)

Picked by: most-played 'Ichor better'. God record: 453/893 won (50.7%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.027, survival axis 1.114 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.055 / 1.037). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Spear of Desolation, The Cosmic Horror, Spear of the Magus, Rod of Tahuti, Soul Gem, Obsidian Shard (16,400 g)
- Community: Spear of Desolation, Chronos' Pendant, Rod of Tahuti, Obsidian Shard, Dreamer's Idol, Book of Thoth (16,750 g)
- Shared: Spear of Desolation, Rod of Tahuti, Obsidian Shard
- Community slot 5: Evil Eye (unfinished) → Book of Thoth

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 2,884 | 2,762 | 1.044 |
| Burst vs tank | 1,791 | 1,797 | 0.997 |
| 10s sustained vs squishy | 7,615 | 7,194 | 1.059 |
| 10s sustained vs tank | 4,682 | 4,641 | 1.009 |
| Effective health vs physical | 4,214 | 3,760 | 1.121 |
| Effective health vs magical | 3,764 | 3,399 | 1.107 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.071 | 1.000 | 2,861 | 2,895 |
| 4 items | 1.068 | 1.000 | 4,673 | 4,585 |
| 6 items | 1.027 | 1.114 | 7,615 | 7,194 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Chronos' Pendant | community | 14% | 125 | 50% vs 51% (-0.7 pt) | 0.410 | model rank #13, quality 0.616 (efficiency 0.57, fit 0.67); the weakest item Ichor kept scores 0.667, 0.051 short | for Soul Gem: 0.946 / 0.898 |
| Dreamer's Idol | community | 6% | 54 | 53% vs 51% (+2.3 pt) | 0.406 | model rank #9, quality 0.656 (efficiency 0.53, fit 0.78); the weakest item Ichor kept scores 0.667, 0.011 short | for Soul Gem: 1.154 / 0.898 |
| Book of Thoth | community | 23% | 205 | 50% vs 51% (-0.7 pt) | 0.430 | model rank #23, quality 0.468 (efficiency 0.49, fit 0.44); the weakest item Ichor kept scores 0.667, 0.199 short | for Spear of the Magus: 0.964 / 1.000 |
| The Cosmic Horror | ichor | — | — | not in community record | — | model rank #4, quality 0.758 (efficiency 0.52, fit 1.00); the weakest item Ichor kept scores 0.667 | — |
| Spear of the Magus | ichor | — | — | not in community record | — | model rank #7, quality 0.667 (efficiency 0.56, fit 0.78); the weakest item Ichor kept scores 0.667 | — |
| Soul Gem | ichor | 23% | 205 | 49% vs 51% (-1.7 pt) | 0.420 | model rank #3, quality 0.762 (efficiency 0.52, fit 1.00); the weakest item Ichor kept scores 0.667 | — |


## Merlin (Mid)

Picked by: most-played 'community better'. God record: 233/487 won (47.8%). Kit: base.

**Verdict: community better.** Damage axis 1.032, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.014 / 0.902). Without the coverage rule: community better; six items only: level. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Spear of Desolation, The Cosmic Horror, Spear of the Magus, Rod of Tahuti, Soul Gem, Obsidian Shard (16,400 g)
- Community: Spear of Desolation, Soul Gem, Rod of Tahuti, Obsidian Shard, Soul Reaver, Book of Thoth (16,300 g)
- Shared: Spear of Desolation, Rod of Tahuti, Soul Gem, Obsidian Shard
- Community slot 6: Evil Eye (unfinished) → Book of Thoth

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 3,356 | 3,280 | 1.023 |
| Burst vs tank | 2,060 | 2,310 | 0.892 |
| 10s sustained vs squishy | 8,860 | 7,725 | 1.147 |
| 10s sustained vs tank | 5,636 | 5,189 | 1.086 |
| Effective health vs physical | 4,667 | 4,667 | 1.000 |
| Effective health vs magical | 3,792 | 3,792 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.019 | 0.857 | 3,560 | 3,450 |
| 4 items | 0.991 | 0.857 | 5,993 | 5,780 |
| 6 items | 1.032 | 1.000 | 8,860 | 7,725 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Soul Reaver | community | 9% | 44 | 50% vs 48% (+2.2 pt) | 0.358 | model rank #16, quality 0.532 (efficiency 0.45, fit 0.62); the weakest item Ichor kept scores 0.673, 0.141 short | for The Cosmic Horror: 1.106 / 1.000 |
| Book of Thoth | community | 19% | 93 | 49% vs 48% (+1.2 pt) | 0.395 | model rank #22, quality 0.456 (efficiency 0.49, fit 0.42); the weakest item Ichor kept scores 0.673, 0.217 short | for The Cosmic Horror: 0.997 / 1.000 |
| The Cosmic Horror | ichor | — | — | not in community record | — | model rank #4, quality 0.758 (efficiency 0.52, fit 1.00); the weakest item Ichor kept scores 0.673 | — |
| Spear of the Magus | ichor | — | — | not in community record | — | model rank #7, quality 0.673 (efficiency 0.56, fit 0.79); the weakest item Ichor kept scores 0.673 | — |


## Hua Mulan (Solo)

Picked by: most-played 'Ichor better'. God record: 152/286 won (53.1%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.011, survival axis 1.249 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.044 / 1.107). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Berserker's Shield, Kinetic Cuirass, Shield Splitter, Freya's Tears, Draconic Scale, Amanita Charm (14,850 g)
- Community: Shifter's Shield, Brawler’s Beat Stick, Freya's Tears, Genji's Guard, Hide of the Nemean Lion, Devourer's Gauntlet (15,250 g)
- Shared: Freya's Tears
- Community slot 5: Sundering Echo (unscoreable) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 831 | 783 | 1.062 |
| Burst vs tank | 569 | 486 | 1.171 |
| 10s sustained vs squishy | 2,694 | 2,990 | 0.901 |
| 10s sustained vs tank | 1,743 | 1,868 | 0.934 |
| Effective health vs physical | 16,250 | 11,419 | 1.423 |
| Effective health vs magical | 12,385 | 11,300 | 1.096 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.961 | 1.063 | 2,012 | 1,861 |
| 4 items | 1.172 | 1.021 | 2,587 | 2,313 |
| 6 items | 1.011 | 1.249 | 2,694 | 2,990 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Shifter's Shield | community | 32% | 92 | 43% vs 53% (-10.1 pt) | 0.338 | model rank #11, quality 0.496 (efficiency 0.50, fit 0.49); the weakest item Ichor kept scores 0.513, 0.017 short | for Amanita Charm: 1.083 / 0.932 |
| Brawler’s Beat Stick | community | 16% | 46 | 40% vs 53% (-13.1 pt) | 0.264 | model rank #53, quality 0.402 (efficiency 0.46, fit 0.35); the weakest item Ichor kept scores 0.513, 0.110 short | for Amanita Charm: 1.101 / 0.861 |
| Genji's Guard | community | 9% | 26 | 56% vs 53% (+2.9 pt) | — (n<30) | model rank #14, quality 0.486 (efficiency 0.70, fit 0.27); the weakest item Ichor kept scores 0.513, 0.027 short | for Amanita Charm: 1.067 / 0.861 |
| Hide of the Nemean Lion | community | 5% | 14 | 47% vs 53% (-6.1 pt) | — (n<30) | model rank #41, quality 0.429 (efficiency 0.54, fit 0.31); the weakest item Ichor kept scores 0.513, 0.084 short | for Amanita Charm: 1.056 / 0.904 |
| Devourer's Gauntlet | community | 19% | 54 | 56% vs 53% (+2.9 pt) | 0.424 | model rank #72, quality 0.345 (efficiency 0.40, fit 0.29); the weakest item Ichor kept scores 0.513, 0.168 short | for Berserker's Shield: 1.206 / 1.089 |
| Berserker's Shield | ichor | — | — | not in community record | — | model rank #4, quality 0.563 (efficiency 0.72, fit 0.40); the weakest item Ichor kept scores 0.513 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #1, quality 0.602 (efficiency 0.61, fit 0.59); the weakest item Ichor kept scores 0.513 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #2, quality 0.599 (efficiency 0.65, fit 0.55); the weakest item Ichor kept scores 0.513 | — |
| Draconic Scale | ichor | — | — | not in community record | — | model rank #6, quality 0.513 (efficiency 0.54, fit 0.49); the weakest item Ichor kept scores 0.513 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #3, quality 0.589 (efficiency 0.69, fit 0.49); the weakest item Ichor kept scores 0.513 | — |


## Sun Wukong (Solo)

Picked by: no 'community better' god; most-played 'trade-off'. God record: 267/540 won (49.4%). Kit: base.

**Verdict: trade-off.** Damage axis 1.251, survival axis 0.983 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.275 / 0.934). Without the coverage rule: trade-off; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Golden Blade, Berserker's Shield, Kinetic Cuirass, Shield Splitter, Tyrfing, Amanita Charm (14,400 g)
- Community: Shifter's Shield, Brawler’s Beat Stick, Freya's Tears, Gladiator's Shield, Eye of Erebus, Devourer's Gauntlet (15,400 g)
- Community slot 4: Sundering Echo (unscoreable) → Eye of Erebus
- Community slot 6: Medal of Defense (unfinished) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 799 | 978 | 0.817 |
| Burst vs tank | 549 | 657 | 0.836 |
| 10s sustained vs squishy | 4,982 | 2,616 | 1.905 |
| 10s sustained vs tank | 3,169 | 1,687 | 1.879 |
| Effective health vs physical | 11,186 | 11,092 | 1.008 |
| Effective health vs magical | 8,696 | 9,075 | 0.958 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.047 | 0.918 | 1,803 | 1,498 |
| 4 items | 1.583 | 0.903 | 3,342 | 1,593 |
| 6 items | 1.251 | 0.983 | 4,982 | 2,616 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Shifter's Shield | community | 24% | 130 | 60% vs 49% (+10.6 pt) | 0.514 | model rank #19, quality 0.461 (efficiency 0.50, fit 0.42); the weakest item Ichor kept scores 0.552, 0.091 short | for Amanita Charm: 1.093 / 0.937 |
| Brawler’s Beat Stick | community | 13% | 70 | 49% vs 49% (-0.4 pt) | 0.372 | model rank #68, quality 0.344 (efficiency 0.46, fit 0.23); the weakest item Ichor kept scores 0.552, 0.208 short | for Amanita Charm: 1.102 / 0.837 |
| Freya's Tears | community | 21% | 113 | 53% vs 49% (+3.6 pt) | 0.439 | model rank #30, quality 0.440 (efficiency 0.61, fit 0.27); the weakest item Ichor kept scores 0.552, 0.112 short | for Amanita Charm: 1.029 / 0.908 |
| Gladiator's Shield | community | 4% | 22 | 68% vs 49% (+18.6 pt) | — (n<30) | model rank #31, quality 0.438 (efficiency 0.43, fit 0.44); the weakest item Ichor kept scores 0.552, 0.114 short | for Amanita Charm: 1.084 / 0.838 |
| Eye of Erebus | community | 21% | 113 | 47% vs 49% (-2.4 pt) | 0.380 | model rank #77, quality 0.314 (efficiency 0.55, fit 0.08); the weakest item Ichor kept scores 0.552, 0.238 short | for Amanita Charm: 1.265 / 0.840 |
| Devourer's Gauntlet | community | 16% | 86 | 58% vs 49% (+8.6 pt) | 0.476 | model rank #56, quality 0.386 (efficiency 0.40, fit 0.37); the weakest item Ichor kept scores 0.552, 0.167 short | for Berserker's Shield: 1.109 / 0.987 |
| Golden Blade | ichor | — | — | not in community record | — | model rank #1, quality 0.583 (efficiency 0.52, fit 0.65); the weakest item Ichor kept scores 0.552 | — |
| Berserker's Shield | ichor | — | — | not in community record | — | model rank #2, quality 0.571 (efficiency 0.72, fit 0.42); the weakest item Ichor kept scores 0.552 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #3, quality 0.566 (efficiency 0.61, fit 0.52); the weakest item Ichor kept scores 0.552 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #4, quality 0.566 (efficiency 0.65, fit 0.48); the weakest item Ichor kept scores 0.552 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #6, quality 0.552 (efficiency 0.54, fit 0.56); the weakest item Ichor kept scores 0.552 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #5, quality 0.553 (efficiency 0.69, fit 0.42); the weakest item Ichor kept scores 0.552 | — |


## Kumbhakarna (Support)

Picked by: most-played 'Ichor better'. God record: 271/584 won (46.4%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.244, survival axis 0.934 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.177 / 0.981). Without the coverage rule: Ichor better; six items only: trade-off. Simulated share Ichor 84%, community 66%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Erosion (enemy shields); Stone of Binding (crowd control); Stampede (movement).

- Ichor: Kinetic Cuirass, Draconic Scale, Freya's Tears, Shifter's Shield, Amanita Charm, Erosion (15,200 g)
- Community: Gauntlet of Thebes, Genji's Guard, Freya's Tears, Shell of Rebuke, Stone of Binding, Stampede (14,600 g)
- Shared: Freya's Tears
- Community slot 6: Engraved Guard (unfinished) → Stampede

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 787 | 767 | 1.025 |
| Burst vs tank | 457 | 446 | 1.025 |
| 10s sustained vs squishy | 2,915 | 1,949 | 1.496 |
| 10s sustained vs tank | 1,743 | 1,145 | 1.522 |
| Effective health vs physical | 17,808 | 17,656 | 1.009 |
| Effective health vs magical | 15,504 | 17,929 | 0.865 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.069 | 1.239 | 2,035 | 1,796 |
| 4 items | 1.225 | 0.816 | 2,819 | 1,943 |
| 6 items | 1.244 | 0.934 | 2,915 | 1,949 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Gauntlet of Thebes | community | 31% | 181 | 45% vs 46% (-1.4 pt) | 0.377 | model rank #84, quality 0.250 (efficiency 0.31, fit 0.19); the weakest item Ichor kept scores 0.561, 0.311 short | for Draconic Scale: 1.017 / 1.046 |
| Genji's Guard | community | 17% | 99 | 53% vs 46% (+6.6 pt) | 0.428 | model rank #11, quality 0.523 (efficiency 0.70, fit 0.34); the weakest item Ichor kept scores 0.561, 0.039 short | for Erosion: 1.013 / 0.947 |
| Shell of Rebuke | community | 11% | 64 | 52% vs 46% (+5.6 pt) | 0.396 | model rank #42, quality 0.418 (efficiency 0.41, fit 0.43); the weakest item Ichor kept scores 0.561, 0.144 short | for Erosion: 0.996 / 1.244 |
| Stone of Binding | community | 3% | 18 | 59% vs 46% (+12.6 pt) | — (n<30) | model rank #13, quality 0.508 (efficiency 0.49, fit 0.53); the weakest item Ichor kept scores 0.561, 0.053 short | for Erosion: 0.993 / 0.965 |
| Stampede | community | 17% | 99 | 51% vs 46% (+4.6 pt) | 0.408 | model rank #33, quality 0.460 (efficiency 0.51, fit 0.40); the weakest item Ichor kept scores 0.561, 0.101 short | for Erosion: 1.000 / 0.971 |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #1, quality 0.666 (efficiency 0.61, fit 0.72); the weakest item Ichor kept scores 0.561 | — |
| Draconic Scale | ichor | — | — | not in community record | — | model rank #4, quality 0.578 (efficiency 0.54, fit 0.62); the weakest item Ichor kept scores 0.561 | — |
| Shifter's Shield | ichor | — | — | not in community record | — | model rank #7, quality 0.561 (efficiency 0.50, fit 0.62); the weakest item Ichor kept scores 0.561 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #2, quality 0.654 (efficiency 0.69, fit 0.62); the weakest item Ichor kept scores 0.561 | — |
| Erosion | ichor | — | — | not in community record | — | model rank #5, quality 0.567 (efficiency 0.52, fit 0.62); the weakest item Ichor kept scores 0.561 | — |


## Ymir (Support)

Picked by: no 'community better' god; most-played 'trade-off'. God record: 292/527 won (55.4%). Kit: base.

**Verdict: trade-off.** Damage axis 0.739, survival axis 1.166 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.841 / 1.198). Without the coverage rule: trade-off; six items only: trade-off. Simulated share Ichor 84%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Erosion (enemy shields).

- Ichor: Kinetic Cuirass, Draconic Scale, Freya's Tears, Shifter's Shield, Amanita Charm, Erosion (15,200 g)
- Community: Devourer's Gauntlet, Berserker's Shield, Shogun's Ofuda, Freya's Tears, Kinetic Cuirass, Hide of the Nemean Lion (14,950 g)
- Shared: Kinetic Cuirass, Freya's Tears
- Community slot 6: Medal of Defense (unfinished) → Hide of the Nemean Lion

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 432 | 491 | 0.881 |
| Burst vs tank | 251 | 281 | 0.893 |
| 10s sustained vs squishy | 2,355 | 3,868 | 0.609 |
| 10s sustained vs tank | 1,417 | 2,281 | 0.621 |
| Effective health vs physical | 17,809 | 16,125 | 1.104 |
| Effective health vs magical | 15,504 | 12,586 | 1.232 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.933 | 1.273 | 1,943 | 2,020 |
| 4 items | 0.864 | 1.158 | 2,259 | 2,733 |
| 6 items | 0.739 | 1.166 | 2,355 | 3,868 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 32% | 169 | 63% vs 55% (+7.6 pt) | 0.552 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Draconic Scale: 1.243 / 1.027 |
| Berserker's Shield | community | 31% | 163 | 67% vs 55% (+11.6 pt) | 0.593 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Erosion: 1.068 / 0.988 |
| Shogun's Ofuda | community | 17% | 90 | 62% vs 55% (+6.6 pt) | 0.519 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Erosion: 1.097 / 0.977 |
| Hide of the Nemean Lion | community | 3% | 16 | 47% vs 55% (-8.4 pt) | — (n<30) | model rank #28, quality 0.478 (efficiency 0.54, fit 0.41); the weakest item Ichor kept scores 0.573, 0.094 short | for Erosion: 1.068 / 1.001 |
| Draconic Scale | ichor | — | — | not in community record | — | model rank #4, quality 0.589 (efficiency 0.54, fit 0.64); the weakest item Ichor kept scores 0.573 | — |
| Shifter's Shield | ichor | — | — | not in community record | — | model rank #6, quality 0.573 (efficiency 0.50, fit 0.64); the weakest item Ichor kept scores 0.573 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #2, quality 0.665 (efficiency 0.69, fit 0.64); the weakest item Ichor kept scores 0.573 | — |
| Erosion | ichor | — | — | not in community record | — | model rank #5, quality 0.579 (efficiency 0.52, fit 0.64); the weakest item Ichor kept scores 0.573 | — |

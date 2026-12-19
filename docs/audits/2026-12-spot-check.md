# Done criterion 3: the 10-god spot check (rebuilt 2026-12-14)

A packet for Jacob's sitting: ten Conquest gods, two per role, each with the
side-by-side verdict and the numbers behind it. **Diagnosis only.** Nothing here
changes a model, a weight, a verdict, `COVERAGE_MIN` or `COVERAGE_GAP`.

This replaces the 2026-11-14 packet and the first 2026-12-14 one (both in this
file's git history). The November one was built before OB49 and before #152, so
28 gods had no verdict. The first December one was built after #152 but before
#195, which weighs value and fit evenly, counts basic attacks in the
Intelligence check and counts Erosion as a stated zero. This one is built on
main after #195 merged.

This is a dated, point-in-time file. It goes stale on the next
`chore(data): daily community refresh`; the live verdicts are on each god's page.

## Inputs and the commands every number came from

Run from `pipeline/` on `d20eafb9` (main after #195, data from the 2026-12-14
refresh), Linux:

| Command | What it gave |
|---|---|
| `python -m smite.calibrate --control` | input fingerprint **`4da7475363f0`**, random-core baseline 6.0%, eff 0.70 : fit 0.30 gives 39.8% (6.6x chance), eff 0.45 : fit 0.55 gives 37.4% (6.2x). (`_calibration.md` is stamped `047109f54fd7`, a different dataset, not used.) |
| `python -m smite.side_by_side --out <scratch>/sbs.md --json <scratch>/sbs` | every verdict, damage/EHP figure, breakpoint, coverage share, stated zero, diff, model reason and best swap below, and the role counts. Written to scratch, not to `viewer/public/`. |
| `PYTHONPATH=. PYTHONIOENCODING=utf-8 python ../docs/audits/2026-12-spot-check_extract.py <scratch>/sbs` | the selection (rule below) and the tables in this file. It adds the god's own record from `data/builds/<God>-Conquest.md` (`god_matches_played`, `god_matches_won`, `god_win_rate`) and `tierlist.wilson_lower_bound` (z 1.96, `MIN_MATCHES` 30). |

**The scratch run against the committed viewer files:** all 97 per-god JSON
files are byte-identical to `viewer/public/side_by_side/`, so the god pages show
the numbers below.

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

**Readable counts this run: 84 of 97**, Carry 20, Jungle 17, Mid 19, Solo 16,
Support 12. Every role has at least two.

**Quotas: met without a swap.** Community better 3 (Ullr, Ravana, Merlin).
Damage-only 9 (all but Merlin).

**Rule hits worth stating up front:**

- **Support has "Ichor better" gods now**, after #195's Erosion zero opened
  seven of them. Slot A is Kumbhakarna, the most-played; no fallback needed.
- **Solo and Support have no "community better" god**, so slot B falls to the
  most-played trade-off: Cu Chulainn and Ymir.
- **Nemesis is still readable as "Ichor better"** and takes Jungle's slot A.

## The ten

| Role | God | Slot | Matches | Verdict | Damage-only | Weighted damage / survival | Six-item damage / survival |
|---|---|---|---:|---|---|---|---|
| Carry | Cupid | A | 1,875 | Ichor better | yes (Tekko-Kagi) | 0.962 / 1.160 | 0.919 / 1.413 |
| Carry | Ullr | B | 1,393 | community better | yes (Tekko-Kagi) | 0.922 / 1.032 | 0.743 / 1.099 |
| Jungle | Nemesis | A (Nemesis rule) | 769 | Ichor better | yes (Tekko-Kagi) | 0.957 / 1.067 | 0.998 / 1.039 |
| Jungle | Ravana | B | 1,675 | community better | yes (Runeforged Hammer) | 1.042 / 0.853 | 1.044 / 0.874 |
| Mid | Ra | A | 1,986 | Ichor better | yes (Lotus Sickle) | 1.078 / 0.987 | 0.995 / 1.069 |
| Mid | Merlin | B | 1,696 | community better | no | 0.984 / 0.899 | 1.023 / 1.000 |
| Solo | Sun Wukong | A | 1,867 | Ichor better | yes (Runeforged Hammer) | 1.417 / 1.029 | 1.415 / 1.272 |
| Solo | Cu Chulainn | B (fallback) | 1,848 | trade-off | yes (Runeforged Hammer) | 1.207 / 0.856 | 1.324 / 0.885 |
| Support | Kumbhakarna | A | 2,142 | Ichor better | yes (Erosion, Stone of Binding, Stampede) | 1.174 / 0.984 | 1.241 / 0.941 |
| Support | Ymir | B (fallback) | 1,991 | trade-off | yes (Erosion) | 0.849 / 1.240 | 0.762 / 1.292 |

Tally: Ichor better 5, community better 3, trade-off 2. The pages are linked
from the pull request.

### What stands out across the ten (for the sitting, not a finding)

- **Cupid is the #195 check.** November's and the first December packet's
  Cupid carried an Intelligence six; it now carries none and reads Ichor
  better on the weighted axes (trade-off on six items alone).
- **Ravana still carries the tank core.** Jotunn's Revenge, Kinetic Cuirass,
  Shield Splitter and Amanita Charm survive the even blend on a Jungle god,
  and Ravana is still community better. It is the clearest place to ask
  whether the model is wrong rather than the verdict.
- **Pairs share a six.** Sun Wukong and Cu Chulainn get the identical six, and
  so do Kumbhakarna and Ymir; Ra and Merlin share five. Each pair reads
  differently, so the verdict there comes from the kit, not the items.
- **Erosion is now counted as zero** on both Support gods. Their verdicts say
  nothing about what it does against a shielded enemy.
- **Close calls:** Nemesis and Merlin read level on six items alone, Cupid
  and Kumbhakarna a trade-off. Each verdict comes from the 2 and 4 item
  weighting.

# Per god

## Cupid (Carry)

Picked by: most-played 'Ichor better'. God record: 1087/1875 won (58.0%). Kit: base.

**Verdict: Ichor better.** Damage axis 0.919, survival axis 1.413 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.962 / 1.160). Without the coverage rule: Ichor better; six items only: trade-off. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Tekko-Kagi (movement).

- Ichor: Jotunn's Revenge, Tyrfing, The Reaper, Tekko-Kagi, Riptalon, Demon Blade (15,500 g)
- Community: Devourer's Gauntlet, Dagger of Frenzy, The Executioner, Silverbranch Bow, Qin's Blade, Deathbringer (15,750 g)

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,287 | 1,168 | 1.102 |
| Burst vs tank | 740 | 723 | 1.024 |
| 10s sustained vs squishy | 9,699 | 11,025 | 0.880 |
| 10s sustained vs tank | 5,619 | 7,803 | 0.720 |
| Effective health vs physical | 6,401 | 4,199 | 1.524 |
| Effective health vs magical | 4,796 | 3,664 | 1.309 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.074 | 0.956 | 3,238 | 2,951 |
| 4 items | 0.901 | 1.157 | 5,296 | 6,526 |
| 6 items | 0.919 | 1.413 | 9,699 | 11,025 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 80% | 1500 | 58% vs 58% (+0.0 pt) | 0.555 | model rank #35, quality 0.317 (efficiency 0.40, fit 0.24); the weakest item Ichor kept scores 0.488, 0.171 short | for Jotunn's Revenge: 1.062 / 1.105 |
| Dagger of Frenzy | community | 49% | 919 | 56% vs 58% (-2.0 pt) | 0.528 | model rank #24, quality 0.361 (efficiency 0.42, fit 0.30); the weakest item Ichor kept scores 0.488, 0.127 short | for Jotunn's Revenge: 1.058 / 1.037 |
| The Executioner | community | 22% | 412 | 58% vs 58% (+0.0 pt) | 0.532 | model rank #34, quality 0.318 (efficiency 0.30, fit 0.33); the weakest item Ichor kept scores 0.488, 0.171 short | for Jotunn's Revenge: 1.042 / 1.037 |
| Silverbranch Bow | community | 24% | 450 | 61% vs 58% (+3.0 pt) | 0.563 | model rank #10, quality 0.476 (efficiency 0.49, fit 0.47); the weakest item Ichor kept scores 0.488, 0.012 short | for Jotunn's Revenge: 1.083 / 1.037 |
| Qin's Blade | community | 15% | 281 | 61% vs 58% (+3.0 pt) | 0.550 | model rank #16, quality 0.446 (efficiency 0.39, fit 0.50); the weakest item Ichor kept scores 0.488, 0.042 short | for Jotunn's Revenge: 1.039 / 1.037 |
| Deathbringer | community | 7% | 131 | 60% vs 58% (+2.0 pt) | 0.517 | model rank #19, quality 0.408 (efficiency 0.44, fit 0.38); the weakest item Ichor kept scores 0.488, 0.080 short | for Jotunn's Revenge: 1.080 / 1.037 |
| Jotunn's Revenge | ichor | — | — | not in community record | — | model rank #1, quality 0.551 (efficiency 0.65, fit 0.45); the weakest item Ichor kept scores 0.488 | — |
| Tyrfing | ichor | 12% | 225 | 56% vs 58% (-2.0 pt) | 0.495 | model rank #2, quality 0.542 (efficiency 0.54, fit 0.55); the weakest item Ichor kept scores 0.488 | — |
| The Reaper | ichor | — | — | not in community record | — | model rank #6, quality 0.488 (efficiency 0.57, fit 0.41); the weakest item Ichor kept scores 0.488 | — |
| Tekko-Kagi | ichor | — | — | not in community record | — | model rank #3, quality 0.519 (efficiency 0.49, fit 0.55); the weakest item Ichor kept scores 0.488 | — |
| Riptalon | ichor | — | — | not in community record | — | model rank #5, quality 0.500 (efficiency 0.45, fit 0.55); the weakest item Ichor kept scores 0.488 | — |
| Demon Blade | ichor | — | — | not in community record | — | model rank #4, quality 0.503 (efficiency 0.39, fit 0.61); the weakest item Ichor kept scores 0.488 | — |


## Ullr (Carry)

Picked by: most-played 'community better'. God record: 726/1393 won (52.1%). Kit: base.

**Verdict: community better.** Damage axis 0.743, survival axis 1.099 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.922 / 1.032). Without the coverage rule: community better; six items only: trade-off. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Tekko-Kagi (movement).

- Ichor: Lernaean Bow, Jotunn's Revenge, Tyrfing, Tekko-Kagi, Riptalon, Demon Blade (15,400 g)
- Community: Transcendence, Hydra's Lament, Jotunn's Revenge, Heartseeker, Titan's Bane, The Crusher (15,850 g)
- Shared: Jotunn's Revenge
- Community slot 6: Blinking Abyss (unscoreable) → The Crusher

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,435 | 2,693 | 0.533 |
| Burst vs tank | 850 | 1,776 | 0.479 |
| 10s sustained vs squishy | 9,867 | 8,706 | 1.133 |
| 10s sustained vs tank | 5,883 | 5,595 | 1.052 |
| Effective health vs physical | 4,595 | 4,148 | 1.108 |
| Effective health vs magical | 3,975 | 3,644 | 1.091 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.147 | 1.000 | 2,757 | 2,007 |
| 4 items | 0.920 | 1.000 | 5,844 | 5,039 |
| 6 items | 0.743 | 1.099 | 9,867 | 8,706 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Transcendence | community | 89% | 1240 | 52% vs 52% (-0.1 pt) | 0.492 | model rank #31, quality 0.335 (efficiency 0.50, fit 0.17); the weakest item Ichor kept scores 0.495, 0.160 short | for Tekko-Kagi: 1.039 / 1.000 |
| Hydra's Lament | community | 65% | 905 | 54% vs 52% (+1.9 pt) | 0.508 | model rank #13, quality 0.461 (efficiency 0.55, fit 0.37); the weakest item Ichor kept scores 0.495, 0.034 short | for Riptalon: 0.996 / 0.910 |
| Heartseeker | community | 58% | 808 | 53% vs 52% (+0.9 pt) | 0.495 | model rank #9, quality 0.487 (efficiency 0.45, fit 0.52); the weakest item Ichor kept scores 0.495, 0.009 short | for Riptalon: 1.149 / 0.910 |
| Titan's Bane | community | 29% | 404 | 53% vs 52% (+0.9 pt) | 0.481 | model rank #16, quality 0.449 (efficiency 0.48, fit 0.42); the weakest item Ichor kept scores 0.495, 0.046 short | for Riptalon: 1.088 / 0.910 |
| The Crusher | community | 11% | 153 | 48% vs 52% (-4.1 pt) | 0.400 | model rank #12, quality 0.465 (efficiency 0.51, fit 0.42); the weakest item Ichor kept scores 0.495, 0.031 short | for Riptalon: 1.147 / 0.910 |
| Lernaean Bow | ichor | — | — | not in community record | — | model rank #6, quality 0.495 (efficiency 0.48, fit 0.51); the weakest item Ichor kept scores 0.495 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #1, quality 0.555 (efficiency 0.54, fit 0.58); the weakest item Ichor kept scores 0.495 | — |
| Tekko-Kagi | ichor | — | — | not in community record | — | model rank #3, quality 0.527 (efficiency 0.49, fit 0.56); the weakest item Ichor kept scores 0.495 | — |
| Riptalon | ichor | — | — | not in community record | — | model rank #5, quality 0.496 (efficiency 0.45, fit 0.55); the weakest item Ichor kept scores 0.495 | — |
| Demon Blade | ichor | — | — | not in community record | — | model rank #4, quality 0.526 (efficiency 0.39, fit 0.66); the weakest item Ichor kept scores 0.495 | — |


## Nemesis (Jungle)

Picked by: Nemesis rule (readable, 'Ichor better'). God record: 418/769 won (54.4%). Kit: base.

**Verdict: Ichor better.** Damage axis 0.998, survival axis 1.039 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.957 / 1.067). Without the coverage rule: Ichor better; six items only: level. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Tekko-Kagi (movement).

- Ichor: Golden Blade, Jotunn's Revenge, Tyrfing, Tekko-Kagi, Demon Blade, Heartseeker (15,650 g)
- Community: Hydra's Lament, Jotunn's Revenge, The Crusher, Heartseeker, Titan's Bane, Devourer's Gauntlet (15,950 g)
- Shared: Jotunn's Revenge, Heartseeker
- Community slot 6: Skeggox (unfinished) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 734 | 1,120 | 0.655 |
| Burst vs tank | 464 | 761 | 0.609 |
| 10s sustained vs squishy | 8,240 | 5,017 | 1.642 |
| 10s sustained vs tank | 4,978 | 3,297 | 1.510 |
| Effective health vs physical | 4,705 | 4,553 | 1.033 |
| Effective health vs magical | 4,117 | 3,941 | 1.045 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.985 | 1.081 | 2,038 | 1,856 |
| 4 items | 0.893 | 1.081 | 4,995 | 3,494 |
| 6 items | 0.998 | 1.039 | 8,240 | 5,017 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Hydra's Lament | community | 38% | 292 | 55% vs 54% (+0.6 pt) | 0.494 | model rank #17, quality 0.480 (efficiency 0.55, fit 0.41); the weakest item Ichor kept scores 0.563, 0.082 short | for Golden Blade: 1.030 / 0.925 |
| The Crusher | community | 14% | 108 | 55% vs 54% (+0.6 pt) | 0.452 | model rank #10, quality 0.541 (efficiency 0.51, fit 0.57); the weakest item Ichor kept scores 0.563, 0.022 short | for Golden Blade: 1.151 / 0.918 |
| Titan's Bane | community | 7% | 54 | 58% vs 54% (+3.6 pt) | 0.442 | model rank #12, quality 0.525 (efficiency 0.48, fit 0.57); the weakest item Ichor kept scores 0.563, 0.037 short | for Golden Blade: 1.115 / 0.918 |
| Devourer's Gauntlet | community | 16% | 123 | 53% vs 54% (-1.4 pt) | 0.441 | model rank #38, quality 0.311 (efficiency 0.36, fit 0.26); the weakest item Ichor kept scores 0.563, 0.252 short | for Golden Blade: 1.072 / 1.015 |
| Golden Blade | ichor | — | — | not in community record | — | model rank #6, quality 0.563 (efficiency 0.45, fit 0.67); the weakest item Ichor kept scores 0.563 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #1, quality 0.653 (efficiency 0.54, fit 0.77); the weakest item Ichor kept scores 0.563 | — |
| Tekko-Kagi | ichor | — | — | not in community record | — | model rank #2, quality 0.615 (efficiency 0.49, fit 0.74); the weakest item Ichor kept scores 0.563 | — |
| Demon Blade | ichor | — | — | not in community record | — | model rank #4, quality 0.567 (efficiency 0.39, fit 0.74); the weakest item Ichor kept scores 0.563 | — |


## Ravana (Jungle)

Picked by: most-played 'community better'. God record: 818/1675 won (48.8%). Kit: base.

**Verdict: community better.** Damage axis 1.044, survival axis 0.874 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.042 / 0.853). Without the coverage rule: community better; six items only: community better. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Runeforged Hammer (crowd control).

- Ichor: Jotunn's Revenge, Kinetic Cuirass, Shield Splitter, Runeforged Hammer, Heartseeker, Amanita Charm (15,100 g)
- Community: Devourer's Gauntlet, Shifter's Shield, Freya's Tears, Heartseeker, Jotunn's Revenge, Hide of the Nemean Lion (15,800 g)
- Shared: Jotunn's Revenge, Heartseeker
- Community slot 4: Sundering Echo (unscoreable) → Jotunn's Revenge
- Community slot 6: Medal of Defense (unfinished) → Hide of the Nemean Lion

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,615 | 1,583 | 1.020 |
| Burst vs tank | 1,085 | 1,004 | 1.081 |
| 10s sustained vs squishy | 4,931 | 4,547 | 1.084 |
| 10s sustained vs tank | 2,831 | 2,850 | 0.993 |
| Effective health vs physical | 9,441 | 11,892 | 0.794 |
| Effective health vs magical | 8,845 | 9,186 | 0.963 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.062 | 0.894 | 2,764 | 2,085 |
| 4 items | 1.020 | 0.795 | 3,885 | 3,148 |
| 6 items | 1.044 | 0.874 | 4,931 | 4,547 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 47% | 787 | 52% vs 49% (+3.2 pt) | 0.485 | model rank #73, quality 0.313 (efficiency 0.36, fit 0.27); the weakest item Ichor kept scores 0.539, 0.226 short | for Kinetic Cuirass: 1.111 / 0.934 |
| Shifter's Shield | community | 26% | 436 | 54% vs 49% (+5.2 pt) | 0.492 | model rank #22, quality 0.461 (efficiency 0.50, fit 0.42); the weakest item Ichor kept scores 0.539, 0.078 short | for Amanita Charm: 1.072 / 0.944 |
| Freya's Tears | community | 15% | 251 | 52% vs 49% (+3.2 pt) | 0.460 | model rank #15, quality 0.482 (efficiency 0.60, fit 0.36); the weakest item Ichor kept scores 0.539, 0.057 short | for Amanita Charm: 1.022 / 0.921 |
| Hide of the Nemean Lion | community | 3% | 50 | 50% vs 49% (+1.2 pt) | 0.366 | model rank #35, quality 0.422 (efficiency 0.54, fit 0.31); the weakest item Ichor kept scores 0.539, 0.116 short | for Amanita Charm: 1.035 / 0.883 |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #2, quality 0.567 (efficiency 0.61, fit 0.52); the weakest item Ichor kept scores 0.539 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #6, quality 0.539 (efficiency 0.58, fit 0.50); the weakest item Ichor kept scores 0.539 | — |
| Runeforged Hammer | ichor | — | — | not in community record | — | model rank #3, quality 0.553 (efficiency 0.55, fit 0.55); the weakest item Ichor kept scores 0.539 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #5, quality 0.552 (efficiency 0.68, fit 0.42); the weakest item Ichor kept scores 0.539 | — |


## Ra (Mid)

Picked by: most-played 'Ichor better'. God record: 1011/1986 won (50.9%). Kit: base.

**Verdict: Ichor better.** Damage axis 0.995, survival axis 1.069 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.078 / 0.987). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 86%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Lotus Sickle (ally).

- Ichor: Spear of Desolation, Spear of the Magus, Rod of Tahuti, Obsidian Shard, Lotus Sickle, Soul Gem (15,900 g)
- Community: Spear of Desolation, The World Stone, Rod of Tahuti, Nimble Ring, Obsidian Shard, Book of Thoth (16,150 g)
- Shared: Spear of Desolation, Rod of Tahuti, Obsidian Shard
- Community slot 6: Evil Eye (unfinished) → Book of Thoth

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 3,113 | 2,777 | 1.121 |
| Burst vs tank | 1,987 | 1,675 | 1.186 |
| 10s sustained vs squishy | 6,484 | 7,788 | 0.833 |
| 10s sustained vs tank | 4,126 | 4,664 | 0.885 |
| Effective health vs physical | 4,601 | 4,378 | 1.051 |
| Effective health vs magical | 3,914 | 3,600 | 1.087 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.076 | 1.000 | 3,199 | 3,049 |
| 4 items | 1.171 | 0.900 | 5,190 | 5,384 |
| 6 items | 0.995 | 1.069 | 6,484 | 7,788 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| The World Stone | community | 17% | 338 | 52% vs 51% (+1.1 pt) | 0.468 | model rank #11, quality 0.606 (efficiency 0.50, fit 0.72); the weakest item Ichor kept scores 0.636, 0.030 short | for Lotus Sickle: 1.120 / 0.935 |
| Nimble Ring | community | 17% | 338 | 52% vs 51% (+1.1 pt) | 0.468 | model rank #40, quality 0.380 (efficiency 0.35, fit 0.41); the weakest item Ichor kept scores 0.636, 0.256 short | for Lotus Sickle: 1.156 / 0.995 |
| Book of Thoth | community | 24% | 477 | 52% vs 51% (+1.1 pt) | 0.475 | model rank #23, quality 0.443 (efficiency 0.48, fit 0.41); the weakest item Ichor kept scores 0.636, 0.193 short | for Lotus Sickle: 1.034 / 0.935 |
| Spear of the Magus | ichor | — | — | not in community record | — | model rank #7, quality 0.636 (efficiency 0.56, fit 0.72); the weakest item Ichor kept scores 0.636 | — |
| Lotus Sickle | ichor | — | — | not in community record | — | model rank #4, quality 0.681 (efficiency 0.57, fit 0.79); the weakest item Ichor kept scores 0.636 | — |
| Soul Gem | ichor | — | — | not in community record | — | model rank #3, quality 0.765 (efficiency 0.53, fit 1.00); the weakest item Ichor kept scores 0.636 | — |


## Merlin (Mid)

Picked by: most-played 'community better'. God record: 763/1696 won (45.0%). Kit: base.

**Verdict: community better.** Damage axis 1.023, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.984 / 0.899). Without the coverage rule: community better; six items only: level. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Spear of Desolation, Doom Orb, Spear of the Magus, Rod of Tahuti, Soul Gem, Obsidian Shard (16,450 g)
- Community: Spear of Desolation, Soul Gem, Rod of Tahuti, Obsidian Shard, Soul Reaver, Book of Thoth (16,300 g)
- Shared: Spear of Desolation, Rod of Tahuti, Soul Gem, Obsidian Shard
- Community slot 6: Evil Eye (unfinished) → Book of Thoth

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 3,222 | 3,261 | 0.988 |
| Burst vs tank | 1,970 | 2,248 | 0.876 |
| 10s sustained vs squishy | 8,881 | 7,662 | 1.159 |
| 10s sustained vs tank | 5,561 | 5,094 | 1.092 |
| Effective health vs physical | 4,691 | 4,691 | 1.000 |
| Effective health vs magical | 3,813 | 3,813 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.987 | 0.853 | 3,582 | 3,437 |
| 4 items | 0.943 | 0.853 | 5,901 | 5,769 |
| 6 items | 1.023 | 1.000 | 8,881 | 7,662 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Soul Reaver | community | 8% | 136 | 49% vs 45% (+4.0 pt) | 0.410 | model rank #16, quality 0.538 (efficiency 0.46, fit 0.62); the weakest item Ichor kept scores 0.651, 0.112 short | for Doom Orb: 1.123 / 1.000 |
| Book of Thoth | community | 19% | 322 | 43% vs 45% (-2.0 pt) | 0.376 | model rank #22, quality 0.449 (efficiency 0.48, fit 0.42); the weakest item Ichor kept scores 0.651, 0.202 short | for Doom Orb: 1.012 / 1.000 |
| Doom Orb | ichor | — | — | not in community record | — | model rank #8, quality 0.651 (efficiency 0.51, fit 0.79); the weakest item Ichor kept scores 0.651 | — |
| Spear of the Magus | ichor | — | — | not in community record | — | model rank #6, quality 0.673 (efficiency 0.56, fit 0.79); the weakest item Ichor kept scores 0.651 | — |


## Sun Wukong (Solo)

Picked by: most-played 'Ichor better'. God record: 1041/1867 won (55.8%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.415, survival axis 1.272 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.417 / 1.029). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 82%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Runeforged Hammer (crowd control).

- Ichor: Golden Blade, Berserker's Shield, Kinetic Cuirass, Tyrfing, Runeforged Hammer, Amanita Charm (14,550 g)
- Community: Shifter's Shield, Brawler’s Beat Stick, Freya's Tears, Rod of Tahuti, Heartseeker, Devourer's Gauntlet (16,350 g)
- Community slot 4: Sundering Echo (unscoreable) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 654 | 698 | 0.937 |
| Burst vs tank | 393 | 447 | 0.878 |
| 10s sustained vs squishy | 4,803 | 2,124 | 2.261 |
| 10s sustained vs tank | 2,910 | 1,352 | 2.152 |
| Effective health vs physical | 11,549 | 8,314 | 1.389 |
| Effective health vs magical | 8,787 | 7,546 | 1.164 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.046 | 0.918 | 1,792 | 1,492 |
| 4 items | 1.921 | 0.933 | 4,240 | 1,307 |
| 6 items | 1.415 | 1.272 | 4,803 | 2,124 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Shifter's Shield | community | 30% | 560 | 56% vs 56% (+0.2 pt) | 0.519 | model rank #21, quality 0.458 (efficiency 0.50, fit 0.42); the weakest item Ichor kept scores 0.543, 0.085 short | for Amanita Charm: 1.104 / 0.941 |
| Brawler’s Beat Stick | community | 13% | 243 | 53% vs 56% (-2.8 pt) | 0.468 | model rank #68, quality 0.342 (efficiency 0.45, fit 0.23); the weakest item Ichor kept scores 0.543, 0.201 short | for Amanita Charm: 1.115 / 0.839 |
| Freya's Tears | community | 22% | 411 | 58% vs 56% (+2.2 pt) | 0.531 | model rank #29, quality 0.439 (efficiency 0.60, fit 0.27); the weakest item Ichor kept scores 0.543, 0.104 short | for Amanita Charm: 1.030 / 0.920 |
| Rod of Tahuti | community | 4% | 75 | 56% vs 56% (+0.2 pt) | 0.447 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Amanita Charm: 1.062 / 0.754 |
| Heartseeker | community | 3% | 56 | 72% vs 56% (+16.2 pt) | 0.585 | model rank #13, quality 0.478 (efficiency 0.45, fit 0.50); the weakest item Ichor kept scores 0.543, 0.066 short | for Amanita Charm: 1.246 / 0.754 |
| Devourer's Gauntlet | community | 19% | 355 | 57% vs 56% (+1.2 pt) | 0.517 | model rank #53, quality 0.382 (efficiency 0.40, fit 0.37); the weakest item Ichor kept scores 0.543, 0.161 short | for Berserker's Shield: 1.144 / 0.971 |
| Golden Blade | ichor | — | — | not in community record | — | model rank #1, quality 0.578 (efficiency 0.51, fit 0.65); the weakest item Ichor kept scores 0.543 | — |
| Berserker's Shield | ichor | — | — | not in community record | — | model rank #2, quality 0.569 (efficiency 0.72, fit 0.42); the weakest item Ichor kept scores 0.543 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #3, quality 0.565 (efficiency 0.61, fit 0.52); the weakest item Ichor kept scores 0.543 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #5, quality 0.547 (efficiency 0.54, fit 0.56); the weakest item Ichor kept scores 0.543 | — |
| Runeforged Hammer | ichor | — | — | not in community record | — | model rank #6, quality 0.543 (efficiency 0.55, fit 0.53); the weakest item Ichor kept scores 0.543 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #4, quality 0.550 (efficiency 0.68, fit 0.42); the weakest item Ichor kept scores 0.543 | — |


## Cu Chulainn (Solo)

Picked by: no 'community better' god; most-played 'trade-off'. God record: 878/1848 won (47.5%). Kit: base.

**Verdict: trade-off.** Damage axis 1.324, survival axis 0.885 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.207 / 0.856). Without the coverage rule: trade-off; six items only: trade-off. Simulated share Ichor 82%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Runeforged Hammer (crowd control).

- Ichor: Golden Blade, Berserker's Shield, Kinetic Cuirass, Tyrfing, Runeforged Hammer, Amanita Charm (14,550 g)
- Community: Shifter's Shield, Brawler’s Beat Stick, Freya's Tears, Hide of the Nemean Lion, Mystical Mail, Devourer's Gauntlet (15,450 g)
- Community slot 4: Sundering Echo (unscoreable) → Mystical Mail
- Community slot 6: Medal of Defense (unfinished) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,647 | 1,635 | 1.007 |
| Burst vs tank | 989 | 981 | 1.007 |
| 10s sustained vs squishy | 5,146 | 2,964 | 1.736 |
| 10s sustained vs tank | 3,116 | 1,788 | 1.743 |
| Effective health vs physical | 11,678 | 13,804 | 0.846 |
| Effective health vs magical | 8,963 | 9,687 | 0.925 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.005 | 0.917 | 2,355 | 2,164 |
| 4 items | 1.321 | 0.773 | 4,379 | 2,479 |
| 6 items | 1.324 | 0.885 | 5,146 | 2,964 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Shifter's Shield | community | 55% | 1016 | 48% vs 48% (+0.5 pt) | 0.450 | model rank #33, quality 0.402 (efficiency 0.50, fit 0.31); the weakest item Ichor kept scores 0.491, 0.089 short | for Amanita Charm: 1.052 / 0.942 |
| Brawler’s Beat Stick | community | 17% | 314 | 47% vs 48% (-0.5 pt) | 0.417 | model rank #74, quality 0.316 (efficiency 0.45, fit 0.18); the weakest item Ichor kept scores 0.491, 0.175 short | for Amanita Charm: 1.059 / 0.841 |
| Freya's Tears | community | 29% | 536 | 45% vs 48% (-2.5 pt) | 0.408 | model rank #29, quality 0.408 (efficiency 0.60, fit 0.21); the weakest item Ichor kept scores 0.491, 0.083 short | for Amanita Charm: 0.997 / 0.921 |
| Hide of the Nemean Lion | community | 9% | 166 | 52% vs 48% (+4.5 pt) | 0.443 | model rank #46, quality 0.378 (efficiency 0.54, fit 0.22); the weakest item Ichor kept scores 0.491, 0.113 short | for Amanita Charm: 1.027 / 0.883 |
| Mystical Mail | community | 11% | 203 | 48% vs 48% (+0.5 pt) | 0.410 | model rank #66, quality 0.329 (efficiency 0.44, fit 0.22); the weakest item Ichor kept scores 0.491, 0.162 short | for Amanita Charm: 1.019 / 0.879 |
| Devourer's Gauntlet | community | 9% | 166 | 53% vs 48% (+5.5 pt) | 0.454 | model rank #62, quality 0.346 (efficiency 0.40, fit 0.30); the weakest item Ichor kept scores 0.491, 0.145 short | for Berserker's Shield: 1.071 / 0.979 |
| Golden Blade | ichor | — | — | not in community record | — | model rank #2, quality 0.527 (efficiency 0.51, fit 0.54); the weakest item Ichor kept scores 0.491 | — |
| Berserker's Shield | ichor | — | — | not in community record | — | model rank #1, quality 0.558 (efficiency 0.72, fit 0.39); the weakest item Ichor kept scores 0.491 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #4, quality 0.508 (efficiency 0.61, fit 0.41); the weakest item Ichor kept scores 0.491 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #3, quality 0.526 (efficiency 0.54, fit 0.52); the weakest item Ichor kept scores 0.491 | — |
| Runeforged Hammer | ichor | — | — | not in community record | — | model rank #6, quality 0.491 (efficiency 0.55, fit 0.43); the weakest item Ichor kept scores 0.491 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #5, quality 0.493 (efficiency 0.68, fit 0.31); the weakest item Ichor kept scores 0.491 | — |


## Kumbhakarna (Support)

Picked by: most-played 'Ichor better'. God record: 1091/2142 won (50.9%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.241, survival axis 0.941 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.174 / 0.984). Without the coverage rule: Ichor better; six items only: trade-off. Simulated share Ichor 84%, community 66%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Erosion (enemy shields); Stone of Binding (crowd control); Stampede (movement).

- Ichor: Kinetic Cuirass, Draconic Scale, Freya's Tears, Shifter's Shield, Amanita Charm, Erosion (15,200 g)
- Community: Gauntlet of Thebes, Genji's Guard, Freya's Tears, Shell of Rebuke, Stone of Binding, Stampede (14,600 g)
- Shared: Freya's Tears
- Community slot 6: Engraved Guard (unfinished) → Stampede

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 787 | 767 | 1.025 |
| Burst vs tank | 455 | 444 | 1.025 |
| 10s sustained vs squishy | 2,910 | 1,944 | 1.497 |
| 10s sustained vs tank | 1,720 | 1,140 | 1.509 |
| Effective health vs physical | 17,847 | 17,650 | 1.011 |
| Effective health vs magical | 15,548 | 17,760 | 0.875 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.067 | 1.239 | 2,026 | 1,786 |
| 4 items | 1.222 | 0.818 | 2,813 | 1,937 |
| 6 items | 1.241 | 0.941 | 2,910 | 1,944 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Gauntlet of Thebes | community | 31% | 664 | 52% vs 51% (+1.1 pt) | 0.482 | model rank #86, quality 0.247 (efficiency 0.30, fit 0.19); the weakest item Ichor kept scores 0.559, 0.311 short | for Draconic Scale: 1.016 / 1.046 |
| Genji's Guard | community | 18% | 386 | 50% vs 51% (-0.9 pt) | 0.450 | model rank #11, quality 0.525 (efficiency 0.71, fit 0.34); the weakest item Ichor kept scores 0.559, 0.034 short | for Erosion: 1.013 / 0.947 |
| Shell of Rebuke | community | 9% | 193 | 53% vs 51% (+2.1 pt) | 0.458 | model rank #42, quality 0.416 (efficiency 0.40, fit 0.43); the weakest item Ichor kept scores 0.559, 0.143 short | for Erosion: 0.997 / 1.231 |
| Stone of Binding | community | 3% | 64 | 60% vs 51% (+9.1 pt) | 0.471 | model rank #13, quality 0.510 (efficiency 0.49, fit 0.53); the weakest item Ichor kept scores 0.559, 0.049 short | for Erosion: 0.993 / 0.965 |
| Stampede | community | 15% | 321 | 48% vs 51% (-2.9 pt) | 0.426 | model rank #32, quality 0.457 (efficiency 0.51, fit 0.40); the weakest item Ichor kept scores 0.559, 0.102 short | for Erosion: 1.000 / 0.971 |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #1, quality 0.665 (efficiency 0.61, fit 0.72); the weakest item Ichor kept scores 0.559 | — |
| Draconic Scale | ichor | — | — | not in community record | — | model rank #4, quality 0.577 (efficiency 0.54, fit 0.62); the weakest item Ichor kept scores 0.559 | — |
| Shifter's Shield | ichor | — | — | not in community record | — | model rank #7, quality 0.559 (efficiency 0.50, fit 0.62); the weakest item Ichor kept scores 0.559 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #2, quality 0.650 (efficiency 0.68, fit 0.62); the weakest item Ichor kept scores 0.559 | — |
| Erosion | ichor | — | — | not in community record | — | model rank #5, quality 0.568 (efficiency 0.52, fit 0.62); the weakest item Ichor kept scores 0.559 | — |


## Ymir (Support)

Picked by: no 'community better' god; most-played 'trade-off'. God record: 1091/1991 won (54.8%). Kit: base.

**Verdict: trade-off.** Damage axis 0.762, survival axis 1.292 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.849 / 1.240). Without the coverage rule: trade-off; six items only: trade-off. Simulated share Ichor 84%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Erosion (enemy shields).

- Ichor: Kinetic Cuirass, Draconic Scale, Freya's Tears, Shifter's Shield, Amanita Charm, Erosion (15,200 g)
- Community: Devourer's Gauntlet, Berserker's Shield, Shogun's Ofuda, Freya's Tears, Kinetic Cuirass, Gauntlet of Thebes (14,600 g)
- Shared: Kinetic Cuirass, Freya's Tears
- Community slot 6: Medal of Defense (unfinished) → Gauntlet of Thebes

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 432 | 491 | 0.881 |
| Burst vs tank | 250 | 280 | 0.893 |
| 10s sustained vs squishy | 2,350 | 3,628 | 0.648 |
| 10s sustained vs tank | 1,396 | 2,112 | 0.661 |
| Effective health vs physical | 17,848 | 13,700 | 1.303 |
| Effective health vs magical | 15,548 | 12,137 | 1.281 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.931 | 1.275 | 1,934 | 2,009 |
| 4 items | 0.862 | 1.159 | 2,253 | 2,725 |
| 6 items | 0.762 | 1.292 | 2,350 | 3,628 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 37% | 737 | 59% vs 55% (+4.2 pt) | 0.554 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Draconic Scale: 1.244 / 1.031 |
| Berserker's Shield | community | 34% | 677 | 59% vs 55% (+4.2 pt) | 0.552 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Erosion: 1.068 / 0.989 |
| Shogun's Ofuda | community | 18% | 358 | 56% vs 55% (+1.2 pt) | 0.507 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Erosion: 1.098 / 0.977 |
| Gauntlet of Thebes | community | 12% | 239 | 53% vs 55% (-1.8 pt) | 0.468 | model rank #86, quality 0.244 (efficiency 0.30, fit 0.18); the weakest item Ichor kept scores 0.570, 0.326 short | for Draconic Scale: 1.020 / 1.046 |
| Draconic Scale | ichor | — | — | not in community record | — | model rank #4, quality 0.589 (efficiency 0.54, fit 0.64); the weakest item Ichor kept scores 0.570 | — |
| Shifter's Shield | ichor | — | — | not in community record | — | model rank #6, quality 0.570 (efficiency 0.50, fit 0.64); the weakest item Ichor kept scores 0.570 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #2, quality 0.662 (efficiency 0.68, fit 0.64); the weakest item Ichor kept scores 0.570 | — |
| Erosion | ichor | — | — | not in community record | — | model rank #5, quality 0.579 (efficiency 0.52, fit 0.64); the weakest item Ichor kept scores 0.570 | — |


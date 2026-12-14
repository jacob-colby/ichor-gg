# Done criterion 3: the 10-god spot check (rebuilt 2026-12-14)

A packet for Jacob's sitting: ten Conquest gods, two per role, each with the
side-by-side verdict and the numbers behind it. **Diagnosis only.** Nothing here
changes a model, a weight, a verdict, `COVERAGE_MIN` or `COVERAGE_GAP`.

This replaces the 2026-11-14 packet (in this file's git history). That one was
built before OB49 and before #152, so 28 gods had no verdict and the stated-zero
rule did not exist. This one is built on main after #152 merged.

This is a dated, point-in-time file. It goes stale on the next
`chore(data): daily community refresh`; the live verdicts are on each god's page.

## Inputs and the commands every number came from

Run from `pipeline/` on `9b04c39c` (main after #152, data from the 2026-12-14
refresh), Linux:

| Command | What it gave |
|---|---|
| `python -m smite.calibrate --control` | input fingerprint **`593fc339d632`**, random-core baseline 5.8%, eff 0.70 : fit 0.30 gives 39.3% (6.8x chance), eff 0.45 : fit 0.55 gives 36.4% (6.3x). (`_calibration.md` is stamped `047109f54fd7`, a different dataset, not used.) |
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
  whose passive is movement, crowd control, ally or ward is counted as a zero,
  not as missing, so the comparison can be read. The god page says what was left
  out. The verdict says nothing about that passive's value.
- **Community record per item:** `Pick` and the item's win rate are the god's
  community-build sighting (rounded to 2 places at source).
  `Est. matches = round(pick x god matches)`; wins = `round(win x est)`; the
  Wilson lower bound is on those. Compare the item's win rate with **the god's
  own win rate**, not with 50%. Under 30 estimated matches there is no bound.
  An Ichor item with no community row was never seen in this god's builds.
- **Ichor's reason** is the `model` archetype's own score for that god: rank,
  quality = blend of efficiency (gold value of the stats) and fit (role/kit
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

**Readable counts this run: 79 of 97**, Carry 20, Jungle 17, Mid 19, Solo 16,
Support 7. Every role has at least two.

**Quotas: met without a swap.** Community better 5 (Cupid, Ravana, Merlin, Nike,
Yemoja). Damage-only 4 (Hachiman, Nemesis, Ravana, Horus).

**Rule hits worth stating up front:**

- **Nemesis is readable now**, as "Ichor better", damage-only (Tekko-Kagi's
  movement is the stated zero). It takes Jungle's slot A in place of Loki.
- **Support still has no "Ichor better" god** (community better 1, trade-off 6,
  withheld 7). Slot A falls back to the highest product: Horus, a trade-off.

## The ten

| Role | God | Slot | Matches | Verdict | Damage-only | Weighted damage / survival | Six-item damage / survival |
|---|---|---|---:|---|---|---|---|
| Carry | Hachiman | A | 1,460 | Ichor better | yes (Tekko-Kagi) | 1.092 / 1.147 | 1.035 / 1.393 |
| Carry | Cupid | B | 1,875 | community better | no | 0.924 / 1.021 | 0.890 / 1.124 |
| Jungle | Nemesis | A (Nemesis rule) | 769 | Ichor better | yes (Tekko-Kagi) | 1.103 / 0.980 | 1.122 / 0.954 |
| Jungle | Ravana | B | 1,675 | community better | yes (Runeforged Hammer) | 0.929 / 0.866 | 0.854 / 0.984 |
| Mid | Agni | A | 1,457 | Ichor better | no | 1.106 / 0.956 | 1.116 / 0.976 |
| Mid | Merlin | B | 1,696 | community better | no | 0.984 / 0.899 | 1.023 / 1.000 |
| Solo | Sun Wukong | A | 1,867 | Ichor better | no | 1.199 / 0.983 | 1.135 / 1.293 |
| Solo | Nike | B | 1,149 | community better | no | 0.864 / 1.014 | 0.723 / 1.253 |
| Support | Horus | A (fallback) | 1,554 | trade-off | yes (Stampede) | 1.535 / 0.667 | 1.912 / 0.587 |
| Support | Yemoja | B | 747 | community better | no | 0.913 / 1.002 | 0.835 / 1.222 |

Tally: Ichor better 4, community better 5, trade-off 1. The pages are linked
from the pull request.

### What stands out across the ten (for the sitting, not a finding)

- **One tank template covers four gods.** Ravana, Nike and Horus get the same
  five-item core (Genji's Guard, Jotunn's Revenge, Kinetic Cuirass, Shield
  Splitter, Amanita Charm) across three roles. Sun Wukong shares four of the
  five and Yemoja three. Ichor's Agni and Merlin sixes are also identical.
- **Cupid repeats November's Hou Yi finding.** An Intelligence six on a
  physical hunter, none of it in the community record. It is the clearest
  candidate for "the model is wrong here", not "the verdict is wrong".
- **Horus is the trade-off case.** About twice the damage for about half the
  effective health on a Support. Whether the verdict rule should have an
  exchange rate between the axes is the question it asks.
- **Two of the four damage-only labels are the same item.** Hachiman and
  Nemesis both carry Tekko-Kagi, so both "Ichor better" calls exclude what a
  movement item does. Ravana's label is its own Runeforged Hammer (crowd
  control) and Horus's is the community's Stampede.
- **Merlin and Yemoja are close calls.** Both are "community better" only
  through the 2 and 4 item weighting; on 6 items alone Merlin reads level and
  Yemoja a trade-off.

# Per god

## Hachiman (Carry)

Picked by: most-played 'Ichor better'. God record: 693/1460 won (47.5%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.035, survival axis 1.393 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.092 / 1.147). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Tekko-Kagi (movement).

- Ichor: Lernaean Bow, Tyrfing, Dominance, The Reaper, Tekko-Kagi, Riptalon (15,450 g)
- Community: Devourer's Gauntlet, Dagger of Frenzy, Dominance, Silverbranch Bow, Deathbringer, The Executioner (15,750 g)
- Shared: Dominance
- Community slot 6: Manchu Bow (unfinished) → The Executioner

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,447 | 1,162 | 1.245 |
| Burst vs tank | 854 | 718 | 1.189 |
| 10s sustained vs squishy | 9,205 | 9,812 | 0.938 |
| 10s sustained vs tank | 5,646 | 6,844 | 0.825 |
| Effective health vs physical | 6,322 | 4,200 | 1.505 |
| Effective health vs magical | 4,725 | 3,664 | 1.289 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.233 | 0.946 | 3,333 | 2,530 |
| 4 items | 1.022 | 1.146 | 5,408 | 6,124 |
| 6 items | 1.035 | 1.393 | 9,205 | 9,812 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 73% | 1066 | 48% vs 47% (+0.5 pt) | 0.450 | model rank #32, quality 0.372 (efficiency 0.40, fit 0.32); the weakest item Ichor kept scores 0.501, 0.129 short | for The Reaper: 1.041 / 0.792 |
| Dagger of Frenzy | community | 53% | 774 | 47% vs 47% (-0.5 pt) | 0.435 | model rank #25, quality 0.399 (efficiency 0.42, fit 0.34); the weakest item Ichor kept scores 0.501, 0.101 short | for The Reaper: 1.031 / 0.719 |
| Silverbranch Bow | community | 13% | 190 | 49% vs 47% (+1.5 pt) | 0.419 | model rank #8, quality 0.496 (efficiency 0.49, fit 0.52); the weakest item Ichor kept scores 0.501, 0.004 short | for The Reaper: 1.056 / 0.719 |
| Deathbringer | community | 15% | 219 | 54% vs 47% (+6.5 pt) | 0.473 | model rank #16, quality 0.441 (efficiency 0.44, fit 0.45); the weakest item Ichor kept scores 0.501, 0.060 short | for The Reaper: 1.032 / 0.719 |
| The Executioner | community | 18% | 263 | 54% vs 47% (+6.5 pt) | 0.480 | model rank #39, quality 0.320 (efficiency 0.30, fit 0.36); the weakest item Ichor kept scores 0.501, 0.181 short | for The Reaper: 1.019 / 0.719 |
| Lernaean Bow | ichor | — | — | not in community record | — | model rank #4, quality 0.501 (efficiency 0.48, fit 0.56); the weakest item Ichor kept scores 0.501 | — |
| Tyrfing | ichor | 9% | 131 | 57% vs 47% (+9.5 pt) | 0.487 | model rank #1, quality 0.568 (efficiency 0.54, fit 0.65); the weakest item Ichor kept scores 0.501 | — |
| The Reaper | ichor | — | — | not in community record | — | model rank #2, quality 0.548 (efficiency 0.57, fit 0.49); the weakest item Ichor kept scores 0.501 | — |
| Tekko-Kagi | ichor | — | — | not in community record | — | model rank #3, quality 0.535 (efficiency 0.49, fit 0.64); the weakest item Ichor kept scores 0.501 | — |
| Riptalon | ichor | — | — | not in community record | — | model rank #5, quality 0.501 (efficiency 0.45, fit 0.63); the weakest item Ichor kept scores 0.501 | — |

**What would make this indefensible:** The lead is mostly survival (six-item 1.393; effective health vs physical +50%), and the damage lead is the 2-item burst (1.233); at 6 items Ichor trails 10s sustained vs tank by 17.5%. Tekko-Kagi's movement counts as zero, so if a hunter's sixth item should be judged on what it does for damage, Ichor gave up a damage slot for a passive this comparison does not price. Four of Ichor's five own items are not in the 1,460-match record.

## Cupid (Carry)

Picked by: most-played 'community better'. God record: 1087/1875 won (58.0%). Kit: base.

**Verdict: community better.** Damage axis 0.890, survival axis 1.124 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.924 / 1.021). Without the coverage rule: community better; six items only: trade-off. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Jotunn's Revenge, Death Metal, Nimble Ring, Spear of Desolation, Rod of Tahuti, Soul Gem (15,550 g)
- Community: Devourer's Gauntlet, Dagger of Frenzy, The Executioner, Silverbranch Bow, Qin's Blade, Deathbringer (15,750 g)

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,537 | 1,168 | 1.316 |
| Burst vs tank | 886 | 723 | 1.225 |
| 10s sustained vs squishy | 7,580 | 11,025 | 0.688 |
| 10s sustained vs tank | 4,409 | 7,803 | 0.565 |
| Effective health vs physical | 4,823 | 4,199 | 1.149 |
| Effective health vs magical | 4,031 | 3,664 | 1.100 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.037 | 0.956 | 2,745 | 2,951 |
| 4 items | 0.856 | 0.989 | 4,611 | 6,526 |
| 6 items | 0.890 | 1.124 | 7,580 | 11,025 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 80% | 1500 | 58% vs 58% (+0.0 pt) | 0.555 | model rank #69, quality 0.338 (efficiency 0.40, fit 0.20); the weakest item Ichor kept scores 0.523, 0.185 short | for Jotunn's Revenge: 1.080 / 1.117 |
| Dagger of Frenzy | community | 49% | 919 | 56% vs 58% (-2.0 pt) | 0.528 | model rank #57, quality 0.374 (efficiency 0.42, fit 0.25); the weakest item Ichor kept scores 0.523, 0.150 short | for Jotunn's Revenge: 1.103 / 0.974 |
| The Executioner | community | 22% | 412 | 58% vs 58% (+0.0 pt) | 0.532 | model rank #82, quality 0.302 (efficiency 0.30, fit 0.30); the weakest item Ichor kept scores 0.523, 0.221 short | for Jotunn's Revenge: 1.117 / 0.975 |
| Silverbranch Bow | community | 24% | 450 | 61% vs 58% (+3.0 pt) | 0.563 | model rank #25, quality 0.460 (efficiency 0.49, fit 0.40); the weakest item Ichor kept scores 0.523, 0.063 short | for Jotunn's Revenge: 1.133 / 0.974 |
| Qin's Blade | community | 15% | 281 | 61% vs 58% (+3.0 pt) | 0.550 | model rank #42, quality 0.413 (efficiency 0.39, fit 0.45); the weakest item Ichor kept scores 0.523, 0.110 short | for Jotunn's Revenge: 1.068 / 0.974 |
| Deathbringer | community | 7% | 131 | 60% vs 58% (+2.0 pt) | 0.517 | model rank #44, quality 0.403 (efficiency 0.44, fit 0.33); the weakest item Ichor kept scores 0.523, 0.120 short | for Jotunn's Revenge: 1.120 / 0.974 |
| Jotunn's Revenge | ichor | — | — | not in community record | — | model rank #4, quality 0.573 (efficiency 0.65, fit 0.38); the weakest item Ichor kept scores 0.523 | — |
| Death Metal | ichor | — | — | not in community record | — | model rank #3, quality 0.575 (efficiency 0.62, fit 0.47); the weakest item Ichor kept scores 0.523 | — |
| Nimble Ring | ichor | — | — | not in community record | — | model rank #6, quality 0.523 (efficiency 0.57, fit 0.42); the weakest item Ichor kept scores 0.523 | — |
| Spear of Desolation | ichor | — | — | not in community record | — | model rank #5, quality 0.543 (efficiency 0.60, fit 0.40); the weakest item Ichor kept scores 0.523 | — |
| Rod of Tahuti | ichor | — | — | not in community record | — | model rank #1, quality 0.658 (efficiency 0.82, fit 0.29); the weakest item Ichor kept scores 0.523 | — |
| Soul Gem | ichor | — | — | not in community record | — | model rank #2, quality 0.582 (efficiency 0.58, fit 0.58); the weakest item Ichor kept scores 0.523 | — |

**What would make this indefensible:** Ichor's six is an Intelligence build on a physical hunter (Rod of Tahuti fit 0.29, Death Metal, Nimble Ring, Spear of Desolation, Soul Gem), none of it in the 1,875-match record. It wins burst (1.32 / 1.23) and loses 10s sustained badly (0.69 / 0.57). If burst should count for more than ten seconds of attacks on a hunter, the six-item read (trade-off) is the fairer one; if not, this is the clearest model miss in the packet, the same pattern Hou Yi showed in November.

## Nemesis (Jungle)

Picked by: Nemesis rule (readable, 'Ichor better'). God record: 418/769 won (54.4%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.122, survival axis 0.954 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.103 / 0.980). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Tekko-Kagi (movement).

- Ichor: Jotunn's Revenge, Tyrfing, Death Metal, Bragi's Harp, Tekko-Kagi, The Crusher (15,250 g)
- Community: Hydra's Lament, Jotunn's Revenge, The Crusher, Heartseeker, Titan's Bane, Devourer's Gauntlet (15,950 g)
- Shared: Jotunn's Revenge, The Crusher
- Community slot 6: Skeggox (unfinished) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 950 | 1,120 | 0.848 |
| Burst vs tank | 532 | 761 | 0.699 |
| 10s sustained vs squishy | 8,864 | 5,017 | 1.767 |
| 10s sustained vs tank | 4,986 | 3,297 | 1.512 |
| Effective health vs physical | 4,293 | 4,553 | 0.943 |
| Effective health vs magical | 3,805 | 3,941 | 0.965 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.171 | 0.993 | 2,757 | 1,856 |
| 4 items | 1.021 | 0.993 | 5,253 | 3,494 |
| 6 items | 1.122 | 0.954 | 8,864 | 5,017 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Hydra's Lament | community | 38% | 292 | 55% vs 54% (+0.6 pt) | 0.494 | model rank #14, quality 0.503 (efficiency 0.55, fit 0.39); the weakest item Ichor kept scores 0.519, 0.016 short | for Tyrfing: 0.957 / 1.008 |
| Heartseeker | community | 21% | 161 | 55% vs 54% (+0.6 pt) | 0.476 | model rank #12, quality 0.510 (efficiency 0.45, fit 0.64); the weakest item Ichor kept scores 0.519, 0.009 short | for Tyrfing: 1.081 / 1.000 |
| Titan's Bane | community | 7% | 54 | 58% vs 54% (+3.6 pt) | 0.442 | model rank #15, quality 0.497 (efficiency 0.48, fit 0.54); the weakest item Ichor kept scores 0.519, 0.022 short | for Tyrfing: 1.026 / 1.000 |
| Devourer's Gauntlet | community | 16% | 123 | 53% vs 54% (-1.4 pt) | 0.441 | model rank #70, quality 0.326 (efficiency 0.36, fit 0.24); the weakest item Ichor kept scores 0.519, 0.193 short | for Tyrfing: 0.981 / 1.107 |
| Tyrfing | ichor | — | — | not in community record | — | model rank #3, quality 0.593 (efficiency 0.54, fit 0.73); the weakest item Ichor kept scores 0.519 | — |
| Death Metal | ichor | — | — | not in community record | — | model rank #4, quality 0.586 (efficiency 0.62, fit 0.51); the weakest item Ichor kept scores 0.519 | — |
| Bragi's Harp | ichor | — | — | not in community record | — | model rank #6, quality 0.527 (efficiency 0.47, fit 0.66); the weakest item Ichor kept scores 0.519 | — |
| Tekko-Kagi | ichor | — | — | not in community record | — | model rank #5, quality 0.551 (efficiency 0.49, fit 0.69); the weakest item Ichor kept scores 0.519 | — |

**What would make this indefensible:** The damage lead is all sustained (1.77 / 1.51) while Ichor trails burst (0.85 / 0.70), and survival is just inside the band (0.980). Tekko-Kagi counts as zero for its movement. The four items Ichor picks that the community does not use have no community record at all, while Heartseeker (rank #12) sits 0.009 below the weakest item Ichor kept.

## Ravana (Jungle)

Picked by: most-played 'community better'. God record: 818/1675 won (48.8%). Kit: base.

**Verdict: community better.** Damage axis 0.854, survival axis 0.984 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.929 / 0.866). Without the coverage rule: community better; six items only: community better. Simulated share Ichor 82%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Runeforged Hammer (crowd control).

- Ichor: Genji's Guard, Jotunn's Revenge, Kinetic Cuirass, Shield Splitter, Runeforged Hammer, Amanita Charm (14,450 g)
- Community: Devourer's Gauntlet, Shifter's Shield, Freya's Tears, Heartseeker, Jotunn's Revenge, Hide of the Nemean Lion (15,800 g)
- Shared: Jotunn's Revenge
- Community slot 4: Sundering Echo (unscoreable) → Jotunn's Revenge
- Community slot 6: Medal of Defense (unfinished) → Hide of the Nemean Lion

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,253 | 1,583 | 0.792 |
| Burst vs tank | 800 | 1,004 | 0.797 |
| 10s sustained vs squishy | 4,219 | 4,547 | 0.928 |
| 10s sustained vs tank | 2,584 | 2,850 | 0.907 |
| Effective health vs physical | 9,441 | 11,892 | 0.794 |
| Effective health vs magical | 11,203 | 9,186 | 1.220 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.979 | 0.817 | 2,225 | 2,085 |
| 4 items | 0.960 | 0.808 | 3,606 | 3,148 |
| 6 items | 0.854 | 0.984 | 4,219 | 4,547 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 47% | 787 | 52% vs 49% (+3.2 pt) | 0.485 | model rank #76, quality 0.332 (efficiency 0.36, fit 0.27); the weakest item Ichor kept scores 0.553, 0.221 short | for Genji's Guard: 1.132 / 1.031 |
| Shifter's Shield | community | 26% | 436 | 54% vs 49% (+5.2 pt) | 0.492 | model rank #25, quality 0.476 (efficiency 0.50, fit 0.42); the weakest item Ichor kept scores 0.553, 0.077 short | for Amanita Charm: 1.065 / 0.936 |
| Freya's Tears | community | 15% | 251 | 52% vs 49% (+3.2 pt) | 0.460 | model rank #9, quality 0.531 (efficiency 0.60, fit 0.36); the weakest item Ichor kept scores 0.553, 0.022 short | for Amanita Charm: 0.993 / 0.924 |
| Heartseeker | community | 5% | 84 | 55% vs 49% (+6.2 pt) | 0.441 | model rank #13, quality 0.512 (efficiency 0.45, fit 0.65); the weakest item Ichor kept scores 0.553, 0.041 short | for Amanita Charm: 1.294 / 0.749 |
| Hide of the Nemean Lion | community | 3% | 50 | 50% vs 49% (+1.2 pt) | 0.366 | model rank #30, quality 0.469 (efficiency 0.54, fit 0.31); the weakest item Ichor kept scores 0.553, 0.084 short | for Amanita Charm: 1.037 / 0.898 |
| Genji's Guard | ichor | — | — | not in community record | — | model rank #4, quality 0.569 (efficiency 0.71, fit 0.24); the weakest item Ichor kept scores 0.553 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #3, quality 0.585 (efficiency 0.61, fit 0.52); the weakest item Ichor kept scores 0.553 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #5, quality 0.554 (efficiency 0.58, fit 0.50); the weakest item Ichor kept scores 0.553 | — |
| Runeforged Hammer | ichor | — | — | not in community record | — | model rank #6, quality 0.553 (efficiency 0.55, fit 0.55); the weakest item Ichor kept scores 0.553 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #2, quality 0.604 (efficiency 0.68, fit 0.42); the weakest item Ichor kept scores 0.553 | — |

**What would make this indefensible:** Ichor's six is a tank six (Genji's Guard, Kinetic Cuirass, Shield Splitter, Amanita Charm, Runeforged Hammer) that also loses on survival through 4 items (0.817 / 0.808). Runeforged Hammer's crowd control counts as zero; if that control is why a jungler buys it, damage-only undersells Ichor here. Ichor's gold is 1,350 lower, which the axes do not adjust for.

## Agni (Mid)

Picked by: most-played 'Ichor better'. God record: 731/1457 won (50.2%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.116, survival axis 0.976 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.106 / 0.956). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Spear of Desolation, Doom Orb, Spear of the Magus, Rod of Tahuti, Obsidian Shard, Soul Gem (16,450 g)
- Community: Chronos' Pendant, The World Stone, Soul Gem, Rod of Tahuti, Obsidian Shard, Spear of Desolation (16,250 g)
- Shared: Spear of Desolation, Rod of Tahuti, Obsidian Shard, Soul Gem
- Community slot 6: Evil Eye (unfinished) → Spear of Desolation

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,524 | 1,330 | 1.145 |
| Burst vs tank | 922 | 773 | 1.192 |
| 10s sustained vs squishy | 5,337 | 5,040 | 1.059 |
| 10s sustained vs tank | 2,848 | 2,652 | 1.074 |
| Effective health vs physical | 4,223 | 4,223 | 1.000 |
| Effective health vs magical | 3,600 | 3,783 | 0.952 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.004 | 1.000 | 1,668 | 1,777 |
| 4 items | 1.206 | 0.894 | 3,736 | 2,692 |
| 6 items | 1.116 | 0.976 | 5,337 | 5,040 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Chronos' Pendant | community | 32% | 466 | 51% vs 50% (+0.8 pt) | 0.465 | model rank #10, quality 0.583 (efficiency 0.56, fit 0.63); the weakest item Ichor kept scores 0.595, 0.012 short | for Doom Orb: 0.934 / 1.025 |
| The World Stone | community | 22% | 321 | 52% vs 50% (+1.8 pt) | 0.466 | model rank #9, quality 0.584 (efficiency 0.50, fit 0.79); the weakest item Ichor kept scores 0.595, 0.011 short | for Doom Orb: 1.022 / 1.025 |
| Doom Orb | ichor | — | — | not in community record | — | model rank #8, quality 0.595 (efficiency 0.51, fit 0.79); the weakest item Ichor kept scores 0.595 | — |
| Spear of the Magus | ichor | — | — | not in community record | — | model rank #5, quality 0.626 (efficiency 0.56, fit 0.79); the weakest item Ichor kept scores 0.595 | — |

**What would make this indefensible:** Four of six items are shared; the verdict comes from Doom Orb and Spear of the Magus against Chronos' Pendant and The World Stone, and it is decided at 4 items (damage 1.206 with survival 0.894). At 6 items survival is 0.976 and the magical side is 5% behind. If cooldown from the community's two items is worth more than the comparison gives it, this is level.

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
| Soul Reaver | community | 8% | 136 | 49% vs 45% (+4.0 pt) | 0.410 | model rank #17, quality 0.506 (efficiency 0.46, fit 0.62); the weakest item Ichor kept scores 0.595, 0.089 short | for Doom Orb: 1.123 / 1.000 |
| Book of Thoth | community | 19% | 322 | 43% vs 45% (-2.0 pt) | 0.376 | model rank #19, quality 0.460 (efficiency 0.48, fit 0.42); the weakest item Ichor kept scores 0.595, 0.135 short | for Doom Orb: 1.012 / 1.000 |
| Doom Orb | ichor | — | — | not in community record | — | model rank #8, quality 0.595 (efficiency 0.51, fit 0.79); the weakest item Ichor kept scores 0.595 | — |
| Spear of the Magus | ichor | — | — | not in community record | — | model rank #5, quality 0.626 (efficiency 0.56, fit 0.79); the weakest item Ichor kept scores 0.595 | — |

**What would make this indefensible:** At 6 items it reads level (1.023 / 1.000, effective health identical). The verdict is carried by 2 and 4 items, where Ichor's survival is 0.853. Ichor's six is identical to its Agni six. If the end state should weigh more than the build-up, community better is too strong a call.

## Sun Wukong (Solo)

Picked by: most-played 'Ichor better'. God record: 1041/1867 won (55.8%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.135, survival axis 1.293 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.199 / 0.983). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Golden Blade, Genji's Guard, Berserker's Shield, Jotunn's Revenge, Kinetic Cuirass, Amanita Charm (14,350 g)
- Community: Shifter's Shield, Brawler’s Beat Stick, Freya's Tears, Rod of Tahuti, Heartseeker, Devourer's Gauntlet (16,350 g)
- Community slot 4: Sundering Echo (unscoreable) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 601 | 698 | 0.861 |
| Burst vs tank | 357 | 447 | 0.798 |
| 10s sustained vs squishy | 3,398 | 2,124 | 1.600 |
| 10s sustained vs tank | 2,039 | 1,352 | 1.508 |
| Effective health vs physical | 10,491 | 8,314 | 1.262 |
| Effective health vs magical | 9,998 | 7,546 | 1.325 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.017 | 0.848 | 1,691 | 1,492 |
| 4 items | 1.494 | 0.865 | 2,542 | 1,307 |
| 6 items | 1.135 | 1.293 | 3,398 | 2,124 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Shifter's Shield | community | 30% | 560 | 56% vs 56% (+0.2 pt) | 0.519 | model rank #31, quality 0.468 (efficiency 0.50, fit 0.40); the weakest item Ichor kept scores 0.541, 0.074 short | for Amanita Charm: 1.088 / 0.934 |
| Brawler’s Beat Stick | community | 13% | 243 | 53% vs 56% (-2.8 pt) | 0.468 | model rank #93, quality 0.383 (efficiency 0.45, fit 0.22); the weakest item Ichor kept scores 0.541, 0.158 short | for Amanita Charm: 1.099 / 0.841 |
| Freya's Tears | community | 22% | 411 | 58% vs 56% (+2.2 pt) | 0.531 | model rank #14, quality 0.501 (efficiency 0.60, fit 0.26); the weakest item Ichor kept scores 0.541, 0.040 short | for Genji's Guard: 1.002 / 1.072 |
| Rod of Tahuti | community | 4% | 75 | 56% vs 56% (+0.2 pt) | 0.447 | model rank #2, quality 0.603 (efficiency 0.82, fit 0.11); the weakest item Ichor kept scores 0.541; ranked inside the six but the assembler's caps/coherence left it out | for Amanita Charm: 1.077 / 0.759 |
| Heartseeker | community | 3% | 56 | 72% vs 56% (+16.2 pt) | 0.585 | model rank #37, quality 0.463 (efficiency 0.45, fit 0.49); the weakest item Ichor kept scores 0.541, 0.078 short | for Amanita Charm: 1.277 / 0.759 |
| Devourer's Gauntlet | community | 19% | 355 | 57% vs 56% (+1.2 pt) | 0.517 | model rank #95, quality 0.382 (efficiency 0.40, fit 0.35); the weakest item Ichor kept scores 0.541, 0.159 short | for Genji's Guard: 1.220 / 1.046 |
| Golden Blade | ichor | — | — | not in community record | — | model rank #7, quality 0.541 (efficiency 0.51, fit 0.61); the weakest item Ichor kept scores 0.541 | — |
| Genji's Guard | ichor | — | — | not in community record | — | model rank #8, quality 0.541 (efficiency 0.71, fit 0.15); the weakest item Ichor kept scores 0.541 | — |
| Berserker's Shield | ichor | — | — | not in community record | — | model rank #1, quality 0.623 (efficiency 0.72, fit 0.40); the weakest item Ichor kept scores 0.541 | — |
| Jotunn's Revenge | ichor | — | — | not in community record | — | model rank #5, quality 0.556 (efficiency 0.65, fit 0.33); the weakest item Ichor kept scores 0.541 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #4, quality 0.577 (efficiency 0.61, fit 0.50); the weakest item Ichor kept scores 0.541 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #3, quality 0.596 (efficiency 0.68, fit 0.40); the weakest item Ichor kept scores 0.541 | — |

**What would make this indefensible:** Ichor better rests on 10s sustained (1.60 / 1.51) while burst trails (0.86 / 0.80) and weighted survival is 0.983; the six-item survival lead (1.293) only appears after 4 items (0.848, 0.865). Brawler's Beat Stick and Devourer's Gauntlet, ranked #93 and #95 by the model, are in 32% of the record between them. Ichor's gold is 2,000 lower.

## Nike (Solo)

Picked by: most-played 'community better'. God record: 592/1149 won (51.5%). Kit: base.

**Verdict: community better.** Damage axis 0.723, survival axis 1.253 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.864 / 1.014). Without the coverage rule: community better; six items only: trade-off. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Genji's Guard, Jotunn's Revenge, Kinetic Cuirass, Shield Splitter, Freya's Tears, Amanita Charm (14,500 g)
- Community: Shifter's Shield, Transcendence, Freya's Tears, Heartseeker, Jotunn's Revenge, Hide of the Nemean Lion (15,700 g)
- Shared: Jotunn's Revenge, Freya's Tears
- Community slot 4: Sundering Echo (unscoreable) → Jotunn's Revenge
- Community slot 6: Medal of Defense (unfinished) → Hide of the Nemean Lion

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 857 | 1,230 | 0.697 |
| Burst vs tank | 565 | 783 | 0.722 |
| 10s sustained vs squishy | 3,281 | 4,614 | 0.711 |
| 10s sustained vs tank | 2,024 | 2,651 | 0.764 |
| Effective health vs physical | 10,329 | 9,757 | 1.059 |
| Effective health vs magical | 11,522 | 7,769 | 1.483 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.953 | 0.874 | 1,810 | 1,839 |
| 4 items | 0.935 | 0.951 | 3,209 | 3,008 |
| 6 items | 0.723 | 1.253 | 3,281 | 4,614 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Shifter's Shield | community | 31% | 356 | 45% vs 52% (-6.5 pt) | 0.399 | model rank #16, quality 0.504 (efficiency 0.50, fit 0.52); the weakest item Ichor kept scores 0.574, 0.070 short | for Amanita Charm: 1.075 / 0.932 |
| Transcendence | community | 13% | 149 | 58% vs 52% (+6.5 pt) | 0.497 | model rank #55, quality 0.411 (efficiency 0.50, fit 0.21); the weakest item Ichor kept scores 0.574, 0.163 short | for Genji's Guard: 1.213 / 0.914 |
| Heartseeker | community | 6% | 69 | 59% vs 52% (+7.5 pt) | 0.476 | model rank #39, quality 0.452 (efficiency 0.45, fit 0.45); the weakest item Ichor kept scores 0.574, 0.122 short | for Amanita Charm: 1.303 / 0.765 |
| Hide of the Nemean Lion | community | 3% | 34 | 57% vs 52% (+5.5 pt) | 0.395 | model rank #23, quality 0.477 (efficiency 0.54, fit 0.33); the weakest item Ichor kept scores 0.574, 0.097 short | for Amanita Charm: 1.048 / 0.911 |
| Genji's Guard | ichor | — | — | not in community record | — | model rank #3, quality 0.593 (efficiency 0.71, fit 0.32); the weakest item Ichor kept scores 0.574 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #2, quality 0.613 (efficiency 0.61, fit 0.62); the weakest item Ichor kept scores 0.574 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #4, quality 0.577 (efficiency 0.58, fit 0.58); the weakest item Ichor kept scores 0.574 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #1, quality 0.632 (efficiency 0.68, fit 0.52); the weakest item Ichor kept scores 0.574 | — |

**What would make this indefensible:** Ichor's six is the same tank template as Ravana's and Horus's (Genji's Guard, Jotunn's Revenge, Kinetic Cuirass, Shield Splitter, Amanita Charm) and gives up 24 to 30% of the community's damage for +48% effective health vs magical. Shifter's Shield, the community's most-picked differing item, wins 6.5 points under Nike's own rate, so the community six is not clean either.

## Horus (Support)

Picked by: no 'Ichor better' god; highest damage x survival axis product. God record: 860/1554 won (55.3%). Kit: base.

**Verdict: trade-off.** Damage axis 1.912, survival axis 0.587 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.535 / 0.667). Without the coverage rule: trade-off; six items only: trade-off. Simulated share Ichor 100%, community 84%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Stampede (movement).

- Ichor: Genji's Guard, Jotunn's Revenge, Kinetic Cuirass, Freya's Tears, Shield Splitter, Amanita Charm (14,500 g)
- Community: Gauntlet of Thebes, Stampede, Freya's Tears, Shell of Rebuke, Draconic Scale, Genji's Guard (14,750 g)
- Shared: Genji's Guard, Freya's Tears
- Community slot 6: Engraved Guard (unfinished) → Genji's Guard

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 857 | 561 | 1.526 |
| Burst vs tank | 565 | 337 | 1.677 |
| 10s sustained vs squishy | 3,078 | 1,354 | 2.273 |
| 10s sustained vs tank | 1,904 | 828 | 2.299 |
| Effective health vs physical | 11,064 | 21,243 | 0.521 |
| Effective health vs magical | 12,667 | 19,177 | 0.661 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.326 | 0.859 | 1,692 | 1,070 |
| 4 items | 1.426 | 0.589 | 2,438 | 1,343 |
| 6 items | 1.912 | 0.587 | 3,078 | 1,354 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Gauntlet of Thebes | community | 32% | 497 | 56% vs 55% (+0.7 pt) | 0.515 | model rank #88, quality 0.259 (efficiency 0.30, fit 0.15); the weakest item Ichor kept scores 0.569, 0.310 short | for Amanita Charm: 0.996 / 0.797 |
| Stampede | community | 18% | 280 | 54% vs 55% (-1.3 pt) | 0.481 | model rank #37, quality 0.454 (efficiency 0.51, fit 0.33); the weakest item Ichor kept scores 0.569, 0.115 short | for Amanita Charm: 0.998 / 0.852 |
| Shell of Rebuke | community | 12% | 186 | 63% vs 55% (+7.7 pt) | 0.558 | model rank #64, quality 0.386 (efficiency 0.40, fit 0.34); the weakest item Ichor kept scores 0.569, 0.183 short | for Amanita Charm: 1.033 / 1.233 |
| Draconic Scale | community | 4% | 62 | 74% vs 55% (+18.7 pt) | 0.621 | model rank #11, quality 0.524 (efficiency 0.54, fit 0.50); the weakest item Ichor kept scores 0.569, 0.045 short | for Amanita Charm: 1.000 / 0.982 |
| Jotunn's Revenge | ichor | — | — | not in community record | — | model rank #4, quality 0.579 (efficiency 0.65, fit 0.40); the weakest item Ichor kept scores 0.569 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #2, quality 0.607 (efficiency 0.61, fit 0.60); the weakest item Ichor kept scores 0.569 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #5, quality 0.572 (efficiency 0.58, fit 0.56); the weakest item Ichor kept scores 0.569 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #1, quality 0.626 (efficiency 0.68, fit 0.50); the weakest item Ichor kept scores 0.569 | — |

**What would make this indefensible:** This is the Thor of this packet: Ichor builds 1.5 to 2.3x the damage onto a Support for about half the effective health (0.52 vs physical, 0.66 vs magical). The verdict rule has no exchange rate between the axes, so it calls that a trade-off. Stampede's movement counts as zero on the community side. Picked by the fallback, which takes the most lopsided product, so it is the extreme case by construction.

## Yemoja (Support)

Picked by: most-played 'community better'. God record: 358/747 won (47.9%). Kit: base.

**Verdict: community better.** Damage axis 0.835, survival axis 1.222 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.913 / 1.002). Without the coverage rule: community better; six items only: trade-off. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Genji's Guard, Breastplate of Valor, Kinetic Cuirass, Freya's Tears, Draconic Scale, Amanita Charm (14,800 g)
- Community: Spear of Desolation, Freya's Tears, Genji's Guard, Shell of Rebuke, Obsidian Shard, Gauntlet of Thebes (15,200 g)
- Shared: Genji's Guard, Freya's Tears
- Community slot 6: Killing Stone (unfinished) → Gauntlet of Thebes

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 396 | 614 | 0.646 |
| Burst vs tank | 229 | 394 | 0.583 |
| 10s sustained vs squishy | 1,832 | 1,574 | 1.164 |
| 10s sustained vs tank | 1,097 | 989 | 1.110 |
| Effective health vs physical | 14,770 | 10,797 | 1.368 |
| Effective health vs magical | 13,559 | 12,416 | 1.092 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.833 | 1.006 | 943 | 1,184 |
| 4 items | 1.095 | 0.817 | 1,709 | 1,230 |
| 6 items | 0.835 | 1.222 | 1,832 | 1,574 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Spear of Desolation | community | 27% | 202 | 50% vs 48% (+2.1 pt) | 0.432 | model rank #14, quality 0.522 (efficiency 0.60, fit 0.33); the weakest item Ichor kept scores 0.547, 0.025 short | for Breastplate of Valor: 1.157 / 0.939 |
| Shell of Rebuke | community | 10% | 75 | 56% vs 48% (+8.1 pt) | 0.447 | model rank #64, quality 0.405 (efficiency 0.40, fit 0.41); the weakest item Ichor kept scores 0.547, 0.142 short | for Breastplate of Valor: 1.006 / 1.343 |
| Obsidian Shard | community | 5% | 37 | 62% vs 48% (+14.1 pt) | 0.461 | model rank #40, quality 0.456 (efficiency 0.53, fit 0.28); the weakest item Ichor kept scores 0.547, 0.091 short | for Breastplate of Valor: 1.290 / 0.939 |
| Gauntlet of Thebes | community | 12% | 90 | 48% vs 48% (+0.1 pt) | 0.378 | model rank #92, quality 0.262 (efficiency 0.30, fit 0.16); the weakest item Ichor kept scores 0.547, 0.285 short | for Breastplate of Valor: 1.045 / 1.206 |
| Breastplate of Valor | ichor | — | — | not in community record | — | model rank #9, quality 0.550 (efficiency 0.63, fit 0.36); the weakest item Ichor kept scores 0.547 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #2, quality 0.630 (efficiency 0.61, fit 0.67); the weakest item Ichor kept scores 0.547 | — |
| Draconic Scale | ichor | — | — | not in community record | — | model rank #10, quality 0.547 (efficiency 0.54, fit 0.57); the weakest item Ichor kept scores 0.547 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #1, quality 0.649 (efficiency 0.68, fit 0.57); the weakest item Ichor kept scores 0.547 | — |

**What would make this indefensible:** The loss is burst (0.65 / 0.58) while Ichor leads 10s sustained (1.16 / 1.11) and survival (1.222 at six). Weighted, survival is level (1.002) only because Ichor is 18% behind at 4 items. If a Support is not judged on damage, this is level or better.

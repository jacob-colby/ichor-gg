# Done criterion 3: the 10-god spot check (rebuilt 2026-12-25, OB50)

A packet for Jacob's sitting: ten Conquest gods, two per role, each with the
side-by-side verdict and the numbers behind it. **Diagnosis only.** Nothing here
changes a model, a weight, a verdict, `COVERAGE_MIN` or `COVERAGE_GAP`.

This replaces the 2026-11-14, 2026-12-14, 2026-12-21 and 2026-12-23 packets (all
in this file's git history). **The 2026-12-25 rebuild** is for #213, which
compares a base-kit god whose aspect is common against its no-aspect players
in their main role, not against SmiteBrain's pooled record. Four of the ten
now read that record (Hachiman, Ne Zha, Nox, Athena); Nox and Athena change
verdict. **Updated the same day for #214** (eight passive rules re-read and
every passive value re-measured): Hachiman's and Ullr's Ichor builds change
(The Reaper for Lernaean Bow; Riptalon for Dominance), no verdict among the ten
changes, and the other eight keep their builds. The ten are kept as drawn on 2026-12-23 because a reviewer has already
answered on five of them (below); the rule's own draw today is stated under
the selection rule.

On 2026-12-23: The 2026-12-21 one was built on OB50's first refresh, when
the community window held 5,565 matches; it now holds 15,515. Ichor's own six
did not change for any god in that packet, but the community builds did, and
four of the ten no longer fit the selection rule, so the rule was re-run
unchanged on the new data.

This is a dated, point-in-time file. It goes stale on the next
`chore(data): daily community refresh`; the live verdicts are on each god's page.

## Inputs and the commands every number came from

Run from `pipeline/` on `75cbabe1` (this branch with main `adcb6716` merged in: the 2026-12-24 refresh, #213 and #214), Linux:

| Command | What it gave |
|---|---|
| `python -m smite.calibrate --control` | input fingerprint **`ef62a91c1083`**, random-core baseline 6.0%, eff 0.70 : fit 0.30 gives 38.4% (6.4x chance), eff 0.45 : fit 0.55 gives 37.9% (6.3x). (`_calibration.md` is stamped `047109f54fd7`, a different dataset, not used.) |
| `python -m smite.side_by_side --out <scratch>/sbs.md --json <scratch>/sbs` | every verdict, damage/EHP figure, breakpoint, coverage share, stated zero, diff, model reason and best swap below, and the role counts. Written to scratch, not to `viewer/public/`. |
| `FIXED="Hachiman,Ullr,Ne Zha,Mercury,Nox,Merlin,Sun Wukong,Cu Chulainn,Athena,Ymir" PYTHONPATH=. PYTHONIOENCODING=utf-8 python ../docs/audits/2026-12-spot-check_extract.py <scratch>/sbs` | the selection (rule below) and the per-god sections in this file. It adds the god's own record from `data/builds/<God>-Conquest.md` (`god_matches_played`, `god_matches_won`, `god_win_rate`) and `tierlist.wilson_lower_bound` (z 1.96, `MIN_MATCHES` 30). |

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
  Where a god's section says "Community record: no-aspect ... games", the
  pick and win rates, the estimate and the god's own win rate are all over
  those stored games (#213), not over the pooled record.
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

**Readable counts this run: 82 of 98**, Carry 20, Jungle 18, Mid 19, Solo 17,
Support 8. Every role has at least two.

**Kept, not redrawn.** Run unchanged on today's data, the rule would draw
Loki for Mercury (Loki now reads community better and is more played), Ra for
Nox (Nox now reads trade-off), Nu Wa for Merlin (Nu Wa reads community better
since #214 and is more played) and Kumbhakarna for Athena (Athena now reads
trade-off). The packet keeps the 2026-12-23 ten so the reviewer's answers stay
beside the gods he looked at; the per-god sections say "kept from the
2026-12-23 draw" where the rule now draws someone else.

**Quotas on the kept ten: met.** Community better 3 (Ullr, Mercury, Merlin).
Damage-only 6 (Hachiman, Ullr, Mercury, Nox, Athena, Ymir).

**Rule hits worth stating up front (2026-12-23 draw):**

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
| Carry | Hachiman | A | 831 no-aspect | Ichor better | yes (Tekko-Kagi) | 1.070 / 0.983 | 0.996 / 1.002 |
| Carry | Ullr | B | 1,232 | community better | yes (Tekko-Kagi) | 0.924 / 1.000 | 0.758 / 1.000 |
| Jungle | Ne Zha | A | 516 no-aspect | Ichor better | no | 1.126 / 0.999 | 1.221 / 1.000 |
| Jungle | Mercury | B (kept) | 1,425 | community better | yes (Musashi's Dual Swords) | 0.859 / 1.000 | 0.750 / 1.000 |
| Mid | Nox | A (kept) | 287 no-aspect | trade-off | yes (Helm of Darkness) | 0.704 / 1.900 | 0.688 / 2.156 |
| Mid | Merlin | B (kept) | 1,465 | community better | no | 0.998 / 0.900 | 0.984 / 1.000 |
| Solo | Sun Wukong | A | 1,633 | Ichor better | no | 1.476 / 1.011 | 1.561 / 1.107 |
| Solo | Cu Chulainn | B (fallback) | 1,484 | trade-off | no | 1.210 / 0.876 | 1.383 / 0.870 |
| Support | Athena | A (kept) | 592 no-aspect | trade-off | yes (Erosion, Stampede) | 1.369 / 0.843 | 1.245 / 0.831 |
| Support | Ymir | B (fallback) | 1,572 | trade-off | yes (Erosion, Hussar's Wings) | 0.816 / 1.155 | 0.753 / 1.040 |

"No-aspect" matches are the stored OB50 no-aspect games in the god's main role
(#213); the others are the god's pooled community matches.

Tally: Ichor better 3, community better 3, trade-off 4 (on 2-23: Ichor better 5,
community better 3, trade-off 2). The pages are linked
from the pull request.

### What stands out across the ten (for the sitting, not a finding)

- **Four of the ten now compare against no-aspect players** (#213): Hachiman,
  Ne Zha, Nox and Athena. Nox and Athena change verdict; Hachiman and Ne Zha
  do not.
- **Pairs share a six.** Sun Wukong and Cu Chulainn still get the identical six
  and read differently, so that verdict comes from the kit, not the items. Ne
  Zha and Mercury share five, and read opposite ways.
- **Nox now reads trade-off**: against her no-aspect Mid players' mage six,
  Ichor's six (Kinetic Cuirass and Freya's Tears beside Spear of Desolation,
  Rod of Tahuti and Gluttonous Grimoire) has 30% less damage and 90% more
  survival. Ichor's own six is unchanged; that half of the defect is v2.
- **Mercury is community better on six items alone too** (0.750 damage).
- **Close calls:** Merlin reads level on six items alone; Ymir reads community
  better on six items alone and trade-off weighted.
- **Erosion is still counted as zero** on both Support gods.

## A reviewer's answers (2026-12-24)

A friend of Jacob's who plays the game read five of the ten god pages on
production and answered in his own words. **This is his opinion, recorded as
given.** He says it rests on what other people build. The finding beside each
answer is from the files above and the per-match store
(`data/Analysis/aspect_matches/`), read on main `58d85879` (2026-12-24, before #213). Nothing in the model was
changed. Since #213, two of the five read a different community six: Nox (a
change of verdict, noted in its row) and Hachiman (same verdict; figures in
its row updated). Since #214, Hachiman's and Ullr's own builds changed too;
their rows say so.

| God | His answer (quoted) | Which build it fits | Finding |
|---|---|---|---|
| Mercury | "might be a little less than okay since i believe he really relies on crit in his build for damage" | Ichor's | **Supported.** Ichor's six has no crit (crit EV 1.00); the community's is 100% crit at 1.85x and does 46% more 10s sustained damage. Already stated in the community-better reasons (damage style; Pendulum Blade). The ranking puts the crit items 20th to 34th. Repeats the community record; the duel agrees with it independently. |
| Nox | "confusing her aspect v non aspect in the builds. it brings in both of those worlds when it should be one or the other" | Both | **Supported, and a defect.** In the per-match store, Nox players without her aspect play Mid (90%) and build full Intelligence; Aspect of Silent Night players play Support (99%) and build protection (Freya's Tears 72%). Ichor's six mixes the two: no Nox player in either group buys Kinetic Cuirass, Gluttonous Grimoire or Helm of Darkness. Cause on Ichor's side: her role is "Mid Support", and `scoring._role_stat_map` (which `fit_map` reads) takes the larger of the Mid and Support stat weights for every stat, so protections are weighted like a Support's beside a Mid's Intelligence. All five "Mid Support" gods (Nox, Ix Chel, Hel, Aphrodite, Baron Samedi) get this same half-protection six. The community six is also pooled across both groups (Gauntlet of Thebes and Freya's Tears come from aspect players). New: the record shows it only if split by aspect. **Since #213 (2026-12-25)** the community side is fixed: Nox is compared against her no-aspect Mid players (287 OB50 games: Spear of Desolation, Rod of Tahuti, Obsidian Shard, Chronos' Pendant, Spear of the Magus, Book of Thoth) and reads trade-off, 27% less damage for 90% more survival. Ichor's half-protection six is unchanged and is v2. |
| Ullr | "decent but i think it gets a little too tapped into attack damage/speed. his power is ability based" | Ichor's | **Supported.** Since #214 Ichor's six is Lernaean Bow, Jotunn's Revenge, Tyrfing, Dominance, Tekko-Kagi, Demon Blade (Riptalon out, Dominance in): still a basic-attack build where the community builds abilities (Transcendence, Hydra's Lament, The Crusher), 24% less damage at six. Already stated in the community-better reasons (damage style). Repeats the community record. |
| Hachiman | "taps too much into power rather than attack dmg/speed. but this one is actually not bad, would really benefit from devs gauntlet in current meta" | Ichor's | **Partly, and changed by #214.** Ichor's six is now Lernaean Bow, Tyrfing, Tekko-Kagi, Riptalon, Silverbranch Bow, Demon Blade: The Reaper is gone, so it no longer leans on survival. It reads Ichor better on damage (7% more weighted, level on survival) with less crit than the community's. Devourer's Gauntlet is still the no-aspect Carry players' first item at 88%, and Ichor's six still has none. |
| Merlin | "solid but incorporates pen too late into the build imo" | Ichor's | **Partly.** Ichor buys Obsidian Shard sixth where the community buys it fourth, and is 13% behind on burst against the tank at six. But Ichor carries more penetration overall (Spear of the Magus third), and Merlin's verdict comes from survival at 2 and 4 items (Soul Gem second in the community build), not from penetration. A build-order point the community-better reasons do not make. New in that it is about order. |

**Five not yet judged:** Ne Zha, Sun Wukong, Cu Chulainn, Athena, Ymir.

# Per god

## Hachiman (Carry)

Picked by: most-played 'Ichor better'. Community record: no-aspect Carry games in OB50, 435/831 won (52.3%). Kit: base.

**Verdict: Ichor better.** Damage axis 0.996, survival axis 1.002 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.070 / 0.983). Without the coverage rule: Ichor better; six items only: level. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Tekko-Kagi (movement).

- Ichor: Lernaean Bow, Tyrfing, Tekko-Kagi, Riptalon, Silverbranch Bow, Demon Blade (15,700 g)
- Community: Devourer's Gauntlet, Dagger of Frenzy, Dominance, Deathbringer, Demon Blade, Silverbranch Bow (15,950 g)
- Shared: Silverbranch Bow, Demon Blade
- Community slot 5: Deathbringer (duplicate) → Demon Blade
- Community slot 6: Manchu Bow (unfinished) → Silverbranch Bow

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,334 | 1,276 | 1.045 |
| Burst vs tank | 826 | 792 | 1.043 |
| 10s sustained vs squishy | 11,102 | 11,180 | 0.993 |
| 10s sustained vs tank | 6,920 | 7,615 | 0.909 |
| Effective health vs physical | 4,196 | 4,202 | 0.998 |
| Effective health vs magical | 3,681 | 3,661 | 1.005 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.202 | 0.946 | 3,335 | 2,560 |
| 4 items | 1.022 | 1.002 | 5,529 | 5,583 |
| 6 items | 0.996 | 1.002 | 11,102 | 11,180 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 88% | 730 | 53% vs 52% (+0.3 pt) | 0.490 | model rank #31, quality 0.357 (efficiency 0.40, fit 0.31); the weakest item Ichor kept scores 0.522, 0.166 short | for Riptalon: 1.050 / 0.998 |
| Dagger of Frenzy | community | 77% | 637 | 52% vs 52% (-0.3 pt) | 0.481 | model rank #23, quality 0.407 (efficiency 0.43, fit 0.38); the weakest item Ichor kept scores 0.522, 0.115 short | for Riptalon: 1.067 / 0.907 |
| Dominance | community | 51% | 424 | 50% vs 52% (-2.3 pt) | 0.453 | model rank #9, quality 0.514 (efficiency 0.47, fit 0.56); the weakest item Ichor kept scores 0.522, 0.008 short | for Riptalon: 1.059 / 0.907 |
| Deathbringer | community | 26% | 212 | 47% vs 52% (-5.6 pt) | 0.401 | model rank #17, quality 0.453 (efficiency 0.45, fit 0.45); the weakest item Ichor kept scores 0.522, 0.069 short | for Riptalon: 1.106 / 0.907 |
| Lernaean Bow | ichor | — | — | not in community record | — | model rank #6, quality 0.522 (efficiency 0.48, fit 0.56); the weakest item Ichor kept scores 0.522 | — |
| Tyrfing | ichor | 6% | 54 | 52% vs 52% (-0.4 pt) | 0.389 | model rank #1, quality 0.614 (efficiency 0.54, fit 0.69); the weakest item Ichor kept scores 0.522 | — |
| Tekko-Kagi | ichor | — | — | not in community record | — | model rank #2, quality 0.558 (efficiency 0.48, fit 0.64); the weakest item Ichor kept scores 0.522 | — |
| Riptalon | ichor | — | — | not in community record | — | model rank #4, quality 0.550 (efficiency 0.43, fit 0.67); the weakest item Ichor kept scores 0.522 | — |


## Ullr (Carry)

Picked by: most-played 'community better'. God record: 631/1232 won (51.2%). Kit: base.

**Verdict: community better.** Damage axis 0.758, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.924 / 1.000). Without the coverage rule: community better; six items only: community better. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Tekko-Kagi (movement).

- Ichor: Lernaean Bow, Jotunn's Revenge, Tyrfing, Dominance, Tekko-Kagi, Demon Blade (15,300 g)
- Community: Transcendence, Hydra's Lament, Jotunn's Revenge, Heartseeker, Titan's Bane, The Crusher (15,850 g)
- Shared: Jotunn's Revenge
- Community slot 6: Blinking Abyss (unscoreable) → The Crusher

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,488 | 2,693 | 0.552 |
| Burst vs tank | 871 | 1,811 | 0.481 |
| 10s sustained vs squishy | 10,071 | 8,693 | 1.158 |
| 10s sustained vs tank | 6,091 | 5,673 | 1.074 |
| Effective health vs physical | 4,148 | 4,148 | 1.000 |
| Effective health vs magical | 3,644 | 3,644 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.148 | 1.000 | 2,745 | 1,994 |
| 4 items | 0.907 | 1.000 | 5,749 | 5,027 |
| 6 items | 0.758 | 1.000 | 10,071 | 8,693 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Transcendence | community | 90% | 1109 | 51% vs 51% (-0.2 pt) | 0.481 | model rank #34, quality 0.330 (efficiency 0.49, fit 0.17); the weakest item Ichor kept scores 0.491, 0.161 short | for Dominance: 1.038 / 1.000 |
| Hydra's Lament | community | 66% | 813 | 52% vs 51% (+0.8 pt) | 0.486 | model rank #13, quality 0.457 (efficiency 0.54, fit 0.37); the weakest item Ichor kept scores 0.491, 0.034 short | for Dominance: 0.969 / 1.000 |
| Heartseeker | community | 58% | 715 | 54% vs 51% (+2.8 pt) | 0.503 | model rank #9, quality 0.477 (efficiency 0.43, fit 0.52); the weakest item Ichor kept scores 0.491, 0.014 short | for Dominance: 1.124 / 1.000 |
| Titan's Bane | community | 26% | 320 | 53% vs 51% (+1.8 pt) | 0.477 | model rank #15, quality 0.453 (efficiency 0.49, fit 0.42); the weakest item Ichor kept scores 0.491, 0.038 short | for Dominance: 1.059 / 1.000 |
| The Crusher | community | 11% | 136 | 44% vs 51% (-7.2 pt) | 0.360 | model rank #14, quality 0.455 (efficiency 0.49, fit 0.42); the weakest item Ichor kept scores 0.491, 0.036 short | for Dominance: 1.116 / 1.000 |
| Lernaean Bow | ichor | — | — | not in community record | — | model rank #5, quality 0.499 (efficiency 0.48, fit 0.51); the weakest item Ichor kept scores 0.491 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #1, quality 0.558 (efficiency 0.54, fit 0.58); the weakest item Ichor kept scores 0.491 | — |
| Dominance | ichor | — | — | not in community record | — | model rank #6, quality 0.491 (efficiency 0.47, fit 0.51); the weakest item Ichor kept scores 0.491 | — |
| Tekko-Kagi | ichor | — | — | not in community record | — | model rank #4, quality 0.521 (efficiency 0.48, fit 0.56); the weakest item Ichor kept scores 0.491 | — |
| Demon Blade | ichor | — | — | not in community record | — | model rank #3, quality 0.525 (efficiency 0.39, fit 0.66); the weakest item Ichor kept scores 0.491 | — |


## Ne Zha (Jungle)

Picked by: most-played 'Ichor better'. Community record: no-aspect Jungle games in OB50, 269/516 won (52.1%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.221, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.126 / 0.999). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Jotunn's Revenge, Eye of the Storm, Pendulum Blade, The Crusher, Titan's Bane, Heartseeker (16,350 g)
- Community: Jotunn's Revenge, Hydra's Lament, Deathbringer, Titan's Bane, Heartseeker, Rage (15,950 g)
- Shared: Jotunn's Revenge, Titan's Bane, Heartseeker
- Community slot 4: Deathbringer (duplicate) → Heartseeker
- Community slot 6: Blinking Abyss (unscoreable) → Rage

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 2,217 | 1,660 | 1.336 |
| Burst vs tank | 1,531 | 1,166 | 1.313 |
| 10s sustained vs squishy | 8,687 | 7,763 | 1.119 |
| 10s sustained vs tank | 5,771 | 5,091 | 1.134 |
| Effective health vs physical | 4,268 | 4,268 | 1.000 |
| Effective health vs magical | 3,768 | 3,768 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.068 | 0.998 | 2,880 | 2,675 |
| 4 items | 1.094 | 1.000 | 5,243 | 4,772 |
| 6 items | 1.221 | 1.000 | 8,687 | 7,763 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Hydra's Lament | community | 25% | 131 | 54% vs 52% (+2.1 pt) | 0.457 | model rank #7, quality 0.654 (efficiency 0.54, fit 0.77); the weakest item Ichor kept scores 0.660, 0.006 short | for Pendulum Blade: 0.960 / 1.000 |
| Deathbringer | community | 42% | 214 | 58% vs 52% (+5.8 pt) | 0.512 | model rank #29, quality 0.398 (efficiency 0.35, fit 0.44); the weakest item Ichor kept scores 0.660, 0.262 short | for Pendulum Blade: 0.982 / 0.998 |
| Rage | community | 33% | 170 | 52% vs 52% (-0.3 pt) | 0.443 | model rank #23, quality 0.438 (efficiency 0.43, fit 0.44); the weakest item Ichor kept scores 0.660, 0.222 short | for Pendulum Blade: 0.984 / 0.998 |
| Eye of the Storm | ichor | — | — | not in community record | — | model rank #6, quality 0.660 (efficiency 0.54, fit 0.78); the weakest item Ichor kept scores 0.660 | — |
| Pendulum Blade | ichor | — | — | not in community record | — | model rank #2, quality 0.723 (efficiency 0.45, fit 1.00); the weakest item Ichor kept scores 0.660 | — |
| The Crusher | ichor | — | — | not in community record | — | model rank #4, quality 0.683 (efficiency 0.49, fit 0.88); the weakest item Ichor kept scores 0.660 | — |


## Mercury (Jungle)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. God record: 821/1425 won (57.6%). Kit: base.

**Verdict: community better.** Damage axis 0.750, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.859 / 1.000). Without the coverage rule: community better; six items only: community better. Simulated share Ichor 100%, community 85%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Musashi's Dual Swords (movement).

- Ichor: Jotunn's Revenge, Tyrfing, Pendulum Blade, The Crusher, Titan's Bane, Heartseeker (16,150 g)
- Community: Rage, Dagger of Frenzy, Deathbringer, Musashi's Dual Swords, Titan's Bane, Avatar's Parashu (16,900 g)
- Shared: Titan's Bane
- Community slot 6: Skeggox (unfinished) → Avatar's Parashu

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,252 | 1,245 | 1.006 |
| Burst vs tank | 880 | 819 | 1.074 |
| 10s sustained vs squishy | 6,180 | 11,411 | 0.542 |
| 10s sustained vs tank | 4,181 | 7,748 | 0.540 |
| Effective health vs physical | 4,117 | 4,117 | 1.000 |
| Effective health vs magical | 3,752 | 3,752 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.003 | 1.000 | 2,603 | 2,529 |
| 4 items | 0.842 | 1.000 | 4,062 | 6,187 |
| 6 items | 0.750 | 1.000 | 6,180 | 11,411 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Rage | community | 70% | 997 | 57% vs 58% (-0.6 pt) | 0.539 | model rank #18, quality 0.471 (efficiency 0.49, fit 0.45); the weakest item Ichor kept scores 0.623, 0.152 short | for Jotunn's Revenge: 1.072 / 1.000 |
| Dagger of Frenzy | community | 60% | 855 | 58% vs 58% (+0.4 pt) | 0.547 | model rank #34, quality 0.343 (efficiency 0.43, fit 0.26); the weakest item Ichor kept scores 0.623, 0.280 short | for Jotunn's Revenge: 1.120 / 1.000 |
| Deathbringer | community | 59% | 841 | 60% vs 58% (+2.4 pt) | 0.567 | model rank #22, quality 0.452 (efficiency 0.45, fit 0.45); the weakest item Ichor kept scores 0.623, 0.172 short | for Jotunn's Revenge: 1.065 / 1.000 |
| Musashi's Dual Swords | community | 15% | 214 | 59% vs 58% (+1.4 pt) | 0.522 | model rank #29, quality 0.409 (efficiency 0.37, fit 0.45); the weakest item Ichor kept scores 0.623, 0.214 short | for Jotunn's Revenge: 1.030 / 1.000 |
| Avatar's Parashu | community | 7% | 100 | 66% vs 58% (+8.4 pt) | 0.563 | model rank #11, quality 0.574 (efficiency 0.49, fit 0.66); the weakest item Ichor kept scores 0.623, 0.049 short | for Pendulum Blade: 1.287 / 1.000 |
| Jotunn's Revenge | ichor | — | — | not in community record | — | model rank #1, quality 0.751 (efficiency 0.66, fit 0.84); the weakest item Ichor kept scores 0.623 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #4, quality 0.637 (efficiency 0.54, fit 0.73); the weakest item Ichor kept scores 0.623 | — |
| Pendulum Blade | ichor | — | — | not in community record | — | model rank #3, quality 0.643 (efficiency 0.45, fit 0.84); the weakest item Ichor kept scores 0.623 | — |
| The Crusher | ichor | — | — | not in community record | — | model rank #5, quality 0.625 (efficiency 0.49, fit 0.76); the weakest item Ichor kept scores 0.623 | — |
| Heartseeker | ichor | — | — | not in community record | — | model rank #2, quality 0.647 (efficiency 0.43, fit 0.86); the weakest item Ichor kept scores 0.623 | — |


## Nox (Mid)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. Community record: no-aspect Mid games in OB50, 142/287 won (49.5%). Kit: base.

**Verdict: trade-off.** Damage axis 0.688, survival axis 2.156 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.704 / 1.900). Without the coverage rule: trade-off; six items only: trade-off. Simulated share Ichor 83%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Helm of Darkness (movement).

- Ichor: Kinetic Cuirass, Freya's Tears, Gluttonous Grimoire, Spear of Desolation, Rod of Tahuti, Helm of Darkness (15,950 g)
- Community: Spear of Desolation, Rod of Tahuti, Obsidian Shard, Chronos' Pendant, Spear of the Magus, Book of Thoth (15,950 g)
- Shared: Spear of Desolation, Rod of Tahuti
- Community slot 2: Spear of Desolation (duplicate) → Chronos' Pendant
- Community slot 4: Rod of Tahuti (duplicate) → Spear of the Magus
- Community slot 6: Evil Eye (unfinished) → Book of Thoth

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,549 | 2,194 | 0.706 |
| Burst vs tank | 898 | 1,396 | 0.644 |
| 10s sustained vs squishy | 4,217 | 5,565 | 0.758 |
| 10s sustained vs tank | 2,318 | 3,572 | 0.649 |
| Effective health vs physical | 7,988 | 3,789 | 2.108 |
| Effective health vs magical | 7,494 | 3,399 | 2.205 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.723 | 1.653 | 1,763 | 2,187 |
| 4 items | 0.703 | 1.925 | 3,144 | 4,068 |
| 6 items | 0.688 | 2.156 | 4,217 | 5,565 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Obsidian Shard | community | 22% | 64 | 45% vs 50% (-4.2 pt) | 0.337 | model rank #13, quality 0.489 (efficiency 0.54, fit 0.44); the weakest item Ichor kept scores 0.513, 0.024 short | for Freya's Tears: 1.214 / 0.793 |
| Chronos' Pendant | community | 23% | 65 | 38% vs 50% (-11.0 pt) | 0.276 | model rank #41, quality 0.427 (efficiency 0.56, fit 0.29); the weakest item Ichor kept scores 0.513, 0.085 short | for Freya's Tears: 1.115 / 0.793 |
| Spear of the Magus | community | 8% | 23 | 35% vs 50% (-14.7 pt) | — (n<30) | model rank #21, quality 0.450 (efficiency 0.56, fit 0.34); the weakest item Ichor kept scores 0.513, 0.063 short | for Freya's Tears: 1.220 / 0.793 |
| Book of Thoth | community | 26% | 74 | 43% vs 50% (-6.3 pt) | 0.326 | model rank #72, quality 0.343 (efficiency 0.49, fit 0.19); the weakest item Ichor kept scores 0.513, 0.170 short | for Freya's Tears: 1.174 / 0.793 |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #3, quality 0.591 (efficiency 0.61, fit 0.58); the weakest item Ichor kept scores 0.513 | — |
| Freya's Tears | ichor | — | — | not in community record | — | model rank #6, quality 0.517 (efficiency 0.61, fit 0.43); the weakest item Ichor kept scores 0.513 | — |
| Gluttonous Grimoire | ichor | — | — | not in community record | — | model rank #1, quality 0.633 (efficiency 0.59, fit 0.67); the weakest item Ichor kept scores 0.513 | — |
| Helm of Darkness | ichor | — | — | not in community record | — | model rank #8, quality 0.513 (efficiency 0.50, fit 0.52); the weakest item Ichor kept scores 0.513 | — |


## Merlin (Mid)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. God record: 715/1465 won (48.8%). Kit: base.

**Verdict: community better.** Damage axis 0.984, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.998 / 0.900). Without the coverage rule: community better; six items only: level. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Spear of Desolation, The Cosmic Horror, Spear of the Magus, Rod of Tahuti, Soul Gem, Obsidian Shard (16,400 g)
- Community: Spear of Desolation, Soul Gem, Rod of Tahuti, Obsidian Shard, Soul Reaver, Book of Thoth (16,300 g)
- Shared: Spear of Desolation, Rod of Tahuti, Soul Gem, Obsidian Shard
- Community slot 6: Evil Eye (unfinished) → Book of Thoth

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 3,356 | 3,280 | 1.023 |
| Burst vs tank | 2,051 | 2,627 | 0.781 |
| 10s sustained vs squishy | 8,836 | 7,702 | 1.147 |
| 10s sustained vs tank | 5,612 | 5,493 | 1.022 |
| Effective health vs physical | 4,688 | 4,688 | 1.000 |
| Effective health vs magical | 3,809 | 3,809 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.020 | 0.853 | 3,539 | 3,426 |
| 4 items | 0.991 | 0.853 | 5,972 | 5,756 |
| 6 items | 0.984 | 1.000 | 8,836 | 7,702 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Soul Reaver | community | 10% | 146 | 55% vs 49% (+6.2 pt) | 0.467 | model rank #14, quality 0.540 (efficiency 0.46, fit 0.62); the weakest item Ichor kept scores 0.675, 0.134 short | for The Cosmic Horror: 1.165 / 1.000 |
| Book of Thoth | community | 18% | 264 | 48% vs 49% (-0.8 pt) | 0.421 | model rank #21, quality 0.455 (efficiency 0.49, fit 0.42); the weakest item Ichor kept scores 0.675, 0.219 short | for The Cosmic Horror: 0.997 / 1.000 |
| The Cosmic Horror | ichor | — | — | not in community record | — | model rank #4, quality 0.762 (efficiency 0.52, fit 1.00); the weakest item Ichor kept scores 0.675 | — |
| Spear of the Magus | ichor | — | — | not in community record | — | model rank #7, quality 0.675 (efficiency 0.56, fit 0.79); the weakest item Ichor kept scores 0.675 | — |


## Sun Wukong (Solo)

Picked by: most-played 'Ichor better'. God record: 843/1633 won (51.6%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.561, survival axis 1.107 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.476 / 1.011). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Golden Blade, Berserker's Shield, Kinetic Cuirass, Shield Splitter, Tyrfing, Amanita Charm (14,400 g)
- Community: Shifter's Shield, Brawler’s Beat Stick, Freya's Tears, Rod of Tahuti, Eye of Erebus, Devourer's Gauntlet (15,950 g)
- Community slot 4: Sundering Echo (unscoreable) → Eye of Erebus
- Community slot 6: Medal of Defense (unfinished) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 799 | 784 | 1.020 |
| Burst vs tank | 537 | 541 | 0.992 |
| 10s sustained vs squishy | 4,760 | 1,916 | 2.484 |
| 10s sustained vs tank | 2,953 | 1,250 | 2.362 |
| Effective health vs physical | 11,209 | 9,365 | 1.197 |
| Effective health vs magical | 8,726 | 8,516 | 1.025 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.069 | 0.918 | 1,862 | 1,487 |
| 4 items | 1.929 | 1.016 | 3,131 | 1,303 |
| 6 items | 1.561 | 1.107 | 4,760 | 1,916 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Shifter's Shield | community | 24% | 392 | 58% vs 52% (+6.4 pt) | 0.530 | model rank #19, quality 0.463 (efficiency 0.51, fit 0.42); the weakest item Ichor kept scores 0.550, 0.088 short | for Amanita Charm: 1.085 / 0.935 |
| Brawler’s Beat Stick | community | 14% | 229 | 55% vs 52% (+3.4 pt) | 0.485 | model rank #68, quality 0.342 (efficiency 0.45, fit 0.23); the weakest item Ichor kept scores 0.550, 0.209 short | for Amanita Charm: 1.097 / 0.836 |
| Freya's Tears | community | 19% | 310 | 54% vs 52% (+2.4 pt) | 0.483 | model rank #32, quality 0.440 (efficiency 0.61, fit 0.27); the weakest item Ichor kept scores 0.550, 0.110 short | for Amanita Charm: 1.022 / 0.906 |
| Rod of Tahuti | community | 3% | 49 | 53% vs 52% (+1.4 pt) | 0.394 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Amanita Charm: 1.059 / 0.754 |
| Eye of Erebus | community | 23% | 376 | 54% vs 52% (+2.4 pt) | 0.489 | model rank #77, quality 0.312 (efficiency 0.55, fit 0.08); the weakest item Ichor kept scores 0.550, 0.238 short | for Amanita Charm: 1.263 / 0.838 |
| Devourer's Gauntlet | community | 16% | 261 | 56% vs 52% (+4.4 pt) | 0.499 | model rank #56, quality 0.385 (efficiency 0.40, fit 0.37); the weakest item Ichor kept scores 0.550, 0.165 short | for Kinetic Cuirass: 1.126 / 0.965 |
| Golden Blade | ichor | — | — | not in community record | — | model rank #1, quality 0.575 (efficiency 0.51, fit 0.65); the weakest item Ichor kept scores 0.550 | — |
| Berserker's Shield | ichor | — | — | not in community record | — | model rank #2, quality 0.571 (efficiency 0.72, fit 0.42); the weakest item Ichor kept scores 0.550 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #4, quality 0.562 (efficiency 0.61, fit 0.52); the weakest item Ichor kept scores 0.550 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #3, quality 0.564 (efficiency 0.65, fit 0.48); the weakest item Ichor kept scores 0.550 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #6, quality 0.550 (efficiency 0.54, fit 0.56); the weakest item Ichor kept scores 0.550 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #5, quality 0.555 (efficiency 0.69, fit 0.42); the weakest item Ichor kept scores 0.550 | — |


## Cu Chulainn (Solo)

Picked by: no 'community better' god; most-played 'trade-off'. God record: 698/1484 won (47.0%). Kit: base.

**Verdict: trade-off.** Damage axis 1.383, survival axis 0.870 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.210 / 0.876). Without the coverage rule: trade-off; six items only: trade-off. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Golden Blade, Berserker's Shield, Kinetic Cuirass, Shield Splitter, Tyrfing, Amanita Charm (14,400 g)
- Community: Shifter's Shield, Brawler’s Beat Stick, Freya's Tears, Hide of the Nemean Lion, Mystical Mail, Devourer's Gauntlet (15,450 g)
- Community slot 4: Sundering Echo (unscoreable) → Mystical Mail
- Community slot 6: Medal of Defense (unfinished) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,791 | 1,635 | 1.096 |
| Burst vs tank | 1,135 | 985 | 1.152 |
| 10s sustained vs squishy | 4,979 | 2,959 | 1.683 |
| 10s sustained vs tank | 3,085 | 1,793 | 1.720 |
| Effective health vs physical | 11,346 | 13,774 | 0.824 |
| Effective health vs magical | 8,904 | 9,681 | 0.920 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.005 | 0.917 | 2,345 | 2,159 |
| 4 items | 1.277 | 0.842 | 3,507 | 2,474 |
| 6 items | 1.383 | 0.870 | 4,979 | 2,959 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Shifter's Shield | community | 57% | 846 | 48% vs 47% (+1.0 pt) | 0.446 | model rank #33, quality 0.406 (efficiency 0.51, fit 0.31); the weakest item Ichor kept scores 0.499, 0.093 short | for Amanita Charm: 1.051 / 0.935 |
| Brawler’s Beat Stick | community | 24% | 356 | 52% vs 47% (+5.0 pt) | 0.468 | model rank #74, quality 0.316 (efficiency 0.45, fit 0.18); the weakest item Ichor kept scores 0.499, 0.184 short | for Amanita Charm: 1.059 / 0.838 |
| Freya's Tears | community | 29% | 430 | 50% vs 47% (+3.0 pt) | 0.453 | model rank #31, quality 0.409 (efficiency 0.61, fit 0.21); the weakest item Ichor kept scores 0.499, 0.090 short | for Amanita Charm: 0.999 / 0.907 |
| Hide of the Nemean Lion | community | 9% | 134 | 52% vs 47% (+5.0 pt) | 0.438 | model rank #47, quality 0.381 (efficiency 0.55, fit 0.22); the weakest item Ichor kept scores 0.499, 0.118 short | for Amanita Charm: 1.027 / 0.888 |
| Mystical Mail | community | 8% | 119 | 52% vs 47% (+5.0 pt) | 0.432 | model rank #70, quality 0.322 (efficiency 0.43, fit 0.22); the weakest item Ichor kept scores 0.499, 0.177 short | for Amanita Charm: 1.019 / 0.883 |
| Devourer's Gauntlet | community | 8% | 119 | 44% vs 47% (-3.0 pt) | 0.351 | model rank #63, quality 0.349 (efficiency 0.40, fit 0.30); the weakest item Ichor kept scores 0.499, 0.151 short | for Kinetic Cuirass: 1.090 / 0.966 |
| Golden Blade | ichor | — | — | not in community record | — | model rank #3, quality 0.524 (efficiency 0.51, fit 0.54); the weakest item Ichor kept scores 0.499 | — |
| Berserker's Shield | ichor | — | — | not in community record | — | model rank #1, quality 0.560 (efficiency 0.72, fit 0.39); the weakest item Ichor kept scores 0.499 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #5, quality 0.506 (efficiency 0.61, fit 0.41); the weakest item Ichor kept scores 0.499 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #4, quality 0.515 (efficiency 0.65, fit 0.38); the weakest item Ichor kept scores 0.499 | — |
| Tyrfing | ichor | — | — | not in community record | — | model rank #2, quality 0.529 (efficiency 0.54, fit 0.52); the weakest item Ichor kept scores 0.499 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #6, quality 0.499 (efficiency 0.69, fit 0.31); the weakest item Ichor kept scores 0.499 | — |


## Athena (Support)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. Community record: no-aspect Support games in OB50, 323/592 won (54.6%). Kit: base.

**Verdict: trade-off.** Damage axis 1.245, survival axis 0.831 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.369 / 0.843). Without the coverage rule: trade-off; six items only: trade-off. Simulated share Ichor 84%, community 84%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Erosion (enemy shields); Stampede (movement).

- Ichor: Kinetic Cuirass, Shield Splitter, Freya's Tears, Draconic Scale, Amanita Charm, Erosion (14,850 g)
- Community: Gauntlet of Thebes, Stampede, Freya's Tears, Shell of Rebuke, Hide of the Nemean Lion, Genji's Guard (14,600 g)
- Shared: Freya's Tears
- Community slot 4: Freya's Tears (duplicate) → Shell of Rebuke
- Community slot 5: Freya's Tears (duplicate) → Hide of the Nemean Lion
- Community slot 6: Medal of Defense (unfinished) → Genji's Guard

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,103 | 907 | 1.215 |
| Burst vs tank | 697 | 525 | 1.327 |
| 10s sustained vs squishy | 2,969 | 2,477 | 1.199 |
| 10s sustained vs tank | 1,812 | 1,459 | 1.242 |
| Effective health vs physical | 15,790 | 18,648 | 0.847 |
| Effective health vs magical | 13,536 | 16,604 | 0.815 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.463 | 1.013 | 2,840 | 1,703 |
| 4 items | 1.408 | 0.711 | 2,896 | 1,888 |
| 6 items | 1.245 | 0.831 | 2,969 | 2,477 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Gauntlet of Thebes | community | 40% | 236 | 54% vs 55% (-0.8 pt) | 0.474 | model rank #127, quality 0.243 (efficiency 0.31, fit 0.17); the weakest item Ichor kept scores 0.564, 0.321 short | for Draconic Scale: 1.011 / 1.054 |
| Stampede | community | 20% | 121 | 54% vs 55% (-0.9 pt) | 0.449 | model rank #35, quality 0.454 (efficiency 0.52, fit 0.39); the weakest item Ichor kept scores 0.564, 0.110 short | for Erosion: 1.000 / 0.970 |
| Shell of Rebuke | community | 12% | 69 | 62% vs 55% (+7.7 pt) | 0.505 | model rank #46, quality 0.425 (efficiency 0.41, fit 0.44); the weakest item Ichor kept scores 0.564, 0.139 short | for Erosion: 1.029 / 1.253 |
| Hide of the Nemean Lion | community | 5% | 32 | 62% vs 55% (+7.9 pt) | 0.453 | model rank #31, quality 0.470 (efficiency 0.55, fit 0.39); the weakest item Ichor kept scores 0.564, 0.094 short | for Erosion: 1.052 / 1.002 |
| Genji's Guard | community | 16% | 93 | 55% vs 55% (+0.2 pt) | 0.447 | model rank #12, quality 0.514 (efficiency 0.69, fit 0.33); the weakest item Ichor kept scores 0.564, 0.050 short | for Erosion: 1.064 / 0.943 |
| Kinetic Cuirass | ichor | — | — | not in community record | — | model rank #1, quality 0.659 (efficiency 0.61, fit 0.71); the weakest item Ichor kept scores 0.564 | — |
| Shield Splitter | ichor | — | — | not in community record | — | model rank #4, quality 0.570 (efficiency 0.65, fit 0.49); the weakest item Ichor kept scores 0.564 | — |
| Draconic Scale | ichor | 5% | 30 | 77% vs 55% (+22.1 pt) | 0.591 | model rank #5, quality 0.569 (efficiency 0.53, fit 0.61); the weakest item Ichor kept scores 0.564 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #2, quality 0.652 (efficiency 0.69, fit 0.61); the weakest item Ichor kept scores 0.564 | — |
| Erosion | ichor | — | — | not in community record | — | model rank #6, quality 0.564 (efficiency 0.52, fit 0.61); the weakest item Ichor kept scores 0.564 | — |


## Ymir (Support)

Picked by: no 'community better' god; most-played 'trade-off'. God record: 825/1572 won (52.5%). Kit: base.

**Verdict: trade-off.** Damage axis 0.753, survival axis 1.040 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.816 / 1.155). Without the coverage rule: trade-off; six items only: community better. Simulated share Ichor 84%, community 78%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Erosion (enemy shields); Hussar's Wings (movement).

- Ichor: Kinetic Cuirass, Draconic Scale, Freya's Tears, Shifter's Shield, Amanita Charm, Erosion (15,200 g)
- Community: Devourer's Gauntlet, Berserker's Shield, Shogun's Ofuda, Freya's Tears, Kinetic Cuirass, Hussar's Wings (15,900 g)
- Shared: Kinetic Cuirass, Freya's Tears
- Community slot 6: Medal of Defense (unfinished) → Hussar's Wings

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 432 | 491 | 0.881 |
| Burst vs tank | 250 | 280 | 0.893 |
| 10s sustained vs squishy | 2,105 | 3,327 | 0.633 |
| 10s sustained vs tank | 1,254 | 1,937 | 0.647 |
| Effective health vs physical | 17,835 | 16,846 | 1.059 |
| Effective health vs magical | 15,537 | 15,201 | 1.022 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.881 | 1.276 | 1,722 | 1,999 |
| 4 items | 0.820 | 1.161 | 2,033 | 2,717 |
| 6 items | 0.753 | 1.040 | 2,105 | 3,327 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 33% | 519 | 58% vs 52% (+5.5 pt) | 0.537 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Draconic Scale: 1.262 / 1.029 |
| Berserker's Shield | community | 32% | 503 | 58% vs 52% (+5.5 pt) | 0.537 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Erosion: 1.050 / 0.989 |
| Shogun's Ofuda | community | 20% | 314 | 57% vs 52% (+4.5 pt) | 0.515 | not in the model's pool for this god (fails the damage-type filter or cannot take a core slot) | for Erosion: 1.083 / 0.977 |
| Hussar's Wings | community | 4% | 63 | 51% vs 52% (-1.5 pt) | 0.388 | model rank #10, quality 0.522 (efficiency 0.40, fit 0.64); the weakest item Ichor kept scores 0.575, 0.052 short | for Erosion: 1.007 / 1.090 |
| Draconic Scale | ichor | — | — | not in community record | — | model rank #4, quality 0.584 (efficiency 0.53, fit 0.64); the weakest item Ichor kept scores 0.575 | — |
| Shifter's Shield | ichor | — | — | not in community record | — | model rank #6, quality 0.575 (efficiency 0.51, fit 0.64); the weakest item Ichor kept scores 0.575 | — |
| Amanita Charm | ichor | — | — | not in community record | — | model rank #2, quality 0.668 (efficiency 0.69, fit 0.64); the weakest item Ichor kept scores 0.575 | — |
| Erosion | ichor | — | — | not in community record | — | model rank #5, quality 0.579 (efficiency 0.52, fit 0.64); the weakest item Ichor kept scores 0.575 | — |


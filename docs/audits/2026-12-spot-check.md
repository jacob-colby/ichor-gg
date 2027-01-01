# Done criterion 3: the 10-god spot check (rebuilt 2026-12-30, OB50)

A packet for Jacob's sitting: ten Conquest gods, two per role, each with the
side-by-side verdict and the numbers behind it. **Diagnosis only.** Nothing here
changes a model, a weight, a verdict, `COVERAGE_MIN` or `COVERAGE_GAP`.

This replaces the 2026-11-14, 2026-12-14, 2026-12-21, 2026-12-23 and 2026-12-25
packets (all in this file's git history). **The 2026-12-30 rebuild** is for
#217, merged that day: every god page now leads with the blended `core` build,
the head-to-head judges that build (it judged `model` before), the lead build
reads a base-kit god's no-aspect players, and an item with no community record
loses to one with a record (`unknown_win_shrink` 1.0, STATE.md register
§4.36). It is also on three more days of OB50 data (Dec 27 to 29). All ten
Ichor sixes changed since 2026-12-25: each section below shows today's six, and
"A reviewer's answers" says what moved for the five he judged. **The
2026-12-25 rebuild** is for #213, which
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

Run from `pipeline/` on `e4a8f4a7` (this branch with main `16acbb6d` merged in: the Dec 29 refresh, #217 and #222), Linux:

| Command | What it gave |
|---|---|
| `python -m smite.calibrate --control` | input fingerprint **`50e9d3b323b5`**, random-core baseline 6.0%, eff 0.70 : fit 0.30 gives 39.3% (6.6x chance), eff 0.45 : fit 0.55 gives 38.0% (6.4x). (`_calibration.md` is stamped `047109f54fd7`, a different dataset, not used.) |
| `python -m smite.side_by_side --out <scratch>/sbs.md --json <scratch>/sbs` | every verdict, damage/EHP figure, breakpoint, coverage share, stated zero, diff, Ichor's reason and best swap below, and the role counts. Written to scratch, not to `viewer/public/`. |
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
- **Ichor's reason** is the lead (`core`) build's own score for that god
  (since #217): rank, and the blended score of efficiency (gold value of the
  stats), fit (role/kit weight), win and pick rate, with the score of the
  weakest item Ichor kept. Before #217 it was the `model` build's quality. **Best swap**: the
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

**Readable counts this run: 83 of 98**, Carry 20, Jungle 18, Mid 19, Solo 17,
Support 9. Every role has at least two.

**Kept, not redrawn.** Run unchanged on today's data, the rule would draw
Xbalanque, Apollo, Maman Brigitte, Nemesis, Morgan Le Fay, Nu Wa, Sun Wukong,
Nike, Ganesha and Ares: only Sun Wukong is in the kept ten. The packet keeps
the 2026-12-23 ten so the reviewer's answers stay beside the gods he looked at,
and the round-2 sheet for him asks about these ten; the per-god sections say
"kept from the 2026-12-23 draw" where the rule now draws someone else.

**Quotas on the kept ten: met.** Community better 3 (Ullr, Mercury, Merlin).
Damage-only 3 (Mercury, Athena, Ymir).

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
| Carry | Hachiman | A (kept) | 1,558 no-aspect | trade-off | no | 1.090 / 0.923 | 0.988 / 0.911 |
| Carry | Ullr | B (kept) | 1,814 | community better | no | 0.896 / 1.000 | 0.845 / 1.000 |
| Jungle | Ne Zha | A (kept) | 897 no-aspect | Ichor better | no | 1.168 / 0.999 | 1.209 / 1.000 |
| Jungle | Mercury | B (kept) | 2,094 | community better | yes (Musashi's Dual Swords) | 0.868 / 1.000 | 0.799 / 1.000 |
| Mid | Nox | A (kept) | 592 no-aspect | level | no | 1.040 / 1.020 | 1.093 / 1.061 |
| Mid | Merlin | B (kept) | 2,090 | community better | no | 0.969 / 0.902 | 0.948 / 1.000 |
| Solo | Sun Wukong | A | 2,350 | Ichor better | no | 1.194 / 1.227 | 1.083 / 1.460 |
| Solo | Cu Chulainn | B (kept) | 1,985 | Ichor better | no | 1.080 / 0.980 | 1.114 / 1.060 |
| Support | Athena | A (kept) | 1,033 no-aspect | trade-off | yes (Stampede) | 1.228 / 0.819 | 1.189 / 0.809 |
| Support | Ymir | B (kept) | 2,204 | trade-off | yes (Hussar's Wings) | 0.830 / 1.067 | 0.743 / 1.055 |

"No-aspect" matches are the stored OB50 no-aspect games in the god's main role
(#213); the others are the god's pooled community matches.

Tally: Ichor better 3, community better 3, trade-off 3, level 1 (on 12-25:
Ichor better 3, community better 3, trade-off 4; on 12-23: Ichor better 5,
community better 3, trade-off 2). The pages are linked
from the pull request.

### What stands out across the ten (for the sitting, not a finding)

- **The verdict now judges the six the page leads with** (#217). That build
  reads the community's win and pick rates, so a "level" against the
  community's six is partly built in.
- **Nox reads level**: her lead six is a full mage build (Book of Thoth,
  Ancient Signet, Spear of Desolation, Rod of Tahuti, Obsidian Shard, Soul
  Gem) against her no-aspect Mid players, 9% more damage and 6% more survival
  at six items.
- **Hachiman moves from Ichor better to trade-off**, Cu Chulainn from
  trade-off to Ichor better.
- **Sun Wukong and Cu Chulainn no longer share a six**: Genji's Guard leads
  Cu Chulainn's, Berserker's Shield Sun Wukong's.
- **Mercury is still community better on six items alone** (0.799 damage) and
  still has no crit item.
- **Erosion is out of both Support sixes**; Stampede and Hussar's Wings are the
  damage-only items.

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

**Since #217 (2026-12-30)** all five judged builds changed, and the friend has a
round-2 sheet with the new sixes. Mercury: Hydra's Lament, Dominance and
Avatar's Parashu are in, still no crit item. Nox: the tank items are gone, a full
mage six, now level against her no-aspect players. Ullr: Transcendence and
Hydra's Lament lead, the attack speed items are gone. Hachiman: more attack
speed (Dagger of Frenzy, Qin's Blade), still no Devourer's Gauntlet, now
trade-off. Merlin: Doom Orb replaced Spear of the Magus, Obsidian Shard still
sixth. The finding column above is as written for the builds he judged.

**Round 2 (2026-12-30).** The friend was sent the round-2 sheet (all ten
gods, the sixes above). As Jacob passed it on, his overall answer was "the
builds look way better". Asked whether he would still change Mercury, Hachiman
or Merlin, Jacob recalled: "I think Mercury would need crit. I think that was
probably the only thing though." **This is Jacob's account of the friend's view,
not answers to the sheet's ten questions one by one,** so no god is marked
passed here; no change other than Mercury's crit was named. Mercury's missing
crit is open (cause under Mercury below). Ne Zha, Sun Wukong, Cu Chulainn,
Athena and Ymir were judged for the first time in this round, covered only by
the overall answer.

# Per god

## Hachiman (Carry)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. Community record: no-aspect Carry games in OB50, 781/1558 won (50.1%). Kit: base.

**Verdict: trade-off.** Damage axis 0.988, survival axis 0.911 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.090 / 0.923). Without the coverage rule: trade-off; six items only: community better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Tyrfing, Dagger of Frenzy, Dominance, Qin's Blade, Demon Blade, Silverbranch Bow (15,550 g)
- Community: Devourer's Gauntlet, Dagger of Frenzy, Dominance, Deathbringer, Demon Blade, Silverbranch Bow (15,950 g)
- Shared: Dagger of Frenzy, Dominance, Demon Blade, Silverbranch Bow
- Community slot 5: Deathbringer (duplicate) → Demon Blade
- Community slot 6: Manchu Bow (unfinished) → Silverbranch Bow

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,072 | 1,276 | 0.840 |
| Burst vs tank | 715 | 814 | 0.878 |
| 10s sustained vs squishy | 12,440 | 11,187 | 1.112 |
| 10s sustained vs tank | 9,083 | 7,814 | 1.162 |
| Effective health vs physical | 3,789 | 4,188 | 0.905 |
| Effective health vs magical | 3,353 | 3,655 | 0.917 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.206 | 0.947 | 3,988 | 2,567 |
| 4 items | 1.087 | 0.911 | 6,828 | 5,591 |
| 6 items | 0.988 | 0.911 | 12,440 | 11,187 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 88% | 1363 | 51% vs 50% (+0.8 pt) | 0.483 | rank #7, score 0.460 (efficiency 0.40, fit 0.31, win 0.51, pick 0.88); the weakest item Ichor kept scores 0.478, 0.018 short | for Qin's Blade: 1.001 / 1.098 |
| Deathbringer | community | 25% | 390 | 47% vs 50% (-3.1 pt) | 0.420 | rank #8, score 0.459 (efficiency 0.45, fit 0.45, win 0.47, pick 0.42); the weakest item Ichor kept scores 0.478, 0.019 short | for Qin's Blade: 1.015 / 1.000 |
| Tyrfing | ichor | 7% | 111 | 47% vs 50% (-2.8 pt) | 0.387 | rank #2, score 0.510 (efficiency 0.54, fit 0.69, win 0.47, pick 0.10); the weakest item Ichor kept scores 0.478 | — |
| Qin's Blade | ichor | 8% | 122 | 52% vs 50% (+2.0 pt) | 0.437 | rank #6, score 0.478 (efficiency 0.42, fit 0.58, win 0.52, pick 0.17); the weakest item Ichor kept scores 0.478 | — |


## Ullr (Carry)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. God record: 932/1814 won (51.4%). Kit: base.

**Verdict: community better.** Damage axis 0.845, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.896 / 1.000). Without the coverage rule: community better; six items only: community better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Transcendence, Hydra's Lament, Jotunn's Revenge, Tyrfing, Heartseeker, Titan's Bane (15,500 g)
- Community: Transcendence, Hydra's Lament, Jotunn's Revenge, Heartseeker, Titan's Bane, The Crusher (15,850 g)
- Shared: Transcendence, Hydra's Lament, Jotunn's Revenge, Heartseeker, Titan's Bane
- Community slot 6: Blinking Abyss (unscoreable) → The Crusher

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,993 | 2,693 | 0.740 |
| Burst vs tank | 1,420 | 1,846 | 0.769 |
| 10s sustained vs squishy | 8,132 | 8,701 | 0.935 |
| 10s sustained vs tank | 5,551 | 5,801 | 0.957 |
| Effective health vs physical | 4,148 | 4,148 | 1.000 |
| Effective health vs magical | 3,644 | 3,644 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.000 | 1.000 | 2,002 | 2,002 |
| 4 items | 0.851 | 1.000 | 5,132 | 5,034 |
| 6 items | 0.845 | 1.000 | 8,132 | 8,701 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| The Crusher | community | 11% | 200 | 47% vs 51% (-4.4 pt) | 0.402 | rank #7, score 0.455 (efficiency 0.49, fit 0.42, win 0.47, pick 0.18); the weakest item Ichor kept scores 0.460, 0.005 short | for Tyrfing: 1.184 / 1.000 |
| Tyrfing | ichor | — | — | not in community record | — | rank #6, score 0.460 (efficiency 0.54, fit 0.58, win 0.41, pick 0.00); the weakest item Ichor kept scores 0.460 | — |


## Ne Zha (Jungle)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. Community record: no-aspect Jungle games in OB50, 460/897 won (51.3%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.209, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.168 / 0.999). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Lernaean Bow, Rage, Jotunn's Revenge, Hydra's Lament, Titan's Bane, Heartseeker (15,550 g)
- Community: Jotunn's Revenge, Hydra's Lament, Deathbringer, Titan's Bane, Heartseeker, Rage (15,950 g)
- Shared: Rage, Jotunn's Revenge, Hydra's Lament, Titan's Bane, Heartseeker
- Community slot 4: Deathbringer (duplicate) → Heartseeker
- Community slot 6: Titan's Bane (duplicate) → Rage

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 2,068 | 1,660 | 1.246 |
| Burst vs tank | 1,456 | 1,187 | 1.227 |
| 10s sustained vs squishy | 9,103 | 7,771 | 1.171 |
| 10s sustained vs tank | 6,219 | 5,207 | 1.194 |
| Effective health vs physical | 4,268 | 4,268 | 1.000 |
| Effective health vs magical | 3,767 | 3,767 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.148 | 0.998 | 3,031 | 2,683 |
| 4 items | 1.148 | 1.000 | 5,708 | 4,779 |
| 6 items | 1.209 | 1.000 | 9,103 | 7,771 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Deathbringer | community | 40% | 363 | 56% vs 51% (+4.3 pt) | 0.505 | rank #7, score 0.472 (efficiency 0.35, fit 0.44, win 0.56, pick 0.63); the weakest item Ichor kept scores 0.473, 0.001 short | for Lernaean Bow: 0.906 / 1.000 |
| Lernaean Bow | ichor | 10% | 88 | 59% vs 51% (+7.8 pt) | 0.486 | rank #5, score 0.490 (efficiency 0.39, fit 0.54, win 0.59, pick 0.13); the weakest item Ichor kept scores 0.473 | — |


## Mercury (Jungle)

**Why Ichor's six has no crit (diagnosed 2026-12-30, read and local runs only,
nothing changed).** The round-2 answer above names it. Three things combine.
(1) The fit map's crit weight is a role constant, and Mercury's role, Jungle,
carries only Strength and Penetration (`scoring` `role_stats`); his crit weight
comes from the kit overlay alone and lands at 0.35 against Strength's 1.1.
(2) `damage_value.ability_damage_components` drops Made You Look, his 1, which
"can Critically Hit" and scales "80% Basic Attack Damage": `_SCALING` does not
read the words Basic Attack Damage, so the ability has no scaling and is
skipped by the damage value AND the Sim. (3) Nothing in the repo lets an
ability crit; Critical Chance is priced on the basic attack only. The result is
close. On main `16acbb6d` (Dec 29 data) Rage (71% of his players, slot 1)
missed the core by 0.014 and Deathbringer (60%, slot 3) by 0.003. On main
`d493fbbe` (Dec 30 refresh, which swapped Avatar's Parashu for Transcendence)
both score above the weakest kept item (0.527 and 0.534 against 0.479) and
the assembler's coherence charge keeps them out: their Strength repeats what
the core already holds, and their crit is weighted too low to make up for it.
The Sim already reads the community's crit six as 45% (Dec 29) to 67% (Dec 30)
ahead on 10s sustained damage, which is why the verdict is community better. Local probe only: lifting his fit-map crit weight
to about 0.5 brings Deathbringer into the core, about 0.7 brings Rage and
Deathbringer. Reading Basic Attack Damage would add a component on exactly two
gods (Mercury's Made You Look, Hachiman's Eagle Eye); letting stated crit
abilities crit also reaches Fenrir, Ishtar, Ne Zha and Ratatoskr. Both sit in
§4.34's territory and are model changes; a per-god crit constant is the hand
table §4 refuses. Not fixed here.

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. God record: 1191/2094 won (56.9%). Kit: base.

**Verdict: community better.** Damage axis 0.799, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.868 / 1.000). Without the coverage rule: community better; six items only: community better. Simulated share Ichor 100%, community 85%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Musashi's Dual Swords (movement).

- Ichor: Jotunn's Revenge, Tyrfing, Hydra's Lament, Dominance, Titan's Bane, Avatar's Parashu (16,400 g)
- Community: Rage, Dagger of Frenzy, Deathbringer, Musashi's Dual Swords, Titan's Bane, Avatar's Parashu (16,900 g)
- Shared: Titan's Bane, Avatar's Parashu

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,133 | 1,245 | 0.910 |
| Burst vs tank | 779 | 839 | 0.928 |
| 10s sustained vs squishy | 7,850 | 11,419 | 0.687 |
| 10s sustained vs tank | 5,572 | 7,941 | 0.702 |
| Effective health vs physical | 4,117 | 4,117 | 1.000 |
| Effective health vs magical | 3,752 | 3,752 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.004 | 1.000 | 2,611 | 2,537 |
| 4 items | 0.815 | 1.000 | 4,274 | 6,194 |
| 6 items | 0.799 | 1.000 | 7,850 | 11,419 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Rage | community | 71% | 1487 | 56% vs 57% (-0.9 pt) | 0.535 | rank #13, score 0.527 (efficiency 0.49, fit 0.45, win 0.56, pick 0.71); the weakest item Ichor kept scores 0.541, 0.014 short | for Jotunn's Revenge: 1.102 / 1.000 |
| Dagger of Frenzy | community | 62% | 1298 | 57% vs 57% (+0.1 pt) | 0.543 | rank #19, score 0.488 (efficiency 0.43, fit 0.26, win 0.57, pick 0.85); the weakest item Ichor kept scores 0.541, 0.054 short | for Jotunn's Revenge: 1.123 / 1.000 |
| Deathbringer | community | 60% | 1256 | 59% vs 57% (+2.1 pt) | 0.563 | rank #8, score 0.538 (efficiency 0.45, fit 0.45, win 0.59, pick 0.93); the weakest item Ichor kept scores 0.541, 0.003 short | for Jotunn's Revenge: 1.080 / 1.000 |
| Musashi's Dual Swords | community | 15% | 314 | 61% vs 57% (+4.1 pt) | 0.557 | rank #22, score 0.483 (efficiency 0.37, fit 0.45, win 0.61, pick 0.25); the weakest item Ichor kept scores 0.541, 0.058 short | for Jotunn's Revenge: 1.045 / 1.000 |
| Jotunn's Revenge | ichor | — | — | not in community record | — | rank #1, score 0.610 (efficiency 0.66, fit 0.84, win 0.56, pick 0.00); the weakest item Ichor kept scores 0.541 | — |
| Tyrfing | ichor | — | — | not in community record | — | rank #4, score 0.551 (efficiency 0.54, fit 0.73, win 0.56, pick 0.00); the weakest item Ichor kept scores 0.541 | — |
| Hydra's Lament | ichor | 4% | 84 | 69% vs 57% (+12.1 pt) | 0.585 | rank #2, score 0.601 (efficiency 0.54, fit 0.65, win 0.69, pick 0.04); the weakest item Ichor kept scores 0.541 | — |
| Dominance | ichor | 12% | 251 | 63% vs 57% (+6.1 pt) | 0.568 | rank #6, score 0.541 (efficiency 0.47, fit 0.56, win 0.63, pick 0.20); the weakest item Ichor kept scores 0.541 | — |


## Nox (Mid)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. Community record: no-aspect Mid games in OB50, 293/592 won (49.5%). Kit: base.

**Verdict: level.** Damage axis 1.093, survival axis 1.061 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.040 / 1.020). Without the coverage rule: level; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Book of Thoth, Ancient Signet, Spear of Desolation, Rod of Tahuti, Obsidian Shard, Soul Gem (15,950 g)
- Community: Spear of Desolation, Chronos' Pendant, Rod of Tahuti, Obsidian Shard, Soul Reaver, Book of Thoth (16,200 g)
- Shared: Book of Thoth, Spear of Desolation, Rod of Tahuti, Obsidian Shard
- Community slot 4: Rod of Tahuti (duplicate) → Soul Reaver
- Community slot 6: Evil Eye (unfinished) → Book of Thoth

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 2,835 | 2,349 | 1.207 |
| Burst vs tank | 1,678 | 1,740 | 0.964 |
| 10s sustained vs squishy | 6,405 | 5,447 | 1.176 |
| 10s sustained vs tank | 3,817 | 3,664 | 1.042 |
| Effective health vs physical | 4,033 | 3,789 | 1.064 |
| Effective health vs magical | 3,595 | 3,399 | 1.058 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.969 | 1.000 | 1,984 | 2,565 |
| 4 items | 1.062 | 1.000 | 4,621 | 4,075 |
| 6 items | 1.093 | 1.061 | 6,405 | 5,447 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Chronos' Pendant | community | 26% | 152 | 43% vs 50% (-6.7 pt) | 0.352 | rank #10, score 0.451 (efficiency 0.56, fit 0.29, win 0.43, pick 0.35); the weakest item Ichor kept scores 0.408; scores above it but the assembler's caps/coherence left it out | for Soul Gem: 0.921 / 0.943 |
| Soul Reaver | community | 9% | 52 | 50% vs 50% (+0.5 pt) | 0.369 | rank #6, score 0.481 (efficiency 0.46, fit 0.39, win 0.56, pick 0.19); the weakest item Ichor kept scores 0.408; ranked inside the six but the assembler's caps/coherence left it out | for Soul Gem: 1.111 / 0.943 |
| Ancient Signet | ichor | 17% | 100 | 62% vs 50% (+12.5 pt) | 0.522 | rank #3, score 0.528 (efficiency 0.56, fit 0.29, win 0.62, pick 0.17); the weakest item Ichor kept scores 0.408 | — |
| Soul Gem | ichor | 8% | 50 | 66% vs 50% (+16.5 pt) | 0.522 | rank #1, score 0.604 (efficiency 0.59, fit 0.62, win 0.66, pick 0.13); the weakest item Ichor kept scores 0.408 | — |


## Merlin (Mid)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. God record: 1017/2090 won (48.7%). Kit: base.

**Verdict: community better.** Damage axis 0.948, survival axis 1.000 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.969 / 0.902). Without the coverage rule: community better; six items only: community better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Spear of Desolation, The Cosmic Horror, Doom Orb, Rod of Tahuti, Soul Gem, Obsidian Shard (16,400 g)
- Community: Spear of Desolation, Soul Gem, Rod of Tahuti, Obsidian Shard, Soul Reaver, Book of Thoth (16,300 g)
- Shared: Spear of Desolation, Rod of Tahuti, Soul Gem, Obsidian Shard
- Community slot 6: Evil Eye (unfinished) → Book of Thoth

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 3,266 | 3,280 | 0.996 |
| Burst vs tank | 1,856 | 2,533 | 0.733 |
| 10s sustained vs squishy | 8,901 | 7,710 | 1.154 |
| 10s sustained vs tank | 5,167 | 5,400 | 0.957 |
| Effective health vs physical | 4,664 | 4,664 | 1.000 |
| Effective health vs magical | 3,800 | 3,800 | 1.000 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.020 | 0.856 | 3,546 | 3,432 |
| 4 items | 0.942 | 0.856 | 5,973 | 5,764 |
| 6 items | 0.948 | 1.000 | 8,901 | 7,710 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Soul Reaver | community | 9% | 188 | 54% vs 49% (+5.3 pt) | 0.471 | rank #10, score 0.507 (efficiency 0.46, fit 0.62, win 0.54, pick 0.19); the weakest item Ichor kept scores 0.522, 0.015 short | for Doom Orb: 1.159 / 1.000 |
| Book of Thoth | community | 18% | 376 | 49% vs 49% (+0.3 pt) | 0.439 | rank #17, score 0.464 (efficiency 0.49, fit 0.42, win 0.49, pick 0.18); the weakest item Ichor kept scores 0.522, 0.058 short | for The Cosmic Horror: 1.018 / 1.000 |
| The Cosmic Horror | ichor | — | — | not in community record | — | rank #4, score 0.541 (efficiency 0.52, fit 1.00, win 0.46, pick 0.00); the weakest item Ichor kept scores 0.522 | — |
| Doom Orb | ichor | 13% | 272 | 48% vs 49% (-0.7 pt) | 0.423 | rank #6, score 0.522 (efficiency 0.52, fit 0.79, win 0.48, pick 0.13); the weakest item Ichor kept scores 0.522 | — |


## Sun Wukong (Solo)

Picked by: most-played 'Ichor better'. God record: 1242/2350 won (52.9%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.083, survival axis 1.460 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.194 / 1.227). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Berserker's Shield, Kinetic Cuirass, Shifter's Shield, Shield Splitter, Freya's Tears, Amanita Charm (14,900 g)
- Community: Shifter's Shield, Brawler’s Beat Stick, Freya's Tears, Rod of Tahuti, Eye of Erebus, Devourer's Gauntlet (15,950 g)
- Shared: Shifter's Shield, Freya's Tears
- Community slot 4: Sundering Echo (unscoreable) → Eye of Erebus
- Community slot 6: Medal of Defense (unfinished) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 720 | 784 | 0.919 |
| Burst vs tank | 500 | 544 | 0.919 |
| 10s sustained vs squishy | 2,473 | 1,918 | 1.289 |
| 10s sustained vs tank | 1,609 | 1,273 | 1.264 |
| Effective health vs physical | 14,319 | 9,352 | 1.531 |
| Effective health vs magical | 11,838 | 8,504 | 1.392 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.933 | 1.069 | 1,564 | 1,490 |
| 4 items | 1.685 | 1.184 | 2,428 | 1,305 |
| 6 items | 1.083 | 1.460 | 2,473 | 1,918 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Brawler’s Beat Stick | community | 15% | 352 | 55% vs 53% (+2.1 pt) | 0.499 | rank #20, score 0.451 (efficiency 0.45, fit 0.23, win 0.55, pick 0.20); the weakest item Ichor kept scores 0.497, 0.046 short | for Amanita Charm: 1.108 / 0.858 |
| Rod of Tahuti | community | 3% | 70 | 54% vs 53% (+1.1 pt) | 0.427 | not in Ichor's pool for this god (fails the damage-type filter or cannot take a core slot) | for Amanita Charm: 0.993 / 0.783 |
| Eye of Erebus | community | 23% | 540 | 57% vs 53% (+4.1 pt) | 0.528 | rank #12, score 0.471 (efficiency 0.55, fit 0.08, win 0.57, pick 0.23); the weakest item Ichor kept scores 0.497, 0.026 short | for Amanita Charm: 1.319 / 0.871 |
| Devourer's Gauntlet | community | 14% | 329 | 56% vs 53% (+3.1 pt) | 0.505 | rank #18, score 0.455 (efficiency 0.40, fit 0.37, win 0.56, pick 0.14); the weakest item Ichor kept scores 0.497, 0.042 short | for Berserker's Shield: 1.159 / 1.076 |
| Berserker's Shield | ichor | — | — | not in community record | — | rank #1, score 0.523 (efficiency 0.72, fit 0.42, win 0.46, pick 0.00); the weakest item Ichor kept scores 0.497 | — |
| Kinetic Cuirass | ichor | — | — | not in community record | — | rank #6, score 0.497 (efficiency 0.61, fit 0.52, win 0.46, pick 0.00); the weakest item Ichor kept scores 0.497 | — |
| Shield Splitter | ichor | — | — | not in community record | — | rank #4, score 0.506 (efficiency 0.65, fit 0.48, win 0.46, pick 0.00); the weakest item Ichor kept scores 0.497 | — |
| Amanita Charm | ichor | — | — | not in community record | — | rank #3, score 0.512 (efficiency 0.69, fit 0.42, win 0.46, pick 0.00); the weakest item Ichor kept scores 0.497 | — |


## Cu Chulainn (Solo)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. God record: 933/1985 won (47.0%). Kit: base.

**Verdict: Ichor better.** Damage axis 1.114, survival axis 1.060 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.080 / 0.980). Without the coverage rule: Ichor better; six items only: Ichor better. Simulated share Ichor 100%, community 100%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

- Ichor: Genji's Guard, Berserker's Shield, Shifter's Shield, Shield Splitter, Freya's Tears, Amanita Charm (14,850 g)
- Community: Shifter's Shield, Brawler’s Beat Stick, Freya's Tears, Hide of the Nemean Lion, Mystical Mail, Devourer's Gauntlet (15,450 g)
- Shared: Shifter's Shield, Freya's Tears
- Community slot 4: Sundering Echo (unscoreable) → Mystical Mail
- Community slot 6: Medal of Defense (unfinished) → Devourer's Gauntlet

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 1,705 | 1,635 | 1.043 |
| Burst vs tank | 1,110 | 1,013 | 1.096 |
| 10s sustained vs squishy | 3,394 | 2,970 | 1.143 |
| 10s sustained vs tank | 2,179 | 1,847 | 1.180 |
| Effective health vs physical | 12,408 | 13,757 | 0.902 |
| Effective health vs magical | 12,048 | 9,666 | 1.246 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.950 | 0.983 | 2,199 | 2,161 |
| 4 items | 1.190 | 0.903 | 3,050 | 2,485 |
| 6 items | 1.114 | 1.060 | 3,394 | 2,970 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Brawler’s Beat Stick | community | 23% | 457 | 50% vs 47% (+3.0 pt) | 0.453 | rank #14, score 0.426 (efficiency 0.45, fit 0.18, win 0.50, pick 0.31); the weakest item Ichor kept scores 0.463, 0.037 short | for Amanita Charm: 1.084 / 0.852 |
| Hide of the Nemean Lion | community | 8% | 159 | 51% vs 47% (+4.0 pt) | 0.432 | rank #7, score 0.462 (efficiency 0.55, fit 0.22, win 0.51, pick 0.17); the weakest item Ichor kept scores 0.463, 0.001 short | for Amanita Charm: 1.045 / 0.916 |
| Mystical Mail | community | 10% | 198 | 53% vs 47% (+6.0 pt) | 0.461 | rank #13, score 0.426 (efficiency 0.43, fit 0.22, win 0.53, pick 0.10); the weakest item Ichor kept scores 0.463, 0.037 short | for Amanita Charm: 1.031 / 0.908 |
| Devourer's Gauntlet | community | 8% | 159 | 46% vs 47% (-1.0 pt) | 0.384 | rank #46, score 0.396 (efficiency 0.40, fit 0.30, win 0.46, pick 0.08); the weakest item Ichor kept scores 0.463, 0.067 short | for Berserker's Shield: 1.157 / 1.073 |
| Genji's Guard | ichor | 6% | 119 | 50% vs 47% (+3.0 pt) | 0.416 | rank #2, score 0.491 (efficiency 0.69, fit 0.12, win 0.50, pick 0.09); the weakest item Ichor kept scores 0.463 | — |
| Berserker's Shield | ichor | — | — | not in community record | — | rank #1, score 0.493 (efficiency 0.72, fit 0.39, win 0.40, pick 0.00); the weakest item Ichor kept scores 0.463 | — |
| Shield Splitter | ichor | — | — | not in community record | — | rank #5, score 0.464 (efficiency 0.65, fit 0.38, win 0.40, pick 0.00); the weakest item Ichor kept scores 0.463 | — |
| Amanita Charm | ichor | — | — | not in community record | — | rank #4, score 0.468 (efficiency 0.69, fit 0.31, win 0.40, pick 0.00); the weakest item Ichor kept scores 0.463 | — |


## Athena (Support)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. Community record: no-aspect Support games in OB50, 567/1033 won (54.9%). Kit: base.

**Verdict: trade-off.** Damage axis 1.189, survival axis 0.809 (Ichor ÷ community, 6 items; weighted over 2/4/6: 1.228 / 0.819). Without the coverage rule: trade-off; six items only: trade-off. Simulated share Ichor 84%, community 83%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Stampede (movement).

- Ichor: Kinetic Cuirass, Genji's Guard, Hide of the Nemean Lion, Stampede, Freya's Tears, Amanita Charm (14,650 g)
- Community: Gauntlet of Thebes, Stampede, Freya's Tears, Shell of Rebuke, Genji's Guard, Prophetic Cloak (14,450 g)
- Shared: Genji's Guard, Stampede, Freya's Tears
- Community slot 4: Freya's Tears (duplicate) → Shell of Rebuke
- Community slot 5: Freya's Tears (duplicate) → Genji's Guard
- Community slot 6: Medal of Defense (unfinished) → Prophetic Cloak

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 907 | 907 | 1.000 |
| Burst vs tank | 525 | 525 | 1.000 |
| 10s sustained vs squishy | 3,042 | 2,174 | 1.400 |
| 10s sustained vs tank | 1,818 | 1,274 | 1.427 |
| Effective health vs physical | 14,276 | 16,889 | 0.845 |
| Effective health vs magical | 13,083 | 16,880 | 0.775 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 1.232 | 1.047 | 2,600 | 1,708 |
| 4 items | 1.264 | 0.649 | 2,995 | 1,891 |
| 6 items | 1.189 | 0.809 | 3,042 | 2,174 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Gauntlet of Thebes | community | 40% | 412 | 55% vs 55% (-0.3 pt) | 0.498 | rank #80, score 0.401 (efficiency 0.31, fit 0.17, win 0.55, pick 0.40); the weakest item Ichor kept scores 0.510, 0.110 short | for Amanita Charm: 0.998 / 0.830 |
| Shell of Rebuke | community | 11% | 115 | 58% vs 55% (+3.4 pt) | 0.491 | rank #10, score 0.482 (efficiency 0.41, fit 0.44, win 0.58, pick 0.19); the weakest item Ichor kept scores 0.510, 0.029 short | for Amanita Charm: 0.997 / 1.207 |
| Prophetic Cloak | community | 9% | 93 | 52% vs 55% (-3.3 pt) | 0.416 | rank #13, score 0.477 (efficiency 0.45, fit 0.55, win 0.52, pick 0.12); the weakest item Ichor kept scores 0.510, 0.033 short | for Amanita Charm: 0.994 / 0.850 |
| Kinetic Cuirass | ichor | — | — | not in community record | — | rank #4, score 0.515 (efficiency 0.61, fit 0.71, win 0.44, pick 0.00); the weakest item Ichor kept scores 0.510 | — |
| Hide of the Nemean Lion | ichor | 4% | 44 | 57% vs 55% (+1.9 pt) | 0.422 | rank #6, score 0.510 (efficiency 0.55, fit 0.39, win 0.57, pick 0.09); the weakest item Ichor kept scores 0.510 | — |
| Amanita Charm | ichor | — | — | not in community record | — | rank #3, score 0.530 (efficiency 0.69, fit 0.61, win 0.44, pick 0.00); the weakest item Ichor kept scores 0.510 | — |


## Ymir (Support)

Picked by: kept from the 2026-12-23 draw; the rule now draws another god. God record: 1146/2204 won (52.0%). Kit: base.

**Verdict: trade-off.** Damage axis 0.743, survival axis 1.055 (Ichor ÷ community, 6 items; weighted over 2/4/6: 0.830 / 1.067). Without the coverage rule: trade-off; six items only: trade-off. Simulated share Ichor 78%, community 78%; counted with stated zeros Ichor 100%, community 100% (gap 0.0%).

**Damage-only verdict.** Counted as zero, outside what the comparison measures: Hussar's Wings (movement).

- Ichor: Genji's Guard, Kinetic Cuirass, Freya's Tears, Draconic Scale, Hussar's Wings, Amanita Charm (15,900 g)
- Community: Devourer's Gauntlet, Berserker's Shield, Shogun's Ofuda, Freya's Tears, Kinetic Cuirass, Hussar's Wings (15,900 g)
- Shared: Kinetic Cuirass, Freya's Tears, Hussar's Wings
- Community slot 6: Medal of Defense (unfinished) → Hussar's Wings

| At 6 items | Ichor | Community | Ichor ÷ community |
|---|---:|---:|---:|
| Burst vs squishy | 404 | 491 | 0.823 |
| Burst vs tank | 234 | 280 | 0.835 |
| 10s sustained vs squishy | 2,192 | 3,331 | 0.658 |
| 10s sustained vs tank | 1,312 | 1,947 | 0.674 |
| Effective health vs physical | 16,520 | 16,758 | 0.986 |
| Effective health vs magical | 17,081 | 15,141 | 1.128 |

| Power at | damage axis | survival axis | Ichor sustained vs squishy | community |
|---|---:|---:|---:|---:|
| 2 items | 0.957 | 1.090 | 2,036 | 2,004 |
| 4 items | 0.804 | 1.059 | 2,090 | 2,721 |
| 6 items | 0.743 | 1.055 | 2,192 | 3,331 |

| Differing item | Side | Pick | Est. matches | Item win vs god | Wilson LB | Ichor's reason (model) | Best swap |
|---|---|---:|---:|---|---:|---|---|
| Devourer's Gauntlet | community | 32% | 705 | 58% vs 52% (+6.0 pt) | 0.543 | not in Ichor's pool for this god (fails the damage-type filter or cannot take a core slot) | for Draconic Scale: 1.267 / 1.020 |
| Berserker's Shield | community | 30% | 661 | 57% vs 52% (+5.0 pt) | 0.532 | not in Ichor's pool for this god (fails the damage-type filter or cannot take a core slot) | for Amanita Charm: 1.034 / 0.906 |
| Shogun's Ofuda | community | 19% | 419 | 54% vs 52% (+2.0 pt) | 0.492 | not in Ichor's pool for this god (fails the damage-type filter or cannot take a core slot) | for Amanita Charm: 1.083 / 0.888 |
| Genji's Guard | ichor | — | — | not in community record | — | rank #5, score 0.506 (efficiency 0.69, fit 0.34, win 0.47, pick 0.00); the weakest item Ichor kept scores 0.492 | — |
| Draconic Scale | ichor | — | — | not in community record | — | rank #7, score 0.492 (efficiency 0.53, fit 0.64, win 0.47, pick 0.00); the weakest item Ichor kept scores 0.492 | — |
| Amanita Charm | ichor | — | — | not in community record | — | rank #2, score 0.550 (efficiency 0.69, fit 0.64, win 0.47, pick 0.00); the weakest item Ichor kept scores 0.492 | — |

# Done criterion 2: a stated reason for each "community better" god (rebuilt 2026-12-23, OB50)

The nine Conquest gods whose side-by-side verdict reads "community better"
on main at `6849ef68` (the 2026-12-23 refresh, OB50 community window at 15,515
matches), each with the reason the numbers give. **Diagnosis only.** Nothing
here changes a model, a weight or a verdict. This is a dated file and is never
updated; it goes stale on the next `chore(data): daily community refresh`.

It replaces the 2026-12-14 (OB49, twelve gods) and 2026-12-21 (OB50's first
refresh, seven gods) versions, both in this file's git history. Between 12-21
and 12-23 the community window grew from 5,565 to 15,515 matches: Anubis and
Cernunnos left the list and Aladdin, Pele, Princess Bari and Zeus joined.
Ichor's own six did not change for any of the seven gods in that version; the
community builds did. Expect the list to keep moving until the window settles.

Figures come from `viewer/public/side_by_side/<god>.json` and the
`side_by_side` report on the same commit. Axes are Ichor over community
(1.00 = level); "weighted" is the 2/4/6-item verdict axis, "six" the six-item
one; a rank is the model's item rank for that god; a swap is the change to
Ichor's damage / survival axes if that one community item replaced the named
Ichor item.

Jacob's rule (2026-12-14): a stated reason per god counts as done for this
criterion, and a cause that covers 3 or more gods is a model fix for v2.

## The shared cause

**In all nine, the model's item ranking and the duel disagree about the same
items.** Every item Ichor picks ranks in the model's top 9 for that god; the
community's replacements rank 8th to 63rd, and the duel prices the community's
choice higher anyway. Some of that holds by construction (Ichor builds from
the top of its own ranking), so the useful part is where the misses cluster.
Whether it is the scaling-line gap in STATE §4.34 is inferred, not measured.
Three clusters cover 3 or more gods each:

**A. The Mid mage template, 3 gods (a v2 model fix).** Merlin, The Morrigan
and Zeus get the same Ichor six: Spear of Desolation, The Cosmic Horror, Spear
of the Magus, Rod of Tahuti, Obsidian Shard, Soul Gem. Merlin and Zeus lose on
survival at 2 and 4 items, where the community buys Soul Gem second; The
Morrigan loses on damage throughout.

**B. A different damage style, 5 gods (a v2 model fix).** Ullr builds for
basic attacks where the community builds abilities; Mercury and Nut the other
way round. Aladdin and Princess Bari split on power: Ichor builds Strength and
attack items, the community full Intelligence.

**C. Pendulum Blade in the Jungle six, 3 gods (a v2 model fix).** Aladdin,
Mercury and Pele carry it, ranked 2nd to 4th. On Mercury and Pele the best
single swap replaces it: Avatar's Parashu for +29% damage, The Reaper for +33%
survival.

## Per god

| God | Role | Weighted | Six | Cause | Reason |
|---|---|---|---|---|---|
| Merlin | Mid | 1.01 / 0.90 | 1.02 / 1.00 | A | Level at six; 14% less survival at 2 and 4 items, where the community has Soul Gem second and Ichor has The Cosmic Horror. Soul Reaver for The Cosmic Horror: +12% damage. |
| The Morrigan | Mid | 0.88 / 1.04 | 0.88 / 1.12 | A | 13%, 10% and 12% less damage at 2, 4 and 6 items, for 12% more survival at six. Polynomicon for Soul Gem: +23% damage, -10% survival. |
| Zeus | Mid | 1.04 / 0.92 | 1.07 / 0.88 | A | Ahead on damage throughout, but 6% less survival at 2 and 4 items and 12% at six, against the community's Soul Gem second and Bancroft's Talon. Bancroft's Talon for The Cosmic Horror: +13% survival, -10% damage. |
| Ullr | Carry | 0.92 / 1.03 | 0.74 / 1.10 | B | Ichor builds basic attacks (Lernaean Bow, Tyrfing, Riptalon, Demon Blade), the community abilities (Transcendence, Hydra's Lament, The Crusher). 15% ahead at 2 items, about half the burst at six. |
| Nut | Carry | 0.93 / 0.97 | 0.97 / 0.96 | B | Ichor leans on abilities (Rod of Tahuti, Soul Gem), the community on basic attacks (The Executioner, Qin's Blade, Barbed Carver): 13% behind at 2 items, level at six. Barbed Carver for Jotunn's Revenge: +7% damage, +6% survival. |
| Mercury | Jungle | 0.86 / 1.00 | 0.75 / 1.00 | B, C | Ichor builds abilities, the community attack speed and crit (Rage, Dagger of Frenzy, Deathbringer): level at 2 items, 16% behind at 4 and 25% at six. Avatar's Parashu for Pendulum Blade: +29% damage. |
| Aladdin | Jungle | 0.95 / 1.02 | 0.77 / 1.06 | B, C | Ichor builds Strength (Pendulum Blade, The Crusher, Titan's Bane), the community full Intelligence. 14% ahead at 2 items, 23% less damage at six (about 30% less burst). |
| Princess Bari | Carry | 0.94 / 1.00 | 0.76 / 1.00 | B | Ichor mixes attack items (Tyrfing, Bragi's Harp, Silverbranch Bow) with Rod of Tahuti and Soul Gem; the community goes full Intelligence (Spear of Desolation, Chronos' Pendant, Dreamer's Idol). Ahead at 2 items, about half the burst at six. Dreamer's Idol for Tyrfing: +20% damage. |
| Pele | Jungle | 1.02 / 0.82 | 1.03 / 0.76 | C | Loses on survival: 24% less effective health from 4 items on, against the community's The Reaper and Barbed Carver. The Reaper for Pendulum Blade: +33% survival. |

## For v2

Causes A, B and C each cover 3 or more gods, so by Jacob's rule all three are
model fixes rather than per-god notes. C is the narrowest place to start: one
item, three gods, and a single swap that recovers most of the gap on two of
them. A model fix has to be judged with `python -m smite.calibrate` and the
held-out table, not by the swap rows above, which measure the duel only.

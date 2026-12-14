# Done criterion 2: a stated reason for each "community better" god (2026-12-14)

The twelve Conquest gods whose side-by-side verdict reads "community better"
on main at `d20eafb9` (after #195), each with the reason the numbers give.
**Diagnosis only.** Nothing here changes a model, a weight or a verdict. This
is a dated file and is never updated; it goes stale on the next
`chore(data): daily community refresh`. Figures come from
`viewer/public/side_by_side/<god>.json`: axes are Ichor over community
(1.00 = level), "weighted" is the 2/4/6-item verdict axis, "six" the
six-item one, and a ranking is the model's item rank for that god.

Jacob's rule (2026-12-14): a stated reason per god counts as done for this
criterion, and a cause that covers 3 or more gods is a model fix for v2.

## The shared cause

**In all 12, the model's item ranking and the duel disagree about the same
items.** Every item Ichor picks ranks in the model's top 8 for that god; the
community's replacements rank 7th to 73rd, and the duel prices the community's
choice higher anyway. Some of that holds by construction (Ichor builds from
the top of its own ranking), so the useful part is where the misses cluster.
Whether it is the scaling-line gap in STATE §4.34 (fit map and simulator
reading different lines) is inferred, not measured. It clusters four ways:

**A. Mid mage template, 5 gods (3+, so a v2 model fix).** Merlin, Morgan Le
Fay, The Morrigan and Anubis get the identical six (Spear of Desolation, Doom
Orb, Spear of the Magus, Rod of Tahuti, Obsidian Shard, Soul Gem); Eset gets
it with Lotus Sickle in Doom Orb's place. Doom Orb, Spear of the Magus and Soul
Gem rank 3rd to 8th; the community's Soul Reaver, Ancient Signet, Polynomicon
and Book of Thoth rank 15th to 23rd, yet one of them swapped in gains Ichor
12 to 22% damage on four of the five.

**B. A different damage style, 4 gods (3+, so a v2 model fix).** Ullr,
Mercury and Nut split on basic attacks against abilities, Aladdin on
Strength against Intelligence. The other style's items rank 8th to 57th
(Mercury's community attack items 10th to 35th, Ullr's ability items 9th to
31st), and on Mercury the community build does about twice Ichor's
sustained damage.

**C. Jungle Pendulum Blade six, 2 gods (4 counting Mercury and Aladdin, who
also carry Pendulum Blade).** Da Ji and Pele get the identical six. Pendulum
Blade ranks 3rd for both (fit 1.00) with the lowest efficiency in the six (0.43);
Avatar's Parashu in its place gains 29% damage on Da Ji and on Mercury.

**D. Ravana's tank core, 1 god.** Ichor's tank items rank 2nd to 6th; the
community's rank 15th to 73rd and survive more in the duel. #195's even
value and fit weighting did not move these items.

## Per god

| God | Role | Weighted | Six | Cause | Reason |
|---|---|---|---|---|---|
| Merlin | Mid | 0.98 / 0.90 | 1.02 / 1.00 | A | Level at six; 15% less survival at 2 and 4 items, where the community has Soul Gem second and Ichor has Doom Orb. Soul Reaver for Doom Orb: +12% damage. |
| Morgan Le Fay | Mid | 0.84 / 1.02 | 1.01 / 1.06 | A | Ichor better at six, but 27% and 20% less damage at 2 and 4 items, where Ichor's next items are Doom Orb and Spear of the Magus and the community's Soul Reaver and Rod of Tahuti. Soul Reaver for Doom Orb: +14%. |
| The Morrigan | Mid | 0.90 / 1.04 | 0.94 / 1.12 | A | 13% and 11% less damage at 2 and 4 items; a trade-off at six (6% less damage, 18% less burst, 12% more survival). Polynomicon for Soul Gem: +20% damage. |
| Eset | Mid | 0.94 / 1.04 | 0.88 / 1.12 | A | Trade-off at six: 12% less damage (about 20% less burst) for 12% more survival. Lotus Sickle's passive needs an ally and counts zero; Soul Reaver in its place: +22% damage. |
| Anubis | Mid | 1.04 / 0.84 | 0.94 / 0.76 | A | Ahead on damage at 2 and 4 items but 24% less effective health at six: the community's Bancroft's Talon, Blood-Bound Book and Dreamer's Idol stand where Ichor has Doom Orb, Spear of the Magus and Soul Gem. |
| Ullr | Carry | 0.92 / 1.03 | 0.74 / 1.10 | B | Ichor builds basic attacks (Lernaean Bow, Tyrfing, Riptalon, Demon Blade), the community abilities (Transcendence, Hydra's Lament, The Crusher). Ichor is 15% ahead at 2 items and has half the burst at six. |
| Mercury | Jungle | 0.86 / 0.94 | 0.74 / 0.91 | B | Ichor builds abilities; the community builds attack speed and crit (Rage, Dagger of Frenzy, Deathbringer, Dominance) and does about twice the sustained damage. Level at 2 items, behind from 4. |
| Nut | Carry | 0.90 / 0.98 | 0.90 / 1.00 | B | Ichor leans on abilities (Rod of Tahuti, Soul Gem), the community on basic attacks (The Executioner, Qin's Blade, Barbed Carver): 20 to 30% less sustained damage for 7 to 11% more burst. |
| Aladdin | Jungle | 0.93 / 1.00 | 0.79 / 1.00 | B | Ichor builds Strength (Pendulum Blade, The Crusher, Titan's Bane), the community full Intelligence. Ahead at 2 items, level at 4, 21% less damage at six (about 30% less burst). |
| Da Ji | Jungle | 0.94 / 0.96 | 0.83 / 0.94 | C | Level through 4 items, 17% less damage at six, where the community's Barbed Carver and Avatar's Parashu stand in for Pendulum Blade and Titan's Bane. Avatar's Parashu for Pendulum Blade: +29%. |
| Pele | Jungle | 0.92 / 0.85 | 0.94 / 0.70 | C | Loses on survival: 35% less effective health against physical damage at six. The community's The Reaper heals on kills; The Reaper for Hydra's Lament: +25% survival. |
| Ravana | Jungle | 1.04 / 0.85 | 1.04 / 0.87 | D | Ahead on damage throughout, but 21% less effective health against physical: Ichor's Kinetic Cuirass, Shield Splitter and Amanita Charm against the community's Shifter's Shield and Hide of the Nemean Lion. |

## For v2

Causes A and B each cover 3 or more gods, so by Jacob's rule both are model
fixes rather than per-god notes. A is the narrower one to start with: one
template, and four of the five gods recover 12 to 22% from a single item.
The swap figures above are the report's single-item swap rows; a model fix
has to be judged with `python -m smite.calibrate` and the held-out table,
not by these rows, which measure the duel only.

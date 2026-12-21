# Done criterion 2: a stated reason for each "community better" god (rebuilt 2026-12-21, OB50)

The seven Conquest gods whose side-by-side verdict reads "community better"
on main at `66cc4ad4` (the 2026-12-20 OB50 refresh plus #207's Echo items),
each with the reason the numbers give. **Diagnosis only.** Nothing here
changes a model, a weight or a verdict. This is a dated file and is never
updated; it goes stale on the next `chore(data): daily community refresh`.

It replaces the 2026-12-14 version (in this file's git history), which
covered twelve gods on OB49. On OB50, Aladdin, Da Ji, Eset, Morgan Le Fay,
Pele and Ravana no longer read community better, and Cernunnos does.

Figures come from `viewer/public/side_by_side/<god>.json` and the
`side_by_side` report on the same commit. Axes are Ichor over community
(1.00 = level); "weighted" is the 2/4/6-item verdict axis, "six" the six-item
one; a rank is the model's item rank for that god; a swap is the change to
Ichor's damage / survival axes if that one community item replaced the named
Ichor item.

Jacob's rule (2026-12-14): a stated reason per god counts as done for this
criterion, and a cause that covers 3 or more gods is a model fix for v2.

## The shared cause

**In all seven, the model's item ranking and the duel disagree about the
same items.** Every item Ichor picks ranks in the model's top 9 for that god;
the community's replacements rank 8th to 58th, and the duel prices the
community's choice higher anyway. Some of that holds by construction (Ichor
builds from the top of its own ranking), so the useful part is where the
misses cluster. Whether it is the scaling-line gap in STATE §4.34 is
inferred, not measured. Two clusters cover 3 or more gods each:

**A. The Mid mage template, 3 gods (a v2 model fix).** Anubis, Merlin and
The Morrigan get the same Ichor six: Spear of Desolation, The Cosmic Horror
(where Doom Orb stood on OB49), Spear of the Magus, Rod of Tahuti, Obsidian
Shard, Soul Gem. All three lose at 2 and 4 items, Merlin and The Morrigan
read level or a trade-off on six items alone, and one community item swapped
in gains 11 to 23% damage.

**B. Basic attacks against abilities, 4 gods (a v2 model fix).** Ullr builds
for basic attacks where the community builds abilities; Mercury, Nut and
Cernunnos the other way round. Within B, **Devourer's Gauntlet is in the
community six of Mercury, Nut and Cernunnos** and is one of the best single
swaps on all three: the duel runs its stacks, while the ranking leaves them
unpriced (31st to 58th), because pricing them lowered leakage-free accuracy
when it was measured.

## Per god

| God | Role | Weighted | Six | Cause | Reason |
|---|---|---|---|---|---|
| Anubis | Mid | 1.03 / 0.92 | 0.92 / 0.98 | A | Behind on survival at 2 and 4 items (0.91, 0.88), where the community buys Bancroft's Talon first; 8% less damage at six. Dreamer's Idol for Soul Gem: +22% damage, -10% survival. |
| Merlin | Mid | 1.01 / 0.90 | 1.03 / 1.00 | A | Level at six; 14% less survival at 2 and 4 items, where the community has Soul Gem second and Ichor has The Cosmic Horror. Soul Reaver for The Cosmic Horror: +11% damage. |
| The Morrigan | Mid | 0.90 / 1.04 | 0.93 / 1.12 | A | 13% and 10% less damage at 2 and 4 items; a trade-off at six (7% less damage, 12% more survival). Polynomicon for Soul Gem: +23% damage, -10% survival. |
| Ullr | Carry | 0.92 / 1.03 | 0.74 / 1.09 | B | Ichor builds basic attacks (Lernaean Bow, Tyrfing, Riptalon, Demon Blade), the community abilities (Transcendence, Hydra's Lament, The Crusher). 15% ahead at 2 items, half the burst at six. |
| Mercury | Jungle | 0.95 / 0.99 | 1.01 / 0.96 | B | Ichor builds abilities, the community attack speed and crit (Rage, Dagger of Frenzy, Deathbringer, Devourer's Gauntlet): 16% behind at 4 items, level at six. Dagger of Frenzy for Jotunn's Revenge: +12% damage. |
| Nut | Carry | 0.93 / 0.97 | 0.97 / 0.96 | B | Ichor leans on abilities (Rod of Tahuti, Soul Gem), the community on basic attacks (The Executioner, Qin's Blade, Devourer's Gauntlet): 13% behind at 2 items, level at six. Devourer's Gauntlet for Jotunn's Revenge: +12% survival. |
| Cernunnos | Carry | 0.94 / 0.98 | 0.94 / 1.00 | B | Ichor mixes ability items (Jotunn's Revenge, Heartseeker) into a basic-attack six; the community goes full attack speed and on-hit (Devourer's Gauntlet, Dagger of Frenzy, Odysseus' Bow, The Executioner). Ichor has 30 to 35% more burst and 29 to 36% less sustained damage; 13% behind at 4 items. Devourer's Gauntlet for Jotunn's Revenge: +8% damage, +10% survival. |

## For v2

Causes A and B each cover 3 or more gods, so by Jacob's rule both are model
fixes rather than per-god notes. Devourer's Gauntlet is the narrowest place
to start: one item, three gods, and a register entry that already measured
the obvious pricing. A model fix has to be judged with `python -m
smite.calibrate` and the held-out table, not by the swap rows above, which
measure the duel only.

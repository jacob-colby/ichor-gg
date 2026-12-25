# Done criterion 2: reasons for the two new "community better" gods (2026-12-25, OB50)

An addendum to [`2026-12-community-better-reasons.md`](2026-12-community-better-reasons.md),
which states the reason for the nine community-better gods on `6849ef68`.
Two more read "community better" on the branch that rebuilds the base-kit
community six from no-aspect games (`side_by_side.noaspect_record`), run on
main at `b44a31a2` (the 2026-12-24 refresh): **Thanatos**, which the refresh
itself moved (it reads community better on main with the pooled six, and the
no-aspect six is the same six), and **Loki**, which this change moved (level on
main). The nine in the original file are still community better on this data.
**Diagnosis only**: nothing here changes a model, a weight or a verdict. This
is a dated file and is never updated.

Figures come from `viewer/public/side_by_side/<god>.json` on that branch, read
the same way as the original file: axes are Ichor over community (1.00 =
level), "weighted" is the 2/4/6-item verdict axis, "six" the six-item one, a
rank is the model's item rank for that god, and a swap is the change to
Ichor's damage / survival axes if that one community item replaced the named
Ichor item.

## Both are cause C, and both share one Ichor six

Loki and Thanatos get the same Ichor six, which Ne Zha also gets: Jotunn's
Revenge, Eye of the Storm, Pendulum Blade, The Crusher, Heartseeker, Titan's
Bane. On both, Pendulum Blade (rank 6) and Eye of the Storm (rank 5) are the
two items the community does not buy, and the community's no-aspect Jungle
players buy Hydra's Lament (rank 11) in one of their first two slots. That
puts them in the original file's cause C, **Pendulum Blade in the Jungle six**,
which now covers five gods (Aladdin, Mercury, Pele, Loki, Thanatos). By
Jacob's rule (2026-12-14) it was already a v2 model fix; this makes it the
largest of the three.

| God | Role | Weighted | Six | Cause | Reason |
|---|---|---|---|---|---|
| Thanatos | Jungle | 1.02 / 0.85 | 0.92 / 0.76 | C | Ahead on damage at 2 and 4 items (9% and 5%), but 21% less survival at 4 items and 24% at six, against the community's The Reaper and Avatar's Parashu. 865 no-aspect Jungle games. The Reaper for Pendulum Blade: +31% survival; Avatar's Parashu for Pendulum Blade: +33% damage. |
| Loki | Jungle | 0.99 / 0.95 | 1.10 / 0.94 | C | Narrow: level on damage, 5.2% less survival (the band is 5%), from the community's Barbed Carver lifesteal. 5 to 6% behind on damage at 2 and 4 items, 10% ahead at six. 743 no-aspect Jungle games. Barbed Carver for Eye of the Storm: +6% survival, -4% damage. |

Loki is a borderline call: a 0.2-point move in survival puts it back to level.
Read it as "the community's six survives slightly longer", not as a clear loss.

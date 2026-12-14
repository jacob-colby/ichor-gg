"""What a point of a stat is actually worth to a specific god. (B4/B5)

The precision problem this exists to fix, stated exactly: `god_fit_score` asked
whether an item *has* a stat, threw the magnitude away, and weighted the answer
by a role table. So an item with 5 Strength and one with 80 scored identically,
and every Mid-laner valued Intelligence the same regardless of whether their
abilities scaled 90% off it or 20%.

Both halves are now derived from the god's own scraped coefficients:

  MAGNITUDE  an item contributes its actual numbers
  PER-GOD    weighted by how much damage one more point of that stat adds to
             THIS god's kit, computed from the scaling lines the wiki prints

The arithmetic underneath is `combat`, calibrated against the game to the digit
(`data/_combat_observations.yaml`), so "damage" here means damage rather than a
weighting dressed up as one.

MEASURED RESULT, AND IT IS NEGATIVE. The plan called magnitude-aware fit "the
biggest single precision win". It is not. Every variant was measured against
`validate.compute`, the same gate that arbitrates everything else here, and
every one was worse than the presence-based fit it replaced:

    fit signal                              coverage   win-weighted
    role/kit presence (shipped)                48.4%         50.6%
    + magnitude                                44.9%         46.9%
    + per-god damage weights                   47.1%         49.2%
    + both                                     44.7%         46.9%
    B5 damage gain as the fit signal           23.6%         25.1%

So both halves ship OFF (`magnitude_fit`, `damage_fit_blend`). The code is here
because the measurement is worth keeping and because the same arithmetic is
what the draft needs; it is not here because it improved anything.

READ THAT TABLE THROUGH docs/STATE.md SECTION 1. Every row of it is
`validate.compute`, whose targets are also model inputs. `damage_fit_blend` was
swept against the leakage-free splits for the first time on 2026-08-21 and the
SIGN REVERSES: every setting from 0.05 to 0.75 beats control on both splits
(probe 38.7% -> 39.8% at 0.75), and not one paired CI excludes zero on either.
It stays at 0.0 because nothing clears the noise, not because it is harmful.
Sweep, paired CIs and core churn under `damage_fit_blend` in `_weights.yaml`.

Two explanations, both testable, neither confirmed:

  * MAGNITUDE DOUBLE-COUNTS. Fit is meant to answer "does this god want this
    kind of item". How MUCH of a stat an item carries is already priced by the
    gold model, so making fit proportional to it says the same thing twice and
    crowds out the categorical judgement fit exists to make.
  * DAMAGE GAIN CANNOT PRICE DEFENCE. As a fit signal it collapses because
    every protection and health item scores zero, so guardians and supports get
    incoherent builds. That is structural, not a tuning failure — which is why
    the number is halved rather than nudged.

The honest reading of the last row is that a damage model belongs where a
TARGET is known. `item_damage_gain` reverses the ranking of an item depending
on who you are hitting, and the base score has nobody to hit. The draft does.

WHAT THIS DELIBERATELY DOES NOT DO. It values offence only. Protections, health
and the rest add no damage, and pretending a damage model prices them would be
worse than admitting it doesn't — those keep the role table, which is what a
role table is actually good at. `blend_stat_values` is where the two meet.

KNOWN LIMITS, all inherited and all disclosed on the method page:
  * NEITHER PATH OUT OF THIS MODULE HAS A CLOCK BY DEFAULT.
    `marginal_damage_per_stat` counts one mean swing against a whole ability
    rotation and `item_damage_gain` does the same, so both mixes are
    declarations. `item_damage_gain` can be put on `combat`'s calibrated clock
    with `per_second`; it was measured on 2026-08-21 and ships off, for reasons
    that are structural rather than tunable — see the docstring there and
    register entry 12
  * item passives are prose we extract nothing from, so a passive-heavy item is
    valued at its stat line alone
  * 341 of 497 non-basic abilities carry both a rank list and a scaling line
    the parser reads (2026-11-04; 271 before the per-ability label rule); the rest
    contribute nothing here, and a god with fewer than `min_abilities` usable
    ones falls back to the role table entirely
  * damage-over-time tick counts and durations exist only as prose, so a DoT is
    counted as its listed damage once
"""
import re

from smite import combat

# "Damage: 95 | 165 | 235" and its many labelled variants (Initial Damage,
# Explosion Damage, Damage Per Tick, ...). The label is not load-bearing; what
# matters is that the line states a per-rank damage number.
_RANKS = re.compile(r"^[A-Za-z ]*Damage[A-Za-z ]*:\s*([\d.]+(?:\s*\|\s*[\d.]+)*)\s*$")
_SCALING = re.compile(r"([\d.]+)%\s+(Strength|Intelligence|Attack Damage)")

# Stats that add damage and therefore have a defensible per-point value here.
# Anything absent from this set is left to the role table on purpose.
OFFENSIVE = ("Strength", "Intelligence", "Attack Damage")


def ability_damage_components(god):
    """Every ability that states both a per-rank damage number and a scaling
    line, as `{name, ranks, scaling, damage_type, is_ultimate}`.

    An ability missing either is skipped rather than half-counted: a rank list
    with no scaling would look like a flat nuke no stat improves, which would
    drag the god's valuation toward zero for reasons that are an artefact of
    the scrape rather than the kit.

    TWO RULES, PER ABILITY. The strict rule reads the first rank line with a
    scaling line that reads `Damage Scaling:` exactly. An ability the strict
    rule reads nothing from is then read LABEL-PAIRED (`_label_paired_component`):
    its first labelled rank line (`Damage Per Tick:`, `Initial Damage:`) with
    the scaling line carrying the same label (`Damage Scaling Per Tick:`,
    `Initial Damage Scaling:`). The strict rule wins wherever it reads
    anything, so no ability it read before changes.

    History. Until 2026-11-04 the label rule was a whole-kit fallback that
    fired only when the strict rule read NOTHING on the kit — Ares, and no one
    else (model audit, PR #96, finding 5; fixed in PR #97). That left 70
    labelled abilities unread on 48 gods that parse something else, Medusa's
    Viper Shot (`Damage Scaling Per Tick:`) among them, and `build_quality`'s
    pinned Medusa example was hand-computed without it. Reading them per
    ability is the change STATE.md §5 recorded; the Medusa example was
    re-derived by hand with Viper Shot in it (`build_quality` docstring).

    A labelled DoT is still counted as its listed damage ONCE — the module's
    standing DoT limit below — so Viper Shot's 10-30 per tick enters as one
    tick per cast. An undercount, in the direction the limit already states.
    """
    out = []
    for ability in god.get("abilities") or []:
        if "Basic Attack" in (ability.get("slot") or ""):
            continue
        component = _strict_component(ability) or _label_paired_component(ability)
        if component:
            out.append(component)
    return out


def _component(ability, ranks, scaling):
    return {"name": ability.get("name"), "ranks": ranks, "scaling": scaling,
            "damage_type": ability.get("damage_type"),
            "is_ultimate": "Ultimate" in (ability.get("slot") or "")}


def _strict_component(ability):
    """The first rank line, with the line that reads `Damage Scaling:`."""
    ranks = scaling = None
    for line in ability.get("details") or []:
        line = line.strip()
        match = _RANKS.match(line)
        if match and ranks is None:
            ranks = [float(x) for x in match.group(1).split("|")]
        elif line.startswith("Damage Scaling:"):
            scaling = {stat: float(pct) / 100
                       for pct, stat in _SCALING.findall(line)}
    return _component(ability, ranks, scaling) if ranks and scaling else None


def _label_paired_component(ability):
    """An ability's FIRST labelled rank line (`Initial Damage: ...`, `Damage
    Per Tick: ...`) paired with the scaling line carrying the same label
    (`Initial Damage Scaling:`, `Damage Scaling Per Tick:`, and Aladdin's
    `Landing Damage:` / `Landing Scaling:`). Pairing by label,
    never by position, so a `Minion Damage Scaling` or `% Enemy Max Health`
    line can never be read as the god's ratio. First line, as the strict rule
    takes the first: on Ares's ultimate that is the 200 initial hit and not
    the 550 final one, an undercount in the same direction as the rule's DoT
    limit."""
    details = [line.strip() for line in ability.get("details") or []]
    scalings = {}
    for line in details:
        label, _, rest = line.partition(":")
        if label.endswith("Scaling") or "Scaling Per" in label:
            found = {stat: float(pct) / 100 for pct, stat in _SCALING.findall(rest)}
            if found:
                scalings.setdefault(label.strip(), found)
    for line in details:
        match = _RANKS.match(line)
        label = line.partition(":")[0].strip()
        if not match or "Scaling" in label:
            continue
        wanted = [label + " Scaling"]
        if label.endswith(" Per Tick"):
            wanted.append(label[:-len(" Per Tick")] + " Scaling Per Tick")
        if label.endswith(" Damage") and label != "Damage":
            # Aladdin's grammar: `Landing Damage:` with `Landing Scaling:`.
            wanted.append(label[:-len(" Damage")] + " Scaling")
        scaling = next((scalings[w] for w in wanted if w in scalings), None)
        if scaling:
            return _component(ability, [float(x) for x in match.group(1).split("|")],
                              scaling)
    return None


def marginal_damage_per_stat(god, rank=1):
    """`{stat: extra raw damage from one more point}` for this god's kit.

    Pure coefficient arithmetic: one more point of Strength adds its scaling
    ratio to every ability that scales on Strength, plus the basic attack's
    own ratio. No rank values enter — a flat nuke does not change what a point
    of a stat is worth, only what the ability is worth.

    The basic attack counts once at the chain's mean multiplier. Its
    multipliers apply to swing time as well as damage, so the mean is the
    honest per-swing figure rather than the first hit.
    """
    values = {}
    for component in ability_damage_components(god):
        for stat, ratio in component["scaling"].items():
            values[stat] = values.get(stat, 0.0) + ratio

    chain = combat.attack_chain_multipliers(god)
    mean_swing = sum(chain) / len(chain) if chain else 1.0
    basic = _basic_attack_scaling(god)
    for stat, ratio in basic.items():
        values[stat] = values.get(stat, 0.0) + ratio * mean_swing
    return values


def _basic_attack_scaling(god):
    """The god's own basic-attack ratios, or the roster default."""
    for ability in god.get("abilities") or []:
        if "Basic Attack" not in (ability.get("slot") or ""):
            continue
        for line in ability.get("details") or []:
            if line.strip().startswith("Damage Scaling:"):
                found = {stat: float(pct) / 100
                         for pct, stat in _SCALING.findall(line)}
                if found:
                    return found
    return dict(combat.DEFAULT_ATTACK_SCALING)


def usable_ability_count(god):
    return len(ability_damage_components(god))


def stat_weights(god, min_abilities=2):
    """Per-god offensive stat weights in [0,1], normalised to the largest.

    Returns `{}` when the god's kit did not parse well enough to support a
    valuation. That was 13 of 87 gods, then 10 (labelled kits — Anubis,
    Artemis, Atlas, Horus, Ne Zha, Nut, Rama, Sun Wukong, The Morrigan,
    Aladdin) until the label rule went per-ability on 2026-11-04; it is none
    on that day's roster. An empty dict means "use the role table", which is
    an honest fallback rather than a fabricated profile.
    """
    if usable_ability_count(god) < min_abilities:
        return {}
    raw = marginal_damage_per_stat(god)
    offensive = {s: v for s, v in raw.items() if s in OFFENSIVE and v > 0}
    if not offensive:
        return {}
    top = max(offensive.values())
    return {s: v / top for s, v in offensive.items()}


ATTACK_DAMAGE_KEY = "Attack Damage"


def attack_damage_fit(god, role_map, strength=1.0, min_abilities=2):
    """Give the fit map an Attack Damage column, from the god's own scaling.

    THE FIT MAP HAS NO SUCH COLUMN AT ALL. The `role_stats` table in
    `_weights.yaml` — read by `scoring._role_stat_map` — names Attack Speed,
    Critical Chance, Strength, Intelligence, Penetration, Cooldown Rate and the
    defensive stats, and `kit.kit_stat_overlay` emits those same six offensive
    keys. Neither ever says "Attack Damage", so the merged role+kit map scores
    it at exactly 0.0 on **89 of 89 gods**, while `stat_weights` measures it
    NON-ZERO on all 78 gods whose kit parses. It is not a low weight that could be argued
    about; it is an absent column, and this is the only thing in the repo that
    fills it.

    That is the fit-side twin of the hole §3 of docs/STATE.md closed on the
    damage side (`item_damage_gain` skipped the Basic Attack slot, so Attack
    Damage bought no modelled damage either). The same stat was missing from
    both halves of the model for the same reason — every source we scrape
    describes basic attacks somewhere other than where the code was reading.

    `strength` is a pure scale, because the value it blends against is zero:
    `(1 - s) * 0 + s * w * ref`. So there is no prior here to trade off against
    the measurement, and 1.0 means "the measurement, on the fit map's own
    scale" rather than a tuned argmax — the metric is flat from 0.75 to 2.0.

    THE COLUMN IS CREDITED BUT NOT CHARGED, which is not a detail. `fit` is
    normalised by the sum of the map, so injecting a column the ordinary way
    shrinks the stat term of every item that does not carry the stat — -12.5%
    over 10,065 (god, item) pairs against +48.7% for the 702 that do. That is a
    pool-wide re-weighting rather than this measurement, it silently promotes
    the flat tag bonuses that are added after normalisation, and in Joust and
    Arena — where those bonuses reach +0.30 — it pulled 43 anti-heal items into
    cores. `scoring.score_god_items` therefore passes this key in
    `denom_exclude`; see `scoring.god_fit_score` for the full argument.

    Sweep, paired CIs, core churn and the Joust/Arena sweeps under
    `attack_damage_fit` in `_weights.yaml`.
    """
    if strength <= 0:
        return dict(role_map)
    weight = stat_weights(god, min_abilities).get(ATTACK_DAMAGE_KEY, 0.0)
    if weight <= 0:
        return dict(role_map)
    # Same commensurability argument as `blend_stat_values`: the measured
    # weight is normalised to the god's own top stat, so it has to be put on
    # the fit map's scale before it can compete with one.
    reference = max(role_map.values()) if role_map else 1.0
    current = role_map.get(ATTACK_DAMAGE_KEY, 0.0)
    out = dict(role_map)
    out[ATTACK_DAMAGE_KEY] = (1 - min(strength, 1.0)) * current + strength * weight * reference
    return out


def blend_stat_values(god, role_map, blend=0.5, min_abilities=2):
    """Role table with the god's measured offensive weights blended over it.

    Offensive stats move toward what this god's coefficients actually say;
    everything else — protections, health, cooldown rate — keeps its role
    weight untouched, because no part of this module can price a stat that
    adds no damage.

    `blend` 0 is the old behaviour exactly, 1 ignores the role table for
    offensive stats.

    ATTACK DAMAGE IS EXCLUDED HERE — `attack_damage_fit` owns it. Measured
    2026-08-21, this knob decomposes into two halves that do opposite things,
    and reporting them as one number hid both: the Attack-Damage column is the
    whole of the gain, and the Strength/Intelligence remainder left behind is
    the null this docstring used to describe. Splitting them also removes the
    double-count that having both flags on would otherwise produce.

    ITS OWN NORMALISATION IS THE REASON IT LOOKED HARMFUL AT FULL STRENGTH.
    "Everything else keeps its role weight untouched" is true of the VALUES and
    false of the COMPARISON: `reference` is the largest weight in the whole
    role map, which for a tank or a support is a PROTECTION, so blending
    promotes every offensive stat toward it while defence stands still. Mean
    offensive fit mass at blend 0.75 goes +30% for a damage god and **+71% for
    a tank or support**, and defensive stats then walk out of cores — net
    −1535 points of Health/Protection across the moved cores at 0.75 and −4125
    at 1.00, which is where coverage turned back down. Scaling by the largest
    OFFENSIVE role weight instead removes the turn-down entirely (probe 38.9%
    → 40.0%, best 39.4% → 40.1% at blend 1.00, defensive flow −4125 → −1150).
    That variant is measured and NOT shipped, because with Attack Damage carved
    out there is no longer a gain for it to protect; it is recorded so the next
    attempt starts from the fixed arithmetic rather than rediscovering this.
    """
    measured = stat_weights(god, min_abilities)
    if not measured or blend <= 0:
        return dict(role_map)

    out = dict(role_map)
    for stat, weight in measured.items():
        if stat == ATTACK_DAMAGE_KEY:
            continue
        current = role_map.get(stat, 0.0)
        # Scale the measured weight to the role map's own magnitude so the two
        # remain commensurable — this is a re-weighting, not a re-scaling.
        reference = max(role_map.values()) if role_map else 1.0
        out[stat] = (1 - blend) * current + blend * (weight * reference)
    return out


def item_damage_gain(god, item, target_protection, level=1, rank_index=0,
                     per_second=False):
    """B5: extra damage this item buys against a target, over one ability
    rotation plus one basic attack — or per SECOND, with `per_second`.

    The number a build comparison actually wants. Penetration is valued
    correctly against a high-protection target and barely at all against a
    squishy one; raw power is the other way round. A per-stat weighting cannot
    express that at all, because the answer depends on who you are hitting.

    THE BASIC ATTACK IS PART OF THE ROTATION (2026-08-21). It was not, and the
    omission was structural rather than incidental: `ability_damage_components`
    opens by skipping the Basic Attack slot, so every stat that only reaches a
    basic attack contributed exactly zero to the one damage path that reaches a
    recommendation. That is 12 Attack Damage items and 10 Critical Chance items
    scoring 0.0 by construction, on a roster where 84 of 89 basic attacks scale
    100% off Attack Damage. Medusa is the worked case: a Carry whose community
    build is Tyrfing / Odysseus' Bow / Silverbranch Bow / Riptalon /
    The Executioner / Manchu Bow, three of which carry Attack Damage and were
    unpriced here.

    THE UNIT IS A CHOICE AND `per_second` IS IT. One rotation and one swing are
    both natural units and neither converts to the other without a clock, so
    with `per_second` False the ratio below is 1:1 BY DECLARATION and every
    consequence of the ratio — how an attack-speed item compares to a cooldown
    item — is unmodelled. With it True each channel gets its own clock:
    ability damage x `combat.casts_per_second` off the scraped cooldown, basic
    damage x `combat.attacks_per_second` off the scraped base attack speed.
    Attack Speed (34 items) and Cooldown Rate (34 items) buy modelled damage
    for the first time anywhere in this repo, and the mix stops being a
    declaration.

    Per gold was the third candidate and is refused. `efficiency` IS the
    per-gold model, and `build_index._god_item_damage` normalises each column
    against its own best item anyway, so dividing by cost would re-inject the
    gold model into the one signal whose job is to say something gold cannot.

    PER SECOND HAS A KNOWN BIAS AND IT IS NOT A TUNING PROBLEM. It lets a god
    cast every ability off cooldown AND swing at full rate in the same second.
    Nothing here has cast times, so neither channel is charged for the other's,
    and the share of marginal power landing in the basic attack goes (median,
    by role, measured 2026-08-21 on the god's own damage stat):

        role      per rotation   per second
        Carry           34.2%        89.3%
        Jungle          35.1%        92.5%
        Solo            32.6%        90.2%
        Support         19.0%        78.8%
        Mid             11.7%        60.5%

    89% for a Carry is the thing this was built for. **Ymir at 61% basic
    attacks and Agni at 71% are the reductio** — the clock is right and the
    uptime assumption is wrong. Correcting it needs a per-god casting/swinging
    time-share that no source this repo has can supply, and inventing one would
    put an unsourced constant in the module whose whole discipline is that
    constants carry evidence tiers. So the bias is disclosed rather than
    patched, and it is why the switch is a switch. See `damage_per_second` in
    `_weights.yaml` for what it measured.

    The swing is taken at the chain's MEAN multiplier, for the reason
    `marginal_damage_per_stat` takes it there: the multipliers apply to swing
    time as well as damage, so the mean is the honest per-swing figure and the
    sum would hand a three-hit-chain god 3x the basic-attack weight of a
    single-swing god for a chain that also takes 3x as long.

    Critical Chance enters here and only here. It multiplies the whole swing,
    base Attack Power included, so it is the one term whose value depends on
    `level` — which is why `level` finally reaches the arithmetic instead of
    being an accepted-and-ignored argument.

    Returns 0.0 for a god whose kit did not parse — never a fabricated figure.
    The guard is on the ABILITIES still, so exactly the same gods get a figure
    as before; a basic-attack-only valuation for a god whose kit we could not
    read would be a new claim, not a better one.
    """
    components = ability_damage_components(god)
    if not components:
        return 0.0
    if per_second:
        components = [c for c in components if _base_cooldown(god, c, rank_index)]
        if not components:
            return 0.0

    stats = _item_stats(item)
    flat_pen = stats.get("Penetration", 0.0)
    pct_pen = stats.get("Penetration %", 0.0) / 100.0
    cdr = stats.get("Cooldown Rate", 0.0) if per_second else 0.0

    before = after = 0.0
    for component in components:
        rank = component["ranks"][min(rank_index, len(component["ranks"]) - 1)]
        base = combat.ability_damage(rank, component["scaling"], {})
        gained = combat.ability_damage(rank, component["scaling"], stats)
        hit_before = combat.damage_dealt(base, target_protection)
        hit_after = combat.damage_dealt(gained, target_protection,
                                        flat_pen=flat_pen, pct_pen=pct_pen)
        if per_second:
            cooldown = _base_cooldown(god, component, rank_index)
            hit_before *= combat.casts_per_second(cooldown)
            hit_after *= combat.casts_per_second(cooldown, cdr)
        before += hit_before
        after += hit_after

    base_hit, gained_hit = _basic_attack_pair(god, stats, level)
    crit = min(stats.get("Critical Chance %", 0.0), 100.0) / 100.0
    if per_second:
        rate = _base_attack_speed(god)
        before += combat.attack_dps(base_hit, target_protection, rate)
        after += combat.attack_dps(gained_hit, target_protection, rate,
                                   attack_speed_bonus=stats.get("Attack Speed %", 0.0),
                                   crit_chance=crit,
                                   flat_pen=flat_pen, pct_pen=pct_pen)
    else:
        before += combat.expected_attack_damage(base_hit, target_protection)
        after += combat.expected_attack_damage(gained_hit, target_protection,
                                               crit_chance=crit,
                                               flat_pen=flat_pen, pct_pen=pct_pen)
    return after - before


def basic_attack_shares(god, rank_index=0):
    """`{"rotation": share, "per_second": share}` of a point of the god's own
    damage stat landing in the basic attack, or None for an unparsed kit.

    Register 4.12's discriminator. Item-free coefficient arithmetic, so no
    pricing flag reaches it. Both readings carry an assumption and they point
    opposite ways: "rotation" counts one swing per full rotation, and
    "per_second" gives both channels full uptime at once, which is the very
    assumption the clock is accused of.
    """
    components = ability_damage_components(god)
    if not components:
        return None
    stat = "Strength" if str(god.get("damage_type", "")).lower().startswith("phys") else "Intelligence"
    chain = combat.attack_chain_multipliers(god)
    swing = sum(chain) / len(chain) if chain else 1.0
    basic = _basic_attack_scaling(god).get(stat, 0.0) * swing
    per_rotation = sum(c["scaling"].get(stat, 0.0) for c in components)
    per_second = 0.0
    for component in components:
        cooldown = _base_cooldown(god, component, rank_index)
        if cooldown:
            per_second += component["scaling"].get(stat, 0.0) * combat.casts_per_second(cooldown)
    swings = basic * _base_attack_speed(god)
    if not (basic + per_rotation) or not (swings + per_second):
        return None
    return {"rotation": basic / (basic + per_rotation), "per_second": swings / (swings + per_second)}


def power_shares_per_second(god, rank_index=0):
    """`{"Strength": share, "Intelligence": share}` of a point of power landing
    per second, basic attack included, or None for an unparsed kit.

    The `per_second` reading of `basic_attack_shares`, split by stat instead of
    by channel: every ability at its own casts per second off its scraped
    cooldown, plus the basic attack at the god's base attack speed and the
    chain's mean multiplier. The basic attack carries 100% Strength + 20%
    Intelligence on every god on the roster (SMITE 2 unified it), which is why
    a kit-only read can call a hunter a hybrid scaler: Hou Yi's ABILITIES take
    51% of their scaling off Intelligence, but at one swing a second his
    damage does 22%.

    It is the reading that gives both channels full uptime at once, and
    `item_damage_gain` notes that over-weights the basic channel. Used only in
    the Intelligence direction of `scoring.off_type_share` (physical gods),
    where it decides one thing: whether off-type items are admitted at all.
    Item-free coefficient arithmetic, so no pricing flag reaches it."""
    components = ability_damage_components(god)
    if not components:
        return None
    totals = {"Strength": 0.0, "Intelligence": 0.0}
    for component in components:
        cooldown = _base_cooldown(god, component, rank_index)
        if not cooldown:
            continue
        rate = combat.casts_per_second(cooldown)
        for stat in totals:
            totals[stat] += component["scaling"].get(stat, 0.0) * rate
    chain = combat.attack_chain_multipliers(god)
    swing = sum(chain) / len(chain) if chain else 1.0
    basic = _basic_attack_scaling(god)
    speed = _base_attack_speed(god)
    for stat in totals:
        totals[stat] += basic.get(stat, 0.0) * swing * speed
    whole = sum(totals.values())
    if not whole:
        return None
    return {stat: v / whole for stat, v in totals.items()}


def _base_cooldown(god, component, rank_index=0):
    """The scraped cooldown of the ability a component came from, or None.

    241 of the 253 abilities that already carry a damage component also carry
    a cooldown; the other 12 are dropped from the per-second valuation rather
    than imputed, which is the same rule `ability_damage_components` applies to
    an ability missing its scaling line. Nine gods lose an ability that way and
    none loses all of them. `before` and `after` walk the same filtered list,
    so the delta is never taken across two different kits.
    """
    for ability in god.get("abilities") or []:
        if ability.get("name") != component["name"]:
            continue
        cooldowns = ability.get("cooldown") or []
        if not cooldowns:
            return None
        return float(cooldowns[min(rank_index, len(cooldowns) - 1)]) or None
    return None


def _base_attack_speed(god):
    """The god's scraped base attack speed, WITHOUT per-level growth.

    The roster's `attack_speed.per_level` reads 1.4 for 49 gods, which cannot
    be a flat rate — that would be 27 swings a second at level 20 — so it is
    a percentage. "Cannot be anything else" is an inference and not a source,
    and applying it would scale the basic channel up against the ability
    channel by ~27% at level 20. That channel is the one `item_damage_gain`
    already over-weights (see the uptime note there), so the conservative read
    is the one taken: base only.
    """
    return float((god.get("base_stats") or {}).get("attack_speed", {}).get("base") or 1.0)


def _basic_attack_pair(god, stats, level):
    """One mean-multiplier swing before and after the item, raw."""
    attack_power = combat.god_attack_power(god, level)
    scaling = _basic_attack_scaling(god)
    chain = combat.attack_chain_multipliers(god)
    mean_swing = sum(chain) / len(chain) if chain else 1.0
    return (combat.attack_damage(attack_power, scaling, {}, mean_swing),
            combat.attack_damage(attack_power, scaling, stats, mean_swing))


def _item_stats(item):
    """`{stat: magnitude}` with percent columns kept distinct, matching the
    gold model's own view of an item — flat and percent Penetration are
    different goods and must not be summed."""
    from smite import efficiency
    return efficiency.item_stat_values(item)

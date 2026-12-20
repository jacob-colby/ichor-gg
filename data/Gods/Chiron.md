---
type: smite-god
name: Chiron
pantheon: Greek
role: Carry
specializations:
- Sharpshooter
- Nuker
damage_type: physical
release_date: January 27, 2026
base_stats:
  health:
    base: 569.48
    per_level: 86.48
  health_regen:
    base: 1.94
    per_level: 0.22
  mana:
    base: 322.62
    per_level: 48.3
  mana_regen:
    base: 1.45
    per_level: 0.12
  physical_prot:
    base: 18.76
    per_level: 2.76
  magical_prot:
    base: 25.3
    per_level: 1.38
  attack_speed:
    base: 1.0
    per_level: 1.51
  attack_power:
    base: 44.4
    per_level: 2.4
  move_speed:
    base: 381.0
    per_level: 0.0
abilities:
- slot: Basic Attack
  name: Chiron Basic Attack
  details:
  - Projectile stops on first target hit, and does not pass through walls
  - 'Damage Scaling: 100% Strength + 20% Intelligence + 100% Attack Damage'
  - 'Range: 8.8 meters'
  - 'Radius: 0.48 meters'
  detail_kinds:
  - null
  - physical
  - mechanic
  - mechanic
  damage_type: physical
  description: Fire a projectile that deals Physical Damage to the first enemy hit
- slot: Passive
  name: Herbal Medicine
  details:
  - Healed allies also gain Strength and Intelligence for a duration
  - Heal applies 5 times over 5 seconds
  - Poultices prioritize the allied god with the lowest Health in range
  - If no injured allied gods are nearby, a charge will not be consumed
  - 'Heal: 20 + 4 Per Level'
  - 'Strength: 5 + 1 Per Level'
  - 'Intelligence: 10 + 1.5 Per Level'
  - 'Buff Duration: 5 seconds'
  - 'Radius: 4.8 meters'
  detail_kinds:
  - heal
  - heal
  - null
  - null
  - heal
  - buff
  - buff
  - buff
  - mechanic
  description: Gain a charge every 12 seconds. Using an ability consumes a charge
    to throw a poultice to an injured allied god, applying a Heal over time
- slot: 1st Ability
  name: Training Exercise
  cooldown:
  - 13.0
  cost:
  - 55.0
  - 60.0
  - 65.0
  - 70.0
  - 75.0
  details:
  - 'Damage: 100 | 150 | 200 | 250 | 300'
  - 'Damage Scaling: 80% Strength'
  - 'CC Immunity Duration: 0.5 seconds'
  - 'Range: 8.8 meters'
  - 'Radius: 2.8 meters'
  - 'Cooldown: 13 seconds'
  - 'Cost: 55 | 60 | 65 | 70 | 75 mana'
  detail_kinds:
  - physical
  - physical
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  damage_type: physical
  description: Area Damage and Cleanse Deploy a constellation that grants CC Immunity
    to allies in the area. After a 1 second delay, it explodes dealing Physical Damage
    to all enemies in the area
- slot: 2nd Ability
  name: Masterful Shot
  cooldown:
  - 15.0
  cost:
  - 65.0
  details:
  - 'If you have at least 250 Strength, after hitting an enemy god with Mastery Shot,
    you can fire a second larger arrow in a targeted area, dealing Physical Damage,
    plus bonus damage per god initially hit, up to 4 targets (Note: Despite the tooltip,
    hitting more than 4 targets continues scaling the damage)'
  - If you have at least 2.5 Attack Speed, Masterful Shot becomes Masterful Flurry,
    quickly firing 3 arrows with reduced scaling at each Marked enemy god. Each arrow
    procs Attack Item Effects and increases Chiron's Attack Damage
  - Both ability modifiers can be active at once
  - This ability cannot be activated unless an enemy has a mark
  - 'Damage: 55 | 100 | 145 | 195 | 240'
  - 'Damage Scaling: 70% Strength'
  - 'Refire Damage: 55 | 100 | 145 | 195 | 240'
  - 'Refire Damage Scaling: 70% Strength + 15% Per Masterful Shot Target Hit'
  - 'Flurry Damage: 27.5% Strength + 45% Attack Damage'
  - 'Physical Protection Reduction: 10%'
  - 'Debuff Duration: 3.5 seconds'
  - 'Slow: 25 | 27.5 | 30 | 32.5 | 35%'
  - 'Slow Duration: 2 seconds'
  - 'Attack Damage Buff: 8 | 11 | 14 | 17 | 20'
  - 'Max Buff Stacks: 5'
  - 'Buff Duration: 5 seconds'
  - 'Cooldown: 15 seconds'
  - 'Cost: 65 mana'
  detail_kinds:
  - physical
  - physical
  - null
  - null
  - physical
  - physical
  - physical
  - physical
  - physical
  - debuff
  - debuff
  - slow
  - slow
  - buff
  - buff
  - buff
  - mechanic
  - mechanic
  damage_type: physical
  description: 'If you have at least 250 Strength, after hitting an enemy god with
    Mastery Shot, you can fire a second larger arrow in a targeted area, dealing Physical
    Damage , plus bonus damage per god initially hit, up to 4 targets (Note: Despite
    the tooltip, hitting more than 4 targets continues scaling the damage) If you
    have at least 2.5 Attack Speed, becomes Masterful Flurry, quickly firing 3 arrows
    with reduced scaling at each Marked enemy god. Each arrow procs Attack Item Effects
    and increases Chiron''s Attack Damage Apply Target Mark when you damage enemies
    with your Attacks or abilities, reducing their Physical Protections . Activating
    this ability fires seeking arrows toward all marked targets, dealing Physical
    Damage and Slowing them Refire Refire + 15% Per Target Hit'
- slot: 3rd Ability
  name: Giddyup!
  cooldown:
  - 16.0
  cost:
  - 70.0
  details:
  - You are displacement Immune while Dashing
  - You gain Strength for the duration of the Dash
  - You can fire Attacks and Masterful Shot while Dashing
  - 'Damage: 75 | 105 | 135 | 165 | 195'
  - 'Damage Scaling: 50% Strength'
  - 'Strength: 10 | 20 | 30 | 40 | 50'
  - 'Cooldown: 16 seconds'
  - 'Cost: 70 mana'
  detail_kinds:
  - mechanic
  - buff
  - null
  - physical
  - physical
  - buff
  - mechanic
  - mechanic
  damage_type: physical
  description: Dash forward, dealing Physical Damage to enemies, Knocking Up non-god
    enemies, and Knocking Back enemy gods
- slot: Ultimate
  name: Centaurus
  cooldown:
  - 90.0
  cost:
  - 55.0
  - 60.0
  - 65.0
  - 70.0
  - 75.0
  details:
  - If you would be killed while channeling this ability, you do not die until you
    run out of time or shots
  - If you would have died but killed an enemy with this ability, you are Healed for
    health equal to the damage dealt instead
  - You can fire Masterful Shot while channeling this ability
  - This ability passes through and damages all enemies, and passes through walls
  - 'Damage: 130 | 175 | 220 | 265 | 310'
  - 'Damage Scaling: 65% Strength'
  - 'Self Slow: 40%'
  - 'Range: 19.2 meters'
  - 'Radius: 0.96 meters'
  - 'Cooldown: 90 seconds'
  - 'Cost: 55 | 60 | 65 | 70 | 75 mana'
  detail_kinds:
  - null
  - heal
  - null
  - null
  - physical
  - physical
  - slow
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  damage_type: physical
  description: Transform into a constellation, reducing Movement Speed , but gaining
    the ability to fire three long distance arrows, dealing Physical Damage to all
    enemies hit
aspects:
- name: Aspect of the Heroic Tutor
  kit_changes: Target Mark now only applies to one target, and you passively copy
    10% of damage done to that target, dealing it again as Physical Damage. Target
    Mark can no longer apply to lane minions. Training Exercise boosts Allies' Strength
    and Intelligence when it hits or cleanses them. Centaurus has no Strength scaling,
    but slows enemies, and when it hits allies, grants them Attack Speed, Shield and
    applies Herbal Medicine's buff.
source_url: https://wiki.smite2.com/w/Chiron
last_verified: '2026-12-20'
---
<!-- WIKI:START -->
- Chiron Basic Attack
- Herbal Medicine
- Training Exercise
- Masterful Shot
- Giddyup!
- Centaurus
<!-- WIKI:END -->

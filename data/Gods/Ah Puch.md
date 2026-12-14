---
type: smite-god
name: Ah Puch
pantheon: Maya
role: Mid
specializations:
- Nuker
- Burst Damage
- Area Control
damage_type: magical
release_date: May 19, 2026
base_stats:
  health:
    base: 619.0
    per_level: 94.0
  health_regen:
    base: 1.82
    per_level: 0.2
  mana:
    base: 320.0
    per_level: 45.37
  mana_regen:
    base: 1.56
    per_level: 0.12
  physical_prot:
    base: 19.2
    per_level: 3.24
  magical_prot:
    base: 27.7
    per_level: 1.73
  attack_speed:
    base: 0.96
    per_level: 1.4
  attack_power:
    base: 44.0
    per_level: 2.21
  move_speed:
    base: 370.0
    per_level: 0.0
abilities:
- slot: Basic Attack
  name: Ah Puch Basic Attack
  details:
  - Projectile stops on first target hit, and does not pass through walls
  - 'Damage Scaling: 100% Strength + 20% Intelligence + 100% Attack Damage'
  - 'Range: 8.8 meters'
  - 'Radius: 0.48 meters'
  detail_kinds:
  - null
  - magical
  - mechanic
  - mechanic
  damage_type: magical
  description: Fire a projectile that deals Magical Damage to the first enemy hit
- slot: Passive
  name: Hollow Ground
  details:
  - Enemy gods and the Fire Giant can destroy corpses with 2 Attacks
  - You can have up to 6 corpses; placing more removes the oldest
  - Corpses last up to 45 seconds
  - 'Cooldown Reduction: 1 second'
  - 'Max Health Restore: 3%'
  - 'Max Mana Restore: 3%'
  detail_kinds:
  - null
  - null
  - null
  - buff
  - buff
  - buff
  description: Exhume decaying corpses at will. When you walk over a decaying corpse,
    reduce the Cooldown of Undead Surge and Corpse Explosion , and restore a portion
    of your max Health and Mana
- slot: 1st Ability
  name: Undead Surge
  cooldown:
  - 11.0
  cost:
  - 60.0
  - 65.0
  - 70.0
  - 75.0
  - 80.0
  details:
  - Reduces enemy Healing
  - Corpses explode on contact, at max range, or when reactivating Undead Surge
  - Corpses collapse after exploding and remain behind
  - This ability stops on first target hit, and does not pass through walls
  - 'Damage: 90 | 110 | 130 | 150 | 170'
  - 'Damage Scaling: 35% Intelligence'
  - 'Slow: 20 | 25 | 30 | 35 | 40%'
  - 'Slow Duration: 2 seconds'
  - 'Healing Reduction: -40%'
  - 'Healing Reduction Duration: 5 seconds'
  - 'Range: 9.6 meters'
  - 'Radius: 3.2 meters'
  - 'Cooldown: 11 seconds'
  - 'Cost: 60 | 65 | 70 | 75 | 80 mana'
  detail_kinds:
  - debuff
  - null
  - null
  - null
  - magical
  - magical
  - slow
  - slow
  - debuff
  - debuff
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  damage_type: magical
  description: Corpses explode on contact, at max range, or when reactivating Raise
    two decaying corpses from the underworld that surge forward, dealing Magical Damage
    . Enemies hit are Slowed and have Reduced Healing for a duration
- slot: 2nd Ability
  name: Corpse Explosion
  cooldown:
  - 8.0
  cost:
  - 60.0
  details:
  - Any corpses in the area detonate, dealing additional Magical Damage
  - 'Damage: 60 | 70 | 80 | 90 | 100'
  - 'Damage Scaling: 35% Intelligence'
  - 'Corpse Damage: 55 | 80 | 105 | 130 | 155'
  - 'Corpse Damage Scaling: 30% Intelligence'
  - 'Range: 8.8 meters'
  - 'Radius: 3.2 meters'
  - 'Cooldown: 8 seconds'
  - 'Cost: 60 mana'
  detail_kinds:
  - magical
  - magical
  - magical
  - magical
  - magical
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  damage_type: magical
  description: Cause the target area to explode, dealing Magical Damage
- slot: 3rd Ability
  name: Fleeting Breath
  cooldown:
  - 10.0
  cost:
  - 60.0
  - 65.0
  - 70.0
  - 75.0
  - 80.0
  details:
  - Enemies that Heal while affected by miasma take bonus Magical Damage and are Stunned
    at the end of its effect
  - The corpse falls to the ground and remains behind
  - 'Tick Damage: 24 | 32 | 40 | 48 | 56'
  - 'Tick Damage Scaling: 16% Intelligence'
  - 'Bonus Damage: 65 | 120 | 175 | 230 | 285'
  - 'Bonus Damage Scaling: 50% Intelligence'
  - 'Debuff Duration: 4 seconds'
  - 'Stun Duration: 1.5 seconds'
  - 'Range: 8.8 meters'
  - 'Radius: 2.08 meters'
  - 'Cooldown: 10 seconds'
  - 'Cost: 60 | 65 | 70 | 75 | 80 mana'
  detail_kinds:
  - heal
  - null
  - magical
  - magical
  - magical
  - magical
  - debuff
  - stun
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  description: Throw a charm from the underworld that awakens a decaying corpse, applying
    miasma to enemies in an area, dealing Magical Damage over time
- slot: Ultimate
  name: Empty the Crypts
  cooldown:
  - 110.0
  cost:
  - 60.0
  - 65.0
  - 70.0
  - 75.0
  - 80.0
  details:
  - Each tick applies stacking Healing Reduction and Damage Dealt Reduction (stacks
    refresh)
  - After casting this ability, your next 3 Attacks also launch zombies that leave
    decaying corpses behind
  - 'Damage Per Tick: 50 | 55 | 60 | 65 | 70'
  - 'Damage Scaling Per Tick: 20% Intelligence'
  - 'Healing Reduction: 25% per stack'
  - 'Damage Dealt Reduction: 3% per stack'
  - 'Debuff Duration: 5 seconds'
  - 'Max Stacks: 3'
  - 'Range: 12 meters'
  - 'Width: 16 meters'
  - 'Cooldown: 110 seconds'
  - 'Cost: 60 | 65 | 70 | 75 | 80 mana'
  detail_kinds:
  - debuff
  - null
  - magical
  - magical
  - debuff
  - debuff
  - debuff
  - debuff
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  damage_type: magical
  description: Unleash a field of spirits in front of you for 6s. Enemies inside the
    field take Magical Damage every 0.5s
aspects:
- name: Aspect of the Death March
  kit_changes: Each decaying corpse you walk over reduces the Cooldown of Fleeting
    Breath instead of the Cooldown of Corpse Explosion. Corpse Explosion becomes Wraith
    Call, which haunts enemy gods dealing bonus damage and significantly debuffing
    targets on ability hits. Empty The Crypts deals less damage per tick but Slows
    haunted enemy gods inside the field.
source_url: https://wiki.smite2.com/w/Ah_Puch
last_verified: '2026-12-10'
---
<!-- WIKI:START -->
- Ah Puch Basic Attack
- Hollow Ground
- Undead Surge
- Corpse Explosion
- Fleeting Breath
- Empty the Crypts
<!-- WIKI:END -->

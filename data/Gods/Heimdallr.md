---
type: smite-god
name: Heimdallr
pantheon: Norse
role: Carry
specializations:
- Utility
- Constant Damage
damage_type: physical
release_date: December 1, 2026
base_stats:
  health:
    base: 611.5
    per_level: 86.48
  health_regen:
    base: 1.7
    per_level: 0.2
  mana:
    base: 323.0
    per_level: 48.26
  mana_regen:
    base: 1.45
    per_level: 0.12
  physical_prot:
    base: 18.8
    per_level: 2.76
  magical_prot:
    base: 25.3
    per_level: 1.38
  attack_speed:
    base: 0.96
    per_level: 1.4
  attack_power:
    base: 41.0
    per_level: 2.79
  move_speed:
    base: 370.0
    per_level: 0.0
abilities:
- slot: Basic Attack
  name: Heimdallr Basic Attack
  details:
  - Projectile stops on first target hit, and does not pass through walls
  - Has a 3 hit chain. Attacks in order of 1.25, 1.25, 1.5x damage and swing time.
    First 2 hits cleave
  - 'Damage Scaling: 100% Strength + 20% Intelligence + 100% Attack Damage'
  - 'Range: 8.8 meters'
  - 'Radius: 0.48 meters'
  detail_kinds:
  - null
  - null
  - physical
  - mechanic
  - mechanic
  damage_type: physical
  description: Fire a projectile that deals Physical Damage to the first enemy hit
- slot: Passive
  name: The Vigilant
  details:
  - When an enemy god leaves your vision, you keep seeing them for a short time, even
    if they are Stealthed
  - 'Strength Per Stack: +5%'
  - 'Attack Damage Per Stack: +5%'
  - 'Max Buff Stacks: 5'
  - 'Lingering Vision Duration: 6 seconds'
  detail_kinds:
  - buff
  - buff
  - buff
  - buff
  - mechanic
  description: Each enemy god you have vision of grants you Strength from items and
    Attack Damage . Additionally, Heimdallr's Critical Strikes only deal 50% bonus
    damage
- slot: 1st Ability
  name: Piercing Sight
  cooldown:
  - 12.0
  cost:
  - 50.0
  - 55.0
  - 60.0
  - 65.0
  - 70.0
  details:
  - This ability always deploys 8.8 meters in front of you
  - Each enemy god the sword reveals doubles the Strength and Attack Damage they grant
    you from The Vigilant
  - Cooldown starts when you call the sword down or when the reactivation window ends
  - Enemies see a warning where the sword will land
  - 'Damage: 100 | 155 | 210 | 265 | 320'
  - 'Damage Scaling: 95% Strength'
  - 'Maximum Deploy Time: 10 seconds'
  - 'Vision Radius: 12.8 meters'
  - 'Landing Radius: 2.4 meters'
  - 'Cooldown: 12 seconds'
  - 'Cost: 50 | 55 | 60 | 65 | 70 mana'
  detail_kinds:
  - null
  - buff
  - null
  - null
  - physical
  - physical
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  damage_type: physical
  description: Throw your sword high above a target location, where it Reveals nearby
    enemies. Reactivate to call it down to a target location, dealing Physical Damage
    to enemies where it lands
- slot: 2nd Ability
  name: Gjallarhorn
  cooldown:
  - 14.0
  cost:
  - 60.0
  - 65.0
  - 70.0
  - 75.0
  - 80.0
  details:
  - This is a channeled ability
  - Completing the channel also deals Physical Damage to enemies in front of you
  - While channeling, you are Displacement Immune and Slowed
  - This ability hits 0.8 meters behind you, making the actual range 9.6 meters
  - You can cancel this ability at any time
  - 'Damage Per Tick: 10 | 20 | 30 | 40 | 50'
  - 'Damage Scaling Per Tick: 30% Strength'
  - 'Final Blast Damage: 50 | 90 | 130 | 170 | 210'
  - 'Final Blast Damage Scaling: 60% Strength'
  - 'Full Channel Damage: 30 | 50 | 70 | 90 | 110'
  - 'Full Channel Damage Scaling: 30% Strength'
  - 'Slow: 15 | 17.5 | 20 | 22.5 | 25%'
  - 'Slow Duration: 1.5 seconds'
  - 'Self Slow: 7.5%'
  - 'Range: 8.8 meters'
  - 'Cone Angle: 60 degrees'
  - 'Knockback Radius: 3.2 meters'
  - 'Cooldown: 14 seconds'
  - 'Cost: 60 | 65 | 70 | 75 | 80 mana'
  detail_kinds:
  - null
  - physical
  - mechanic
  - null
  - null
  - physical
  - physical
  - physical
  - physical
  - physical
  - physical
  - slow
  - slow
  - slow
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  damage_type: physical
  description: Channel the , dealing Physical Damage repeatedly to enemies in front
    of you and Slowing them. When the channel ends or you cancel it, a final blast
    deals Physical Damage and Knocks Back nearby enemies
- slot: 3rd Ability
  name: The Bifrost
  cooldown:
  - 1.2
  cost:
  - 10.0
  details:
  - The farther apart the fragments, the longer it takes to start traveling and the
    longer before you can travel again
  - Placing a third fragment removes the oldest one
  - Enemies that cross between the fragments are Revealed to you
  - You are unable to traverse the Bifrost if you are either Crippled or affected
    by hard crowd control
  - For the shortest links, the Bifrost cannot be used again for 16 seconds
  - 'Minimum Travel Delay: 0.8 seconds'
  - 'Maximum Travel Delay: 3.5 seconds'
  - 'Maximum Travel Cooldown: 210 | 180 | 150 | 120 | 90 seconds'
  - 'Cooldown: 1.2 seconds'
  - 'Cost: 10 mana'
  detail_kinds:
  - null
  - null
  - debuff
  - debuff
  - null
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  description: Place a fragment of the Bifrost at a target location. When two fragments
    are placed, they link, and standing on one lets you Teleport to the other
- slot: Ultimate
  name: Through the Realms
  cooldown:
  - 90.0
  - 85.0
  - 80.0
  - 75.0
  - 70.0
  cost:
  - 50.0
  - 55.0
  - 60.0
  - 65.0
  - 70.0
  details:
  - In Muspelheim, they burn for Physical Damage repeatedly
  - In Niflheim, they are struck twice for Physical Damage
  - They return at a random location in front of you
  - You are CC Immune during the dash and while striking an enemy god
  - If you do not hit an enemy god, the ability ends after the dash
  - A Banished god cannot die until they return. If they took lethal damage while
    Banished, they die when they return
  - This ability passes through and damages non-god enemies, but stops on walls and
    enemy gods
  - 'Strike Damage: 135 | 215 | 295 | 375 | 455'
  - 'Strike Damage Scaling: 80% Strength'
  - 'Burn Damage Per Tick: 25 | 35 | 45 | 55 | 65'
  - 'Burn Damage Scaling Per Tick: 15% Strength'
  - 'Niflheim Damage Per Hit: 35 | 75 | 115 | 155 | 195'
  - 'Niflheim Damage Scaling Per Hit: 30% Strength'
  - 'Initial Stun Duration: 0.7 seconds'
  - 'Banish Duration: 4 seconds'
  - 'Dash Range: 8.8 meters'
  - 'Cooldown: 90 | 85 | 80 | 75 | 70 seconds'
  - 'Cost: 50 | 55 | 60 | 65 | 70 mana'
  detail_kinds:
  - physical
  - physical
  - null
  - mechanic
  - null
  - null
  - null
  - physical
  - physical
  - physical
  - physical
  - physical
  - physical
  - stun
  - stun
  - mechanic
  - mechanic
  - mechanic
  description: Dash forward. The first enemy god hit is Stunned before you strike
    them for Physical Damage and Banish them through the realms
aspects:
- name: Aspect of Vigilance
  kit_changes: The Vigilant no longer provides Strength and Attack Damage but instead
    grants Protections. Your Basic Attack is now 2 cleaving melee attacks followed
    by a short range projectile. Percing Sight now knocks enemies toward you. Gjallajorn
    now provides a heal over time when fully channeled.
source_url: https://wiki.smite2.com/w/Heimdallr
last_verified: '2026-12-20'
---
<!-- WIKI:START -->
- Heimdallr Basic Attack
- The Vigilant
- Piercing Sight
- Gjallarhorn
- The Bifrost
- Through the Realms
<!-- WIKI:END -->

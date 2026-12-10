---
type: smite-god
name: Kumbhakarna
pantheon: Hindu
role: Support
specializations:
- Lockdown
- Crowd Control
damage_type: magical
release_date: November 17, 2026
base_stats:
  health:
    base: 675.1
    per_level: 108.1
  health_regen:
    base: 1.84
    per_level: 0.22
  mana:
    base: 296.0
    per_level: 42.0
  mana_regen:
    base: 1.45
    per_level: 0.12
  physical_prot:
    base: 20.5
    per_level: 3.24
  magical_prot:
    base: 29.7
    per_level: 1.62
  attack_speed:
    base: 0.98
    per_level: 1.51
  attack_power:
    base: 36.0
    per_level: 2.58
  move_speed:
    base: 370.0
    per_level: 0.0
abilities:
- slot: Basic Attack
  name: Kumbhakarna Basic Attack
  details:
  - If multiple enemies are in the area, the enemy closest to the center of the area
    will be hit
  - Has a 3 hit chain. Attacks in order of 1, 0.75, 1.25x damage and swing time. First
    2 hits cleave
  - 'Damage Scaling: 100% Strength + 20% Intelligence + 100% Attack Damage'
  - 'Range: 1.92 meters'
  - 'Cone Angle: 120 degrees'
  detail_kinds:
  - null
  - null
  - magical
  - mechanic
  - mechanic
  damage_type: magical
  description: Deal Magical Damage to an enemy in front of you
- slot: Passive
  name: Sleepy
  cooldown:
  - 120.0
  details:
  - While asleep, you are CC Immune and only take damage from enemy god Attacks
  - While this passive is on cooldown, you gain Health Regeneration
  - Execute effects bypass this passive and do not put it on Cooldown
  - You cannot be Healed while asleep. If you are killed while asleep, time spent
    asleep is removed from your respawn timer
  - 'Health Regen: 4'
  - 'Sleep Duration: 4 seconds'
  - 'Attacks to Kill: 6 + 1 Per 5 Levels'
  - 'Wake Health and Mana: 40%'
  - 'Cooldown: 120 seconds'
  detail_kinds:
  - mechanic
  - buff
  - null
  - heal
  - buff
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  description: When you would die, fall asleep instead. If you survive, you wake with
    a portion of your max Health and Mana
- slot: 1st Ability
  name: Throw Back
  cooldown:
  - 10.0
  cost:
  - 55.0
  - 60.0
  - 65.0
  - 70.0
  - 75.0
  details:
  - Minions hit are thrown forward, dealing Magical Damage to each enemy they collide
    with
  - Thrown minions travel in the direction your camera is facing when you hit them
  - Thrown minions take the damage again if they hit a wall. A thrown minion that
    reaches 0 Health dies when it lands
  - Thrown minions pass through and damage all enemies, but stop on walls
  - 'Dash Damage: 105 | 170 | 235 | 300 | 365'
  - 'Dash Damage Scaling: 60% Intelligence'
  - 'Thrown Minion Damage: 95 | 165 | 235 | 305 | 375'
  - 'Thrown Minion Damage Scaling: 60% Intelligence'
  - 'Dash Range: 7.2 meters'
  - 'Throw Range: 12 meters'
  - 'Cooldown: 10 seconds'
  - 'Cost: 55 | 60 | 65 | 70 | 75 mana'
  detail_kinds:
  - magical
  - null
  - null
  - null
  - magical
  - magical
  - magical
  - magical
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  description: Dash forward, stopping at the first enemy hit and dealing Magical Damage
- slot: 2nd Ability
  name: Groggy Strike
  cooldown:
  - 10.0
  cost:
  - 50.0
  - 55.0
  - 60.0
  - 65.0
  - 70.0
  details:
  - You are Displacement Immune during the windup
  - 'Damage: 120 | 185 | 250 | 315 | 380'
  - 'Damage Scaling: 60% Intelligence'
  - 'Root Duration: 1.5 seconds'
  - 'Range: 6.4 meters'
  - 'Cooldown: 10 seconds'
  - 'Cost: 50 | 55 | 60 | 65 | 70 mana'
  detail_kinds:
  - mechanic
  - magical
  - magical
  - debuff
  - mechanic
  - mechanic
  - mechanic
  damage_type: magical
  description: After a brief windup, smash the ground in front of you, dealing Magical
    Damage and Rooting enemies
- slot: 3rd Ability
  name: Mighty Yawn
  cooldown:
  - 15.0
  cost:
  - 50.0
  details:
  - Enemies that are damaged wake early, taking Magical Damage, becoming Slowed, and
    losing Attack Speed
  - You can fire this ability while asleep
  - 'Wake Damage: 40 | 75 | 110 | 145 | 180'
  - 'Wake Damage Scaling: 25% Intelligence'
  - 'Mesmerize Duration: 1.5 | 1.75 | 2 | 2.25 | 2.5 seconds'
  - 'Wake Slow: 20 | 22.5 | 25 | 27.5 | 30%'
  - 'Wake Attack Speed Reduction: 20 | 22.5 | 25 | 27.5 | 30%'
  - 'Debuff Duration: 2 seconds'
  - 'Radius: 6.4 meters'
  - 'Cooldown: 15 seconds'
  - 'Cost: 50 mana'
  detail_kinds:
  - magical
  - null
  - magical
  - magical
  - stun
  - slow
  - debuff
  - debuff
  - mechanic
  - mechanic
  - mechanic
  description: Enemies that are damaged wake early, taking Magical Damage , becoming
    Slowed , and losing Attack Speed Let out a mighty yawn, Mesmerizing nearby enemies
- slot: Ultimate
  name: Epic Uppercut
  cooldown:
  - 90.0
  - 85.0
  - 80.0
  - 75.0
  - 70.0
  cost:
  - 100.0
  details:
  - You are CC Immune during this ability
  - Enemy gods that are CC Immune are not uppercut. If you do not uppercut an enemy
    god, the ability ends after the dash
  - 'Dash Damage: 75 | 100 | 125 | 150 | 175'
  - 'Dash Damage Scaling: 15% Intelligence'
  - 'Landing Damage: 225 | 315 | 405 | 495 | 585'
  - 'Landing Damage Scaling: 40% Intelligence'
  - 'Dash Range: 4.8 meters'
  - 'Landing Radius: 3.2 meters'
  - 'Cooldown: 90 | 85 | 80 | 75 | 70 seconds'
  - 'Cost: 100 mana'
  detail_kinds:
  - mechanic
  - mechanic
  - magical
  - magical
  - magical
  - magical
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  description: Dash forward, dealing Magical Damage to enemies in your path. The first
    enemy god hit is Knocked Up by a massive uppercut. When they land, enemies around
    them take additional Magical Damage and are Knocked Back
aspects:
- name: Aspect of the Rude Awakening
  kit_changes: Throw Back Knocks Back enemy gods hit a shorter distance. Groggy Strike
    no longer Roots, but deals higher damage and can be refired early for less damage.
    Mighty Yawn deals damage instead of Mesmerizing, and yawns again shortly after,
    damaging all enemies around them
source_url: https://wiki.smite2.com/w/Kumbhakarna
last_verified: '2026-12-10'
---
<!-- WIKI:START -->
- Kumbhakarna Basic Attack
- Sleepy
- Throw Back
- Groggy Strike
- Mighty Yawn
- Epic Uppercut
<!-- WIKI:END -->

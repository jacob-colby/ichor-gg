---
type: smite-god
name: Maman Brigitte
pantheon: Voodoo
role: Jungle
specializations:
- Burst Damage
- Mobile
damage_type: magical
release_date: December 15, 2026
base_stats:
  health:
    base: 569.48
    per_level: 86.48
  health_regen:
    base: 1.7
    per_level: 0.2
  mana:
    base: 296.0
    per_level: 42.0
  mana_regen:
    base: 1.56
    per_level: 0.12
  physical_prot:
    base: 19.0
    per_level: 3.0
  magical_prot:
    base: 27.5
    per_level: 1.5
  attack_speed:
    base: 1.0
    per_level: 1.61
  attack_power:
    base: 33.12
    per_level: 2.21
  move_speed:
    base: 380.0
    per_level: 0.0
abilities:
- slot: Basic Attack
  name: Maman Brigitte Basic Attack
  details:
  - If multiple enemies are in the area, the enemy closest to the center of the area
    will be hit
  - Has a 3 hit chain. Attacks in order of 0.5, 0.5, 1x damage and swing time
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
  name: Soul Spikes
  details:
  - Each Soul Orb lasts for its own duration
  - Soul Orbs empower Explosion of Souls
  - You lose all Soul Orbs when you die
  - Getting the killing blow on an enemy god, a Brute minion, a jungle boss or large
    jungle monster also grants a Soul Orb
  - Soul Spikes affect gods, minions and jungle monsters. Structures, the Titan, pets
    and decoys are not affected
  - Soul Spikes damage does not trigger item effects
  - 'Damage: 1% of Your Intelligence per 1% of Their Missing Health'
  - 'Missing Health Cap: 60%'
  - 'Soul Spikes Stacks to Absorb: 5'
  - 'Soul Spikes Duration: 10 seconds'
  - 'Max Soul Orbs: 5'
  - 'Soul Orbs Duration: 30 seconds'
  detail_kinds:
  - null
  - null
  - null
  - null
  - null
  - null
  - magical
  - magical
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  damage_type: magical
  description: 'affect gods, minions and jungle monsters. Structures, the Titan, pets
    and decoys are not affected damage does not trigger item effects Damaging an enemy
    with an Attack or Ability applies a stack of . At max stacks, absorb part of their
    soul, granting a Soul Orb and dealing Magical Damage based on your Intelligence
    and the Health they are missing Stacks to Absorb: 5 Duration: 10 seconds'
- slot: 1st Ability
  name: Party Trick
  cost:
  - 20.0
  - 30.0
  - 40.0
  - 50.0
  - 60.0
  details:
  - This is a channeled ability
  - The burn hits 4 times over 1.5 seconds
  - The more Rum you have left when you slam, the longer the Cooldown
  - Cancel to stop without slamming or starting the Cooldown
  - Item effects from this ability deal 25% damage. Item healing is not reduced
  - Drinking Baron's Brew restores 10 Rum
  - 'Flame Damage: 6 | 14 | 22 | 30 | 38'
  - 'Flame Damage Scaling: 10% Intelligence'
  - 'Slam Damage: 40 | 80 | 120 | 160 | 200'
  - 'Slam Damage Scaling: 35% Intelligence'
  - 'Stun Duration: 1.2 seconds'
  - 'Range: 5.6 meters'
  - 'Cone Angle: 90 degrees'
  - 'Slam Radius: 2.4 meters'
  - 'Full Bottle Cooldown: 16 seconds'
  - 'Empty Bottle Cooldown: 8 seconds'
  - 'Cost: 20 | 30 | 40 | 50 | 60 mana'
  detail_kinds:
  - null
  - debuff
  - null
  - null
  - null
  - null
  - magical
  - magical
  - magical
  - magical
  - stun
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  description: Breathe fire in front of you until you run out of Rum, dealing Magical
    Damage to enemies and making them burn . Reactivate, or run out of Rum, to slam
    your bottle, dealing Magical Damage and Stunning nearby enemies
- slot: 2nd Ability
  name: Madame Fangs
  cooldown:
  - 11.0
  cost:
  - 55.0
  details:
  - Marked enemies take extra Magical Damage each time you damage them with an Attack
    or Ability
  - Mark damage does not trigger item effects
  - 'Snake Damage: 50 | 75 | 100 | 125 | 150'
  - 'Snake Damage Scaling: 40% Intelligence'
  - 'Repeat Hit Damage: 7.5 | 11.25 | 15 | 18.75 | 22.5'
  - 'Repeat Hit Damage Scaling: 6% Intelligence'
  - 'Mark Damage Scaling: 2.5% Intelligence'
  - 'Mark Duration: 5 seconds'
  - 'Range: 9.6 meters'
  - 'Cooldown: 11 seconds'
  - 'Cost: 55 mana'
  detail_kinds:
  - debuff
  - null
  - magical
  - magical
  - magical
  - magical
  - magical
  - debuff
  - mechanic
  - mechanic
  - mechanic
  description: Send slithering forward through enemies, dealing Magical Damage and
    applying Madame's Mark. Enemies hit multiple times take reduced damage
- slot: 3rd Ability
  name: Spirit Seize
  cooldown:
  - 16.0
  cost:
  - 50.0
  - 60.0
  - 70.0
  - 80.0
  - 90.0
  details:
  - Possessed gods are hit 5 times over 2 seconds
  - While Dashing you pass through player made walls
  - Reactivate to Dash out early, or cancel to step out
  - 'Dash Damage: 60 | 90 | 120 | 150 | 180'
  - 'Dash Damage Scaling: 10% Intelligence'
  - 'Possession Damage Per Tick: 20 | 25 | 30 | 35 | 40'
  - 'Possession Damage Scaling Per Tick: 10% Intelligence'
  - 'Range: 6.4 meters'
  - 'Cooldown: 16 seconds'
  - 'Cost: 50 | 60 | 70 | 80 | 90 mana'
  detail_kinds:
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
  description: Dash forward, dealing Magical Damage to enemies in your path. If you
    hit an enemy god, possess them, traveling with them untargetable and dealing Magical
    Damage to them over time. When the possession ends, you Dash out, damaging other
    enemies in your path
- slot: Ultimate
  name: Explosion of Souls
  cooldown:
  - 90.0
  cost:
  - 100.0
  details:
  - Each Soul Orb you hold makes the explosion larger. Expends all Soul Orbs on cast
  - You are CC Immune while casting
  - 'Damage: 190 | 235 | 280 | 325 | 370'
  - 'Damage Scaling: 85% Intelligence'
  - 'Range: 7.2 meters'
  - 'Min Radius: 2.64 meters'
  - 'Max Radius: 3.84 meters'
  - 'Cooldown: 90 seconds'
  - 'Cost: 100 mana'
  detail_kinds:
  - null
  - mechanic
  - magical
  - magical
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  - mechanic
  damage_type: magical
  description: Gather an orb of souls and throw it at the target location. It explodes,
    dealing Magical Damage , Knocking Up enemies and applying Madame's Mark
aspects:
- name: Aspect of the Last Call
  kit_changes: Coming Soon
source_url: https://wiki.smite2.com/w/Maman_Brigitte
last_verified: '2026-12-16'
---
<!-- WIKI:START -->
- Maman Brigitte Basic Attack
- Soul Spikes
- Party Trick
- Madame Fangs
- Spirit Seize
- Explosion of Souls
<!-- WIKI:END -->

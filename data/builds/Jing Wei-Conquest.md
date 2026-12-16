---
type: smite-build
god: Jing Wei
mode: Conquest
builds:
- source: community
  aspect: null
  aspect_pick_rate: null
  aspect_win_rate: null
  slot_order:
  - name: Devourer's Gauntlet
    pick_rate: 0.92
    win_rate: 0.57
    alternates:
    - name: Bloodforge
      pick_rate: 0.01
      win_rate: 1.0
    - name: Dagger of Frenzy
      pick_rate: 0.01
      win_rate: 0.0
  - name: Dagger of Frenzy
    pick_rate: 0.78
    win_rate: 0.53
    alternates:
    - name: Transcendence
      pick_rate: 0.04
      win_rate: 1.0
    - name: Dominance
      pick_rate: 0.02
      win_rate: 0.5
  - name: Dominance
    pick_rate: 0.4
    win_rate: 0.59
    alternates:
    - name: The Executioner
      pick_rate: 0.19
      win_rate: 0.47
    - name: Rage
      pick_rate: 0.11
      win_rate: 0.56
  - name: Deathbringer
    pick_rate: 0.52
    win_rate: 0.55
    alternates:
    - name: Demon Blade
      pick_rate: 0.18
      win_rate: 0.71
    - name: Dominance
      pick_rate: 0.11
      win_rate: 0.56
  - name: Silverbranch Bow
    pick_rate: 0.18
    win_rate: 0.57
    alternates:
    - name: Deathbringer
      pick_rate: 0.16
      win_rate: 0.62
    - name: Demon Blade
      pick_rate: 0.16
      win_rate: 0.77
  - name: Demon Blade
    pick_rate: 0.06
    win_rate: 0.8
    alternates:
    - name: Deathbringer
      pick_rate: 0.08
      win_rate: 0.83
    - name: Dominance
      pick_rate: 0.06
      win_rate: 0.8
  community_starters:
  - name: Sharpshooter's Arrow
    pick_rate: 0.66
    win_rate: 0.58
  - name: Gilded Arrow
    pick_rate: 0.3
    win_rate: 0.42
  - name: Hunter's Cowl
    pick_rate: 0.04
    win_rate: 1.0
  community_relics:
  - name: Purification Beads
    pick_rate: 0.49
    win_rate: 0.44
  - name: Aegis of Acceleration
    pick_rate: 0.3
    win_rate: 0.54
  - name: Agility Relic
    pick_rate: 0.21
    win_rate: 0.82
  starter_sightings:
  - name: Sharpshooter's Arrow
    pick_rate: 0.66
    win_rate: 0.58
  - name: Gilded Arrow
    pick_rate: 0.3
    win_rate: 0.42
  - name: Hunter's Cowl
    pick_rate: 0.04
    win_rate: 1.0
  relic_sightings:
  - name: Purification Beads
    pick_rate: 0.49
    win_rate: 0.44
  - name: Aegis of Acceleration
    pick_rate: 0.3
    win_rate: 0.54
  - name: Agility Relic
    pick_rate: 0.21
    win_rate: 0.82
  source_url: https://smitebrain.com/gods/jing-wei/
  last_verified: '2026-12-16'
  god_win_rate: 0.55
  god_matches_won: 44
  god_matches_played: 80
  god_division: obsidian
  god_window_start: '2026-12-15'
  god_window_end: '2026-12-16'
  god_matches_analyzed: 1718
  starter:
    base: Gilded Arrow
    upgrade: Sharpshooter's Arrow
    pick_rate: 0.96
    win_rate: 0.53
    matches: 77
    basis: community
  relic:
    name: Purification Beads
    pick_rate: 0.49
    win_rate: 0.44
    matches: 39
    basis: community
- source: suggested
  archetype: core
  slot_order:
  - Transcendence
  - Tyrfing
  - Bloodforge
  - Dominance
  - Deathbringer
  - Demon Blade
  flex_slots:
  - Tyrfing
  - Deathbringer
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Avatar's Parashu — CC-immunity / cleanse
    swap_item: Avatar's Parashu
  - vs_tag: magic_heavy
    swap: Shield Splitter — magical protection
    swap_item: Shield Splitter
  - vs_tag: physical_heavy
    swap: Berserker's Shield — physical protection
    swap_item: Berserker's Shield
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Top weighted-score core (efficiency + fit + win/pick). Underrated for
    this god: Bloodforge, Tyrfing, Lernaean Bow, Golden Blade, Qin''s Blade, Tekko-Kagi,
    The Reaper, Hydra''s Lament, Berserker''s Shield, Riptalon, Musashi''s Dual Swords,
    Barbed Carver, Runeforged Hammer, Sun Beam Bow, Odysseus'' Bow, The Crusher, Avenging
    Blade, Toxic Blade, Heartseeker, Vital Amplifier, Sanguine Lash, Hastened Fatalis.'
  slot_scores:
    Transcendence:
      total: 0.66
      efficiency: 0.5
      win: 1.0
      pick: 0.05
      fit: 0.21
    Tyrfing:
      total: 0.56
      efficiency: 0.54
      win: 0.57
      pick: 0.0
      fit: 0.75
    Bloodforge:
      total: 0.66
      efficiency: 0.46
      win: 1.0
      pick: 0.01
      fit: 0.33
    Dominance:
      total: 0.56
      efficiency: 0.48
      win: 0.59
      pick: 0.62
      fit: 0.64
    Deathbringer:
      total: 0.52
      efficiency: 0.44
      win: 0.55
      pick: 0.87
      fit: 0.54
    Demon Blade:
      total: 0.64
      efficiency: 0.39
      win: 0.8
      pick: 0.18
      fit: 0.87
  community_ordered:
  - Transcendence
  - Bloodforge
  - Dominance
  - Deathbringer
  - Demon Blade
  starter: &id001
    base: Gilded Arrow
    upgrade: Sharpshooter's Arrow
    pick_rate: 0.96
    win_rate: 0.53
    matches: 77
    basis: community
  relic: &id002
    name: Purification Beads
    pick_rate: 0.49
    win_rate: 0.44
    matches: 39
    basis: community
- source: suggested
  archetype: mana-stack
  slot_order:
  - Jotunn's Revenge
  - Transcendence
  - Tyrfing
  - Dominance
  - Bloodforge
  - Demon Blade
  flex_slots:
  - Dominance
  - Tyrfing
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Avatar's Parashu — CC-immunity / cleanse
    swap_item: Avatar's Parashu
  - vs_tag: magic_heavy
    swap: Genji's Guard — magical protection
    swap_item: Genji's Guard
  - vs_tag: physical_heavy
    swap: Shield Splitter — physical protection
    swap_item: Shield Splitter
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'mana-stack (efficiency + fit + win/pick). Underrated for this god: Transcendence,
    Bloodforge, Jotunn''s Revenge, Tyrfing, Hydra''s Lament, The Reaper, Heartseeker,
    Tekko-Kagi, The Crusher, Lernaean Bow, Titan''s Bane, Arondight, Golden Blade,
    Riptalon, Pendulum Blade, Avatar''s Parashu, Toxic Blade, Qin''s Blade, Genji''s
    Guard, Runeforged Hammer, Barbed Carver, Avenging Blade, Musashi''s Dual Swords,
    Odysseus'' Bow.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.55
      efficiency: 0.65
      win: 0.57
      pick: 0.0
      fit: 0.44
    Transcendence:
      total: 0.66
      efficiency: 0.5
      win: 1.0
      pick: 0.05
      fit: 0.24
    Tyrfing:
      total: 0.52
      efficiency: 0.54
      win: 0.57
      pick: 0.0
      fit: 0.49
    Dominance:
      total: 0.54
      efficiency: 0.48
      win: 0.59
      pick: 0.62
      fit: 0.5
    Bloodforge:
      total: 0.65
      efficiency: 0.46
      win: 1.0
      pick: 0.01
      fit: 0.24
    Demon Blade:
      total: 0.58
      efficiency: 0.39
      win: 0.8
      pick: 0.18
      fit: 0.5
  community_ordered:
  - Transcendence
  - Dominance
  - Bloodforge
  - Demon Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: crit
  slot_order:
  - Rage
  - Transcendence
  - Bloodforge
  - Dominance
  - Deathbringer
  - Demon Blade
  flex_slots:
  - Deathbringer
  - Rage
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Avatar's Parashu — CC-immunity / cleanse
    swap_item: Avatar's Parashu
  - vs_tag: magic_heavy
    swap: Shield Splitter — magical protection
    swap_item: Shield Splitter
  - vs_tag: physical_heavy
    swap: Berserker's Shield — physical protection
    swap_item: Berserker's Shield
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Crit / auto-attack skew (efficiency + fit + win/pick). Underrated for
    this god: Bloodforge, Transcendence, Tyrfing, Lernaean Bow, Golden Blade, Qin''s
    Blade, The Reaper, Hydra''s Lament, Tekko-Kagi, Musashi''s Dual Swords, Barbed
    Carver, Berserker''s Shield, Riptalon, Runeforged Hammer, The Crusher, Avenging
    Blade, Sun Beam Bow, Odysseus'' Bow, Heartseeker, Toxic Blade, Vital Amplifier,
    Sanguine Lash.'
  slot_scores:
    Rage:
      total: 0.52
      efficiency: 0.49
      win: 0.56
      pick: 0.17
      fit: 0.57
    Transcendence:
      total: 0.66
      efficiency: 0.5
      win: 1.0
      pick: 0.05
      fit: 0.2
    Bloodforge:
      total: 0.66
      efficiency: 0.46
      win: 1.0
      pick: 0.01
      fit: 0.33
    Dominance:
      total: 0.55
      efficiency: 0.48
      win: 0.59
      pick: 0.62
      fit: 0.6
    Deathbringer:
      total: 0.53
      efficiency: 0.44
      win: 0.55
      pick: 0.87
      fit: 0.57
    Demon Blade:
      total: 0.64
      efficiency: 0.39
      win: 0.8
      pick: 0.18
      fit: 0.88
  community_ordered:
  - Rage
  - Transcendence
  - Bloodforge
  - Dominance
  - Deathbringer
  - Demon Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: bruiser
  slot_order:
  - Berserker's Shield
  - Kinetic Cuirass
  - Transcendence
  - Bloodforge
  - Demon Blade
  - Amanita Charm
  flex_slots:
  - Berserker's Shield
  - Kinetic Cuirass
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Mantle Of Discord — CC-immunity / cleanse
    swap_item: Mantle Of Discord
  - vs_tag: magic_heavy
    swap: Phoenix Feather — magical protection
    swap_item: Phoenix Feather
  - vs_tag: physical_heavy
    swap: Shield of the Phoenix — physical protection
    swap_item: Shield of the Phoenix
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Lifesteal bruiser skew (efficiency + fit + win/pick). Underrated for
    this god: Bloodforge, Amanita Charm, Berserker''s Shield, Kinetic Cuirass, Phoenix
    Feather, Shield of the Phoenix, Yogi''s Necklace, Tyrfing, Golden Blade, Shield
    Splitter, Runeforged Hammer, Oni Hunter''s Garb, Draconic Scale, The Reaper, Pharaoh''s
    Curse, Shogun''s Ofuda, Erosion, Shifter''s Shield, Lernaean Bow, Avenging Blade,
    Riptalon, Umbral Link, Void Stone, Wyrmskin Hide, Qin''s Blade, Spirit Robe, Glorious
    Pridwen.'
  slot_scores:
    Berserker's Shield:
      total: 0.58
      efficiency: 0.72
      win: 0.57
      pick: 0.0
      fit: 0.48
    Kinetic Cuirass:
      total: 0.55
      efficiency: 0.61
      win: 0.57
      pick: 0.0
      fit: 0.5
    Transcendence:
      total: 0.65
      efficiency: 0.5
      win: 1.0
      pick: 0.05
      fit: 0.12
    Bloodforge:
      total: 0.69
      efficiency: 0.46
      win: 1.0
      pick: 0.01
      fit: 0.5
    Demon Blade:
      total: 0.59
      efficiency: 0.39
      win: 0.8
      pick: 0.18
      fit: 0.52
    Amanita Charm:
      total: 0.6
      efficiency: 0.68
      win: 0.57
      pick: 0.0
      fit: 0.7
  community_ordered:
  - Transcendence
  - Bloodforge
  - Demon Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: anti-tank
  slot_order:
  - Transcendence
  - Bloodforge
  - Dominance
  - Tekko-Kagi
  - Silverbranch Bow
  - Demon Blade
  flex_slots:
  - Tekko-Kagi
  - Dominance
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Avatar's Parashu — CC-immunity / cleanse
    swap_item: Avatar's Parashu
  - vs_tag: magic_heavy
    swap: Shield Splitter — magical protection
    swap_item: Shield Splitter
  - vs_tag: physical_heavy
    swap: Berserker's Shield — physical protection
    swap_item: Berserker's Shield
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Full-penetration anti-tank skew (efficiency + fit + win/pick). Underrated
    for this god: Bloodforge, The Reaper, Tekko-Kagi, Tyrfing, The Crusher, Riptalon,
    Heartseeker, Titan''s Bane, Jotunn''s Revenge, Toxic Blade, Lernaean Bow, Avatar''s
    Parashu, Avenging Blade, Golden Blade, Qin''s Blade, Hydra''s Lament, Pendulum
    Blade, Oath-Sworn Spear, Berserker''s Shield, Runeforged Hammer, Barbed Carver,
    Musashi''s Dual Swords, Odysseus'' Bow.'
  slot_scores:
    Transcendence:
      total: 0.65
      efficiency: 0.5
      win: 1.0
      pick: 0.05
      fit: 0.14
    Bloodforge:
      total: 0.65
      efficiency: 0.46
      win: 1.0
      pick: 0.01
      fit: 0.22
    Dominance:
      total: 0.53
      efficiency: 0.48
      win: 0.59
      pick: 0.62
      fit: 0.46
    Tekko-Kagi:
      total: 0.53
      efficiency: 0.49
      win: 0.57
      pick: 0.0
      fit: 0.69
    Silverbranch Bow:
      total: 0.54
      efficiency: 0.49
      win: 0.57
      pick: 0.39
      fit: 0.63
    Demon Blade:
      total: 0.59
      efficiency: 0.39
      win: 0.8
      pick: 0.18
      fit: 0.58
  community_ordered:
  - Transcendence
  - Bloodforge
  - Dominance
  - Silverbranch Bow
  - Demon Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: attack-speed
  slot_order:
  - Golden Blade
  - Transcendence
  - Tyrfing
  - Dominance
  - Bloodforge
  - Demon Blade
  flex_slots:
  - Dominance
  - Golden Blade
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Avatar's Parashu — CC-immunity / cleanse
    swap_item: Avatar's Parashu
  - vs_tag: magic_heavy
    swap: Shield Splitter — magical protection
    swap_item: Shield Splitter
  - vs_tag: physical_heavy
    swap: Berserker's Shield — physical protection
    swap_item: Berserker's Shield
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Basic-attack DPS skew (efficiency + fit + win/pick). Underrated for
    this god: Transcendence, Bloodforge, Tyrfing, Golden Blade, Lernaean Bow, Qin''s
    Blade, Riptalon, Hydra''s Lament, Tekko-Kagi, The Reaper, Berserker''s Shield,
    Sun Beam Bow, Toxic Blade, Barbed Carver, Runeforged Hammer, Musashi''s Dual Swords,
    Odysseus'' Bow, The Crusher, Avenging Blade, Heartseeker, Vital Amplifier, Hastened
    Fatalis.'
  slot_scores:
    Golden Blade:
      total: 0.51
      efficiency: 0.45
      win: 0.57
      pick: 0.0
      fit: 0.65
    Transcendence:
      total: 0.65
      efficiency: 0.5
      win: 1.0
      pick: 0.05
      fit: 0.16
    Tyrfing:
      total: 0.56
      efficiency: 0.54
      win: 0.57
      pick: 0.0
      fit: 0.75
    Dominance:
      total: 0.55
      efficiency: 0.48
      win: 0.59
      pick: 0.62
      fit: 0.55
    Bloodforge:
      total: 0.65
      efficiency: 0.46
      win: 1.0
      pick: 0.01
      fit: 0.25
    Demon Blade:
      total: 0.61
      efficiency: 0.39
      win: 0.8
      pick: 0.18
      fit: 0.71
  community_ordered:
  - Transcendence
  - Dominance
  - Bloodforge
  - Demon Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: cooldown
  slot_order:
  - Jotunn's Revenge
  - Transcendence
  - Hydra's Lament
  - Arondight
  - Bloodforge
  - Demon Blade
  flex_slots:
  - Hydra's Lament
  - Arondight
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Avatar's Parashu — CC-immunity / cleanse
    swap_item: Avatar's Parashu
  - vs_tag: magic_heavy
    swap: Genji's Guard — magical protection
    swap_item: Genji's Guard
  - vs_tag: physical_heavy
    swap: Breastplate of Valor — physical protection
    swap_item: Breastplate of Valor
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Ability-uptime skew — Cooldown Rate is a rate, not a reduction (efficiency
    + fit + win/pick). Underrated for this god: Jotunn''s Revenge, Hydra''s Lament,
    Tyrfing, Arondight, Lernaean Bow, Damaru, Genji''s Guard, Golden Blade, Qin''s
    Blade, Breastplate of Valor, Chandra''s Grace, The Reaper, Berserker''s Shield,
    Tekko-Kagi, Barbed Carver, Screeching Gargoyle, Pendulum Blade, Riptalon, Freya''s
    Tears, Odysseus'' Bow, Shield of the Phoenix, Musashi''s Dual Swords, Heartseeker,
    Gladiator''s Shield.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.53
      efficiency: 0.61
      win: 0.57
      pick: 0.0
      fit: 0.41
    Transcendence:
      total: 0.64
      efficiency: 0.5
      win: 1.0
      pick: 0.05
      fit: 0.1
    Hydra's Lament:
      total: 0.53
      efficiency: 0.55
      win: 0.57
      pick: 0.0
      fit: 0.51
    Arondight:
      total: 0.5
      efficiency: 0.53
      win: 0.57
      pick: 0.0
      fit: 0.41
    Bloodforge:
      total: 0.64
      efficiency: 0.46
      win: 1.0
      pick: 0.01
      fit: 0.17
    Demon Blade:
      total: 0.58
      efficiency: 0.39
      win: 0.8
      pick: 0.18
      fit: 0.51
  community_ordered:
  - Transcendence
  - Bloodforge
  - Demon Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: model
  slot_order:
  - Golden Blade
  - Lernaean Bow
  - Tyrfing
  - Dominance
  - Qin's Blade
  - Demon Blade
  flex_slots:
  - Golden Blade
  - Qin's Blade
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Avatar's Parashu — CC-immunity / cleanse
    swap_item: Avatar's Parashu
  - vs_tag: magic_heavy
    swap: Sanguine Lash — magical protection
    swap_item: Sanguine Lash
  - vs_tag: physical_heavy
    swap: Berserker's Shield — physical protection
    swap_item: Berserker's Shield
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'The model''s own answer — no meta signal (efficiency + fit + win/pick).
    Underrated for this god: Tyrfing, Lernaean Bow, Golden Blade, Qin''s Blade, Tekko-Kagi,
    Riptalon, Musashi''s Dual Swords, Barbed Carver, The Reaper, Sun Beam Bow, Odysseus''
    Bow, Hydra''s Lament, Toxic Blade, Berserker''s Shield, Bloodforge, Heartseeker,
    Runeforged Hammer, The Crusher, Avenging Blade, Vital Amplifier, Sanguine Lash,
    Hastened Fatalis.'
  slot_scores:
    Golden Blade:
      total: 0.51
      efficiency: 0.45
      win: 0.57
      pick: 0.0
      fit: 0.65
    Lernaean Bow:
      total: 0.52
      efficiency: 0.48
      win: 0.57
      pick: 0.0
      fit: 0.64
    Tyrfing:
      total: 0.56
      efficiency: 0.54
      win: 0.57
      pick: 0.0
      fit: 0.75
    Dominance:
      total: 0.56
      efficiency: 0.48
      win: 0.59
      pick: 0.62
      fit: 0.64
    Qin's Blade:
      total: 0.49
      efficiency: 0.39
      win: 0.57
      pick: 0.0
      fit: 0.64
    Demon Blade:
      total: 0.64
      efficiency: 0.39
      win: 0.8
      pick: 0.18
      fit: 0.87
  community_ordered:
  - Dominance
  - Demon Blade
  starter: *id001
  relic: *id002
---

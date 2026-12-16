---
type: smite-build
god: Xbalanque
mode: Conquest
builds:
- source: community
  aspect: Aspect of the Nightstalker
  aspect_pick_rate: 0.07
  aspect_win_rate: 0.33
  slot_order:
  - name: Tyrfing
    pick_rate: 0.44
    win_rate: 0.5
    alternates:
    - name: Devourer's Gauntlet
      pick_rate: 0.29
      win_rate: 0.67
    - name: Transcendence
      pick_rate: 0.15
      win_rate: 0.83
  - name: Odysseus' Bow
    pick_rate: 0.29
    win_rate: 0.5
    alternates:
    - name: Dagger of Frenzy
      pick_rate: 0.2
      win_rate: 0.75
    - name: Berserker's Shield
      pick_rate: 0.17
      win_rate: 0.43
  - name: Dominance
    pick_rate: 0.17
    win_rate: 0.57
    alternates:
    - name: Odysseus' Bow
      pick_rate: 0.24
      win_rate: 0.7
    - name: The Executioner
      pick_rate: 0.12
      win_rate: 0.2
  - name: Silverbranch Bow
    pick_rate: 0.22
    win_rate: 0.67
    alternates:
    - name: Dominance
      pick_rate: 0.15
      win_rate: 0.5
    - name: Qin's Blade
      pick_rate: 0.15
      win_rate: 0.5
  - name: Qin's Blade
    pick_rate: 0.22
    win_rate: 0.78
    alternates:
    - name: Silverbranch Bow
      pick_rate: 0.24
      win_rate: 0.7
    - name: Cursed Sickle
      pick_rate: 0.07
      win_rate: 0.33
  - name: Hunter's Bow
    pick_rate: 0.15
    win_rate: 0.17
    alternates:
    - name: Qin's Blade
      pick_rate: 0.15
      win_rate: 0.67
    - name: Odysseus' Bow
      pick_rate: 0.1
      win_rate: 1.0
  community_starters:
  - name: Death's Embrace
    pick_rate: 0.68
    win_rate: 0.64
  - name: Death's Toll
    pick_rate: 0.2
    win_rate: 0.5
  - name: Archmage's Gem
    pick_rate: 0.02
    win_rate: 1.0
  community_relics:
  - name: Purification Beads
    pick_rate: 0.51
    win_rate: 0.62
  - name: Aegis of Acceleration
    pick_rate: 0.37
    win_rate: 0.47
  - name: Agility Relic
    pick_rate: 0.12
    win_rate: 0.6
  starter_sightings:
  - name: Death's Embrace
    pick_rate: 0.68
    win_rate: 0.64
  - name: Death's Toll
    pick_rate: 0.2
    win_rate: 0.5
  - name: Archmage's Gem
    pick_rate: 0.02
    win_rate: 1.0
  - name: Bluestone Brooch
    pick_rate: 0.02
    win_rate: 0.0
  - name: Bluestone Pendant
    pick_rate: 0.02
    win_rate: 0.0
  - name: Leather Cowl
    pick_rate: 0.02
    win_rate: 0.0
  - name: Sharpshooter's Arrow
    pick_rate: 0.02
    win_rate: 0.0
  relic_sightings:
  - name: Purification Beads
    pick_rate: 0.51
    win_rate: 0.62
  - name: Aegis of Acceleration
    pick_rate: 0.37
    win_rate: 0.47
  - name: Agility Relic
    pick_rate: 0.12
    win_rate: 0.6
  source_url: https://smitebrain.com/gods/xbalanque/
  last_verified: '2026-12-16'
  god_win_rate: 0.5609756097560976
  god_matches_won: 23
  god_matches_played: 41
  god_division: obsidian
  god_window_start: '2026-12-15'
  god_window_end: '2026-12-16'
  god_matches_analyzed: 888
  starter:
    base: Death's Toll
    upgrade: Death's Embrace
    pick_rate: 0.88
    win_rate: 0.6082
    matches: 36
    basis: community
  relic:
    name: Purification Beads
    pick_rate: 0.51
    win_rate: 0.62
    matches: 21
    basis: community
- source: suggested
  archetype: core
  slot_order:
  - Transcendence
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Silverbranch Bow
  - Qin's Blade
  flex_slots:
  - Silverbranch Bow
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
  rationale: 'Top weighted-score core (efficiency + fit + win/pick). Underrated for
    this god: Demon Blade, Golden Blade, Lernaean Bow, Rage, Deathbringer, Riptalon,
    Tekko-Kagi, The Reaper, Hydra''s Lament, Bloodforge, Musashi''s Dual Swords, Sun
    Beam Bow, Barbed Carver, Runeforged Hammer, Toxic Blade, The Crusher, Avenging
    Blade, Heartseeker, Vital Amplifier, Hastened Fatalis, Sanguine Lash.'
  slot_scores:
    Transcendence:
      total: 0.59
      efficiency: 0.5
      win: 0.83
      pick: 0.15
      fit: 0.21
    Tyrfing:
      total: 0.56
      efficiency: 0.54
      win: 0.5
      pick: 0.44
      fit: 0.83
    Dagger of Frenzy:
      total: 0.58
      efficiency: 0.42
      win: 0.75
      pick: 0.27
      fit: 0.52
    Dominance:
      total: 0.53
      efficiency: 0.48
      win: 0.57
      pick: 0.26
      fit: 0.64
    Silverbranch Bow:
      total: 0.54
      efficiency: 0.4
      win: 0.67
      pick: 0.37
      fit: 0.52
    Qin's Blade:
      total: 0.62
      efficiency: 0.39
      win: 0.78
      pick: 0.48
      fit: 0.72
  community_ordered:
  - Transcendence
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Silverbranch Bow
  - Qin's Blade
  starter: &id001
    base: Death's Toll
    upgrade: Death's Embrace
    pick_rate: 0.88
    win_rate: 0.6082
    matches: 36
    basis: community
  relic: &id002
    name: Purification Beads
    pick_rate: 0.51
    win_rate: 0.62
    matches: 21
    basis: community
- source: suggested
  archetype: mana-stack
  slot_order:
  - Jotunn's Revenge
  - Transcendence
  - Dagger of Frenzy
  - Dominance
  - Silverbranch Bow
  - Qin's Blade
  flex_slots:
  - Jotunn's Revenge
  - Dominance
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
    Jotunn''s Revenge, Hydra''s Lament, The Reaper, Heartseeker, Tekko-Kagi, The Crusher,
    Lernaean Bow, Titan''s Bane, Arondight, Golden Blade, Rage, Riptalon, Demon Blade,
    Toxic Blade, Pendulum Blade, Avatar''s Parashu, Deathbringer, Genji''s Guard,
    Runeforged Hammer, Bloodforge, Barbed Carver, Avenging Blade, Musashi''s Dual
    Swords.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.54
      efficiency: 0.65
      win: 0.53
      pick: 0.0
      fit: 0.44
    Transcendence:
      total: 0.59
      efficiency: 0.5
      win: 0.83
      pick: 0.15
      fit: 0.24
    Dagger of Frenzy:
      total: 0.54
      efficiency: 0.42
      win: 0.75
      pick: 0.27
      fit: 0.26
    Dominance:
      total: 0.51
      efficiency: 0.48
      win: 0.57
      pick: 0.26
      fit: 0.5
    Silverbranch Bow:
      total: 0.55
      efficiency: 0.49
      win: 0.67
      pick: 0.37
      fit: 0.37
    Qin's Blade:
      total: 0.58
      efficiency: 0.39
      win: 0.78
      pick: 0.48
      fit: 0.46
  community_ordered:
  - Transcendence
  - Dagger of Frenzy
  - Dominance
  - Silverbranch Bow
  - Qin's Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: crit
  slot_order:
  - Rage
  - Transcendence
  - Dagger of Frenzy
  - Demon Blade
  - Qin's Blade
  - Deathbringer
  flex_slots:
  - Rage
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
  rationale: 'Crit / auto-attack skew (efficiency + fit + win/pick). Underrated for
    this god: Transcendence, Demon Blade, Golden Blade, Rage, Lernaean Bow, Deathbringer,
    The Reaper, Hydra''s Lament, Riptalon, Tekko-Kagi, Musashi''s Dual Swords, Bloodforge,
    Barbed Carver, Runeforged Hammer, Sun Beam Bow, Toxic Blade, The Crusher, Avenging
    Blade, Heartseeker, Hastened Fatalis, Sanguine Lash.'
  slot_scores:
    Rage:
      total: 0.5
      efficiency: 0.49
      win: 0.53
      pick: 0.0
      fit: 0.57
    Transcendence:
      total: 0.59
      efficiency: 0.5
      win: 0.83
      pick: 0.15
      fit: 0.2
    Dagger of Frenzy:
      total: 0.57
      efficiency: 0.42
      win: 0.75
      pick: 0.27
      fit: 0.49
    Demon Blade:
      total: 0.51
      efficiency: 0.39
      win: 0.53
      pick: 0.0
      fit: 0.88
    Qin's Blade:
      total: 0.62
      efficiency: 0.39
      win: 0.78
      pick: 0.48
      fit: 0.69
    Deathbringer:
      total: 0.48
      efficiency: 0.44
      win: 0.53
      pick: 0.0
      fit: 0.57
  community_ordered:
  - Transcendence
  - Dagger of Frenzy
  - Qin's Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: bruiser
  slot_order:
  - Kinetic Cuirass
  - Transcendence
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Qin's Blade
  - Amanita Charm
  flex_slots:
  - Kinetic Cuirass
  - Devourer's Gauntlet
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Mantle Of Discord — CC-immunity / cleanse
    swap_item: Mantle Of Discord
  - vs_tag: magic_heavy
    swap: Phoenix Feather — magical protection
    swap_item: Phoenix Feather
  - vs_tag: physical_heavy
    swap: Berserker's Shield — physical protection
    swap_item: Berserker's Shield
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Lifesteal bruiser skew (efficiency + fit + win/pick). Underrated for
    this god: Amanita Charm, Kinetic Cuirass, Phoenix Feather, Shield of the Phoenix,
    Golden Blade, Yogi''s Necklace, Shield Splitter, Runeforged Hammer, Oni Hunter''s
    Garb, Draconic Scale, The Reaper, Pharaoh''s Curse, Shogun''s Ofuda, Erosion,
    Bloodforge, Shifter''s Shield, Lernaean Bow, Riptalon, Avenging Blade, Umbral
    Link, Demon Blade, Wyrmskin Hide, Toxic Blade, Spirit Robe, Glorious Pridwen.'
  slot_scores:
    Kinetic Cuirass:
      total: 0.53
      efficiency: 0.61
      win: 0.53
      pick: 0.0
      fit: 0.5
    Transcendence:
      total: 0.57
      efficiency: 0.5
      win: 0.83
      pick: 0.15
      fit: 0.12
    Dagger of Frenzy:
      total: 0.55
      efficiency: 0.42
      win: 0.75
      pick: 0.27
      fit: 0.31
    Devourer's Gauntlet:
      total: 0.53
      efficiency: 0.4
      win: 0.67
      pick: 0.29
      fit: 0.5
    Qin's Blade:
      total: 0.59
      efficiency: 0.39
      win: 0.78
      pick: 0.48
      fit: 0.51
    Amanita Charm:
      total: 0.58
      efficiency: 0.68
      win: 0.53
      pick: 0.0
      fit: 0.7
  community_ordered:
  - Transcendence
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Qin's Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: anti-tank
  slot_order:
  - Transcendence
  - Tyrfing
  - Dagger of Frenzy
  - Silverbranch Bow
  - The Reaper
  - Qin's Blade
  flex_slots:
  - The Reaper
  - Tyrfing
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
    for this god: The Reaper, Tekko-Kagi, Riptalon, The Crusher, Heartseeker, Toxic
    Blade, Titan''s Bane, Jotunn''s Revenge, Lernaean Bow, Avatar''s Parashu, Golden
    Blade, Avenging Blade, Rage, Demon Blade, Hydra''s Lament, Deathbringer, Pendulum
    Blade, Oath-Sworn Spear, Runeforged Hammer, Barbed Carver, Musashi''s Dual Swords,
    Sun Beam Bow.'
  slot_scores:
    Transcendence:
      total: 0.58
      efficiency: 0.5
      win: 0.83
      pick: 0.15
      fit: 0.14
    Tyrfing:
      total: 0.52
      efficiency: 0.54
      win: 0.5
      pick: 0.44
      fit: 0.58
    Dagger of Frenzy:
      total: 0.55
      efficiency: 0.42
      win: 0.75
      pick: 0.27
      fit: 0.35
    Silverbranch Bow:
      total: 0.59
      efficiency: 0.49
      win: 0.67
      pick: 0.37
      fit: 0.69
    The Reaper:
      total: 0.52
      efficiency: 0.57
      win: 0.53
      pick: 0.0
      fit: 0.56
    Qin's Blade:
      total: 0.59
      efficiency: 0.39
      win: 0.78
      pick: 0.48
      fit: 0.55
  community_ordered:
  - Transcendence
  - Tyrfing
  - Dagger of Frenzy
  - Silverbranch Bow
  - Qin's Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: attack-speed
  slot_order:
  - Transcendence
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Silverbranch Bow
  - Qin's Blade
  flex_slots:
  - Silverbranch Bow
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
  rationale: 'Basic-attack DPS skew (efficiency + fit + win/pick). Underrated for
    this god: Transcendence, Golden Blade, Lernaean Bow, Demon Blade, Rage, Deathbringer,
    Riptalon, Hydra''s Lament, Tekko-Kagi, The Reaper, Sun Beam Bow, Bloodforge, Toxic
    Blade, Barbed Carver, Runeforged Hammer, Musashi''s Dual Swords, The Crusher,
    Avenging Blade, Heartseeker, Vital Amplifier, Hastened Fatalis.'
  slot_scores:
    Transcendence:
      total: 0.58
      efficiency: 0.5
      win: 0.83
      pick: 0.15
      fit: 0.16
    Tyrfing:
      total: 0.55
      efficiency: 0.54
      win: 0.5
      pick: 0.44
      fit: 0.75
    Dagger of Frenzy:
      total: 0.57
      efficiency: 0.42
      win: 0.75
      pick: 0.27
      fit: 0.49
    Dominance:
      total: 0.52
      efficiency: 0.48
      win: 0.57
      pick: 0.26
      fit: 0.55
    Silverbranch Bow:
      total: 0.53
      efficiency: 0.4
      win: 0.67
      pick: 0.37
      fit: 0.49
    Qin's Blade:
      total: 0.62
      efficiency: 0.39
      win: 0.78
      pick: 0.48
      fit: 0.69
  community_ordered:
  - Transcendence
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Silverbranch Bow
  - Qin's Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: cooldown
  slot_order:
  - Jotunn's Revenge
  - Transcendence
  - Hydra's Lament
  - Dagger of Frenzy
  - Arondight
  - Qin's Blade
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
    Arondight, Lernaean Bow, Damaru, Genji''s Guard, Golden Blade, Rage, Demon Blade,
    Breastplate of Valor, Chandra''s Grace, Deathbringer, Tekko-Kagi, Riptalon, Barbed
    Carver, Screeching Gargoyle, Pendulum Blade, Sun Beam Bow, Freya''s Tears, Shield
    of the Phoenix, Musashi''s Dual Swords, Toxic Blade, Gladiator''s Shield.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.52
      efficiency: 0.61
      win: 0.53
      pick: 0.0
      fit: 0.41
    Transcendence:
      total: 0.57
      efficiency: 0.5
      win: 0.83
      pick: 0.15
      fit: 0.1
    Hydra's Lament:
      total: 0.51
      efficiency: 0.55
      win: 0.53
      pick: 0.0
      fit: 0.51
    Dagger of Frenzy:
      total: 0.55
      efficiency: 0.42
      win: 0.75
      pick: 0.27
      fit: 0.32
    Arondight:
      total: 0.49
      efficiency: 0.53
      win: 0.53
      pick: 0.0
      fit: 0.41
    Qin's Blade:
      total: 0.59
      efficiency: 0.39
      win: 0.78
      pick: 0.48
      fit: 0.52
  community_ordered:
  - Transcendence
  - Dagger of Frenzy
  - Qin's Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: intelligence
  slot_order:
  - Transcendence
  - Dagger of Frenzy
  - Silverbranch Bow
  - Rod of Tahuti
  - Qin's Blade
  - Soul Gem
  flex_slots:
  - Dagger of Frenzy
  - Soul Gem
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Dreamer's Idol — CC-immunity / cleanse
    swap_item: Dreamer's Idol
  - vs_tag: magic_heavy
    swap: Genji's Guard — magical protection
    swap_item: Genji's Guard
  - vs_tag: physical_heavy
    swap: Helm of Radiance — physical protection
    swap_item: Helm of Radiance
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Off-type Intelligence build — this kit scales on it (efficiency + fit
    + win/pick). Underrated for this god: Rod of Tahuti, Soul Gem, Death Metal, Jotunn''s
    Revenge, Spear of Desolation, Nimble Ring, Gluttonous Grimoire, Blood-Bound Book,
    Bragi''s Harp, Obsidian Shard, The Reaper, Ancient Signet, Spear of the Magus,
    Chronos'' Pendant, Bracer of The Abyss, Hydra''s Lament, Polynomicon, Dreamer''s
    Idol, Tekko-Kagi, Doom Orb, The Crusher, Riptalon, Heartseeker, Heartwood Charm,
    The World Stone, Gem of Focus, Lernaean Bow, Bancroft''s Talon, Soul Reaver, Titan''s
    Bane, Golden Blade, Toxic Blade, Rage, The Cosmic Horror, Demon Blade, Totem of
    Death, Pendulum Blade.'
  slot_scores:
    Transcendence:
      total: 0.57
      efficiency: 0.5
      win: 0.83
      pick: 0.15
      fit: 0.11
    Dagger of Frenzy:
      total: 0.54
      efficiency: 0.42
      win: 0.75
      pick: 0.27
      fit: 0.28
    Silverbranch Bow:
      total: 0.55
      efficiency: 0.49
      win: 0.67
      pick: 0.37
      fit: 0.42
    Rod of Tahuti:
      total: 0.58
      efficiency: 0.82
      win: 0.53
      pick: 0.0
      fit: 0.35
    Qin's Blade:
      total: 0.59
      efficiency: 0.39
      win: 0.78
      pick: 0.48
      fit: 0.48
    Soul Gem:
      total: 0.54
      efficiency: 0.58
      win: 0.53
      pick: 0.0
      fit: 0.63
  community_ordered:
  - Transcendence
  - Dagger of Frenzy
  - Silverbranch Bow
  - Qin's Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: str-int
  slot_order:
  - Transcendence
  - Tyrfing
  - Dagger of Frenzy
  - Death Metal
  - Silverbranch Bow
  - Qin's Blade
  flex_slots:
  - Death Metal
  - Tyrfing
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Dreamer's Idol — CC-immunity / cleanse
    swap_item: Dreamer's Idol
  - vs_tag: magic_heavy
    swap: Shield Splitter — magical protection
    swap_item: Shield Splitter
  - vs_tag: physical_heavy
    swap: Helm of Radiance — physical protection
    swap_item: Helm of Radiance
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Hybrid Strength + Intelligence — this kit scales on both (efficiency
    + fit + win/pick). Underrated for this god: Rod of Tahuti, Death Metal, Nimble
    Ring, Bragi''s Harp, Gluttonous Grimoire, Soul Gem, The Reaper, Blood-Bound Book,
    Tekko-Kagi, Obsidian Shard, Spear of the Magus, The Crusher, Ancient Signet, Spear
    of Desolation, Bracer of The Abyss, Lernaean Bow, Heartseeker, Dreamer''s Idol,
    Riptalon, Polynomicon, Golden Blade, Titan''s Bane, Jotunn''s Revenge, Doom Orb,
    Rage, Demon Blade, The World Stone, Toxic Blade, Bancroft''s Talon, Soul Reaver,
    Hydra''s Lament, Avatar''s Parashu, Deathbringer, The Cosmic Horror, Barbed Carver,
    Triton''s Conch, Musashi''s Dual Swords.'
  slot_scores:
    Transcendence:
      total: 0.58
      efficiency: 0.5
      win: 0.83
      pick: 0.15
      fit: 0.18
    Tyrfing:
      total: 0.52
      efficiency: 0.54
      win: 0.5
      pick: 0.44
      fit: 0.6
    Dagger of Frenzy:
      total: 0.55
      efficiency: 0.42
      win: 0.75
      pick: 0.27
      fit: 0.31
    Death Metal:
      total: 0.54
      efficiency: 0.62
      win: 0.53
      pick: 0.0
      fit: 0.57
    Silverbranch Bow:
      total: 0.56
      efficiency: 0.49
      win: 0.67
      pick: 0.37
      fit: 0.47
    Qin's Blade:
      total: 0.59
      efficiency: 0.39
      win: 0.78
      pick: 0.48
      fit: 0.51
  community_ordered:
  - Transcendence
  - Tyrfing
  - Dagger of Frenzy
  - Silverbranch Bow
  - Qin's Blade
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
  - Lernaean Bow
  - Dominance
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
    Underrated for this god: Demon Blade, Golden Blade, Lernaean Bow, Rage, Riptalon,
    Deathbringer, Tekko-Kagi, Musashi''s Dual Swords, Sun Beam Bow, Toxic Blade, Barbed
    Carver, The Reaper, Hydra''s Lament, Bloodforge, Hastened Fatalis, Heartseeker,
    Runeforged Hammer, The Crusher, Avenging Blade, Vital Amplifier, Sanguine Lash.'
  slot_scores:
    Golden Blade:
      total: 0.51
      efficiency: 0.45
      win: 0.53
      pick: 0.0
      fit: 0.73
    Lernaean Bow:
      total: 0.5
      efficiency: 0.48
      win: 0.53
      pick: 0.0
      fit: 0.64
    Tyrfing:
      total: 0.56
      efficiency: 0.54
      win: 0.5
      pick: 0.44
      fit: 0.83
    Dominance:
      total: 0.53
      efficiency: 0.48
      win: 0.57
      pick: 0.26
      fit: 0.64
    Qin's Blade:
      total: 0.62
      efficiency: 0.39
      win: 0.78
      pick: 0.48
      fit: 0.72
    Demon Blade:
      total: 0.51
      efficiency: 0.39
      win: 0.53
      pick: 0.0
      fit: 0.87
  community_ordered:
  - Tyrfing
  - Dominance
  - Qin's Blade
  starter: *id001
  relic: *id002
community_aspects:
  source: SmiteBrain per-match feed, obsidian+ (data/Analysis/aspect_matches)
  complete_from: '2026-11-17'
  minimum_matches: 30
  window_rule: the newest patch window; else the last closed one; else the newest
    windows pooled, reaching back one closed window at a time, until they hold minimum_matches
    of the aspect's matches
  item_changes: an item is flagged when its cost, tier or stats moved at a patch after
    the oldest window read (data/Analysis/snapshots); a passive change is not recorded
    there and is never flagged
  aspects:
  - aspect: Aspect of the Nightstalker
    status: shown
    windows:
    - ob49
    patches: OB49
    window_rule: last closed
    window_start: '2026-12-01'
    window_end: '2026-12-15'
    matches: 111
    wins: 61
    win_share: 0.55
    aggregate:
      aspect_matches: 140
      aspect_win_rate: 0.5
      no_aspect_matches: 1181
      no_aspect_win_rate: 0.558
    roles:
    - role: Mid
      matches: 75
      share: 0.68
    - role: Carry
      matches: 18
      share: 0.16
    - role: Solo
      matches: 16
      share: 0.14
    - role: Jungle
      matches: 2
      share: 0.02
    base_role: Carry
    base_role_share: 0.16
    role_shift:
      role: Mid
      share: 0.68
      says: 'most Aspect of the Nightstalker players do not play Carry: Mid 68%, Carry
        16%'
    items:
    - name: Rod of Tahuti
      share: 0.77
    - name: Spear of Desolation
      share: 0.52
    - name: The Cosmic Horror
      share: 0.41
    - name: Obsidian Shard
      share: 0.33
    - name: Spear of the Magus
      share: 0.32
    - name: Totem of Death
      share: 0.31
    - name: Ancient Signet
      share: 0.29
    - name: Chronos' Pendant
      share: 0.28
    starters:
    - name: Pendulum of the Ages
      share: 0.32
    - name: Archmage's Gem
      share: 0.25
    - name: Bluestone Brooch
      share: 0.14
    - name: Conduit Gem
      share: 0.12
    - name: Sands Of Time
      share: 0.11
    - name: Bluestone Pendant
      share: 0.05
    - name: Death's Embrace
      share: 0.01
    relics:
    - name: Aegis of Acceleration
      share: 0.49
    - name: Purification Beads
      share: 0.49
    - name: Blink Rune
      share: 0.02
    matches_by_window:
      ob50: 3
      ob49: 111
      ob48: 116
---

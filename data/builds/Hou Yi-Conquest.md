---
type: smite-build
god: Hou Yi
mode: Conquest
builds:
- source: community
  aspect: null
  aspect_pick_rate: null
  aspect_win_rate: null
  slot_order:
  - name: Bloodforge
    pick_rate: 0.5
    win_rate: 0.0
    alternates:
    - name: Devourer's Gauntlet
      pick_rate: 0.5
      win_rate: 0.5
  - name: Dagger of Frenzy
    pick_rate: 0.75
    win_rate: 0.33
    alternates:
    - name: Bow
      pick_rate: 0.25
      win_rate: 0.0
  - name: Dominance
    pick_rate: 0.5
    win_rate: 0.5
    alternates:
    - name: Hunter's Bow
      pick_rate: 0.25
      win_rate: 0.0
    - name: Xibalban Effigy
      pick_rate: 0.25
      win_rate: 0.0
  - name: Demon Blade
    pick_rate: 0.25
    win_rate: 0.0
    alternates:
    - name: Dominance
      pick_rate: 0.25
      win_rate: 0.0
    - name: Silverbranch Bow
      pick_rate: 0.25
      win_rate: 1.0
  - name: Odysseus' Bow
    pick_rate: 0.25
    win_rate: 1.0
    alternates:
    - name: Skeggox
      pick_rate: 0.25
      win_rate: 0.0
    - name: The Executioner
      pick_rate: 0.25
      win_rate: 0.0
  - name: Deathbringer
    pick_rate: 0.25
    win_rate: 0.0
    alternates:
    - name: Sabre
      pick_rate: 0.25
      win_rate: 0.0
  community_starters:
  - name: Gilded Arrow
    pick_rate: 0.75
    win_rate: 0.33
  - name: Sharpshooter's Arrow
    pick_rate: 0.25
    win_rate: 0.0
  community_relics:
  - name: Purification Beads
    pick_rate: 0.75
    win_rate: 0.33
  - name: Aegis of Acceleration
    pick_rate: 0.25
    win_rate: 0.0
  starter_sightings:
  - name: Gilded Arrow
    pick_rate: 0.75
    win_rate: 0.33
  - name: Sharpshooter's Arrow
    pick_rate: 0.25
    win_rate: 0.0
  relic_sightings:
  - name: Purification Beads
    pick_rate: 0.75
    win_rate: 0.33
  - name: Aegis of Acceleration
    pick_rate: 0.25
    win_rate: 0.0
  source_url: https://smitebrain.com/gods/hou-yi/
  last_verified: '2026-12-16'
  god_win_rate: 0.25
  god_matches_won: 1
  god_matches_played: 4
  god_division: obsidian
  god_window_start: '2026-12-15'
  god_window_end: '2026-12-16'
  god_matches_analyzed: 1718
  starter:
    base: Gilded Arrow
    upgrade: Sharpshooter's Arrow
    pick_rate: 1.0
    win_rate: 0.2475
    matches: 4
    basis: community
  relic:
    name: Purification Beads
    pick_rate: 0.75
    win_rate: 0.33
    matches: 3
    basis: community
- source: suggested
  archetype: core
  slot_order:
  - Tyrfing
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  flex_slots:
  - Dagger of Frenzy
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
  rationale: 'Top weighted-score core (efficiency + fit + win/pick). Underrated for
    this god: Tyrfing, Jotunn''s Revenge, Lernaean Bow, The Reaper, Tekko-Kagi, Golden
    Blade, Rage, Riptalon, Hydra''s Lament, Qin''s Blade, The Crusher, Heartseeker,
    Toxic Blade, Arondight, Titan''s Bane, Berserker''s Shield, Barbed Carver, Musashi''s
    Dual Swords, Runeforged Hammer, Avatar''s Parashu, Sun Beam Bow, Pendulum Blade,
    Avenging Blade.'
  slot_scores:
    Tyrfing:
      total: 0.29
      efficiency: 0.54
      win: 0.0
      pick: 0.0
      fit: 0.71
    Dagger of Frenzy:
      total: 0.41
      efficiency: 0.42
      win: 0.33
      pick: 1.0
      fit: 0.42
    Devourer's Gauntlet:
      total: 0.43
      efficiency: 0.4
      win: 0.5
      pick: 0.5
      fit: 0.31
    Odysseus' Bow:
      total: 0.67
      efficiency: 0.38
      win: 1.0
      pick: 0.54
      fit: 0.4
    Dominance:
      total: 0.52
      efficiency: 0.48
      win: 0.5
      pick: 0.78
      fit: 0.59
    Silverbranch Bow:
      total: 0.71
      efficiency: 0.49
      win: 1.0
      pick: 0.42
      fit: 0.48
  community_ordered:
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  starter: &id001
    base: Gilded Arrow
    upgrade: Sharpshooter's Arrow
    pick_rate: 1.0
    win_rate: 0.2475
    matches: 4
    basis: community
  relic: &id002
    name: Purification Beads
    pick_rate: 0.75
    win_rate: 0.33
    matches: 3
    basis: community
- source: suggested
  archetype: mana-stack
  slot_order:
  - Jotunn's Revenge
  - Devourer's Gauntlet
  - Transcendence
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  flex_slots:
  - Jotunn's Revenge
  - Transcendence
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
  rationale: 'mana-stack (efficiency + fit + win/pick). Underrated for this god: Jotunn''s
    Revenge, Tyrfing, Hydra''s Lament, The Reaper, Heartseeker, Tekko-Kagi, The Crusher,
    Lernaean Bow, Titan''s Bane, Arondight, Rage, Golden Blade, Riptalon, Transcendence,
    Pendulum Blade, Toxic Blade, Avatar''s Parashu, Qin''s Blade, Genji''s Guard,
    Runeforged Hammer, Barbed Carver, Avenging Blade, Musashi''s Dual Swords.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.29
      efficiency: 0.65
      win: 0.0
      pick: 0.0
      fit: 0.44
    Devourer's Gauntlet:
      total: 0.42
      efficiency: 0.4
      win: 0.5
      pick: 0.5
      fit: 0.24
    Transcendence:
      total: 0.21
      efficiency: 0.5
      win: 0.0
      pick: 0.0
      fit: 0.24
    Odysseus' Bow:
      total: 0.65
      efficiency: 0.38
      win: 1.0
      pick: 0.54
      fit: 0.26
    Dominance:
      total: 0.51
      efficiency: 0.48
      win: 0.5
      pick: 0.78
      fit: 0.5
    Silverbranch Bow:
      total: 0.69
      efficiency: 0.49
      win: 1.0
      pick: 0.42
      fit: 0.34
  community_ordered:
  - Devourer's Gauntlet
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  starter: *id001
  relic: *id002
- source: suggested
  archetype: crit
  slot_order:
  - Rage
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  - Demon Blade
  - Deathbringer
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
    this god: Tyrfing, Jotunn''s Revenge, The Reaper, Rage, Lernaean Bow, Tekko-Kagi,
    Golden Blade, Hydra''s Lament, Riptalon, The Crusher, Qin''s Blade, Heartseeker,
    Toxic Blade, Arondight, Titan''s Bane, Musashi''s Dual Swords, Barbed Carver,
    Berserker''s Shield, Runeforged Hammer, Avatar''s Parashu, Pendulum Blade, Sun
    Beam Bow, Avenging Blade.'
  slot_scores:
    Rage:
      total: 0.25
      efficiency: 0.49
      win: 0.0
      pick: 0.0
      fit: 0.52
    Odysseus' Bow:
      total: 0.66
      efficiency: 0.38
      win: 1.0
      pick: 0.54
      fit: 0.37
    Dominance:
      total: 0.51
      efficiency: 0.48
      win: 0.5
      pick: 0.78
      fit: 0.55
    Silverbranch Bow:
      total: 0.71
      efficiency: 0.49
      win: 1.0
      pick: 0.42
      fit: 0.45
    Demon Blade:
      total: 0.28
      efficiency: 0.39
      win: 0.0
      pick: 0.42
      fit: 0.79
    Deathbringer:
      total: 0.27
      efficiency: 0.44
      win: 0.0
      pick: 0.77
      fit: 0.52
  community_ordered:
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  - Demon Blade
  - Deathbringer
  starter: *id001
  relic: *id002
- source: suggested
  archetype: bruiser
  slot_order:
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  - Amanita Charm
  flex_slots:
  - Dagger of Frenzy
  - Amanita Charm
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Mantle Of Discord — CC-immunity / cleanse
    swap_item: Mantle Of Discord
  - vs_tag: magic_heavy
    swap: Kinetic Cuirass — magical protection
    swap_item: Kinetic Cuirass
  - vs_tag: physical_heavy
    swap: Berserker's Shield — physical protection
    swap_item: Berserker's Shield
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Lifesteal bruiser skew (efficiency + fit + win/pick). Underrated for
    this god: Amanita Charm, Berserker''s Shield, Shield of the Phoenix, Kinetic Cuirass,
    The Reaper, Phoenix Feather, Yogi''s Necklace, Tyrfing, Golden Blade, Riptalon,
    Shield Splitter, Freya''s Tears, Runeforged Hammer, Draconic Scale, Chandra''s
    Grace, Pharaoh''s Curse, Shogun''s Ofuda, Erosion, Shifter''s Shield, Toxic Blade,
    Regrowth Striders, Lernaean Bow, Umbral Link, Glorious Pridwen, Qin''s Blade,
    Spirit Robe.'
  slot_scores:
    Dagger of Frenzy:
      total: 0.39
      efficiency: 0.42
      win: 0.33
      pick: 1.0
      fit: 0.26
    Devourer's Gauntlet:
      total: 0.46
      efficiency: 0.4
      win: 0.5
      pick: 0.5
      fit: 0.49
    Odysseus' Bow:
      total: 0.65
      efficiency: 0.38
      win: 1.0
      pick: 0.54
      fit: 0.29
    Dominance:
      total: 0.49
      efficiency: 0.48
      win: 0.5
      pick: 0.78
      fit: 0.41
    Silverbranch Bow:
      total: 0.69
      efficiency: 0.49
      win: 1.0
      pick: 0.42
      fit: 0.3
    Amanita Charm:
      total: 0.34
      efficiency: 0.68
      win: 0.0
      pick: 0.0
      fit: 0.67
  community_ordered:
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  starter: *id001
  relic: *id002
- source: suggested
  archetype: anti-tank
  slot_order:
  - Jotunn's Revenge
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  flex_slots:
  - Dagger of Frenzy
  - Jotunn's Revenge
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Avatar's Parashu — CC-immunity / cleanse
    swap_item: Avatar's Parashu
  - vs_tag: magic_heavy
    swap: Screeching Gargoyle — magical protection
    swap_item: Screeching Gargoyle
  - vs_tag: physical_heavy
    swap: Berserker's Shield — physical protection
    swap_item: Berserker's Shield
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Full-penetration anti-tank skew (efficiency + fit + win/pick). Underrated
    for this god: Jotunn''s Revenge, The Reaper, Tekko-Kagi, Tyrfing, Riptalon, The
    Crusher, Heartseeker, Titan''s Bane, Toxic Blade, Lernaean Bow, Hydra''s Lament,
    Avatar''s Parashu, Avenging Blade, Golden Blade, Rage, Pendulum Blade, Qin''s
    Blade, Arondight, Oath-Sworn Spear, Runeforged Hammer, Barbed Carver, Screeching
    Gargoyle, Musashi''s Dual Swords.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.3
      efficiency: 0.65
      win: 0.0
      pick: 0.0
      fit: 0.49
    Dagger of Frenzy:
      total: 0.39
      efficiency: 0.42
      win: 0.33
      pick: 1.0
      fit: 0.3
    Devourer's Gauntlet:
      total: 0.42
      efficiency: 0.4
      win: 0.5
      pick: 0.5
      fit: 0.22
    Odysseus' Bow:
      total: 0.66
      efficiency: 0.38
      win: 1.0
      pick: 0.54
      fit: 0.31
    Dominance:
      total: 0.5
      efficiency: 0.48
      win: 0.5
      pick: 0.78
      fit: 0.45
    Silverbranch Bow:
      total: 0.74
      efficiency: 0.49
      win: 1.0
      pick: 0.42
      fit: 0.63
  community_ordered:
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  starter: *id001
  relic: *id002
- source: suggested
  archetype: attack-speed
  slot_order:
  - Tyrfing
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  flex_slots:
  - Dagger of Frenzy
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
  rationale: 'Basic-attack DPS skew (efficiency + fit + win/pick). Underrated for
    this god: Tyrfing, Jotunn''s Revenge, Golden Blade, Riptalon, Lernaean Bow, The
    Reaper, Tekko-Kagi, Qin''s Blade, Hydra''s Lament, Rage, Toxic Blade, The Crusher,
    Heartseeker, Arondight, Titan''s Bane, Berserker''s Shield, Sun Beam Bow, Runeforged
    Hammer, Barbed Carver, Musashi''s Dual Swords, Avenging Blade, Hastened Fatalis.'
  slot_scores:
    Tyrfing:
      total: 0.29
      efficiency: 0.54
      win: 0.0
      pick: 0.0
      fit: 0.7
    Dagger of Frenzy:
      total: 0.42
      efficiency: 0.42
      win: 0.33
      pick: 1.0
      fit: 0.45
    Devourer's Gauntlet:
      total: 0.42
      efficiency: 0.4
      win: 0.5
      pick: 0.5
      fit: 0.24
    Odysseus' Bow:
      total: 0.66
      efficiency: 0.38
      win: 1.0
      pick: 0.54
      fit: 0.37
    Dominance:
      total: 0.51
      efficiency: 0.48
      win: 0.5
      pick: 0.78
      fit: 0.52
    Silverbranch Bow:
      total: 0.72
      efficiency: 0.49
      win: 1.0
      pick: 0.42
      fit: 0.5
  community_ordered:
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  starter: *id001
  relic: *id002
- source: suggested
  archetype: cooldown
  slot_order:
  - Jotunn's Revenge
  - Hydra's Lament
  - Odysseus' Bow
  - Dominance
  - Arondight
  - Silverbranch Bow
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
    Tyrfing, Arondight, The Reaper, Lernaean Bow, Damaru, Genji''s Guard, Tekko-Kagi,
    Rage, Riptalon, Golden Blade, Pendulum Blade, The Crusher, Qin''s Blade, Heartseeker,
    Breastplate of Valor, Chandra''s Grace, Titan''s Bane, Toxic Blade, Barbed Carver,
    Screeching Gargoyle, Freya''s Tears, Gladiator''s Shield.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.29
      efficiency: 0.65
      win: 0.0
      pick: 0.0
      fit: 0.43
    Hydra's Lament:
      total: 0.27
      efficiency: 0.55
      win: 0.0
      pick: 0.0
      fit: 0.5
    Odysseus' Bow:
      total: 0.65
      efficiency: 0.38
      win: 1.0
      pick: 0.54
      fit: 0.3
    Dominance:
      total: 0.49
      efficiency: 0.48
      win: 0.5
      pick: 0.78
      fit: 0.39
    Arondight:
      total: 0.24
      efficiency: 0.53
      win: 0.0
      pick: 0.0
      fit: 0.4
    Silverbranch Bow:
      total: 0.69
      efficiency: 0.49
      win: 1.0
      pick: 0.42
      fit: 0.32
  community_ordered:
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  starter: *id001
  relic: *id002
- source: suggested
  archetype: intelligence
  slot_order:
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Death Metal
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  flex_slots:
  - Dagger of Frenzy
  - Death Metal
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Dreamer's Idol — CC-immunity / cleanse
    swap_item: Dreamer's Idol
  - vs_tag: magic_heavy
    swap: Genji's Guard — magical protection
    swap_item: Genji's Guard
  - vs_tag: physical_heavy
    swap: Berserker's Shield — physical protection
    swap_item: Berserker's Shield
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Off-type Intelligence build — this kit scales on it (efficiency + fit
    + win/pick). Underrated for this god: Rod of Tahuti, Soul Gem, Death Metal, Jotunn''s
    Revenge, Spear of Desolation, Nimble Ring, Gluttonous Grimoire, Tyrfing, Bragi''s
    Harp, Blood-Bound Book, Obsidian Shard, The Reaper, Ancient Signet, Spear of the
    Magus, Chronos'' Pendant, Hydra''s Lament, Bracer of The Abyss, Polynomicon, Dreamer''s
    Idol, Tekko-Kagi, Doom Orb, The Crusher, Heartseeker, Lernaean Bow, Heartwood
    Charm, The World Stone, Gem of Focus, Riptalon, Bancroft''s Talon, Soul Reaver,
    Titan''s Bane, Rage, Golden Blade, Toxic Blade, The Cosmic Horror, Qin''s Blade,
    Totem of Death, Pendulum Blade.'
  slot_scores:
    Dagger of Frenzy:
      total: 0.39
      efficiency: 0.42
      win: 0.33
      pick: 1.0
      fit: 0.25
    Devourer's Gauntlet:
      total: 0.42
      efficiency: 0.4
      win: 0.5
      pick: 0.5
      fit: 0.18
    Death Metal:
      total: 0.29
      efficiency: 0.62
      win: 0.0
      pick: 0.0
      fit: 0.5
    Odysseus' Bow:
      total: 0.65
      efficiency: 0.38
      win: 1.0
      pick: 0.54
      fit: 0.28
    Dominance:
      total: 0.49
      efficiency: 0.48
      win: 0.5
      pick: 0.78
      fit: 0.39
    Silverbranch Bow:
      total: 0.7
      efficiency: 0.49
      win: 1.0
      pick: 0.42
      fit: 0.39
  community_ordered:
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  starter: *id001
  relic: *id002
- source: suggested
  archetype: str-int
  slot_order:
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Death Metal
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  flex_slots:
  - Dagger of Frenzy
  - Death Metal
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Dreamer's Idol — CC-immunity / cleanse
    swap_item: Dreamer's Idol
  - vs_tag: magic_heavy
    swap: Shield Splitter — magical protection
    swap_item: Shield Splitter
  - vs_tag: physical_heavy
    swap: Berserker's Shield — physical protection
    swap_item: Berserker's Shield
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Hybrid Strength + Intelligence — this kit scales on both (efficiency
    + fit + win/pick). Underrated for this god: Rod of Tahuti, Death Metal, Soul Gem,
    Jotunn''s Revenge, Tyrfing, Nimble Ring, Spear of Desolation, Bragi''s Harp, Gluttonous
    Grimoire, The Reaper, Blood-Bound Book, Obsidian Shard, Tekko-Kagi, Spear of the
    Magus, Ancient Signet, The Crusher, Bracer of The Abyss, Hydra''s Lament, Lernaean
    Bow, Heartseeker, Dreamer''s Idol, Polynomicon, Titan''s Bane, Riptalon, Doom
    Orb, Chronos'' Pendant, Rage, Golden Blade, The World Stone, Bancroft''s Talon,
    Soul Reaver, Toxic Blade, Avatar''s Parashu, Qin''s Blade, The Cosmic Horror,
    Pendulum Blade, Barbed Carver.'
  slot_scores:
    Dagger of Frenzy:
      total: 0.39
      efficiency: 0.42
      win: 0.33
      pick: 1.0
      fit: 0.27
    Devourer's Gauntlet:
      total: 0.43
      efficiency: 0.4
      win: 0.5
      pick: 0.5
      fit: 0.25
    Death Metal:
      total: 0.3
      efficiency: 0.62
      win: 0.0
      pick: 0.0
      fit: 0.55
    Odysseus' Bow:
      total: 0.65
      efficiency: 0.38
      win: 1.0
      pick: 0.54
      fit: 0.29
    Dominance:
      total: 0.5
      efficiency: 0.48
      win: 0.5
      pick: 0.78
      fit: 0.47
    Silverbranch Bow:
      total: 0.7
      efficiency: 0.49
      win: 1.0
      pick: 0.42
      fit: 0.42
  community_ordered:
  - Dagger of Frenzy
  - Devourer's Gauntlet
  - Odysseus' Bow
  - Dominance
  - Silverbranch Bow
  starter: *id001
  relic: *id002
- source: suggested
  archetype: model
  slot_order:
  - Golden Blade
  - Lernaean Bow
  - Tyrfing
  - Dominance
  - Riptalon
  - Demon Blade
  flex_slots:
  - Dominance
  - Riptalon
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
    Underrated for this god: Tyrfing, Golden Blade, Lernaean Bow, Riptalon, Tekko-Kagi,
    Qin''s Blade, Rage, Jotunn''s Revenge, The Reaper, Toxic Blade, Heartseeker, Hydra''s
    Lament, Musashi''s Dual Swords, The Crusher, Titan''s Bane, Barbed Carver, Sun
    Beam Bow, Berserker''s Shield, Arondight, Runeforged Hammer, Pendulum Blade, Avenging
    Blade, Avatar''s Parashu.'
  slot_scores:
    Golden Blade:
      total: 0.25
      efficiency: 0.45
      win: 0.0
      pick: 0.0
      fit: 0.61
    Lernaean Bow:
      total: 0.25
      efficiency: 0.48
      win: 0.0
      pick: 0.0
      fit: 0.59
    Tyrfing:
      total: 0.29
      efficiency: 0.54
      win: 0.0
      pick: 0.0
      fit: 0.71
    Dominance:
      total: 0.52
      efficiency: 0.48
      win: 0.5
      pick: 0.78
      fit: 0.59
    Riptalon:
      total: 0.24
      efficiency: 0.45
      win: 0.0
      pick: 0.0
      fit: 0.59
    Demon Blade:
      total: 0.28
      efficiency: 0.39
      win: 0.0
      pick: 0.42
      fit: 0.79
  community_ordered:
  - Dominance
  - Demon Blade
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
  - aspect: Aspect of the Mark
    status: shown
    windows:
    - ob49
    patches: OB49
    window_rule: last closed
    window_start: '2026-12-01'
    window_end: '2026-12-15'
    matches: 37
    wins: 14
    win_share: 0.38
    aggregate:
      aspect_matches: 41
      aspect_win_rate: 0.341
      no_aspect_matches: 1978
      no_aspect_win_rate: 0.51
    roles:
    - role: Carry
      matches: 36
      share: 0.97
    - role: Jungle
      matches: 1
      share: 0.03
    base_role: Carry
    base_role_share: 0.97
    role_shift: null
    items:
    - name: Devourer's Gauntlet
      share: 0.68
    - name: Odysseus' Bow
      share: 0.54
    - name: Dagger of Frenzy
      share: 0.51
    - name: Dominance
      share: 0.51
    - name: Silverbranch Bow
      share: 0.51
    - name: Tyrfing
      share: 0.49
    - name: The Executioner
      share: 0.46
    - name: Deathbringer
      share: 0.41
    starters:
    - name: Sharpshooter's Arrow
      share: 0.65
    - name: Gilded Arrow
      share: 0.22
    - name: Hunter's Cowl
      share: 0.08
    - name: Bumba's Spear
      share: 0.03
    - name: Death's Embrace
      share: 0.03
    relics:
    - name: Purification Beads
      share: 0.7
    - name: Aegis of Acceleration
      share: 0.3
    matches_by_window:
      ob49: 37
      ob48: 60
---

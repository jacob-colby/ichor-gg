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
  - name: Devourer's Gauntlet
    pick_rate: 0.56
    win_rate: 0.4
    alternates:
    - name: Bloodforge
      pick_rate: 0.33
      win_rate: 0.33
    - name: Dagger of Frenzy
      pick_rate: 0.11
      win_rate: 1.0
  - name: Dagger of Frenzy
    pick_rate: 0.56
    win_rate: 0.4
    alternates:
    - name: Tyrfing
      pick_rate: 0.22
      win_rate: 0.5
    - name: Bloodforge
      pick_rate: 0.11
      win_rate: 1.0
  - name: Dominance
    pick_rate: 0.56
    win_rate: 0.6
    alternates:
    - name: Dagger of Frenzy
      pick_rate: 0.11
      win_rate: 0.0
    - name: Hunter's Bow
      pick_rate: 0.11
      win_rate: 0.0
  - name: Demon Blade
    pick_rate: 0.22
    win_rate: 0.5
    alternates:
    - name: Dominance
      pick_rate: 0.33
      win_rate: 0.33
    - name: Rage
      pick_rate: 0.11
      win_rate: 0.0
  - name: Deathbringer
    pick_rate: 0.22
    win_rate: 0.5
    alternates:
    - name: Qin's Blade
      pick_rate: 0.22
      win_rate: 0.5
    - name: Manchu Bow
      pick_rate: 0.11
      win_rate: 1.0
  - name: Manchu Bow
    pick_rate: 0.22
    win_rate: 0.5
    alternates:
    - name: Deathbringer
      pick_rate: 0.11
      win_rate: 0.0
    - name: Riptalon
      pick_rate: 0.11
      win_rate: 0.0
  community_starters:
  - name: Sharpshooter's Arrow
    pick_rate: 0.67
    win_rate: 0.5
  - name: Gilded Arrow
    pick_rate: 0.33
    win_rate: 0.33
  community_relics:
  - name: Purification Beads
    pick_rate: 0.67
    win_rate: 0.5
  - name: Aegis of Acceleration
    pick_rate: 0.33
    win_rate: 0.33
  starter_sightings:
  - name: Sharpshooter's Arrow
    pick_rate: 0.67
    win_rate: 0.5
  - name: Gilded Arrow
    pick_rate: 0.33
    win_rate: 0.33
  relic_sightings:
  - name: Purification Beads
    pick_rate: 0.67
    win_rate: 0.5
  - name: Aegis of Acceleration
    pick_rate: 0.33
    win_rate: 0.33
  source_url: https://smitebrain.com/gods/hou-yi/
  last_verified: '2026-12-17'
  god_win_rate: 0.4444444444444444
  god_matches_won: 4
  god_matches_played: 9
  god_division: obsidian
  god_window_start: '2026-12-15'
  god_window_end: '2026-12-17'
  god_matches_analyzed: 2642
  starter:
    base: Gilded Arrow
    upgrade: Sharpshooter's Arrow
    pick_rate: 1.0
    win_rate: 0.4439
    matches: 9
    basis: community
  relic:
    name: Purification Beads
    pick_rate: 0.67
    win_rate: 0.5
    matches: 6
    basis: community
- source: suggested
  archetype: core
  slot_order:
  - Jotunn's Revenge
  - Tyrfing
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  flex_slots:
  - Deathbringer
  - Jotunn's Revenge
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
    this god: Jotunn''s Revenge, Lernaean Bow, The Reaper, Tekko-Kagi, Golden Blade,
    Hydra''s Lament, Silverbranch Bow, The Crusher, Heartseeker, Toxic Blade, Arondight,
    Titan''s Bane, Berserker''s Shield, Barbed Carver, Musashi''s Dual Swords, Runeforged
    Hammer, Avatar''s Parashu, Sun Beam Bow, Pendulum Blade, Odysseus'' Bow, Avenging
    Blade.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.47
      efficiency: 0.65
      win: 0.45
      pick: 0.0
      fit: 0.29
    Tyrfing:
      total: 0.53
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.71
    Dominance:
      total: 0.57
      efficiency: 0.48
      win: 0.6
      pick: 0.87
      fit: 0.59
    Qin's Blade:
      total: 0.48
      efficiency: 0.39
      win: 0.5
      pick: 0.48
      fit: 0.62
    Demon Blade:
      total: 0.5
      efficiency: 0.39
      win: 0.5
      pick: 0.37
      fit: 0.79
    Deathbringer:
      total: 0.47
      efficiency: 0.44
      win: 0.5
      pick: 0.48
      fit: 0.49
  community_ordered:
  - Tyrfing
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  starter: &id001
    base: Gilded Arrow
    upgrade: Sharpshooter's Arrow
    pick_rate: 1.0
    win_rate: 0.4439
    matches: 9
    basis: community
  relic: &id002
    name: Purification Beads
    pick_rate: 0.67
    win_rate: 0.5
    matches: 6
    basis: community
- source: suggested
  archetype: mana-stack
  slot_order:
  - Jotunn's Revenge
  - Transcendence
  - Tyrfing
  - Dominance
  - Hydra's Lament
  - Demon Blade
  flex_slots:
  - Demon Blade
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
    Revenge, Hydra''s Lament, The Reaper, Heartseeker, Tekko-Kagi, The Crusher, Lernaean
    Bow, Titan''s Bane, Arondight, Silverbranch Bow, Golden Blade, Transcendence,
    Pendulum Blade, Toxic Blade, Avatar''s Parashu, Genji''s Guard, Runeforged Hammer,
    Barbed Carver, Avenging Blade, Musashi''s Dual Swords, Odysseus'' Bow.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.5
      efficiency: 0.65
      win: 0.45
      pick: 0.0
      fit: 0.44
    Transcendence:
      total: 0.41
      efficiency: 0.5
      win: 0.45
      pick: 0.0
      fit: 0.24
    Tyrfing:
      total: 0.5
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.5
    Dominance:
      total: 0.55
      efficiency: 0.48
      win: 0.6
      pick: 0.87
      fit: 0.5
    Hydra's Lament:
      total: 0.46
      efficiency: 0.55
      win: 0.45
      pick: 0.0
      fit: 0.42
    Demon Blade:
      total: 0.46
      efficiency: 0.39
      win: 0.5
      pick: 0.37
      fit: 0.5
  community_ordered:
  - Tyrfing
  - Dominance
  - Demon Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: crit
  slot_order:
  - Tyrfing
  - Musashi's Dual Swords
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  flex_slots:
  - Qin's Blade
  - Musashi's Dual Swords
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
    this god: Jotunn''s Revenge, The Reaper, Lernaean Bow, Tekko-Kagi, Golden Blade,
    Hydra''s Lament, Silverbranch Bow, The Crusher, Heartseeker, Toxic Blade, Arondight,
    Titan''s Bane, Musashi''s Dual Swords, Barbed Carver, Berserker''s Shield, Runeforged
    Hammer, Avatar''s Parashu, Pendulum Blade, Sun Beam Bow, Avenging Blade, Odysseus''
    Bow.'
  slot_scores:
    Tyrfing:
      total: 0.53
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.67
    Musashi's Dual Swords:
      total: 0.41
      efficiency: 0.37
      win: 0.45
      pick: 0.0
      fit: 0.52
    Dominance:
      total: 0.56
      efficiency: 0.48
      win: 0.6
      pick: 0.87
      fit: 0.55
    Qin's Blade:
      total: 0.48
      efficiency: 0.39
      win: 0.5
      pick: 0.48
      fit: 0.59
    Demon Blade:
      total: 0.5
      efficiency: 0.39
      win: 0.5
      pick: 0.37
      fit: 0.79
    Deathbringer:
      total: 0.48
      efficiency: 0.44
      win: 0.5
      pick: 0.48
      fit: 0.52
  community_ordered:
  - Tyrfing
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  starter: *id001
  relic: *id002
- source: suggested
  archetype: bruiser
  slot_order:
  - Berserker's Shield
  - Kinetic Cuirass
  - Shield of the Phoenix
  - Dominance
  - Tyrfing
  - Amanita Charm
  flex_slots:
  - Shield of the Phoenix
  - Kinetic Cuirass
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Mantle Of Discord — CC-immunity / cleanse
    swap_item: Mantle Of Discord
  - vs_tag: magic_heavy
    swap: Phoenix Feather — magical protection
    swap_item: Phoenix Feather
  - vs_tag: physical_heavy
    swap: Shield Splitter — physical protection
    swap_item: Shield Splitter
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Lifesteal bruiser skew (efficiency + fit + win/pick). Underrated for
    this god: Amanita Charm, Berserker''s Shield, Shield of the Phoenix, Kinetic Cuirass,
    The Reaper, Phoenix Feather, Yogi''s Necklace, Golden Blade, Shield Splitter,
    Freya''s Tears, Runeforged Hammer, Draconic Scale, Chandra''s Grace, Pharaoh''s
    Curse, Shogun''s Ofuda, Erosion, Shifter''s Shield, Toxic Blade, Regrowth Striders,
    Lernaean Bow, Umbral Link, Glorious Pridwen, Spirit Robe.'
  slot_scores:
    Berserker's Shield:
      total: 0.52
      efficiency: 0.72
      win: 0.45
      pick: 0.0
      fit: 0.45
    Kinetic Cuirass:
      total: 0.49
      efficiency: 0.61
      win: 0.45
      pick: 0.0
      fit: 0.47
    Shield of the Phoenix:
      total: 0.49
      efficiency: 0.57
      win: 0.45
      pick: 0.0
      fit: 0.58
    Dominance:
      total: 0.54
      efficiency: 0.48
      win: 0.6
      pick: 0.87
      fit: 0.41
    Tyrfing:
      total: 0.5
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.48
    Amanita Charm:
      total: 0.54
      efficiency: 0.68
      win: 0.45
      pick: 0.0
      fit: 0.67
  community_ordered:
  - Dominance
  - Tyrfing
  starter: *id001
  relic: *id002
- source: suggested
  archetype: anti-tank
  slot_order:
  - Jotunn's Revenge
  - Tyrfing
  - Dominance
  - The Reaper
  - Tekko-Kagi
  - Silverbranch Bow
  flex_slots:
  - Tekko-Kagi
  - Silverbranch Bow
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
    for this god: Jotunn''s Revenge, The Reaper, Tekko-Kagi, Silverbranch Bow, The
    Crusher, Heartseeker, Titan''s Bane, Toxic Blade, Lernaean Bow, Hydra''s Lament,
    Avatar''s Parashu, Avenging Blade, Golden Blade, Pendulum Blade, Arondight, The
    Executioner, Oath-Sworn Spear, Runeforged Hammer, Barbed Carver, Screeching Gargoyle,
    Musashi''s Dual Swords, Odysseus'' Bow.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.51
      efficiency: 0.65
      win: 0.45
      pick: 0.0
      fit: 0.49
    Tyrfing:
      total: 0.51
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.54
    Dominance:
      total: 0.55
      efficiency: 0.48
      win: 0.6
      pick: 0.87
      fit: 0.45
    The Reaper:
      total: 0.48
      efficiency: 0.57
      win: 0.45
      pick: 0.0
      fit: 0.54
    Tekko-Kagi:
      total: 0.48
      efficiency: 0.49
      win: 0.45
      pick: 0.0
      fit: 0.68
    Silverbranch Bow:
      total: 0.47
      efficiency: 0.49
      win: 0.45
      pick: 0.0
      fit: 0.63
  community_ordered:
  - Tyrfing
  - Dominance
  starter: *id001
  relic: *id002
- source: suggested
  archetype: attack-speed
  slot_order:
  - Jotunn's Revenge
  - Tyrfing
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  flex_slots:
  - Jotunn's Revenge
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
  rationale: 'Basic-attack DPS skew (efficiency + fit + win/pick). Underrated for
    this god: Jotunn''s Revenge, Golden Blade, Silverbranch Bow, Lernaean Bow, The
    Reaper, Tekko-Kagi, Hydra''s Lament, Toxic Blade, The Crusher, Heartseeker, Arondight,
    Titan''s Bane, Berserker''s Shield, Sun Beam Bow, Runeforged Hammer, Barbed Carver,
    Odysseus'' Bow, Musashi''s Dual Swords, Avenging Blade, The Executioner, Hastened
    Fatalis.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.46
      efficiency: 0.65
      win: 0.45
      pick: 0.0
      fit: 0.22
    Tyrfing:
      total: 0.53
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.7
    Dominance:
      total: 0.56
      efficiency: 0.48
      win: 0.6
      pick: 0.87
      fit: 0.52
    Qin's Blade:
      total: 0.48
      efficiency: 0.39
      win: 0.5
      pick: 0.48
      fit: 0.65
    Demon Blade:
      total: 0.48
      efficiency: 0.39
      win: 0.5
      pick: 0.37
      fit: 0.65
    Deathbringer:
      total: 0.46
      efficiency: 0.44
      win: 0.5
      pick: 0.48
      fit: 0.38
  community_ordered:
  - Tyrfing
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  starter: *id001
  relic: *id002
- source: suggested
  archetype: cooldown
  slot_order:
  - Jotunn's Revenge
  - Tyrfing
  - Hydra's Lament
  - Dominance
  - Arondight
  - Qin's Blade
  flex_slots:
  - Qin's Blade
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
    Arondight, The Reaper, Lernaean Bow, Damaru, Genji''s Guard, Tekko-Kagi, Silverbranch
    Bow, Golden Blade, Pendulum Blade, The Crusher, Heartseeker, Breastplate of Valor,
    Chandra''s Grace, Titan''s Bane, Toxic Blade, Barbed Carver, Screeching Gargoyle,
    Freya''s Tears, Odysseus'' Bow, Gladiator''s Shield.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.5
      efficiency: 0.65
      win: 0.45
      pick: 0.0
      fit: 0.43
    Tyrfing:
      total: 0.5
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.47
    Hydra's Lament:
      total: 0.47
      efficiency: 0.55
      win: 0.45
      pick: 0.0
      fit: 0.5
    Dominance:
      total: 0.54
      efficiency: 0.48
      win: 0.6
      pick: 0.87
      fit: 0.39
    Arondight:
      total: 0.45
      efficiency: 0.53
      win: 0.45
      pick: 0.0
      fit: 0.4
    Qin's Blade:
      total: 0.46
      efficiency: 0.39
      win: 0.5
      pick: 0.48
      fit: 0.48
  community_ordered:
  - Tyrfing
  - Dominance
  - Qin's Blade
  starter: *id001
  relic: *id002
- source: suggested
  archetype: intelligence
  slot_order:
  - Jotunn's Revenge
  - Tyrfing
  - Death Metal
  - Dominance
  - Rod of Tahuti
  - Soul Gem
  flex_slots:
  - Death Metal
  - Jotunn's Revenge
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
    Revenge, Spear of Desolation, Nimble Ring, Gluttonous Grimoire, Bragi''s Harp,
    Blood-Bound Book, Obsidian Shard, The Reaper, Ancient Signet, Spear of the Magus,
    Chronos'' Pendant, Hydra''s Lament, Bracer of The Abyss, Polynomicon, Dreamer''s
    Idol, Tekko-Kagi, Doom Orb, The Crusher, Silverbranch Bow, Heartseeker, Lernaean
    Bow, Heartwood Charm, The World Stone, Gem of Focus, Bancroft''s Talon, Soul Reaver,
    Titan''s Bane, Golden Blade, Toxic Blade, The Cosmic Horror, Totem of Death, Pendulum
    Blade.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.49
      efficiency: 0.65
      win: 0.45
      pick: 0.0
      fit: 0.36
    Tyrfing:
      total: 0.5
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.47
    Death Metal:
      total: 0.49
      efficiency: 0.62
      win: 0.45
      pick: 0.0
      fit: 0.5
    Dominance:
      total: 0.54
      efficiency: 0.48
      win: 0.6
      pick: 0.87
      fit: 0.39
    Rod of Tahuti:
      total: 0.54
      efficiency: 0.82
      win: 0.45
      pick: 0.0
      fit: 0.35
    Soul Gem:
      total: 0.5
      efficiency: 0.58
      win: 0.45
      pick: 0.0
      fit: 0.63
  community_ordered:
  - Tyrfing
  - Dominance
  starter: *id001
  relic: *id002
- source: suggested
  archetype: str-int
  slot_order:
  - Jotunn's Revenge
  - Tyrfing
  - Death Metal
  - Dominance
  - Rod of Tahuti
  - Soul Gem
  flex_slots:
  - Soul Gem
  - Jotunn's Revenge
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
    Jotunn''s Revenge, Nimble Ring, Spear of Desolation, Bragi''s Harp, Gluttonous
    Grimoire, The Reaper, Blood-Bound Book, Obsidian Shard, Tekko-Kagi, Spear of the
    Magus, Ancient Signet, The Crusher, Bracer of The Abyss, Hydra''s Lament, Lernaean
    Bow, Heartseeker, Dreamer''s Idol, Polynomicon, Silverbranch Bow, Titan''s Bane,
    Doom Orb, Chronos'' Pendant, Golden Blade, The World Stone, Bancroft''s Talon,
    Soul Reaver, Toxic Blade, Avatar''s Parashu, The Cosmic Horror, Pendulum Blade,
    Barbed Carver.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.48
      efficiency: 0.65
      win: 0.45
      pick: 0.0
      fit: 0.36
    Tyrfing:
      total: 0.51
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.55
    Death Metal:
      total: 0.5
      efficiency: 0.62
      win: 0.45
      pick: 0.0
      fit: 0.55
    Dominance:
      total: 0.55
      efficiency: 0.48
      win: 0.6
      pick: 0.87
      fit: 0.47
    Rod of Tahuti:
      total: 0.54
      efficiency: 0.82
      win: 0.45
      pick: 0.0
      fit: 0.33
    Soul Gem:
      total: 0.49
      efficiency: 0.58
      win: 0.45
      pick: 0.0
      fit: 0.53
  community_ordered:
  - Tyrfing
  - Dominance
  starter: *id001
  relic: *id002
- source: suggested
  archetype: model
  slot_order:
  - Golden Blade
  - Lernaean Bow
  - Tyrfing
  - Dominance
  - Demon Blade
  - Riptalon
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
    Underrated for this god: Golden Blade, Lernaean Bow, Tekko-Kagi, Silverbranch
    Bow, Jotunn''s Revenge, The Reaper, Toxic Blade, Heartseeker, Hydra''s Lament,
    Musashi''s Dual Swords, The Crusher, Titan''s Bane, Barbed Carver, Sun Beam Bow,
    Odysseus'' Bow, Berserker''s Shield, Arondight, Runeforged Hammer, Pendulum Blade,
    Avenging Blade, Avatar''s Parashu.'
  slot_scores:
    Golden Blade:
      total: 0.45
      efficiency: 0.45
      win: 0.45
      pick: 0.0
      fit: 0.61
    Lernaean Bow:
      total: 0.46
      efficiency: 0.48
      win: 0.45
      pick: 0.0
      fit: 0.59
    Tyrfing:
      total: 0.53
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.71
    Dominance:
      total: 0.57
      efficiency: 0.48
      win: 0.6
      pick: 0.87
      fit: 0.59
    Demon Blade:
      total: 0.5
      efficiency: 0.39
      win: 0.5
      pick: 0.37
      fit: 0.79
    Riptalon:
      total: 0.26
      efficiency: 0.45
      win: 0.0
      pick: 0.34
      fit: 0.59
  community_ordered:
  - Tyrfing
  - Dominance
  - Demon Blade
  - Riptalon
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

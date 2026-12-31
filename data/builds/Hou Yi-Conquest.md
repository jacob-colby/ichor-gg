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
  last_verified: '2026-12-31'
  god_win_rate: 0.4444444444444444
  god_matches_won: 4
  god_matches_played: 9
  god_division: obsidian
  god_window_start: '2026-12-15'
  god_window_end: '2026-12-31'
  god_matches_analyzed: 28219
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
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  flex_slots:
  - Deathbringer
  - Dagger of Frenzy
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
    this god: Jotunn''s Revenge, Lernaean Bow, Tekko-Kagi, Golden Blade, The Reaper,
    Silverbranch Bow, Hydra''s Lament, Eye of the Storm, The Crusher, Toxic Blade,
    Titan''s Bane, Arondight, Heartseeker, Barbed Carver, Berserker''s Shield, Avatar''s
    Parashu, Runeforged Hammer, Musashi''s Dual Swords, Pendulum Blade, Sun Beam Bow,
    Odysseus'' Bow.'
  slot_scores:
    Tyrfing:
      total: 0.54
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.71
    Dagger of Frenzy:
      total: 0.43
      efficiency: 0.43
      win: 0.4
      pick: 0.76
      fit: 0.42
    Dominance:
      total: 0.57
      efficiency: 0.47
      win: 0.6
      pick: 0.87
      fit: 0.59
    Qin's Blade:
      total: 0.49
      efficiency: 0.42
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
      total: 0.48
      efficiency: 0.45
      win: 0.5
      pick: 0.48
      fit: 0.49
  community_ordered:
  - Tyrfing
  - Dagger of Frenzy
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
  - Qin's Blade
  - Deathbringer
  flex_slots:
  - Jotunn's Revenge
  - Transcendence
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
  rationale: 'mana-stack (efficiency + fit + win/pick). Underrated for this god: Jotunn''s
    Revenge, Hydra''s Lament, The Reaper, Tekko-Kagi, Lernaean Bow, Heartseeker, Eye
    of the Storm, The Crusher, Titan''s Bane, Silverbranch Bow, Arondight, Golden
    Blade, Avatar''s Parashu, Pendulum Blade, Transcendence, Toxic Blade, Runeforged
    Hammer, Barbed Carver, Shield Splitter, Avenging Blade, Musashi''s Dual Swords.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.3
      efficiency: 0.66
      win: 0.0
      pick: 0.0
      fit: 0.44
    Transcendence:
      total: 0.21
      efficiency: 0.49
      win: 0.0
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
      efficiency: 0.47
      win: 0.6
      pick: 0.87
      fit: 0.5
    Qin's Blade:
      total: 0.46
      efficiency: 0.42
      win: 0.5
      pick: 0.48
      fit: 0.43
    Deathbringer:
      total: 0.46
      efficiency: 0.45
      win: 0.5
      pick: 0.48
      fit: 0.34
  community_ordered:
  - Tyrfing
  - Dominance
  - Qin's Blade
  - Deathbringer
  starter: *id001
  relic: *id002
- source: suggested
  archetype: crit
  slot_order:
  - Rage
  - Tyrfing
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  flex_slots:
  - Qin's Blade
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
    this god: Jotunn''s Revenge, Lernaean Bow, The Reaper, Tekko-Kagi, Golden Blade,
    Silverbranch Bow, Hydra''s Lament, Eye of the Storm, The Crusher, Titan''s Bane,
    Arondight, Toxic Blade, Heartseeker, Barbed Carver, Musashi''s Dual Swords, Avatar''s
    Parashu, Berserker''s Shield, Runeforged Hammer, Pendulum Blade, Sun Beam Bow,
    Odysseus'' Bow.'
  slot_scores:
    Rage:
      total: 0.26
      efficiency: 0.49
      win: 0.0
      pick: 0.18
      fit: 0.52
    Tyrfing:
      total: 0.53
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.67
    Dominance:
      total: 0.56
      efficiency: 0.47
      win: 0.6
      pick: 0.87
      fit: 0.55
    Qin's Blade:
      total: 0.48
      efficiency: 0.42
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
      efficiency: 0.45
      win: 0.5
      pick: 0.48
      fit: 0.52
  community_ordered:
  - Rage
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
  - Tyrfing
  - Bloodforge
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  flex_slots:
  - Deathbringer
  - Bloodforge
  situational_swaps:
  - vs_tag: heavy_cc
    swap: Stampede — CC-immunity / cleanse
    swap_item: Stampede
  - vs_tag: magic_heavy
    swap: Amanita Charm — magical protection
    swap_item: Amanita Charm
  - vs_tag: physical_heavy
    swap: Berserker's Shield — physical protection
    swap_item: Berserker's Shield
  - vs_tag: sustain
    swap: Toxic Blade — anti-heal
    swap_item: Toxic Blade
  rationale: 'Lifesteal bruiser skew (efficiency + fit + win/pick). Underrated for
    this god: Amanita Charm, Berserker''s Shield, Shield of the Phoenix, Kinetic Cuirass,
    Shield Splitter, Phoenix Feather, The Reaper, Yogi''s Necklace, Golden Blade,
    Runeforged Hammer, Freya''s Tears, Pharaoh''s Curse, Shogun''s Ofuda, Draconic
    Scale, Chandra''s Grace, Erosion, Shifter''s Shield, Lernaean Bow, Toxic Blade,
    Regrowth Striders, Umbral Link, Glorious Pridwen, Spirit Robe.'
  slot_scores:
    Tyrfing:
      total: 0.5
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.48
    Bloodforge:
      total: 0.43
      efficiency: 0.53
      win: 0.33
      pick: 0.33
      fit: 0.49
    Dominance:
      total: 0.54
      efficiency: 0.47
      win: 0.6
      pick: 0.87
      fit: 0.41
    Qin's Blade:
      total: 0.47
      efficiency: 0.42
      win: 0.5
      pick: 0.48
      fit: 0.46
    Demon Blade:
      total: 0.45
      efficiency: 0.39
      win: 0.5
      pick: 0.37
      fit: 0.49
    Deathbringer:
      total: 0.45
      efficiency: 0.45
      win: 0.5
      pick: 0.48
      fit: 0.31
  community_ordered:
  - Tyrfing
  - Bloodforge
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  starter: *id001
  relic: *id002
- source: suggested
  archetype: anti-tank
  slot_order:
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  flex_slots:
  - Deathbringer
  - Dagger of Frenzy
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
    for this god: Jotunn''s Revenge, The Reaper, Tekko-Kagi, Silverbranch Bow, Eye
    of the Storm, The Crusher, Titan''s Bane, Heartseeker, Toxic Blade, Avatar''s
    Parashu, Lernaean Bow, Hydra''s Lament, Pendulum Blade, Avenging Blade, Golden
    Blade, The Executioner, Barbed Carver, Oath-Sworn Spear, Screeching Gargoyle,
    Odysseus'' Bow, Musashi''s Dual Swords.'
  slot_scores:
    Tyrfing:
      total: 0.51
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.54
    Dagger of Frenzy:
      total: 0.41
      efficiency: 0.43
      win: 0.4
      pick: 0.76
      fit: 0.3
    Dominance:
      total: 0.54
      efficiency: 0.47
      win: 0.6
      pick: 0.87
      fit: 0.45
    Qin's Blade:
      total: 0.47
      efficiency: 0.42
      win: 0.5
      pick: 0.48
      fit: 0.5
    Demon Blade:
      total: 0.46
      efficiency: 0.39
      win: 0.5
      pick: 0.37
      fit: 0.56
    Deathbringer:
      total: 0.46
      efficiency: 0.45
      win: 0.5
      pick: 0.48
      fit: 0.35
  community_ordered:
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  starter: *id001
  relic: *id002
- source: suggested
  archetype: attack-speed
  slot_order:
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  flex_slots:
  - Deathbringer
  - Dagger of Frenzy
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
    this god: Jotunn''s Revenge, Silverbranch Bow, Lernaean Bow, Golden Blade, Tekko-Kagi,
    The Reaper, Hydra''s Lament, Toxic Blade, Eye of the Storm, The Crusher, Titan''s
    Bane, Arondight, Heartseeker, Berserker''s Shield, Sun Beam Bow, Barbed Carver,
    Runeforged Hammer, Odysseus'' Bow, Musashi''s Dual Swords, Hastened Fatalis, The
    Executioner.'
  slot_scores:
    Tyrfing:
      total: 0.53
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.7
    Dagger of Frenzy:
      total: 0.44
      efficiency: 0.43
      win: 0.4
      pick: 0.76
      fit: 0.45
    Dominance:
      total: 0.55
      efficiency: 0.47
      win: 0.6
      pick: 0.87
      fit: 0.52
    Qin's Blade:
      total: 0.49
      efficiency: 0.42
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
      efficiency: 0.45
      win: 0.5
      pick: 0.48
      fit: 0.38
  community_ordered:
  - Tyrfing
  - Dagger of Frenzy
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
    Arondight, Lernaean Bow, Damaru, The Reaper, Silverbranch Bow, Pendulum Blade,
    Genji''s Guard, Tekko-Kagi, Golden Blade, The Crusher, Titan''s Bane, Breastplate
    of Valor, Totem of Death, Heartseeker, Chandra''s Grace, Toxic Blade, Barbed Carver,
    Screeching Gargoyle, Gladiator''s Shield.'
  slot_scores:
    Jotunn's Revenge:
      total: 0.3
      efficiency: 0.66
      win: 0.0
      pick: 0.0
      fit: 0.43
    Tyrfing:
      total: 0.5
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.47
    Hydra's Lament:
      total: 0.26
      efficiency: 0.54
      win: 0.0
      pick: 0.0
      fit: 0.5
    Dominance:
      total: 0.54
      efficiency: 0.47
      win: 0.6
      pick: 0.87
      fit: 0.39
    Arondight:
      total: 0.25
      efficiency: 0.53
      win: 0.0
      pick: 0.0
      fit: 0.4
    Qin's Blade:
      total: 0.47
      efficiency: 0.42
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
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  flex_slots:
  - Deathbringer
  - Dagger of Frenzy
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
  rationale: 'Off-type Intelligence build — this kit scales on it (efficiency + fit
    + win/pick). Underrated for this god: Rod of Tahuti, Death Metal, Soul Gem, Jotunn''s
    Revenge, Spear of Desolation, Nimble Ring, Gluttonous Grimoire, Bragi''s Harp,
    Obsidian Shard, The Cosmic Horror, Heartwood Charm, Blood-Bound Book, Spear of
    the Magus, Chronos'' Pendant, Bracer of The Abyss, Ancient Signet, The Reaper,
    Dreamer''s Idol, Polynomicon, Hydra''s Lament, Silverbranch Bow, Doom Orb, Tekko-Kagi,
    Lernaean Bow, Eye of the Storm, Gem of Focus, Bancroft''s Talon, The Crusher,
    Soul Reaver, Titan''s Bane, Heartseeker, The World Stone, Golden Blade, Pendulum
    Blade, Toxic Blade.'
  slot_scores:
    Tyrfing:
      total: 0.5
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.47
    Dagger of Frenzy:
      total: 0.41
      efficiency: 0.43
      win: 0.4
      pick: 0.76
      fit: 0.25
    Dominance:
      total: 0.54
      efficiency: 0.47
      win: 0.6
      pick: 0.87
      fit: 0.39
    Qin's Blade:
      total: 0.46
      efficiency: 0.42
      win: 0.5
      pick: 0.48
      fit: 0.45
    Demon Blade:
      total: 0.45
      efficiency: 0.39
      win: 0.5
      pick: 0.37
      fit: 0.47
    Deathbringer:
      total: 0.45
      efficiency: 0.45
      win: 0.5
      pick: 0.48
      fit: 0.29
  community_ordered:
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  starter: *id001
  relic: *id002
- source: suggested
  archetype: str-int
  slot_order:
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
  flex_slots:
  - Deathbringer
  - Dagger of Frenzy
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
    Jotunn''s Revenge, Nimble Ring, Gluttonous Grimoire, Bragi''s Harp, Spear of Desolation,
    The Reaper, Obsidian Shard, Tekko-Kagi, Spear of the Magus, Blood-Bound Book,
    Bracer of The Abyss, Lernaean Bow, Eye of the Storm, Ancient Signet, Silverbranch
    Bow, Dreamer''s Idol, The Cosmic Horror, Hydra''s Lament, The Crusher, Polynomicon,
    Titan''s Bane, Heartseeker, Doom Orb, Golden Blade, Avatar''s Parashu, Soul Reaver,
    The World Stone, Toxic Blade, Pendulum Blade, Barbed Carver.'
  slot_scores:
    Tyrfing:
      total: 0.51
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.55
    Dagger of Frenzy:
      total: 0.41
      efficiency: 0.43
      win: 0.4
      pick: 0.76
      fit: 0.27
    Dominance:
      total: 0.55
      efficiency: 0.47
      win: 0.6
      pick: 0.87
      fit: 0.47
    Qin's Blade:
      total: 0.47
      efficiency: 0.42
      win: 0.5
      pick: 0.48
      fit: 0.47
    Demon Blade:
      total: 0.47
      efficiency: 0.39
      win: 0.5
      pick: 0.37
      fit: 0.57
    Deathbringer:
      total: 0.46
      efficiency: 0.45
      win: 0.5
      pick: 0.48
      fit: 0.37
  community_ordered:
  - Tyrfing
  - Dagger of Frenzy
  - Dominance
  - Qin's Blade
  - Demon Blade
  - Deathbringer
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
  - Dominance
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
    Underrated for this god: Lernaean Bow, Golden Blade, Tekko-Kagi, Silverbranch
    Bow, Jotunn''s Revenge, The Reaper, Toxic Blade, Heartseeker, Hydra''s Lament,
    Musashi''s Dual Swords, The Crusher, Barbed Carver, Titan''s Bane, Sun Beam Bow,
    Eye of the Storm, Odysseus'' Bow, Berserker''s Shield, Arondight, Runeforged Hammer,
    Avatar''s Parashu, Pendulum Blade.'
  slot_scores:
    Golden Blade:
      total: 0.25
      efficiency: 0.45
      win: 0.0
      pick: 0.0
      fit: 0.61
    Lernaean Bow:
      total: 0.26
      efficiency: 0.48
      win: 0.0
      pick: 0.0
      fit: 0.59
    Tyrfing:
      total: 0.54
      efficiency: 0.54
      win: 0.5
      pick: 0.3
      fit: 0.71
    Dominance:
      total: 0.57
      efficiency: 0.47
      win: 0.6
      pick: 0.87
      fit: 0.59
    Qin's Blade:
      total: 0.49
      efficiency: 0.42
      win: 0.5
      pick: 0.48
      fit: 0.62
    Demon Blade:
      total: 0.5
      efficiency: 0.39
      win: 0.5
      pick: 0.37
      fit: 0.79
  community_ordered:
  - Tyrfing
  - Dominance
  - Qin's Blade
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
      no_aspect_matches: 1979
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

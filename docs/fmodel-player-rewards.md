# FModel Player Rewards and Unlockables

Generated from the 96 FModel JSON exports under `DuneSandbox/Content/Dune/Systems/Monetization/Data` on 2026-10-28.

## Summary

- 96 reward packages
- 273 actions: 133 customizations, 123 building sets, 12 emotes, 3 tech-tree entries, and 2 gameplay tags
- 271 unique type/target pairs; the Gunner Set repeats one building set and one weapon customization across aggregate and individual packages

These are entitlement/reward definitions, not ordinary inventory templates. An absent `m_ActionType` is preserved as `default`; numeric action types are recorded without guessing their meaning.

## Verified examples

- **Pre-Order Bonus: Terrarium of Muad'Dib** grants building set `MTX_Neut_MuadDibCage_Patent`.
- **Giveaway: Atreides Battle Rifle** grants customization `DA_MTX_Atreides_Battlerifle_Variant` at `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_Atreides_Battlerifle_Variant.0`.

## Save-file evidence

- Verified: the inspected `game.db` has 78 rows in `building_progression_learned_building_sets`; 39 use `MTX_...` names that also occur in these FModel building-set actions. Building-set rewards are therefore represented locally after they have been granted.
- Verified: `building_progression_new_buildable_pieces` contains an `MTX_..._Placeable` target that also appears in a reward action. Some single-piece grants are stored separately from learned building sets.
- Verified: the installed game executable labels the corresponding persistence actions `update_server_learned_building_sets` and `update_server_learned_new_buildable_pieces`. Each action first deletes the character's local rows and then inserts the complete server-provided list. These tables are account-synchronized caches, not an authoritative local grant mechanism.
- Verified: the save has no customization-ownership or emote-ownership table, and none of the reward customization IDs appear in any text/JSON save field inspected. `items.stats` can hold applied `FCustomizationStats`, but the inspected save had no applied customization values.
- Direct observation: adding a building reward row locally made the editor report it as present but did not make the building available in the game's build menu.
- Conclusion: inserting reward rows into `game.db` is neither a durable nor sufficient unlock. The editor may inspect the cache but must not claim that it grants the account entitlement.
- Verified alternative input: the owned Carrier Ornithopter Miniature target `MTX_Neut_Miniature_Transport_Patent` is also a real slotless item with `ActionsClass = GameItemActionLearnBuildingSet` and tag `Items.Consumables.BuildableSets`. The same exact action class is present on 121 reward-backed item rows (including the two single-placeable targets); 119 are learned-set targets. One learned-set reward, `MTX_Neut_DesertMechanicSet02_Patent`, has no matching exported item row.
- Experimental boundary: inserting the verified learn item allows the game to execute its native action rather than fabricating a cache row, but successful processing and persistence for an offline-added token still require in-game observation.
- Open question: the two gameplay-tag rewards and three tech-tree-entry rewards have plausible local destinations, but their exact grant semantics still need an observed before/after save or runtime code evidence before editing them safely.

## Reward packages

### 2026 Anniversary Tea House Set - Week1

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Anniversary2026_TeaHouse_Week1.uasset`
- Reward IDs: `DA_PlayerRewards_Anniversary_2026_Event_Week1`
- Building set: `MTX_Atre_TeaSet_Patent` (action type: default)
- Customization: `CustomizationVariantData'DA_MTX_Smug_Formal01_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_Smug_Formal01_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Smug_Formal01_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_Smug_Formal01_Bottom_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Smug_Formal01_Footwear_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_Smug_Formal01_Footwear_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Smug_Formal01_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_Smug_Formal01_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Smug_Formal01_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_Smug_Formal01_Helmet_MeshVariant.0`

### 2026 Anniversary Tea House Set - Week2

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Anniversary2026_TeaHouse_Week2.uasset`
- Reward IDs: `DA_PlayerRewards_Anniversary_2026_Event_Week2`
- Building set: `MTX_Atre_TeaSet_Patent2` (action type: default)

### 2026 Anniversary Tea House Set - Week3

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Anniversary2026_TeaHouse_Week3.uasset`
- Reward IDs: `DA_PlayerRewards_Anniversary_2026_Event_Week3`
- Building set: `MTX_Atre_TeaSet_Patent4` (action type: default)

### 2026 Anniversary Tea House Set - Week4

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Anniversary2026_TeaHouse_Week4.uasset`
- Reward IDs: `DA_PlayerRewards_Anniversary_2026_Event_Week4`
- Building set: `MTX_Atre_TeaSet_Patent3` (action type: default)

### MTX: Atreides Tea House Relief 01

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Atreides_TeaHouse_Relief_01.uasset`
- Reward IDs: `MTX_Atre_TeaHouse_WallRelief_Placeable`
- Building set: `MTX_Atre_TeaHouse_Relief_Placeable_Patent` (action type: default)

### Chapter 3 Code Giveaways: Roof Toppers 1

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_B1C3_CodeGiveaway_RoofToppers_01.uasset`
- Reward IDs: `DA_PlayerRewards_B1C3_CodeGiveaway_RoofToppers_01`
- Building set: `MTX_B1C3_RoofToppers_01_Placeables_Patent` (action type: default)

### Chapter 3 Code Giveaways: Roof Toppers 2

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_B1C3_CodeGiveaway_RoofToppers_02.uasset`
- Reward IDs: `DA_PlayerRewards_B1C3_CodeGiveaway_RoofToppers_02`
- Building set: `MTX_B1C3_RoofToppers_02_Placeables_Patent` (action type: default)

### Benchmark Bonus: Frameblade Knife

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_BenchmarkBonus_FramebladeKnife.uasset`
- Reward IDs: `MTX_Frameblade_Knife`
- Customization: `CustomizationVariantData'DA_MTX_Frameblade_Knife_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_Frameblade_Knife_Variant.0`

### Beta Reward: Awoo Emote

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_BetaReward_AwooEmote.uasset`
- Reward IDs: `MTX_Emote_BetaReward`
- Emote: `Emote_BetaReward` (action type: default)

### Beta Reward: B.E.T.A. Sword

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_BetaReward_BETASwordSkin.uasset`
- Reward IDs: `MTX_BETASwordCustomization`
- Customization: `CustomizationVariantData'DA_Beta_Sword_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_Beta_Sword_Variant.0`

### Beta Reward: Memorial Plaque

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_BetaReward_MemorialPlaque.uasset`
- Reward IDs: `MTX_BetaPlaqueDecoration`
- Building set: `Beta_Plaque_Patent` (action type: default)

### Ch4 Event: Dirk Variant

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Ch4Event_Dirk.uasset`
- Reward IDs: `DA_PlayerRewards_Ch4_Event_Milestone1`
- Customization: `CustomizationVariantData'DA_MTX_DesertMechanic_Dirk_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_DesertMechanic_Dirk_Variant.0`

### Ch4 Event: Heavy Pistol Variant

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Ch4Event_HeavyPistol.uasset`
- Reward IDs: `DA_PlayerRewards_Ch4_Event_StretchGoal`
- Customization: `CustomizationVariantData'DA_MTX_Nomad_HeavyPistol_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_Nomad_HeavyPistol_Variant.0`

### Ch4 Event: Maula Pistol Variant

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Ch4Event_MaulaPistol.uasset`
- Reward IDs: `DA_PlayerRewards_Ch4_Event_Milestone2`
- Customization: `CustomizationVariantData'DA_MTX_DesertMechanic_MaulaPistol_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_DesertMechanic_MaulaPistol_Variant.0`

### 1510 community challenge reward milestone 1 - choam extension

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_CommunityChallenge_1510_Milestone1.uasset`
- Reward IDs: `DA_PlayerRewards_CommunityChallenge_1510_Milestone1`
- Building set: `MTX_ChoamExtention_Floor_01_Patent` (action type: default)
- Building set: `MTX_ChoamExtention_Roof_01_Patent` (action type: default)

### 1510 community challenge reward milestone 2 - choam extension

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_CommunityChallenge_1510_Milestone2.uasset`
- Reward IDs: `DA_PlayerRewards_CommunityChallenge_1510_Milestone2`
- Building set: `MTX_ChoamExtention_Wall_01_Patent` (action type: default)
- Building set: `MTX_ChoamExtention_Wall_02_Patent` (action type: default)

### 1510 community challenge reward milestone 3 - choam extension

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_CommunityChallenge_1510_Milestone3.uasset`
- Reward IDs: `DA_PlayerRewards_CommunityChallenge_1510_Milestone3`
- Building set: `MTX_ChoamExtention_Wall_03_Patent` (action type: default)
- Building set: `MTX_ChoamExtention_Passageway_01_Patent` (action type: default)

### 1510 community challenge reward milestone 4 - choam extension

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_CommunityChallenge_1510_Milestone4.uasset`
- Reward IDs: `DA_PlayerRewards_CommunityChallenge_1510_Milestone4`
- Building set: `MTX_ChoamExtention_Column_Patent` (action type: default)
- Building set: `MTX_ChoamExtention_WallRoundCorner_Patent` (action type: default)

### Digital Artbook

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_DigitalArtbook.uasset`
- Reward IDs: `PS5:DIGITALARTBOOK00`, `GDK:9N0RD8VDT4RB`
- Actions: none in this package

### Digital Sountrack

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_DigitalSoundtrack.uasset`
- Reward IDs: `PS5:SOUNDTRACK000000`, `GDK:9N4GVBQFTJC3`
- Actions: none in this package

### DLC: Blue Dasher Ornithopter Swatch

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_DLC_BlueDasherOrnithopterSwatch.uasset`
- Reward IDs: `Steam:3604280`, `PS5:BLUEDORNITHOPTER`, `GDK:9MX2HLK36KGB`
- Customization: `CustomizationSwatchData'DA_Swatch_Ultimate_Ornithopter_01'` (action type: default) — `/Game/Dune/Systems/Customization/Vehicles/Swatches/DA_Swatch_Ultimate_Ornithopter_01.0`

### DLC: Caladan Palace Building Set

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_DLC_CaladanPalaceBuildingSet.uasset`
- Reward IDs: `Steam:3604180`, `PS5:CALADANPALACESET`, `GDK:9PBQWHZVCCL6`
- Building set: `MTX_Atre_BreakfastRoomSet_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_Dresser_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_DecorativeWineBottle_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_Chair_Patent` (action type: default)
- Building set: `MTX_Atre_Hologram_CaladanEmblem_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_LargeCarpet_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_Glass_01_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_FoodPlatter_01_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_Table_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_Vase_01_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_CaladanCastle_Hologram_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_PlateCutlery_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_WaterPitcher_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_Bench_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_BullStatue_Patent` (action type: default)
- Building set: `MTX_Atreides_MovieGlowglobe_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_WindChimes_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_Glass_02_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_Painting_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_DecorativePlate_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_Cabinet_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_Bonsai_Patent` (action type: default)
- Building set: `MTX_Atre_Movie_DecorativeBox_Patent` (action type: default)

### DLC: Chapter 3 Cosmetics

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_DLC_Chapter3_Cosmetics.uasset`
- Reward IDs: `Steam:3596920`, `PS5:RAIDERBROKENLAND`, `GDK:9P6MMS1SN6QZ`
- Building set: `MTX_Smug_BuildingSet_Patent` (action type: default)
- Building set: `MTX_Smug_BuildingSet_Placeables_Patent` (action type: default)
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Heavy_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_MTX_B1C3_Smuggler_Heavy_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Heavy_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_MTX_B1C3_Smuggler_Heavy_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Stillsuit_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_B1C3_Smuggler_Stillsuit_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Stillsuit_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_B1C3_Smuggler_Stillsuit_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Stillsuit_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_B1C3_Smuggler_Stillsuit_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Stillsuit_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_B1C3_Smuggler_Stillsuit_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Rifle_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_B1C3_Smuggler_Rifle_Variant.0`
- Customization: `CustomizationVariantData'DA_MTX_VehicleVariant_Buggy_Nomad'` (action type: default) — `/Game/Dune/Systems/Customization/Vehicles/MeshVariants/DA_MTX_VehicleVariant_Buggy_Nomad.0`
- Customization: `CustomizationSwatchData'DA_Swatch_Smug_Global'` (action type: default) — `/Game/Dune/Systems/Customization/DA_Swatch_Smug_Global.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Kindjal_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_B1C3_Smuggler_Kindjal_Variant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Heavy_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_MTX_B1C3_Smuggler_Heavy_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Heavy_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_MTX_B1C3_Smuggler_Heavy_Bottom_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Heavy_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_MTX_B1C3_Smuggler_Heavy_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Light_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_B1C3_Smuggler_Light_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Light_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_B1C3_Smuggler_Light_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Light_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_B1C3_Smuggler_Light_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Light_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_B1C3_Smuggler_Light_Bottom_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Smuggler_Light_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_B1C3_Smuggler_Light_Boots_MeshVariant.0`
- Emote: `Emote_ScanHorizon` (action type: default)
- Emote: `Emote_ExamineGround` (action type: default)

### DLC: Dune (2021) Film Stillsuit

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_DLC_Dune2021FilmStillsuit.uasset`
- Reward IDs: `Steam:3604160`, `PS5:FILMSTILLSUITE00`, `GDK:9PP727B5ZGBK`
- Customization: `CustomizationVariantData'DA_MTX_Fremen_MovieSuit_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_Fremen_MovieSuit_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Fremen_MovieSuit_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_Fremen_MovieSuit_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Fremen_MovieSuit_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_Fremen_MovieSuit_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Fremen_MovieSuit_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_Fremen_MovieSuit_Top_MeshVariant.0`

### DLC: Dusk Rider Sandbike Swatch

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_DLC_DuskRiderSandbikeSwatch.uasset`
- Reward IDs: `Steam:3604270`, `PS5:DUSKRIDERSANDBIK`, `GDK:9ND14QZVDQCT`
- Customization: `CustomizationSwatchData'DA_Swatch_Deluxe_Sandbike_01'` (action type: default) — `/Game/Dune/Systems/Customization/Vehicles/Swatches/DA_Swatch_Deluxe_Sandbike_01.0`

### DLC: Lost Harvest

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_DLC_LostHarvest.uasset`
- Reward IDs: `Steam:3596900`, `PS5:LOSTHARVEST00000`, `GDK:9NXDD09WSVKQ`
- Building set: `MTX_Neut_DesertMechanicSet_Glowglobe_Patent` (action type: default)
- Building set: `MTX_Neut_HarvesterCaptainChair_Placeable` (action type: 2)
- Building set: `MTX_Neut_TeleporterDevice_Placeable` (action type: 2)
- Building set: `MTX_Neut_DesertMechanicSet02_Patent` (action type: default)
- Building set: `MTX_Neut_DesertMechanicSet_Toolbox_Patent` (action type: default)
- Building set: `MTX_Neut_DesertMechanicSet_Projector_Patent` (action type: default)
- Building set: `MTX_Neut_DesertMechanicSet_Patent` (action type: default)
- Customization: `CustomizationVariantData'DA_MTX_DuneManFlamethrower_Bottoms_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_DuneManFlamethrower_Bottoms_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_DuneManFlamethrower_Footwear_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_DuneManFlamethrower_Footwear_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_B1C2_DuneManCoveralls_Top_Variant'` (action type: 2) — `/Game/DLC/B1C2/Customization/Clothing/MeshVariants/DA_B1C2_DuneManCoveralls_Top_Variant.0`
- Customization: `CustomizationVariantData'DA_B1C2_KirabSniperRifle_Variant'` (action type: 2) — `/Game/DLC/B1C2/Customization/Weapons/MeshVariants/DA_B1C2_KirabSniperRifle_Variant.0`
- Customization: `CustomizationVariantData'DA_B1C2_MakeshiftMelee_Variant'` (action type: 2) — `/Game/DLC/B1C2/Customization/Weapons/MeshVariants/DA_B1C2_MakeshiftMelee_Variant.0`
- Customization: `CustomizationVariantData'DA_B1C2_DragonFlamethrower_Variant'` (action type: 2) — `/Game/DLC/B1C2/Customization/Weapons/MeshVariants/DA_B1C2_DragonFlamethrower_Variant.0`
- Customization: `CustomizationVariantData'DA_MTX_ArtDeco_Sword_Variant'` (action type: 2) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_ArtDeco_Sword_Variant.0`
- Customization: `CustomizationVariantData'DA_MTX_DuneManFlamethrower_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_DuneManFlamethrower_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_DuneManFlamethrower_Headwear_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_DuneManFlamethrower_Headwear_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_DuneManFlamethrower_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_DuneManFlamethrower_Top_MeshVariant.0`
- Customization: `CustomizationSwatchData'DA_Swatch_RedD_Global'` (action type: default) — `/Game/Dune/Systems/Customization/DA_Swatch_RedD_Global.0`
- Customization: `CustomizationVariantData'DA_B1C2_DuneManCoveralls_Bottoms_Variant'` (action type: 2) — `/Game/DLC/B1C2/Customization/Clothing/MeshVariants/DA_B1C2_DuneManCoveralls_Bottoms_Variant.0`
- Customization: `CustomizationVariantData'DA_B1C2_DuneManCoveralls_Footwear_Variant'` (action type: 2) — `/Game/DLC/B1C2/Customization/Clothing/MeshVariants/DA_B1C2_DuneManCoveralls_Footwear_Variant.0`
- Customization: `CustomizationVariantData'DA_B1C2_DuneManCoveralls_Gloves_Variant'` (action type: 2) — `/Game/DLC/B1C2/Customization/Clothing/MeshVariants/DA_B1C2_DuneManCoveralls_Gloves_Variant.0`
- Customization: `CustomizationVariantData'DA_B1C2_DuneManCoveralls_Headwear_Variant'` (action type: 2) — `/Game/DLC/B1C2/Customization/Clothing/MeshVariants/DA_B1C2_DuneManCoveralls_Headwear_Variant.0`
- Emote: `Emote_WormSign` (action type: default)
- Emote: `Emote_ThumperBack` (action type: default)
- Emote: `Emote_ThumperForward` (action type: default)
- Emote: `Emote_ThumperLeft` (action type: default)
- Emote: `Emote_ThumperRight` (action type: default)
- Gameplay tag: `DLC.Access.LostHarvest` (action type: default)
- Tech-tree entry: `TechTreeNodeDataGroup'DA_GRP_Treadwheel4'` (action type: 2) — `/Game/Dune/Systems/TechKnowledge/Data/TechTreeNodes/Vehicles/Chapter2Groups/DA_GRP_Treadwheel4.0`
- Tech-tree entry: `TechTreeNodeDataGroup'DA_GRP_Treadwheel5'` (action type: 2) — `/Game/Dune/Systems/TechKnowledge/Data/TechTreeNodes/Vehicles/Chapter2Groups/DA_GRP_Treadwheel5.0`
- Tech-tree entry: `TechTreeNodeDataGroup'DA_GRP_Treadwheel6'` (action type: 2) — `/Game/Dune/Systems/TechKnowledge/Data/TechTreeNodes/Vehicles/Chapter2Groups/DA_GRP_Treadwheel6.0`

### DLC: Outside the Law

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_DLC_OutsideTheLaw.uasset`
- Reward IDs: `Steam:1`
- Customization: `CustomizationVariantData'DA_MTX_B1C3_Minotaur_Memento_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_B1C3_Minotaur_Memento_Variant.0`
- Gameplay tag: `DLC.Access.OutsideTheLaw` (action type: default)

### DLC: Sardaukar Bator Armor

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_DLC_SardaukarBatorArmor.uasset`
- Reward IDs: `Steam:3604170`, `PS5:SARDAUKARBATOR00`, `GDK:9N2G0T8DVKDR`
- Customization: `CustomizationVariantData'DA_MTX_Sard_Stillsuit_01_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_Sard_Stillsuit_01_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Sard_Stillsuit_01_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_Sard_Stillsuit_01_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Sard_Stillsuit_01_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_Sard_Stillsuit_01_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Sard_Stillsuit_01_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_Sard_Stillsuit_01_Gloves_MeshVariant.0`

### DLC: Wildlife of Arrakis

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_DLC_WildlifeOfArrakis.uasset`
- Reward IDs: `Steam:3596890`, `PS5:WILDLIFEOARRAKIS`, `GDK:9NVZTX10GHHP`
- Building set: `MTX_Neut_Statues_DesertMouse_Patent` (action type: default)
- Building set: `MTX_Neut_Statues_LargeSandworm_Patent` (action type: default)
- Building set: `MTX_Neut_Statues_KulonDonkey_Patent` (action type: default)
- Building set: `MTX_Neut_Statue_Bat_Patent` (action type: default)

### Giveaway: Atreides Battle Rifle

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Giveaway_Atreides_BattleRifle.uasset`
- Reward IDs: `MTX_Atreides_BattleRifle`
- Customization: `CustomizationVariantData'DA_MTX_Atreides_Battlerifle_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_Atreides_Battlerifle_Variant.0`

### Giveaway: Atreides Flagship Wall Art

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Giveaway_AtreidesFlagshipWallArt.uasset`
- Reward IDs: `MTX_Atre_Flagship_Relief_Placeable_Patent`
- Building set: `MTX_Atre_Flagship_Relief_Placeable_Patent` (action type: default)

### Christmas 2025: Giveaway

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Giveaway_Christmas_2025.uasset`
- Reward IDs: `Steam:4156640`, `GDK:9P0N3QFCF9R5`, `PS5:GIFTOFTHESAND000`
- Building set: `MTX_Neut_ChristmasTree_Hologram_Patent` (action type: default)
- Building set: `MTX_Neut_Strategy_RoomSign_Patent` (action type: default)
- Building set: `MTX_Neut_Miniature_Ornithopter_Patent` (action type: default)
- Building set: `MTX_Neut_Miniature_Sandbike_Patent` (action type: default)
- Building set: `MTX_Neut_Miniature_Transport_Patent` (action type: default)
- Building set: `MTX_Neut_StrategyTable_Patent` (action type: default)
- Building set: `MTX_Neut_StrategyRoomCarpet_Patent` (action type: default)
- Building set: `MTX_Neut_Miniature_HarkonnenTroops_Patent` (action type: default)
- Building set: `MTX_Neut_Miniature_AtreidesTroops_Patent` (action type: default)
- Building set: `MTX_Neut_Miniature_SpiceField_Patent` (action type: default)
- Building set: `MTX_Neut_Miniature_StrategyFlag_Patent` (action type: default)
- Building set: `MTX_Neut_Miniature_Worm_Patent` (action type: default)
- Building set: `MTX_Neut_Miniature_Harvester_Patent` (action type: default)
- Customization: `CustomizationVariantData'DA_MTX_Taligari_Rifle_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_Taligari_Rifle_Variant.0`
- Customization: `CustomizationVariantData'DA_MTX_Taligari_SMG_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_Taligari_SMG_Variant.0`

### Giveaway: Flyer’s Friend Maula Pistol

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Giveaway_FlyersFriendMaulaPistol.uasset`
- Reward IDs: `DLC_B1C2_G_Suit_MaulaPistol_Variant`
- Customization: `CustomizationVariantData'DA_MTX_MaterialVariant_Weapon_G_Suit_Maula_Pistol'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MaterialVariants/DA_MTX_MaterialVariant_Weapon_G_Suit_Maula_Pistol.0`

### Giveaway: Makeshift Plaz Knife

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Giveaway_MakeshiftPlazKnife.uasset`
- Reward IDs: `DLC_B1C2_ScrapGlassKnife_Variant`
- Customization: `CustomizationVariantData'DA_MTX_MaterialVariant_Weapon_ScrapGlassKnife'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MaterialVariants/DA_MTX_MaterialVariant_Weapon_ScrapGlassKnife.0`

### Giveaway: Mural: A Memory of Pain

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Giveaway_Mural_AMemoryOfPain.uasset`
- Reward IDs: `MTX_Painting_01`
- Building set: `MTX_Neut_MuralPainting_01_Patent` (action type: default)

### Giveaway: Mural: Arrakis Rising

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Giveaway_Mural_ArrakisRising.uasset`
- Reward IDs: `MTX_Painting_02`
- Building set: `MTX_Neut_MuralPainting_02_Patent` (action type: default)

### Giveaway: Mural: Call to Adventure

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_Giveaway_Mural_CallToAdventure.uasset`
- Reward IDs: `MTX_Painting_03`
- Building set: `MTX_Neut_MuralPainting_03_Patent` (action type: default)

### MTX: Gunner Set Battlerifle

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_GunnerSet_Battlerifle.uasset`
- Reward IDs: `DA_PlayerRewards_Ch3_Event_Tier4`
- Customization: `CustomizationVariantData'DA_MTX_Gunner_Battlerifle_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_Gunner_Battlerifle_Variant.0`

### MTX: Gunner Set Building 1

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_GunnerSet_BuildingSet_01.uasset`
- Reward IDs: `DA_PlayerRewards_Ch3_Event_Tier2`
- Building set: `MTX_Neut_GunnerSet_Patent` (action type: default)

### MTX: Gunner Set Building 2

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_GunnerSet_BuildingSet_02.uasset`
- Reward IDs: `DA_PlayerRewards_Ch3_Event_Tier3`
- Building set: `MTX_Neut_GunnerSet_Patent_02` (action type: default)

### MTX: Gunner Set Sniper

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_GunnerSet_Sniper.uasset`
- Reward IDs: `DA_PlayerRewards_Ch3_Event_Tier1`
- Customization: `CustomizationVariantData'DA_MTX_GunnerSniper_Rifle_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_GunnerSniper_Rifle_Variant.0`

### MTX: Gunner Set

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_GunnerSet.uasset`
- Reward IDs: `None`
- Building set: `MTX_Neut_GunnerSet_Patent` (action type: default)
- Customization: `CustomizationVariantData'DA_MTX_GunnerSniper_Rifle_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_GunnerSniper_Rifle_Variant.0`

### Pre-Order Bonus: Sunset Dye Global Swatch

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_PreOrderBonus_SunsetDyeGlobalSwatch.uasset`
- Reward IDs: `Steam:3604210`, `PS5:SUNSETDYEGLOBALS`, `GDK:9NRV1Q308G45`, `PreOrder_Swatch`
- Customization: `CustomizationSwatchData'DA_Swatch_Bonus_Universal_01'` (action type: default) — `/Game/Dune/Systems/Customization/DA_Swatch_Bonus_Universal_01.0`

### Pre-Order Bonus: Terrarium of Muad'Dib

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_PreOrderBonus_TerrariumofMuadDib.uasset`
- Reward IDs: `Steam:3604150`, `PS5:TERRARIUMMUADDIB`, `GDK:9NZ5TP4ZB3R8`, `PreOrder_Mouse`
- Building set: `MTX_Neut_MuadDibCage_Patent` (action type: default)

### Reverend Mother Giveaway Package

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_ReverendMother_GiveawayPackage.uasset`
- Reward IDs: `DA_PlayerRewards_ReverendMother_GiveawayPackage`
- Building set: `MTX_ReverendMotherRoom_TableRound_Patent` (action type: default)
- Building set: `MTX_ReverendMotherRoom_Banner_Patent` (action type: default)
- Building set: `MTX_ReverendMotherRoom_Carpet_Patent` (action type: default)
- Building set: `MTX_ReverendMotherRoom_Chair_01_Patent` (action type: default)
- Building set: `MTX_ReverendMotherRoom_Chair_02_Patent` (action type: default)
- Building set: `MTX_ReverendMotherRoom_Table_Patent` (action type: default)

### Richese Maula Pistol Variant

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_RicheseMaulaPistol.uasset`
- Reward IDs: `MTX_Richese_MaulaPistol_Variant`
- Customization: `CustomizationVariantData'DA_MTX_Choam_Maula_01_Richese_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_Choam_Maula_01_Richese_Variant.0`

### Sardaukar Set - Filmic Archive DLC

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_SardaukarSet.uasset`
- Reward IDs: `Steam:4857580`, `PS5:0221258190394872`, `GDK:9P9RVQFSVJJD`
- Building set: `MTX_Sardaukar_BuildingSet_Patent` (action type: default)
- Building set: `MTX_SardaukarDecorationSet_Patent` (action type: default)
- Customization: `CustomizationSwatchData'DA_Swatch_Sardaukar_Global'` (action type: default) — `/Game/Dune/Systems/Customization/DA_Swatch_Sardaukar_Global.0`
- Customization: `CustomizationVariantData'DA_MTX_Sard_Scout_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_Sard_Scout_Bottom_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Sardaukar_Stillsuit_Set_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_Sardaukar_Stillsuit_Set_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Sardaukar_Stillsuit_Set_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_Sardaukar_Stillsuit_Set_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Sard_Scout_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_Sard_Scout_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Sard_Scout_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_Sard_Scout_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Sard_Scout_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_Sard_Scout_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Sard_Scout_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_Sard_Scout_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Sardaukar_Disruptor_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_Sardaukar_Disruptor_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Sardaukar_Broadsword_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MaterialVariants/DA_Sardaukar_Broadsword_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Harkonnen_Heavy_Set_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_Harkonnen_Heavy_Set_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Harkonnen_Heavy_Set_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_Harkonnen_Heavy_Set_Bottom_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Sardaukar_Heavy_Set_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_Sardaukar_Heavy_Set_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Harkonnen_Heavy_Set_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_Harkonnen_Heavy_Set_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Harkonnen_Heavy_Set_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_Harkonnen_Heavy_Set_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Atreides_Light_Set_Torso_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_Atreides_Light_Set_Torso_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Atreides_Light_Set_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_Atreides_Light_Set_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Atreides_Light_Set_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_Atreides_Light_Set_Bottom_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Atreides_Light_Set_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_Atreides_Light_Set_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Atreides_Light_Set_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_Atreides_Light_Set_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Smuggler_Stillsuit_Set_Torso_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_Smuggler_Stillsuit_Set_Torso_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Smuggler_Stillsuit_Set_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_Smuggler_Stillsuit_Set_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Smuggler_Stillsuit_Set_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_Smuggler_Stillsuit_Set_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Sardaukar_Heavy_Set_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_Sardaukar_Heavy_Set_Bottom_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Smuggler_Stillsuit_Set_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_Smuggler_Stillsuit_Set_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MaterialVariant_Fremen_FedaykinArmor_Top'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MaterialVariant_Fremen_FedaykinArmor_Top.0`
- Customization: `CustomizationVariantData'DA_MaterialVariant_Fremen_FedaykinArmor_Boots'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MaterialVariant_Fremen_FedaykinArmor_Boots.0`
- Customization: `CustomizationVariantData'DA_MaterialVariant_Fremen_FedaykinArmor_Bottom'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MaterialVariant_Fremen_FedaykinArmor_Bottom.0`
- Customization: `CustomizationVariantData'DA_MaterialVariant_Fremen_FedaykinArmor_Gloves'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MaterialVariant_Fremen_FedaykinArmor_Gloves.0`
- Customization: `CustomizationVariantData'DA_MaterialVariant_Fremen_FedaykinArmor_Helmet'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MaterialVariant_Fremen_FedaykinArmor_Helmet.0`
- Customization: `CustomizationVariantData'DA_MTX_Atre_CaladanTrenchcoat_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Social/DA_MTX_Atre_CaladanTrenchcoat_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Atre_CaladanTrenchcoat_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Social/DA_MTX_Atre_CaladanTrenchcoat_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Atre_CaladanTrenchcoat_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Social/DA_MTX_Atre_CaladanTrenchcoat_Bottom_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Sardaukar_Heavy_Set_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_Sardaukar_Heavy_Set_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_Atre_CaladanTrenchcoat_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Social/DA_MTX_Atre_CaladanTrenchcoat_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Sardaukar_Heavy_Set_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_Sardaukar_Heavy_Set_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Sardaukar_Heavy_Set_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_Sardaukar_Heavy_Set_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Harkonnen_Heavy_Set_Torso_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_Harkonnen_Heavy_Set_Torso_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Sardaukar_Stillsuit_Set_Torso_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_Sardaukar_Stillsuit_Set_Torso_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_Sardaukar_Stillsuit_Set_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_Sardaukar_Stillsuit_Set_Helmet_MeshVariant.0`
- Emote: `Emote_Sardaukar_Kneel` (action type: default)
- Emote: `Emote_Sardaukar_BloodWipe` (action type: default)

### Thorvald LMG Variant

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_ThorvaldLMG.uasset`
- Reward IDs: `MTX_Thorvald_LMG_Variant`
- Customization: `CustomizationVariantData'DA_MTX_Thorvald_LMG_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_Thorvald_LMG_Variant.0`

### TMobile Social Outfit

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TMobile_SocialOutfit.uasset`
- Reward IDs: `DA_PlayerRewards_TMobile_SocialOutfit`
- Customization: `CustomizationVariantData'DA_TMobile_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Social/DA_TMobile_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_TMobile_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Social/DA_TMobile_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_TMobile_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Social/DA_TMobile_Bottom_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_TMobile_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Social/DA_TMobile_Gloves_MeshVariant.0`

### Twitch Drop: Atreides Warship Carving

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_AtreidesWarshipCarving.uasset`
- Reward IDs: `MTX_Atre_Troopship_Relief_Placeable_Patent`
- Building set: `MTX_Atre_Troopship_Relief_Placeable_Patent` (action type: default)

### Twitch Drop: CHOAM Spice Mask

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_CHOAMSpiceMask.uasset`
- Reward IDs: `MTX_Choam_SpiceMask_Variant`
- Customization: `CustomizationVariantData'DA_MTX_Choam_SpiceMask_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_Choam_SpiceMask_MeshVariant.0`

### Twitch Support-a-Streamer Reward: Leto's Outfit Bottom

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_LetoOutfitBottom.uasset`
- Reward IDs: `MTX_Leto_Bottom`
- Customization: `CustomizationVariantData'DA_MTX_Atre_Formal01_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_Atre_Formal01_Bottom_MeshVariant.0`

### Twitch Support-a-Streamer Reward: Leto's Outfit Feet

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_LetoOutfitFeet.uasset`
- Reward IDs: `MTX_Leto_Feet`
- Customization: `CustomizationVariantData'DA_MTX_Atre_Formal01_Footwear_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_Atre_Formal01_Footwear_MeshVariant.0`

### Twitch Support-a-Streamer Reward: Leto's Outfit Gloves

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_LetoOutfitGloves.uasset`
- Reward IDs: `MTX_Leto_Gloves`
- Customization: `CustomizationVariantData'DA_MTX_Atre_Formal01_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_Atre_Formal01_Gloves_MeshVariant.0`

### Twitch Support-a-Streamer Reward: Leto's Outfit Top

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_LetoOutfitTop.uasset`
- Reward IDs: `MTX_Leto_Top`
- Customization: `CustomizationVariantData'DA_MTX_Atre_Formal01_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/DA_MTX_Atre_Formal01_Top_MeshVariant.0`

### Twitch Drop: Observer Column

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverColumn.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Column_Patent`
- Building set: `MTX_Choam_TwitchReward_Column_Patent` (action type: 1)

### Twitch Drop: Observer Column 2

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverColumn2.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Column_02_Patent`
- Building set: `MTX_Choam_TwitchReward_Column_02_Patent` (action type: 1)

### Twitch Drop: Observer Door

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverDoor.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Door_Patent`
- Building set: `MTX_Choam_TwitchReward_Door_Patent` (action type: 1)

### Twitch Drop: Observer Floor

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverFloor.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Floor_Patent`
- Building set: `MTX_Choam_TwitchReward_Floor_Patent` (action type: 1)

### Twitch Drop: Observer Floor Round

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverFloorRound.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Floor_Round_Patent`
- Building set: `MTX_Choam_TwitchReward_Floor_Round_Patent` (action type: 1)

### Twitch Drop: Observer Foundation

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverFoundation.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Foundation_Patent`
- Building set: `MTX_Choam_TwitchReward_Foundation_Patent` (action type: 1)

### Twitch Drop: Observer Foundation Round

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverFoundationRound.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Foundation_Round_Corner_Patent`
- Building set: `MTX_Choam_TwitchReward_Foundation_Round_Corner_Patent` (action type: 1)

### Twitch Drop: Observer Half Triangle Bottom Left

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverHalfTriangleBottomLeft.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Half_Triangle_Bottom_Left_Patent`
- Building set: `MTX_Choam_TwitchReward_Half_Triangle_Bottom_Left_Patent` (action type: 1)

### Twitch Drop: Observer Half Triangle Bottom Right

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverHalfTriangleBottomRight.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Half_Triangle_Bottom_Right_Patent`
- Building set: `MTX_Choam_TwitchReward_Half_Triangle_Bottom_Right_Patent` (action type: 1)

### Twitch Drop: Observer Half Triangle Top Left

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverHalfTriangleTopLeft.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Half_Triangle_Top_Left_Patent`
- Building set: `MTX_Choam_TwitchReward_Half_Triangle_Top_Left_Patent` (action type: 1)

### Twitch Drop: Observer Half Triangle Top Right

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverHalfTriangleTopRight.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Half_Triangle_Top_Right_Patent`
- Building set: `MTX_Choam_TwitchReward_Half_Triangle_Top_Right_Patent` (action type: 1)

### Twitch Drop: Observer Hatch Door

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverHatchDoor.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Hatch_Door_Patent`
- Building set: `MTX_Choam_TwitchReward_Hatch_Door_Patent` (action type: 1)

### Twitch Drop: Observer Ladder

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverLadder.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Ladder_Patent`
- Building set: `MTX_Choam_TwitchReward_Ladder_Patent` (action type: 1)

### Twitch Drop: Observer Passageway

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverPassageway.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Passageway_Patent`
- Building set: `MTX_Choam_TwitchReward_Passageway_Patent` (action type: 1)

### Twitch Drop: Observer Pillar Bottom

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverPillarBottom.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Pillar_Bottom_Patent`
- Building set: `MTX_Choam_TwitchReward_Pillar_Bottom_Patent` (action type: 1)

### Twitch Drop: Observer Pillar Middle

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverPillarMiddle.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Pillar_Middle_Patent`
- Building set: `MTX_Choam_TwitchReward_Pillar_Middle_Patent` (action type: 1)

### Twitch Drop: Observer Pillar Top

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverPillarTop.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Pillar_Top_Patent`
- Building set: `MTX_Choam_TwitchReward_Pillar_Top_Patent` (action type: 1)

### Twitch Drop: Observer Railing 1

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverRailing1.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Railing_01_Patent`
- Building set: `MTX_Choam_TwitchReward_Railing_01_Patent` (action type: 1)

### Twitch Drop: Observer Railing Round Corner

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverRailingCornerRound.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Railing_Corner_Round_Patent`
- Building set: `MTX_Choam_TwitchReward_Railing_Corner_Round_Patent` (action type: 1)

### Twitch Drop: Observer Railing Gate

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverRailingGate.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Railing_Gate_Patent`
- Building set: `MTX_Choam_TwitchReward_Railing_Gate_Patent` (action type: 1)

### Twitch Drop: Observer Railing Inclined

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverRailingInclined.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Railing_Inclined_Patent`
- Building set: `MTX_Choam_TwitchReward_Railing_Inclined_Patent` (action type: 1)

### Twitch Drop: Observer Roof Corner

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverRoofCorner.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Roof_Corner_Patent`
- Building set: `MTX_Choam_TwitchReward_Roof_Corner_Patent` (action type: 1)

### Twitch Drop: Observer Roof Corner Inverted

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverRoofCornerInverted.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Roof_Corner_Inverted_Patent`
- Building set: `MTX_Choam_TwitchReward_Roof_Corner_Inverted_Patent` (action type: 1)

### Twitch Drop: Observer Roof Corner Round

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverRoofCornerRound.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Roof_Corner_Round_Patent`
- Building set: `MTX_Choam_TwitchReward_Roof_Corner_Round_Patent` (action type: 1)

### Twitch Drop: Observer Roof Half

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverRoofHalf.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Roof_Half_Patent`
- Building set: `MTX_Choam_TwitchReward_Roof_Half_Patent` (action type: 1)

### Twitch Drop: Observer Roof Top

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverRoofTop.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Rooftop_Patent`
- Building set: `MTX_Choam_TwitchReward_Rooftop_Patent` (action type: 1)

### Twitch Drop: Observer Stairs

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverStairs.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Stairs_Patent`
- Building set: `MTX_Choam_TwitchReward_Stairs_Patent` (action type: 1)

### Twitch Drop: Observer Stairs Corner

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverStairsCorner.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Stairs_Corner_Patent`
- Building set: `MTX_Choam_TwitchReward_Stairs_Corner_Patent` (action type: 1)

### Twitch Drop: Observer Stairs Inverted

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverStairsCornerInverted.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Stairs_Corner_Inverted_Patent`
- Building set: `MTX_Choam_TwitchReward_Stairs_Corner_Inverted_Patent` (action type: 1)

### Twitch Drop: Observer Triangle Bottom Left

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverTriangleBottomLeft.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Triangle_Bottom_Left_Patent`
- Building set: `MTX_Choam_TwitchReward_Triangle_Bottom_Left_Patent` (action type: 1)

### Twitch Drop: Observer Triangle Bottom Right

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverTriangleBottomRight.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Triangle_Bottom_Right_Patent`
- Building set: `MTX_Choam_TwitchReward_Triangle_Bottom_Right_Patent` (action type: 1)

### Twitch Drop: Observer Triangle Top Left

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverTriangleTopLeft.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Triangle_Top_Left_Patent`
- Building set: `MTX_Choam_TwitchReward_Triangle_Top_Left_Patent` (action type: 1)

### Twitch Drop: Observer Triangle Top Right

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverTriangleTopRight.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Triangle_Top_Right_Patent`
- Building set: `MTX_Choam_TwitchReward_Triangle_Top_Right_Patent` (action type: 1)

### Twitch Drop: Observer Wall

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverWall_01.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Wall_01_Patent`
- Building set: `MTX_Choam_TwitchReward_Wall_01_Patent` (action type: 1)

### Twitch Drop: Observer Wall 2

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverWall_02.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Wall_02_Patent`
- Building set: `MTX_Choam_TwitchReward_Wall_02_Patent` (action type: 1)

### Twitch Drop: Observer Wall Half

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverWallHalf.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Wall_Half_Patent`
- Building set: `MTX_Choam_TwitchReward_Wall_Half_Patent` (action type: 1)

### Twitch Drop: Observer Wall Round

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverWallRound.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Wall_Round_Patent`
- Building set: `MTX_Choam_TwitchReward_Wall_Round_Patent` (action type: 1)

### Twitch Drop: Observer Wall

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverWindow_01.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Window_01_Patent`
- Building set: `MTX_Choam_TwitchReward_Window_01_Patent` (action type: 1)

### Twitch Drop: Observer Window Round

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_TwitchDrop_ObserverWindowRound.uasset`
- Reward IDs: `MTX_Choam_TwitchReward_Window_Round_Patent`
- Building set: `MTX_Choam_TwitchReward_Window_Round_Patent` (action type: 1)

### Watershippers Building Set

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_WatershippersSet.uasset`
- Reward IDs: `Steam:3596930`, `PS5:THEWATERWARS0000`, `GDK:9P12NT4KC9W0`
- Building set: `MTX_WaterShippers_BuildingSet_Patent` (action type: default)
- Building set: `MTX_Watershippers_Placeables_Patent` (action type: default)
- Customization: `CustomizationSwatchData'DA_Swatch_Watershippers_Global'` (action type: default) — `/Game/Dune/Systems/Customization/DA_Swatch_Watershippers_Global.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_Waters_Assault_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_B1C4_Waters_Assault_Bottom_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_WaterS_Stillsuit_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_B1C4_WaterS_Stillsuit_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_WaterS_Stillsuit_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_B1C4_WaterS_Stillsuit_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_Waters_Assault_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_B1C4_Waters_Assault_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_Waters_Assault_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_B1C4_Waters_Assault_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_Waters_Assault_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_B1C4_Waters_Assault_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_Waters_Assault_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Light/DA_MTX_B1C4_Waters_Assault_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_WaterS_Drillshot_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_B1C4_WaterS_Drillshot_Variant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_WaterS_Rapier_Variant'` (action type: default) — `/Game/Dune/Systems/Customization/Weapons/MeshVariants/DA_MTX_B1C4_WaterS_Rapier_Variant.0`
- Customization: `CustomizationVariantData'DA_VehicleVariant_Ornithopter_WaterS_Light'` (action type: default) — `/Game/Dune/Systems/Customization/Vehicles/MeshVariants/DA_VehicleVariant_Ornithopter_WaterS_Light.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_Waters_Heavy_Boots_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_MTX_B1C4_Waters_Heavy_Boots_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_Waters_Heavy_Bottom_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_MTX_B1C4_Waters_Heavy_Bottom_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_Waters_Heavy_Gloves_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_MTX_B1C4_Waters_Heavy_Gloves_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_Waters_Heavy_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_MTX_B1C4_Waters_Heavy_Helmet_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_Waters_Heavy_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Heavy/DA_MTX_B1C4_Waters_Heavy_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_WaterS_Stillsuit_Top_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_B1C4_WaterS_Stillsuit_Top_MeshVariant.0`
- Customization: `CustomizationVariantData'DA_MTX_B1C4_WaterS_Stillsuit_Helmet_MeshVariant'` (action type: default) — `/Game/Dune/Systems/Customization/Clothing/MeshVariants/Stillsuit/DA_MTX_B1C4_WaterS_Stillsuit_Helmet_MeshVariant.0`
- Emote: `Emote_WatershipperFreeze` (action type: default)
- Emote: `Emote_WatershipperSalute` (action type: default)

### Wiki Contributor Swatch

- Asset: `DuneSandbox/Content/Dune/Systems/Monetization/Data/DA_PlayerRewards_WikiContributorSwatch.uasset`
- Reward IDs: `DA_DyePack_WikiContributors`
- Customization: `CustomizationSwatchData'DA_Swatch_WikiContributor_Global'` (action type: default) — `/Game/Dune/Systems/Customization/DA_Swatch_WikiContributor_Global.0`


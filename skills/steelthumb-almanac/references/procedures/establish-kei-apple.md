---
type: Procedure
title: 'Establish Kei Apple: Clean-Seed Sowing vs. Clonal Cuttings, Male Pairing, and Hedgerow vs. Orchard Spacing'
description: 'How to propagate known-sex Dovyalis caffra without pulp-inhibitor seed failure, pair windward males with females, space defensive barriers vs. harvestable orchards, and shield young frost-tender shrubs.'
status: draft
sources:
- id: sanbi_ka
  title: 'Dovyalis caffra (PlantZAfrica - SANBI)'
  resource: 'https://pza.sanbi.org/dovyalis-caffra'
- id: icraf_ka
  title: 'Dovyalis caffra - World Agroforestry (ICRAF) Agroforestree Database 4.0'
  resource: 'https://apps.worldagroforestry.org/treedb/AFTPDFS/Dovyalis_caffra.PDF'
- id: cas1947_ka
  title: 'The Kei Apple - Dr. C. A. Schroeder (CAS Yearbook 1947)'
  resource: 'http://www.avocadosource.com/CAS_Yearbooks/CAS_32_1947/CAS_1947_PG_071-073.pdf'
- id: rfc_ka
  title: 'Dovyalis caffra (Kei Apple) - Rare Fruit Club of Western Australia'
  resource: 'https://rarefruitclub.au/wp/fruit-trees/dovyalis-caffra/'
- id: growables_ka
  title: 'Kei Apple Information Compendium (Growables / Morton)'
  resource: 'https://www.growables.org/information/TropicalFruit/KeiApple.htm'
- id: nsw_ka
  title: 'Kei apple (Dovyalis afra) Biosecurity Profile - NSW WeedWise'
  resource: 'https://weeds.dpi.nsw.gov.au/Weed/KeiApple'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/kei-apple.md
  claims:
  - id: kei-est-prop-wash-or-clone
    kind: recommendation
    statement: 'Wash all fruit pulp off fresh Dovyalis caffra seeds before shade-drying and pressing flush into river sand (since unwashed pulp blocks germination), or root hormone-treated hardwood cuttings, air-layers, or buds from proven fruiting cultivars to avoid 3-5 year seedling sex uncertainty and excess males.'
    applicability:
      conditions: 'Seedling barrier propagation vs. fruit-producing clone propagation'
    quantity:
      property: vegetative_fruiting_age
      unit: yr
      min: 2
      max: 3
    evidence:
    - source_id: sanbi_ka
      relation: supports
      locator: 'Seed cleaning in shade, flush river-sand sowing, hormone-treated hardwood cuttings'
    - source_id: rfc_ka
      relation: supports
      locator: 'Pulp germination inhibitors, excess male seedlings, 2-3 yr cutting fruiting'
    - source_id: cas1947_ka
      relation: supports
      locator: 'Cuttings/layering/budding vs 4-5 yr seedling sex wait'
    - source_id: icraf_ka
      relation: supports
      locator: 'Seed count (27,000-47,000/kg), 5 C hermetic dry viability >2 yr'
  - id: kei-est-spacing-hedge-vs-orchard
    kind: recommendation
    statement: 'Space Dovyalis caffra 3-5 ft (1-1.5 m) apart for clipped living fences, or 12-15 ft (3.5-4.5 m) apart for accessible fruit orchards while positioning one male windward per 20-30 females (or grafting a male branch onto an isolated female) and avoiding soggy clay or neighboring allelopathy-sensitive crops.'
    applicability:
      conditions: 'Field barrier hedges, small orchards, and coastal windbreak plantings'
    quantity:
      property: orchard_plant_spacing
      unit: ft
      min: 12
      max: 15
    evidence:
    - source_id: cas1947_ka
      relation: supports
      locator: '3-5 ft hedge spacing vs 12-15 ft orchard spacing and 1:20-30 male ratio'
    - source_id: growables_ka
      relation: supports
      locator: 'Windward male positioning and male scion grafting'
    - source_id: rfc_ka
      relation: supports
      locator: 'Root allelopathy suppressing nearby plants'
    - source_id: nsw_ka
      relation: supports
      locator: 'Poor growth in waterlogged soils and invasive spread precautions'
  - id: kei-est-young-frost-skirt
    kind: recommendation
    statement: 'Shield young Kei apple transplants from frost during their first two winters, fertilize sparingly once established to keep growth compact, and prune away lower branches up to 1 m high to create a walkable, thorn-clear skirt beneath fruiting canopies.'
    applicability:
      conditions: 'First two winters in cool-margin climates and early canopy formation'
    quantity:
      property: juvenile_frost_protection_period
      unit: yr
      value: 2
    evidence:
    - source_id: icraf_ka
      relation: supports
      locator: 'Young plants require frost protection during first 2 years'
    - source_id: rfc_ka
      relation: supports
      locator: '1 m lower skirting and crown thinning'
    - source_id: growables_ka
      relation: supports
      locator: 'Clearing lower 1 m for safe beneath-tree access'
---
This procedure guides site selection, propagation, sex-ratio layout, and early canopy training for [Kei apple](../crops/kei-apple.md) (*Dovyalis caffra* / *D. afra*).

## 1. Choose Clean-Washed Seed (Barriers) or Known-Sex Clones (Fruit)

- <a id="kei-est-prop-wash-or-clone"></a>**When to grow from seed vs. clones:** Seedlings cannot be sexed until flowering at **3–5 years**, frequently yield a surplus of pollen-only male shrubs, and vary widely in acidity.[^cas1947_ka][^icraf_ka][^rfc_ka] Use washed seed when planting extensive thorny perimeter hedges, and use vegetative propagation (Cuttings, layering, or grafting selections such as `'Arcadian zulufruit'`) when fruit yield is the primary goal—cuttings often fruit in **2–3 years**.[^cas1947_ka][^rfc_ka][^growables_ka]
- **Preparing seed:** Fruit pulp contains natural germination inhibitors; ferment/scrub seeds completely clean of flesh and shade-dry them before sowing flush in coarse river sand with light compost cover.[^sanbi_ka][^rfc_ka] Seed remains viable for **over 2 years** when stored air-dry in hermetic containers at **`5 °C`** (`~27,000–47,000` seeds/kg).[^icraf_ka]
- **Vegetative propagation:** Take firm hardwood or semi-hardwood cuttings from productive female wood and treat bases with rooting hormone, or layer/bud onto seedling rootstocks (cuttings or scions also accept *Flacourtia* rootstocks in warm nursery work).[^sanbi_ka][^cas1947_ka][^growables_ka]

## 2. Lay Out Spacing, Windward Males & Non-Competing Soil Zones

- <a id="kei-est-spacing-hedge-vs-orchard"></a>**Match spacing to mission:**
  - **Thorny windbreak / living fence:** Space seedlings **`3–5 ft` (`1–1.5 m`)** apart; established barriers tolerate repeated shearing even down to tight **`1–2 ft`** architectural hedges or tall dense walls.[^cas1947_ka][^sanbi_ka]
  - **Harvestable fruit orchard:** Space shrubs **`12–15 ft` (`3.5–4.5 m`)** apart so canopies stay open for thinning and spine-safe picking.[^cas1947_ka]
- **Pollination placement:** Place **1 healthy male plant per `20–30` females** on the **upwind (windward) side** of the planting, or graft one male scion directly onto an upper female scaffold where space fits only a single tree.[^cas1947_ka][^growables_ka] Verify biosecurity rules before planting near native bushland because bird-carried seeds escape easily.[^nsw_ka]
- **Drainage & allelopathy buffer:** Plant in full sun to light shade in well-drained sandy, loamy, or light clay (`pH 5.5–8.5`); avoid low waterlogged pockets where roots suffocate.[^rfc_ka][^nsw_ka] Keep vegetable beds and sensitive perennials outside the canopy drip line because Kei apple roots exert strong **allelopathic suppression**.[^rfc_ka]

## 3. Protect Young Plants & Train a 1 m Spine-Clear Skirt

- <a id="kei-est-young-frost-skirt"></a>**First two winters & early training:** Although established trees survive freezes down to **`18–20 °F` (`-7` to `-8 °C`)**, shelter young field transplants with frost cloth or south/west microclimates during their **first `2 years`**.[^icraf_ka][^cas1947_ka] As shoots toughen, equip heavy leather gauntlets and gradually prune away drooping ground-hugging wood up to **`1 m` (`~3 ft`)** above soil level while thinning crowded crossing interior branches; clearing that lower skirt lets you weed safely and collect ripe dropped fruit without stepping onto concealed **`40–70 mm` spines**.[^icraf_ka][^rfc_ka][^growables_ka]

[^sanbi_ka]: SANBI PlantZAfrica, *Dovyalis caffra* (`https://pza.sanbi.org/dovyalis-caffra`).
[^icraf_ka]: World Agroforestry (ICRAF) Agroforestree Database 4.0, *Dovyalis caffra* (`https://apps.worldagroforestry.org/treedb/AFTPDFS/Dovyalis_caffra.PDF`).
[^cas1947_ka]: C. A. Schroeder, *The Kei Apple*, California Avocado Society 1947 Yearbook, pp. 71–73 (`http://www.avocadosource.com/CAS_Yearbooks/CAS_32_1947/CAS_1947_PG_071-073.pdf`).
[^rfc_ka]: Rare Fruit Club of Western Australia, *Dovyalis caffra* (`https://rarefruitclub.au/wp/fruit-trees/dovyalis-caffra/`).
[^growables_ka]: Growables (compiling Morton *Fruits of Warm Climates* and Fairchild sources), *Kei Apple* (`https://www.growables.org/information/TropicalFruit/KeiApple.htm`).
[^nsw_ka]: NSW Department of Primary Industries WeedWise, *Kei apple (Dovyalis afra)* (`https://weeds.dpi.nsw.gov.au/Weed/KeiApple`).

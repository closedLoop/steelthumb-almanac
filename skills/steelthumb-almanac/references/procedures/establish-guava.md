---
type: Procedure
title: 'Establish Guava: Vegetative Stock, Drained Mounds, and Frost/Containment Setup'
description: 'How to select true-to-type air-layered, rooted-cutting, or grafted guava nursery plants, set drainage mounds in full sun, protect young trees from freezes, and prevent volunteer escape.'
status: draft
sources:
- id: uf_guava
  title: 'Guava - UF/IFAS Gardening Solutions'
  resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/guava/'
- id: tnau_guava
  title: 'Horticulture :: Fruits :: Guava (TNAU Agritech Portal)'
  resource: 'https://agritech.tnau.ac.in/horticulture/horti_fruits_guava.html'
- id: morton_guava
  title: 'Fruits of Warm Climates: Guava (Julia F. Morton)'
  resource: 'https://hort.purdue.edu/newcrop/morton/guava.html'
- id: fshs_rafie_guava
  title: 'Challenges for High Tunnel Production of White Guava in Southern Virginia (Proc. Fla. State Hort. Soc. 121:24-25)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/87334/84115'
- id: fshs_pruning
  title: 'A Step-by-Step Guide to Pruning and Shaping Young Tropical Fruit Trees (Proc. Fla. State Hort. Soc. 128:61-63)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/105935/101591'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/guava.md
  claims:
  - id: select-clonal-nursery-stock
    kind: recommendation
    statement: 'Plant air-layered, rooted-cutting, or grafted nursery guavas 2 to 4 ft (60 to 120 cm) tall in healthy uncrowded 3-gallon containers, rejecting oversized pot-bound trees or unimproved seedlings.'
    applicability:
      conditions: 'Home garden or orchard establishment'
    quantity:
      property: nursery_stock_height
      min: 2
      max: 4
      unit: ft
    evidence:
    - source_id: uf_guava
      relation: supports
      locator: 'Planting and Care (2-4 ft in 3-gal pots, avoid rootbound, no seedlings)'
    - source_id: tnau_guava
      relation: supports
      locator: 'Planting material (air layers)'
  - id: mound-sun-and-mulch-ring
    kind: recommendation
    statement: 'Plant guava in full sun in well-drained soil (building a 2 to 3 ft mound in flood-prone terrain), keep turf and mowers at least 2 ft away from the trunk, and apply 2 to 6 inches of mulch held 8 to 12 inches back from the bark.'
    applicability:
      conditions: 'High-water-table or lawn-adjacent landscapes'
    quantity:
      property: turf_free_radius
      value: 2
      unit: ft
    evidence:
    - source_id: uf_guava
      relation: supports
      locator: 'Planting and Care (hole sizing, 2-3 ft mound, 2 ft grass-free, 2-6 in mulch)'
    - source_id: tnau_guava
      relation: supports
      locator: 'Spacing and Planting (45 cm pit, well-drained soil)'
  - id: young-cold-protection-and-containment
    kind: recommendation
    statement: 'Site trees in the warmest microclimate (or unheated high tunnels in cool Zone 7-8 fringe areas) to prevent lethal exposure below 28 F (-2.2 C) for young plants, and monitor surroundings to remove bird-dispersed seedlings where guava is a UF/IFAS caution plant.'
    applicability:
      conditions: 'Marginal freeze belts and frost-free subtropical zones near natural areas'
    quantity:
      property: young_tree_kill_threshold
      value: 28
      unit: degF
    evidence:
    - source_id: uf_guava
      relation: supports
      locator: 'Planting and Care (<28 F kills young, <25 F damages mature) & Status Change (caution)'
    - source_id: fshs_rafie_guava
      relation: qualifies
      locator: 'Introduction & Materials (double poly/high tunnel raised temp 12 F; <19 F defoliated young trees)'
    - source_id: fshs_pruning
      relation: supports
      locator: 'Steps for Shaping Young Trees (initial heading cut around 3 ft at planting)'
---

# Establish Guava: Vegetative Stock, Drained Mounds, and Frost/Containment Setup

True-to-type [guava](../crops/guava.md) yields depend on starting with healthy vegetative trees sited in full sun, warm microclimates, and turf-free drainage mounds.

## Step 1: Choose Vegetative Stock and Match Fruit Type

1. <a id="select-clonal-nursery-stock"></a>Buy clonally propagated **air-layers, stem cuttings, or grafted plants** (`2 to 4 ft` tall in healthy `3-gallon` containers) rather than seedlings, which segregate unpredictably in flesh color and delay bearing[^uf_guava][^tnau_guava]. Inspect root balls and avoid oversized trees circling inside small pots[^uf_guava].
2. Match cultivar class to your kitchen goal: soft pink/red types (`'Homestead'`/`'Ruby x Supreme'`, `'Barbi Pink'`, `'Patillo'`, `'Ka Hua Kula'`) excel for aromatic ripe flesh and puree, whereas white dessert cultivars (`'Crystal'`, `'Lotus'`, `'Asian White'`, `'Supreme'`) are eaten firm and crunchy at pale green stages[^uf_guava][^fshs_rafie_guava].

## Step 2: Prepare Drainage Mounds, Turf-Free Zones, and Spacing

1. <a id="mound-sun-and-mulch-ring"></a>Pick a full-sun location avoiding low frost pockets[^uf_guava]. Where seasonal rains puddle or soil drains slowly, build a **2 to 3 ft high soil mound** because guava endures short flooding only and declines in persistently waterlogged ground[^uf_guava][^tnau_guava].
2. Space orchard trees **5 to 6 m** apart (~10–15 ft in intensively topped/hedged rows; `6 x 7 ft` inside high tunnels), digging pits 3–4x rootball width and setting the root crown flush with or slightly above grade[^uf_guava][^tnau_guava][^fshs_rafie_guava].
3. Keep at least a **2 ft (60 cm) grass-free zone** around the trunk (protecting shallow surface roots from mowers and lawn fertilizer/herbicide drift) and spread **2 to 6 inches of organic mulch** kept **8 to 12 inches away from the trunk** to avoid collar moisture rot[^uf_guava].

## Step 3: Form Early Scaffolds, Protect Against Freeze, and Contain Volunteers

1. <a id="young-cold-protection-and-containment"></a>If the young tree has a tall single whip without branching, make an initial heading cut around **3 ft (90 cm)** high to stimulate 3–4 low, wide-angled scaffold limbs[^fshs_pruning].
2. Young guavas die below **28 °F (-2.2 °C)** (mature trees handle short drops to ~29 °F with defoliation and recover, though prolonged `<= 25 °F` injures wood), so shelter juvenile trees with frost cloth or double-layer high-tunnel covers (`+12 °F` lift documented in Virginia Zone 7a trials) in marginal climates[^uf_guava][^fshs_rafie_guava].
3. In Central/South Florida and warm frost-free tropics where UF/IFAS classifies guava as a **caution plant**, keep canopy height reachable (`<= 8 ft`) so all ripe fruit is harvested or removed promptly before wildlife disperses viable seed into natural areas[^uf_guava].

[^uf_guava]: [Guava - UF/IFAS Gardening Solutions](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/guava/)
[^tnau_guava]: [Horticulture :: Fruits :: Guava (TNAU Agritech Portal)](https://agritech.tnau.ac.in/horticulture/horti_fruits_guava.html)
[^morton_guava]: [Fruits of Warm Climates: Guava (Julia F. Morton)](https://hort.purdue.edu/newcrop/morton/guava.html)
[^fshs_rafie_guava]: [Challenges for High Tunnel Production of White Guava in Southern Virginia (Proc. Fla. State Hort. Soc. 121:24-25)](https://journals.flvc.org/fshs/en/article/download/87334/84115)
[^fshs_pruning]: [A Step-by-Step Guide to Pruning and Shaping Young Tropical Fruit Trees (Proc. Fla. State Hort. Soc. 128:61-63)](https://journals.flvc.org/fshs/en/article/download/105935/101591)

---
type: Procedure
title: 'Prune and Bag Guava: New Terminal Wood Induction and Fruit Fly Exclusion'
description: 'How to shape low guava canopies, prune past-season terminal shoots to force flowering current-season wood, thin young clusters, and bag fruit at olive-to-golf-ball size against tephritid fruit flies.'
status: draft
sources:
- id: morton_guava
  title: 'Fruits of Warm Climates: Guava (Julia F. Morton)'
  resource: 'https://hort.purdue.edu/newcrop/morton/guava.html'
- id: tnau_guava
  title: 'Horticulture :: Fruits :: Guava (TNAU Agritech Portal)'
  resource: 'https://agritech.tnau.ac.in/horticulture/horti_fruits_guava.html'
- id: fshs_pruning
  title: 'A Step-by-Step Guide to Pruning and Shaping Young Tropical Fruit Trees (Proc. Fla. State Hort. Soc. 128:61-63)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/105935/101591'
- id: uf_guava
  title: 'Guava - UF/IFAS Gardening Solutions'
  resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/guava/'
- id: fshs_pena_guava
  title: 'Guava Arthropod Seasonality and Control of Fruit Flies in South Florida (Proc. Fla. State Hort. Soc. 112:206-209)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/91268/87467'
- id: fshs_rafie_guava
  title: 'Challenges for High Tunnel Production of White Guava in Southern Virginia (Proc. Fla. State Hort. Soc. 121:24-25)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/87334/84115'
- id: joarps_bagging
  title: 'Fruit Bagging: An Approach for Control of Fruit Fly Infestation and Quality Improvement in Guava (JOARPS 2024)'
  resource: 'https://joarps.org/index.php/ojs/article/view/206'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/guava.md
  claims:
  - id: terminal-shoot-pruning-for-flowering
    kind: recommendation
    statement: 'Head back past-season terminal growth to 10 to 15 cm (or tip young 20-inch laterals after growth flushes) to force vigorous new current-season shoots that bear flowers, while keeping total tree height at 3 to 8 ft.'
    applicability:
      conditions: 'Bearing guava trees after harvest or during scheduled crop-timing flushes'
    quantity:
      property: retained_past_terminal_length
      min: 10
      max: 15
      unit: cm
    evidence:
    - source_id: tnau_guava
      relation: supports
      locator: 'Aftercultivation (prune past season terminal growth 10-15 cm; peg erect branches)'
    - source_id: morton_guava
      relation: supports
      locator: 'Culture (fruits borne by new shoots from mature wood)'
    - source_id: fshs_pruning
      relation: supports
      locator: 'Steps for Shaping Young Trees & Table 1 (20 in lateral tip cuts; 3-12 ft)'
    - source_id: uf_guava
      relation: supports
      locator: 'Characteristics (light annual pruning to keep <=8 ft)'
  - id: bag-timing-and-fly-exclusion
    kind: recommendation
    statement: 'Thin crowded fruitlets and enclose remaining fruit individually at olive-to-golf-ball stage—always before fruit exceeds 55 mm diameter—to physically block Caribbean, Mediterranean, and Oriental fruit fly oviposition.'
    applicability:
      conditions: 'Any site with active Tephritidae pressure or quarantine restrictions'
    quantity:
      property: maximum_unbagged_fruit_diameter
      value: 55
      unit: mm
    evidence:
    - source_id: fshs_pena_guava
      relation: supports
      locator: 'Experiment 1 & 2 (>55 mm high infestation; 14x20 Delnet bagging best control)'
    - source_id: morton_guava
      relation: supports
      locator: 'Pests (olive-size paper bag enclosure)'
    - source_id: fshs_rafie_guava
      relation: supports
      locator: 'Materials and Methods (thinned and bagged at golf ball size)'
  - id: breathable-bag-material-choice
    kind: recommendation
    statement: 'Use porous non-woven fabric bags, fine Delnet mesh bags (e.g., 14 x 20 mesh), or ventilated brown/butter paper bags fastened snugly around the peduncle rather than unvented plastic sacks, reducing fruit fly infestation to roughly 2 percent and curbing anthracnose/limb rubbing.'
    applicability:
      conditions: 'Humid summer or monsoon fruiting cycles'
    quantity:
      property: non_woven_bag_fly_infestation_rate
      value: 2.13
      unit: percent
    evidence:
    - source_id: joarps_bagging
      relation: supports
      locator: 'Abstract (non-woven 2.13 percent fly, 2.25 percent disease, 10.18 Brix)'
    - source_id: fshs_pena_guava
      relation: supports
      locator: 'Experiment 2 (14x20 Delnet bag)'
---

# Prune and Bag Guava: New Terminal Wood Induction and Fruit Fly Exclusion

Because [guava](../crops/guava.md) flowers strictly on current-season new shoots emerging from mature wood, strategic heading cuts synchronize productive flushes within easy reach so fruit can be bagged early against tephritid fruit flies[^morton_guava][^tnau_guava][^fshs_pena_guava].

## Step 1: Shape Low Scaffolds and Stimulate Current-Season Fruiting Wood

1. <a id="terminal-shoot-pruning-for-flowering"></a>Maintain home trees at **3 to 8 ft** (`0.9–2.4 m`; up to 12 ft in hedged commercial blocks)[^uf_guava][^fshs_pruning]. During the first 2–4 years, tip young shoots each time new branches grow ~20 inches (`50 cm`), removing vertical water-sprouts in favor of wide-angled horizontal branches[^fshs_pruning].
2. After harvest (or in Sept–Oct / Feb–Mar seasonal cycles), **head back past-season terminal shoots leaving 10 to 15 cm stubs** to stimulate multiple lateral current-season shoots that carry the next flower flush[^tnau_guava][^morton_guava]. Erect shoots can also be bent down horizontally and tied to ground pegs to promote lateral flower induction[^tnau_guava].
3. Make clean thinning cuts to keep the interior open to sunlight and breeze, while avoiding gratuitous cuts that create unnecessary fungal wound portals[^fshs_pruning]. For overgrown healthy trees (`>15 ft`), rejuvenation dehorning cuts back secondary limbs ~75 cm from their origin[^tnau_guava].

## Step 2: Thin Fruitlets and Bag Early at Olive-to-Golf-Ball Size

1. <a id="bag-timing-and-fly-exclusion"></a>Watch young green fruit immediately after petal fall and drop/thin clusters down to 1–2 well-spaced fruits per node or shoot so bags fit cleanly and fruit grows large[^fshs_rafie_guava].
2. Enclose each developing guava at **olive-to-golf-ball size** (`~20–40 mm`), strictly **before fruit reaches 55 mm diameter**, when South Florida packinghouse data show Caribbean fruit fly (*Anastrepha suspensa*) oviposition surges[^morton_guava][^fshs_rafie_guava][^fshs_pena_guava]. Check each fruitlet before bagging so eggs are not trapped inside.
3. <a id="breathable-bag-material-choice"></a>Tie **non-woven polypropylene fabric bags**, **14 x 20 Delnet mesh bags**, or **ventilated brown kraft / butter-paper bags** firmly around the fruiting twig above the calyx without crushing the stem[^joarps_bagging][^fshs_pena_guava].
   - In comparative RCBD trials, breathable non-woven bags held fruit fly infestation to **2.13%** and disease to **2.25%** while raising soluble solids (**10.18 °Brix**) and vitamin C (**214.25 mg/100 g**), while brown paper produced peak individual fruit weight (**133.25 g**)[^joarps_bagging].
   - Never seal fruit in unvented airtight plastic bags in humid weather, and protect the fruit wall from branch-rub scarring inside the sleeve[^fshs_rafie_guava].
   - Strip and destroy any stung or dropped fruit from under the canopy weekly so breeding larvae do not re-infest later flushes[^morton_guava].

[^morton_guava]: [Fruits of Warm Climates: Guava (Julia F. Morton)](https://hort.purdue.edu/newcrop/morton/guava.html)
[^tnau_guava]: [Horticulture :: Fruits :: Guava (TNAU Agritech Portal)](https://agritech.tnau.ac.in/horticulture/horti_fruits_guava.html)
[^fshs_pruning]: [A Step-by-Step Guide to Pruning and Shaping Young Tropical Fruit Trees (Proc. Fla. State Hort. Soc. 128:61-63)](https://journals.flvc.org/fshs/en/article/download/105935/101591)
[^uf_guava]: [Guava - UF/IFAS Gardening Solutions](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/guava/)
[^fshs_pena_guava]: [Guava Arthropod Seasonality and Control of Fruit Flies in South Florida (Proc. Fla. State Hort. Soc. 112:206-209)](https://journals.flvc.org/fshs/en/article/download/91268/87467)
[^fshs_rafie_guava]: [Challenges for High Tunnel Production of White Guava in Southern Virginia (Proc. Fla. State Hort. Soc. 121:24-25)](https://journals.flvc.org/fshs/en/article/download/87334/84115)
[^joarps_bagging]: [Fruit Bagging: An Approach for Control of Fruit Fly Infestation and Quality Improvement in Guava (JOARPS 2024)](https://joarps.org/index.php/ojs/article/view/206)

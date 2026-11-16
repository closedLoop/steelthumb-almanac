---
type: Procedure
title: 'Harvest and Process Baobab Leaves, Dry Pods, and Seeds'
description: 'Dual harvest balancing tender mineral-rich culinary leaves against fruiting retention, intact dry woody pod picking, postharvest loss prevention, and CPFA safety precautions for baobab seed oil (Adansonia digitata).'
status: draft
sources:
  - id: icraf_baobab
    title: 'ICRAF Agroforestree Database 4.0: Adansonia digitata'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Adansonia_digitata.PDF
  - id: sanbi_baobab
    title: 'SANBI PlantZAfrica: Adansonia digitata'
    resource: https://pza.sanbi.org/adansonia-digitata
  - id: baobab_phl_2023
    title: 'Determinants of postharvest losses along the baobab value chain in Malawi'
    resource: https://www.frontiersin.org/journals/sustainable-food-systems/articles/10.3389/fsufs.2023.1119107/full
  - id: leaf_minerals_sudan
    title: 'Macro and trace element profiles of Adansonia digitata leaves across habitats in Sudan'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11202836/
  - id: leaf_intervention_2024
    title: 'Evaluation of the nutritional impact of baobab leaves (Adansonia digitata L.) as a dietary intervention'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11677163/
  - id: cpfa_oil_2021
    title: 'Physicochemical properties, fatty acid composition, and heating reduction of cyclopropenoid fatty acids in baobab crude seed oil'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7822711/
  - id: screw_press_2023
    title: 'Impact of different oil extraction techniques on physicochemical properties of Adansonia digitata seed'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10620024/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/baobab.md
  claims:
    - id: baobab-proc-leaf-vs-fruit-pruning
      kind: recommendation
      statement: 'Pluck tender young leaves selectively for mineral-rich culinary powders (up to 2903 mg/100 g Ca and 17.17 mg/100 g Fe dry weight) on dedicated coppiced saplings or light-pruned branches, because heavy full-crown pollarding halts pod fruiting for at least two years.'
      applicability:
        conditions: 'Dual-use trees where dry fruit pods are also harvested'
      quantity:
        property: iron concentration in dried baobab leaves (Kordofan)
        unit: mg/100 g
        basis: dry matter
        value: 17.17
      evidence:
        - source_id: leaf_minerals_sudan
          relation: supports
          locator: 'Section 3.1-3.2 (Kordofan Fe 17.17 +/- 2.76 mg/100 g; habitat Ca 2903 +/- 187 mg/100 g)'
        - source_id: icraf_baobab
          relation: supports
          locator: 'Tree Management & Pests p.4 (pollarding promotes leaves, stopped fruiting >=2 yr in Sudan)'
    - id: baobab-proc-dry-pod-timing
      kind: recommendation
      statement: 'Harvest naturally dry, intact woody fruit capsules (>120 mm, velvety yellow-brown) cleanly during the dry harvest window (April–May in southern Africa) without cracking shells damp, keeping dry powdery ascorbic-acid pulp sealed from moisture and pests to prevent Malawi-style 7.78% postharvest value losses.'
      applicability:
        conditions: 'Dry fruit pulp powder harvesting and clean shelling'
      evidence:
        - source_id: sanbi_baobab
          relation: supports
          locator: 'Description (>120 mm woody shell enclosing naturally dry white ascorbic-acid powder)'
        - source_id: icraf_baobab
          relation: supports
          locator: 'Page 2 (April-May fruiting in southern Africa)'
        - source_id: baobab_phl_2023
          relation: supports
          locator: 'Results 3.4.1 (7.78% of value lost to PHLs across collectors, traders, processors)'
    - id: baobab-proc-cpfa-oil-warning
      kind: recommendation
      statement: 'Do not serve cold-pressed or solvent-extracted crude baobab seed oil raw as an edible culinary oil: crude oil contains 2.16–2.46% carcinogenic/mutagenic cyclopropenoid fatty acids (CPFAs) and is not classified as edible vegetable oil by WHO/FAO; substantial CPFA breakdown requires controlled heating at 200 °C (20 min) to 250 °C.'
      applicability:
        conditions: 'Processing leftover kernels after dry pulp extraction'
      quantity:
        property: minimum CPFA degradation treatment temperature
        unit: °C
        min: 200
        max: 250
      evidence:
        - source_id: cpfa_oil_2021
          relation: supports
          locator: 'Introduction, Table 3 & Section 3.3.3 (2.16-2.46% CPFAs; WHO/FAO exclusion; 200 C 20 min / 250 C reduction)'
        - source_id: screw_press_2023
          relation: qualifies
          locator: 'Intro & Methods (topical/medicinal use and screw-press vs Soxhlet extraction context)'
---

# Harvest and Process Baobab Leaves, Dry Pods, and Seeds

This procedure applies to [Baobab (*Adansonia digitata*)](../crops/baobab.md) across household and smallholder postharvest systems handling both leafy shoots and dried capsules.

## 1. Dual Harvest: Manage Leaf Flushes Without Costing Fruit

1. <a id="baobab-proc-leaf-vs-fruit-pruning"></a>**Separate leafy vegetable coppices from mature pod-bearing trees**: Tender baobab leaves flush in late spring/early summer and yield nutrient-dense cooked greens or shade-dried leaf powder (reaching up to **2,903 mg/100 g calcium**, **1,653 mg/100 g potassium**, **529 mg/100 g magnesium**, and **17.17 mg/100 g iron** on dry basis across Sudanese studies).[^leaf_minerals_sudan] Note that leaves still require assessment for phytate/oxalate mineral bioavailability.[^leaf_intervention_2024]
2. **Avoid heavy pollarding on fruiting canopies**: If dry fruit pods are desired, pluck only scattered lower tender shoots cleanly; Sudanese field observations confirm full pollarding suppresses fruiting for **at least 2 years** while stimulating dense vegetative shoots.[^icraf_baobab] *(Open-access gap: exact coppicing interval and sustainable % defoliation without yield penalty remain unquantified.)*

## 2. Harvest Naturally Dried Fruit Pods and Separate Chalky Pulp

1. <a id="baobab-proc-dry-pod-timing"></a>**Pick intact woody pods dry**: Unlike juicy stone fruits, baobab pulp dries naturally to a chalky, cream-of-tartar-flavored powder around black kidney seeds inside an indehiscent velvety woody capsule (>120 mm; maturing April–May in southern Africa).[^sanbi_baobab][^icraf_baobab] Harvest undamaged, dry pods into clean woven sacks off wet ground.
2. **Crack cleanly and sieve dry**: Break clean woody shells dry, separate white chalky pulp from seeds and red-brown fiber strands without introducing water, and seal dry pulp powder in moisture-barrier containers. Maintaining dry, intact shells and clean grading combats the **7.78% total value postharvest losses** recorded across Malawi collectors, traders, and processors.[^baobab_phl_2023]

## 3. Handle Extracted Seeds With Strict Oil Food-Safety Controls

Baobab pulp separation leaves clean hard black seeds usable either as planting seed[^icraf_baobab] or pressed/Soxhlet-extracted oil (popular in Ghana and Tanzania for topical cosmetics).[^screw_press_2023]

1. <a id="baobab-proc-cpfa-oil-warning"></a>**Do NOT consume crude cold-pressed baobab seed oil raw**: Tanzania analyses found **2.16–2.46% cyclopropenoid fatty acids (sterculic and dehydrosterculic acids)** across crude seed oils—compounds linked to carcinogenic and mutagenic effects in animals. Consequently, **WHO/FAO neither recommend baobab seed oil as an edible oil nor classify it in edible vegetable oils** (and Tanzania restricts crude edible sales).[^cpfa_oil_2021]
2. **Reserve crude oil for topical uses or thermal industrial refining**: Experimental heating demonstrates significant CPFA decomposition starting at **200 °C for 20 minutes (tested 200–250 °C)**, though high heat simultaneously degrades unsaturated polyunsaturated fatty acids; home cooks should therefore treat crude pressed seed oil strictly as a topical/non-food oil unless commercially refined and tested for CPFA depletion.[^cpfa_oil_2021]

[^icraf_baobab]: ICRAF Agroforestree Database 4.0 (*Adansonia digitata*): Apr–May fruiting, pollarding fruiting arrest >=2 yr, seed orthodox behavior.
[^sanbi_baobab]: SANBI PlantZAfrica (*Adansonia digitata*): >120 mm capsule and natural dry powdery ascorbic-acid pulp.
[^baobab_phl_2023]: Frontiers in Sustainable Food Systems (2023, doi:10.3389/fsufs.2023.1119107): 7.78% value PHLs in Malawi baobab chain.
[^leaf_minerals_sudan]: PMC11202836 (2024): Sudanese leaf Ca (2903 mg/100 g) and Fe (17.17 mg/100 g) concentrations.
[^leaf_intervention_2024]: PMC11677163 (2024): Sudanese leaf dietary intervention calculations and phytate/oxalate bioavailability gap.
[^cpfa_oil_2021]: PMC7822711 (2021): 2.16–2.46% crude oil CPFAs, WHO/FAO caution, and 200–250 °C breakdown kinetics.
[^screw_press_2023]: PMC10620024 (2023): Ghana electric screw-press vs Soxhlet topical seed oil extraction.

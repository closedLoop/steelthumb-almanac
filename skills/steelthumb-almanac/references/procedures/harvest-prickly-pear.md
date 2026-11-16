---
type: Procedure
title: 'Harvest, De-Glochid, Diagnose & Store Prickly Pear: Twist-Picking, Flame/Brush De-Spining, Cochineal Triage, and 8-12 C Storage'
description: 'How to identify non-climacteric tuna maturity (>=14 Brix), diagnose cochineal scale vs cactus moth vs overwatered rot, harvest in calm morning air with twist picking, safely strip glochids by brushing or flame singeing, and prevent <10-12 C chilling injury.'
status: draft
sources:
- id: fao_2017
  title: 'Crop Ecology, Cultivation and Uses of Cactus Pear (FAO / ICARDA 2017)'
  resource: 'https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content'
- id: pmc_ofi_rev
  title: 'Physicochemical, Nutritional, and Medicinal Properties of Opuntia ficus-indica and Fruit Applications (PMC10096643)'
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10096643/'
- id: uf_gd_ofi
  title: 'Prickly Pear - UF/IFAS Gardening Solutions'
  resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/ornamentals/prickly-pear/'
- id: ucanr_ofi
  title: 'Prickly Pear Cactus Production - UC Small Farms Network'
  resource: 'https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus'
- id: ncsu_ofi
  title: 'Opuntia Genus Profile - North Carolina State Extension Plant Toolbox'
  resource: 'https://plants.ces.ncsu.edu/plants/opuntia/'
- id: icraf_ofi
  title: 'Opuntia ficus-indica - World Agroforestry (ICRAF) Agroforestree Database 4.0'
  resource: 'https://apps.worldagroforestry.org/treedb/AFTPDFS/Opuntia_ficus-indica.PDF'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/prickly-pear.md
  claims:
  - id: pp-harv-diag-cochineal-moth-rot
    kind: descriptive
    statement: 'Diagnose sticky white cottony colonies draining cladodes as cottony cochineal scale (Dactylopius opuntiae) rather than fungal mildew, separate Cactoblastis cactorum moth larvae (hollowed necrotic cladodes and frass/ooze) from soft wet bacterial/fungal rot triggered by soggy clay or excess nitrogen/overhead wetting.'
    applicability:
      conditions: 'Field cladode and ripening fruit inspection'
    evidence:
    - source_id: ncsu_ofi
      relation: supports
      locator: 'Cochineal scale cottony mold-like pads vs soggy root rot'
    - source_id: fao_2017
      relation: supports
      locator: 'Dactylopius opuntiae top pest vs D. coccus grana; Cactoblastis biological/pest impact'
    - source_id: uf_gd_ofi
      relation: supports
      locator: 'Cactoblastis cactus moth, scale, mealybug, and moist-soil rot risks'
    - source_id: icraf_ofi
      relation: supports
      locator: 'Fruit fly, bacterial rot, and avoiding aerial watering'
  - id: pp-harv-twist-morning-deglochid
    kind: recommendation
    statement: 'Harvest ripe non-climacteric tunas 110-120 days post-bloom (>=14 Brix, full cultivar color break, flattened blossom scar, loosening glochids) in calm humid morning air using thick gloves, tongs, and safety glasses by twisting cleanly off cladodes without pulling, then remove every glochid via mechanical brushing, brief open-flame singeing, or peeled knife trimming before washing.'
    applicability:
      conditions: 'Ripe tuna picking and kitchen glochid decontamination'
    quantity:
      property: ripe_fruit_weight
      unit: g
      min: 80
      max: 200
    evidence:
    - source_id: pmc_ofi_rev
      relation: supports
      locator: '110-120 d ripening, 80-200 g berry, >=14 Brix, color break, flattened receptacle, glochid drop'
    - source_id: fao_2017
      relation: supports
      locator: 'Humid calm morning pick, gloves + safety glasses, brushing vs wind risk'
    - source_id: ucanr_ofi
      relation: supports
      locator: 'Twist (not pull) harvest and no post-harvest sweetness gain'
    - source_id: uf_gd_ofi
      relation: supports
      locator: 'Tongs, bag containment, cautious open-flame singeing + slippery hot fruit grip warning'
  - id: pp-harv-chilling-storage-window
    kind: recommendation
    statement: 'Hold whole fresh prickly pear fruit at 8-12 C (expecting a 3-4 week shelf ceiling due to high pH 5.3-7.1 low acidity) and avoid prolonged storage below 10-12 C on sensitive whole fruit to prevent bronzed scald, sunken peel pitting, and rapid decay upon warming.'
    applicability:
      conditions: 'Postharvest storage of intact unpeeled tunas'
    quantity:
      property: ambient_to_cool_shelf_life
      unit: weeks
      min: 3
      max: 4
    evidence:
    - source_id: fao_2017
      relation: supports
      locator: '8-12 C whole-fruit target; chilling injury symptoms (scald, bronzing, pits) <10-12 C'
    - source_id: pmc_ofi_rev
      relation: supports
      locator: '3-4 week shelf life limit and low acid 0.05-0.18% (pH 5.3-7.1) risk'
---
This procedure details field pest diagnostics, non-climacteric maturity cues, calm-morning glochid-safe twist picking, de-glochid kitchen cleaning, and chilling-safe storage for [prickly pear](../crops/prickly-pear.md) tunas.

## 1. Cladode & Fruit Diagnostics (Pest vs. Moisture Rot)

- <a id="pp-harv-diag-cochineal-moth-rot"></a>**Read cladode symptoms accurately before treating:**
  - **White cottony tufts smearing red when crushed:** **Cochineal scale (*Dactylopius opuntiae* / *D. coccus*)**, NOT fungal powdery mildew (`D. opuntiae` is a major commercial cladode-draining pest).[^fao_2017][^ncsu_ofi] Blast off early colonies with targeted water jets or insecticidal soap, or prune heavily encrusted pads.
  - **Hollowed translucent pads with slime/frass trails:** Larvae of the **cactus moth (*Cactoblastis cactorum*)** tunneling inside succulent pads—excise and bag/destroy infested segments before larvae march into main trunks.[^uf_gd_ofi][^icraf_ofi]
  - **Soft watery black/brown base rot or collapsed juicy stems:** Driven by wet clay, overhead watering, or heavy nitrogen/manure fertilization—stop watering immediately, strip mushy tissue back to clean dry green flesh with an alcohol-wiped knife, and withhold moisture until cuts callus hard.[^uf_gd_ofi][^icraf_ofi]

## 2. Check Full Non-Climacteric Ripeness & Twist-Pick in Calm Morning Air

- <a id="pp-harv-twist-morning-deglochid"></a>**Do not pick green/half-ripe tunas:** Unlike climacteric tree fruits, *Opuntia ficus-indica* berries (`80–200 g`, `5–10 cm` long, `30–40%` peel / `60–70%` pulp) **never get sweeter off the plant**, even if cut skins color slightly later.[^ucanr_ofi][^pmc_ofi_rev] Confirm ALL four harvest cues at **`~110–120 days` after bloom**:
  1. Peel reaches cultivar color break (`yellow, orange, red, or deep purple`), losing raw chlorophyll sheen.[^pmc_ofi_rev]
  2. Top **blossom depression (receptacle) flattens out** cleanly.[^pmc_ofi_rev][^fao_2017]
  3. Surface **glochids begin naturally shedding** (`easy brush off`) and soluble solids test **`>= 14 °Brix`**.[^pmc_ofi_rev][^ucanr_ofi]
- **Calm-morning PPE picking protocol:**
  1. Harvest **early morning when humidity dampens micro-spines** and **never prune or pick in wind** (`dry gusty wind lifts barbed glochids into eyes and throats`).[^fao_2017]
  2. Equip **thick leather/neoprene gloves, long tongs, safety glasses**, and line buckets with paper/bags.[^fao_2017][^uf_gd_ofi][^ncsu_ofi]
  3. **Twist each fruit cleanly sideways/off at the cladode joint** (or slice carefully leaving a sliver without ripping the pad base—yanking rips flesh and opens wounds to fungal/bacterial rot).[^ucanr_ofi][^fao_2017]
- **De-glochid kitchen options (do BEFORE wetting/rinsing fruit!):**
  - *Brush method:* Hold with tongs under a bucket/sink rim or briskly rub/roll against coarse wet burlap/paper or soft-bristle dry brushes, changing paper carefully.[^fao_2017][^uf_gd_ofi]
  - *Open-flame singeing:* Rotate dry fruit carefully over a gas burner or torch flame with tongs just until invisible hair-like glochid tufts flare ash (`keep a firm tong grip—heated prickly pears release juices and turn slippery!`).[^uf_gd_ofi]
  - *Fork-and-knife peel:* Spear fruit vertically with a kitchen fork, slice off both ends cleanly down to pulp (`without touching skin`), slit lengthwise, and roll back the entire `30–40%` rind away cleanly on a cutting board before rinsing pulp (`swallowing/chewing fruit seeds whole or straining smooth juice`).[^uf_gd_ofi][^pmc_ofi_rev]

## 3. Hold Whole Fruit at 8–12 °C (Avoid Cold-Fridge Chilling Injury)

- <a id="pp-harv-chilling-storage-window"></a>**Respect the chilling injury floor:** Prickly pear is an exceptionally low-acid (`0.05–0.18%` citric acid equivalent, **`pH 5.3–7.1`**) subtropical fruit with a maximum fresh shelf life of roughly **`3–4 weeks`**.[^pmc_ofi_rev] Keep intact fruit at **`8–12 °C` (`46–54 °F`)**: prolonged storage **below `10–12 °C`** induces physiological **chilling injury**—bronzed scald patches, sunken brownish-black pits around areoles, and rapid post-warming fungal breakdown.[^fao_2017] Only peeled ready-to-eat fruit segments should be held colder in closed containers for short immediate eating, and home jams or preserves need added lemon/acidification because fresh juice sits near neutral `pH`.[^fao_2017][^pmc_ofi_rev]

[^fao_2017]: P. Inglese et al. (eds.), *Crop Ecology, Cultivation and Uses of Cactus Pear*, FAO/ICARDA (2017) (`https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content`).
[^pmc_ofi_rev]: M. Martins, M. H. Ribeiro, and C. M. M. Almeida, *Physicochemical, Nutritional, and Medicinal Properties of Opuntia ficus-indica (L.) Mill. and Its Main Agro-Industrial Use: A Review*, *Foods* / `PMC10096643` (2023) (`https://pmc.ncbi.nlm.nih.gov/articles/PMC10096643/`).
[^uf_gd_ofi]: UF/IFAS Gardening Solutions, *Prickly Pear* (`https://gardeningsolutions.ifas.ufl.edu/plants/ornamentals/prickly-pear/`).
[^ucanr_ofi]: UC Small Farms Network, *Prickly Pear Cactus Production* (`https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus`).
[^ncsu_ofi]: North Carolina State Extension Plant Toolbox, *Opuntia* spp. (`https://plants.ces.ncsu.edu/plants/opuntia/`).
[^icraf_ofi]: World Agroforestry (ICRAF) Agroforestree Database 4.0, *Opuntia ficus-indica* (`https://apps.worldagroforestry.org/treedb/AFTPDFS/Opuntia_ficus-indica.PDF`).

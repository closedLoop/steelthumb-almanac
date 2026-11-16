---
type: Procedure
title: 'Establish pink oyster mushroom (Pleurotus djamor) warm-tropical spawn and blocks'
description: 'No-refrigeration handling, straw/sawdust colonization, metabolic overheat prevention, side-slit fruiting, and tent exhaust safety for fungi fruiting bodies rather than true plants.'
status: draft
sources:
- id: cornell-indoor
  title: 'Indoor Mushroom Production — Cornell Small Farms'
  resource: https://smallfarms.cornell.edu/resources/indoor-production/
- id: mycelia-djamor
  title: 'M2708 Pleurotus djamor — Mycelia'
  resource: https://mycelia.be/m2708-pleurotus-djamor/
- id: ff-pink-spawn
  title: 'Pink Oyster (Pleurotus djamor) Grain Spawn — Field & Forest Products'
  resource: https://fieldforest.net/pink-oyster-pleurotus-djamor-grain-spawn/
- id: ff-oyster-rtf
  title: 'How to Grow Oysters from Ready to Fruit Blocks — Field & Forest Products'
  resource: https://fieldforest.net/how-to-grow-oysters-from-ready-to-fruit-blocks/
- id: ff-spawn-terms
  title: 'Spawn Storage, Use and Terms — Field & Forest Products'
  resource: https://fieldforest.net/mushroom-spawn-storage-use-and-terms/
- id: ns-pink-sawdust
  title: 'Pink Oyster Mushroom Sawdust Spawn — North Spore'
  resource: https://northspore.com/products/pink-oyster-mushroom-sawdust-spawn-5-5-lbs
- id: ns-pink-grain
  title: 'Pink Oyster Mushroom Grain Spawn — North Spore'
  resource: https://northspore.com/products/pink-oyster-mushroom-grain-spawn
- id: mm-pink
  title: 'Pink Oyster (Pleurotus djamor) — Mushroom Mountain'
  resource: https://mushroommountain.com/pink-oyster-pleurotus-djamor-main/
- id: ncsu-biores
  title: 'Cultural Studies and Yield Attributes of Pink Oyster Mushroom (Pleurotus djamor) in West Bengal — BioResources (NC State)'
  resource: https://bioresources.cnr.ncsu.edu/resources/cultural-studies-and-yield-attributes-of-pink-oyster-mushroom-pleurotus-djamor-in-west-bengal/
- id: psu-resp
  title: 'Farm Respiratory Hazards — Penn State Extension'
  resource: https://extension.psu.edu/farm-respiratory-hazards
- id: ccohs-hp
  title: 'Hypersensitivity Pneumonitis (Extrinsic Allergic Alveolitis) — CCOHS'
  resource: https://www.ccohs.ca/oshanswers/diseases/CCOHS_alveolitis.pdf
- id: rcr-mwl-2018
  title: 'Yalçın et al., Hypersensitivity Pneumonitis Caused by Oyster Mushrooms — Respiratory Case Reports, 2018'
  resource: https://pdf.journalagent.com/respircase/pdfs/RCR_7_1_1_4.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fungi-not-plant
    kind: descriptive
    statement: 'Pleurotus djamor is a warm-climate saprotrophic fungus propagated from live fungal spawn onto pasteurized agricultural waste or sawdust rather than a true vascular plant grown from seed.'
    applicability:
      conditions: 'Indoor tents or warm-season straw/bag beds using verified commercial spawn.'
    evidence:
    - source_id: cornell-indoor
      relation: supports
      locator: 'Saprotrophic fungi lifecycle and clean toxin-free substrate requirements'
    - source_id: mm-pink
      relation: supports
      locator: 'Rapid growth on straws, agricultural wastes, coffee grounds, and cardboard'
  - id: never-refrigerate-spawn
    kind: recommendation
    statement: 'Never store P. djamor mother cultures, grain/sawdust spawn, or colonized ready-to-fruit blocks in a household or commercial refrigerator; temperatures below 8 to 10 C (46 to 50 F) kill the tropical mycelium, so hold spawn at ambient room temperature and use within 2 weeks.'
    applicability:
      conditions: 'Spawn storage, winter transit receiving, and pre-fruiting RTF block holding (in direct opposition to cool-tolerant P. eryngii and generic oyster spawn boilerplate).'
    quantity:
      property: lethal_cold_threshold
      unit: degC
      min: 8
      max: 10
      basis: 'Mycelia M2708 specifies death under 8-10 C (46-50 F); North Spore notes death below 40 F (~4 C); Field & Forest prohibits refrigeration entirely and sets a 2-week room-temp spawn shelf window.'
    evidence:
    - source_id: mycelia-djamor
      relation: supports
      locator: 'Mother cultures, spawn and substrate die at temperatures under 8-10 C'
    - source_id: ff-spawn-terms
      relation: supports
      locator: 'Pink oyster spawn cannot be refrigerated; hold room temp and use within 2 weeks'
    - source_id: ff-oyster-rtf
      relation: supports
      locator: 'RTF pink oyster blocks cannot be refrigerated; grow upon arrival'
    - source_id: ns-pink-sawdust
      relation: supports
      locator: 'Dies if temperatures fall below 40 F'
    - source_id: ns-pink-grain
      relation: contradicts
      locator: 'Boilerplate product line mentions 6-month refrigeration despite tropical mortality warnings'
  - id: straw-and-fast-colonization
    kind: recommendation
    statement: 'Inoculate pasteurized chopped cereal straw, sugarcane bagasse, or supplemented hardwood sawdust (avoiding cold outdoor woodchip beds below 50 F) and incubate around 25 to 30 C for 11 to 16 days until wispy pale-white or faintly salmon mycelium coats the substrate; space bags to avoid metabolic overheating.'
    applicability:
      conditions: 'Warm-room incubation; spawn also self-heats and can die within 24 hours if stacked without airflow.'
    quantity:
      property: spawn_run_duration
      unit: d
      min: 11
      max: 16
      basis: 'Field & Forest reports 11-14 d; Mycelia reports 13-16 d at 25-30 C substrate temperature.'
    evidence:
    - source_id: mycelia-djamor
      relation: supports
      locator: '25-30 C substrate temp, 13-16 d incubation, and <24 h overheat warning'
    - source_id: ff-pink-spawn
      relation: supports
      locator: '11-14 d spawn run and delicate wispy pale mycelium appearance'
    - source_id: ns-pink-sawdust
      relation: supports
      locator: 'Recommend straw over wood chips; do not plant outdoors below 50 F'
    - source_id: ncsu-biores
      relation: supports
      locator: 'Optimal lab mycelial growth at 28 C and pH 7.5 on paddy straw with 4% sorghum spawn'
  - id: warm-fruiting-side-slits
    kind: recommendation
    statement: 'Open colonized bags with side X-cuts or diagonal slits and initiate fruiting at 68 to 85 F (20 to 29 C, tolerating up to 95 F in high humidity) with 85 to 95 percent relative humidity, 800 to 1,500 lux light for 12 hours daily, and fresh air exchange keeping CO2 below 1,000 ppm.'
    applicability:
      conditions: 'Enclosed grow tent or warm room; side-slit lateral cluster habit unlike top-collar P. eryngii.'
    quantity:
      property: fruiting_temperature
      unit: degF
      min: 68
      max: 85
      basis: 'Field & Forest sets 68-85 F (RTF) and 68-80 F (spawn); North Spore sets 70-80 F (21-26 C); Mycelia sets 18-28 C (64-82 F); Mushroom Mountain notes 75-95 F warm tropical upper bound.'
    evidence:
    - source_id: ff-oyster-rtf
      relation: supports
      locator: 'Side X-cuts/diagonal slits, 68-85 F, RH >90 percent, 10+ h light'
    - source_id: mycelia-djamor
      relation: supports
      locator: '18-24 C primordia (90-95% RH), 18-28 C fruiting (85-90% RH), CO2 <1,000 ppm, 800-1,500 lux'
    - source_id: ns-pink-grain
      relation: supports
      locator: '70-80 F, 85-95% fruitbody RH, CO2 500-1,000 ppm, 12 h light'
    - source_id: mm-pink
      relation: supports
      locator: 'Fruits in 7-10 days across 75-95 F (24-35 C)'
  - id: pink-tent-vent-ppe
    kind: recommendation
    statement: 'Exhaust enclosed fruiting tents outside living spaces through particulate filtration and wear a fitted NIOSH N95 or N100 particulate respirator when checking and slitting warm fruiting bags to protect against Hypersensitivity Pneumonitis.'
    applicability:
      conditions: 'Indoor grow tents, closets, or enclosed rooms; heavy rapid spore output develops quickly at warm temperatures.'
    evidence:
    - source_id: psu-resp
      relation: supports
      locator: 'Exhaust blowers and NIOSH-approved N95 or N100 respirators'
    - source_id: ccohs-hp
      relation: supports
      locator: 'Local exhaust ventilation plus respirator program for respirable spores <=5 um'
    - source_id: rcr-mwl-2018
      relation: supports
      locator: 'Indoor Pleurotus spore exposure causes acute and subacute Mushroom Workers Lung'
  relations:
  - predicate: applies_to
    target: /crops/pink-oyster.md
---

# Establish pink oyster mushroom (*Pleurotus djamor*) warm-tropical spawn and blocks

This procedure guides spawn handling, rapid substrate colonization, and warm side-slit fruiting for [pink oyster mushroom (*Pleurotus djamor*)](../crops/pink-oyster.md).

## Biological identity (fungi, not plant seed)

<a id="fungi-not-plant"></a>
*Pleurotus djamor* is a warm-climate saprotrophic fungus propagated from live fungal spawn onto pasteurized agricultural waste or sawdust rather than a true vascular plant grown from seed.[^cornell-indoor][^mm-pink] Ensure substrates contain no fungicide residues or heavy-metal-tainted materials because fungal mycelium bioaccumulates substrate contaminants.[^cornell-indoor]

## Critical thermal rule: never refrigerate (and avoid bag overheating)

<a id="never-refrigerate-spawn"></a>
Never store *P. djamor* mother cultures, grain/sawdust spawn, or colonized ready-to-fruit blocks in a household or commercial refrigerator; temperatures below 8 to 10 °C (46 to 50 °F) kill the tropical mycelium, so hold spawn at ambient room temperature and use within 2 weeks.[^mycelia-djamor][^ff-spawn-terms][^ff-oyster-rtf][^ns-pink-sawdust][^ns-pink-grain]

Notice this direct supplier contradiction: generic grain-spawn product templates sometimes carry automated `"store refrigerated up to 6 months"` boilerplate, even where the same catalog warns that temperatures under 40 °F kill *P. djamor*. Always follow the species-specific tropical rule and keep *P. djamor* out of refrigerators and unheated winter transit docks.[^ff-spawn-terms][^mycelia-djamor][^ns-pink-grain]

On the opposite extreme, fast-metabolizing pink oyster spawn bags generate internal heat and can overheat to death in under 24 hours if stacked tightly without air circulation.[^mycelia-djamor]

## Straw preparation and fast colonization

<a id="straw-and-fast-colonization"></a>
Inoculate pasteurized chopped cereal straw, sugarcane bagasse, or supplemented hardwood sawdust (avoiding cold outdoor woodchip beds below 50 °F) and incubate around 25 to 30 °C for 11 to 16 days until wispy pale-white or faintly salmon mycelium coats the substrate; space bags to avoid metabolic overheating.[^mycelia-djamor][^ff-pink-spawn][^ns-pink-sawdust][^ncsu-biores]

Do not mistake *P. djamor*'s naturally light, cobweb-like, faint pink-white mycelial run for weak growth—its colonization looks thinner than thick white [king oyster](../crops/king-oyster.md) or [oyster mushroom](../crops/oyster-mushroom.md) blocks yet finishes days faster.[^ff-pink-spawn]

## Warm side-slit fruiting, CO2, and airflow

<a id="warm-fruiting-side-slits"></a>
Open colonized bags with side X-cuts or diagonal slits and initiate fruiting at 68 to 85 °F (20 to 29 °C, tolerating up to 95 °F in high humidity) with 85 to 95 percent relative humidity, 800 to 1,500 lux light for 12 hours daily, and fresh air exchange keeping CO2 below 1,000 ppm.[^ff-oyster-rtf][^mycelia-djamor][^ns-pink-grain][^mm-pink]

Unlike top-collar *P. eryngii*, *P. djamor* forms shelved lateral rosettes out of side cuts within 7 to 14 days when warm and humid.[^ff-oyster-rtf][^mm-pink]

## Tent exhaust and respiratory protection

<a id="pink-tent-vent-ppe"></a>
Exhaust enclosed fruiting tents outside living spaces through particulate filtration and wear a fitted NIOSH N95 or N100 particulate respirator when checking and slitting warm fruiting bags to protect against Hypersensitivity Pneumonitis.[^psu-resp][^ccohs-hp][^rcr-mwl-2018]

Follow the post-pin harvest workflow immediately because pink oyster flushes mature overnight: [Harvest pink oyster mushrooms](../procedures/harvest-pink-oyster.md).


[^cornell-indoor]: [Indoor Mushroom Production — Cornell Small Farms](https://smallfarms.cornell.edu/resources/indoor-production/).
[^mycelia-djamor]: [M2708 Pleurotus djamor — Mycelia](https://mycelia.be/m2708-pleurotus-djamor/).
[^ff-pink-spawn]: [Pink Oyster (Pleurotus djamor) Grain Spawn — Field & Forest Products](https://fieldforest.net/pink-oyster-pleurotus-djamor-grain-spawn/).
[^ff-oyster-rtf]: [How to Grow Oysters from Ready to Fruit Blocks — Field & Forest Products](https://fieldforest.net/how-to-grow-oysters-from-ready-to-fruit-blocks/).
[^ff-spawn-terms]: [Spawn Storage, Use and Terms — Field & Forest Products](https://fieldforest.net/mushroom-spawn-storage-use-and-terms/).
[^ns-pink-sawdust]: [Pink Oyster Mushroom Sawdust Spawn — North Spore](https://northspore.com/products/pink-oyster-mushroom-sawdust-spawn-5-5-lbs).
[^ns-pink-grain]: [Pink Oyster Mushroom Grain Spawn — North Spore](https://northspore.com/products/pink-oyster-mushroom-grain-spawn).
[^mm-pink]: [Pink Oyster (Pleurotus djamor) — Mushroom Mountain](https://mushroommountain.com/pink-oyster-pleurotus-djamor-main/).
[^ncsu-biores]: [Cultural Studies and Yield Attributes of Pink Oyster Mushroom (Pleurotus djamor) in West Bengal — BioResources (NC State)](https://bioresources.cnr.ncsu.edu/resources/cultural-studies-and-yield-attributes-of-pink-oyster-mushroom-pleurotus-djamor-in-west-bengal/).
[^psu-resp]: [Farm Respiratory Hazards — Penn State Extension](https://extension.psu.edu/farm-respiratory-hazards).
[^ccohs-hp]: [Hypersensitivity Pneumonitis (Extrinsic Allergic Alveolitis) — CCOHS](https://www.ccohs.ca/oshanswers/diseases/CCOHS_alveolitis.pdf).
[^rcr-mwl-2018]: [Yalçın et al., Hypersensitivity Pneumonitis Caused by Oyster Mushrooms — Respiratory Case Reports, 2018](https://pdf.journalagent.com/respircase/pdfs/RCR_7_1_1_4.pdf).

---
type: Procedure
title: 'Establish King oyster mushroom (Pleurotus eryngii) substrate and fruiting collars'
description: 'Sterilized supplemented substrate setup, top-fruiting collar opening, cool temperature initiation, and CO2/air-exchange balancing for fungi fruiting bodies rather than true plants.'
status: draft
sources:
- id: cornell-indoor
  title: 'Indoor Mushroom Production — Cornell Small Farms'
  resource: https://smallfarms.cornell.edu/resources/indoor-production/
- id: mycelia-eryngii
  title: 'How to grow Pleurotus eryngii – cardoncello? — Mycelia'
  resource: https://mycelia.be/blog/how-to-grow-pleurotus-eryngii-cardoncello/
- id: ff-king-spawn
  title: 'King Oyster (Pleurotus eryngii) Grain Spawn — Field & Forest Products'
  resource: https://fieldforest.net/king-oyster-pleurotus-eryngii-grain-spawn/
- id: ff-king-rtf
  title: 'How to Grow King Oyster from Ready to Fruit Blocks — Field & Forest Products'
  resource: https://fieldforest.net/how-to-grow-king-oyster-from-ready-to-fruit-blocks/
- id: ff-king-tabletop
  title: 'King Oyster Table Top Farm — Field & Forest Products'
  resource: https://fieldforest.net/king-oyster-table-top-farm/
- id: ns-king-kit
  title: 'Grow Your Own King Trumpets — North Spore'
  resource: https://northspore.com/products/grow-your-own-king-trumpets
- id: yue-light-2022
  title: 'Yue et al., Effect of Different Light Qualities and Intensities on Facility-Grown Pleurotus eryngii — Horticulturae (PMC9786600), 2022'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9786600/
- id: psu-blotch
  title: 'Basic IPM Practices for Organic Mushroom Farms: Bacterial and Viral Diseases of Mushrooms — Penn State Extension'
  resource: https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms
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
    statement: 'Pleurotus eryngii is a cultivated saprotrophic fungus grown from grain or sawdust spawn on sterile lignocellulosic substrate rather than a vascular plant grown from seed.'
    applicability:
      conditions: 'Indoor Pleurotus eryngii fruiting cultivation using pure fungal spawn or colonized ready-to-fruit blocks.'
    evidence:
    - source_id: cornell-indoor
      relation: supports
      locator: 'Mushrooms are fungi vs plants and indoor spawn/substrate workflow'
    - source_id: mycelia-eryngii
      relation: supports
      locator: 'Ecology on Eryngium roots and slow mycelium requiring sterile bag/bottle substrates'
  - id: substrate-supplementation
    kind: recommendation
    statement: 'Formulate supplemented hardwood sawdust, corncob, or aerated straw substrate at a C/N ratio of 30 to 40 with 10 to 20 percent wheat bran or oilseed meal, lime, and gypsum, hydrated to 65 to 70 percent moisture and sterilized at 121 C for 2 hours in filter-patch bags before sterile inoculation.'
    applicability:
      conditions: 'DIY or farm-scale block/bottle preparation rather than open bulk straw cooling (which invites molds on slow P. eryngii mycelium).'
    quantity:
      property: substrate_moisture
      unit: percent
      min: 65
      max: 70
      basis: 'Mycelia cites ~70 percent moisture and C/N 30-40; Yue et al. cites 65 percent moisture with 121 C 2-hour autoclaving.'
    evidence:
    - source_id: mycelia-eryngii
      relation: supports
      locator: 'Cultivation of Pleurotus eryngii on 2 kg substrates'
    - source_id: yue-light-2022
      relation: supports
      locator: 'Section 2 Materials and Methods, substrate recipe and 121 C sterilization'
    - source_id: ff-king-spawn
      relation: supports
      locator: 'Prefers sterilized supplemented sawdust over un-supplemented straw'
  - id: colonization-delay
    kind: descriptive
    statement: 'Incubate inoculated blocks in the dark around 25 C until fully colonized; pre-colonized un-opened blocks can be held in refrigeration for up to 4 weeks to delay pinning.'
    applicability:
      conditions: 'Pre-fruiting incubation and schedule staging; unlike tropical P. djamor, P. eryngii tolerates temporary cold storage.'
    quantity:
      property: colonization_temperature
      unit: degC
      value: 25
      basis: 'Controlled dark incubation temperature in Yue et al. 2022.'
    evidence:
    - source_id: yue-light-2022
      relation: supports
      locator: 'Section 2 Materials and Methods, 25 C dark incubation'
    - source_id: ff-king-tabletop
      relation: supports
      locator: 'Refrigerate up to 4 weeks to delay fruiting'
  - id: top-fruiting-collar
    kind: recommendation
    statement: 'Initiate pins on the upper top surface with the bag top intact or with a 2 to 3 inch top seam slit (applying an optional 8 hour refrigerator chill if slow to pin), then cut the plastic away only after 0.5 to 1 inch pins appear, leaving a 4 to 6 inch plastic collar around the cluster.'
    applicability:
      conditions: 'Ready-to-fruit or colonized filter-patch sawdust bags using a top-fruiting morphology workflow.'
    quantity:
      property: collar_height
      unit: in
      min: 4
      max: 6
      basis: 'North Spore leaves ~4 inch sidewalls; Field & Forest leaves a 6 inch collar around pinheads.'
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: 'Keep bag intact until 1/2-1 inch pins then cut leaving 6-inch collar'
    - source_id: ns-king-kit
      relation: supports
      locator: '2-3 inch cut at top seam, optional 8 h fridge cold shock, cut leaving 4-inch sidewalls'
  - id: cool-fruiting-temp
    kind: recommendation
    statement: 'Fruit P. eryngii in cool conditions between 50 and 65 F (10 to 18 C) with 10 to 12 hours per day of light; ambient temperatures above 62 to 65 F stall pinning and raise Pseudomonas bacterial blotch risk.'
    applicability:
      conditions: 'Pinhead induction and fruiting elongation stages across commercial temperate P. eryngii strains.'
    quantity:
      property: fruiting_temperature
      unit: degF
      min: 50
      max: 65
      basis: 'Field & Forest sets 50-62 F (RTF) and 55-60 F (spawn) with >62-65 F failure warnings; North Spore sets 50-65 F (10-18 C).'
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: '50-62 F fruiting range and >65 F blotch risk'
    - source_id: ff-king-spawn
      relation: supports
      locator: '55-60 F fruiting range'
    - source_id: ns-king-kit
      relation: supports
      locator: '50-65 F (10-18 C) and 12 h light'
    - source_id: yue-light-2022
      relation: supports
      locator: '15 C induction, 12 h/d light essential because darkness prevents normal primordia'
  - id: co2-stipe-balance
    kind: recommendation
    statement: 'Keep CO2 elevated inside the unvented bag pocket or around 3,000 ppm for the first 2 to 3 days of primordia elongation to stretch meaty stipes, then increase fresh air exchange to lower CO2 between 1,200 and 2,000 ppm until harvest.'
    applicability:
      conditions: 'Indoor fruiting tents or climate-controlled rooms shaping culinary thick-stemmed king oyster morphology.'
    quantity:
      property: maturation_co2_concentration
      unit: ppm
      min: 1200
      max: 2000
      basis: 'Yue et al. reduces room CO2 from 3,000 ppm to ~1,200 ppm after 2-3 d; North Spore targets <2,000 ppm during fruitbody development.'
    evidence:
    - source_id: yue-light-2022
      relation: supports
      locator: 'Section 2 Materials and Methods, 3,000 ppm onset -> ~1,200 ppm maturation'
    - source_id: ns-king-kit
      relation: supports
      locator: 'Cultivation table: High CO2 in bag at primordia, <2,000 ppm fruitbody'
    - source_id: ff-king-rtf
      relation: supports
      locator: 'Cut sides down to increase airflow if stems grow excessively tall with small caps'
  - id: rh-conflict-surface-moisture
    kind: recommendation
    statement: 'Maintain 85 to 95 percent chamber humidity for exposed fruitbodies in tents, or keep room humidity below 65 percent when relying on a 6-inch bag collar microclimate, and prevent condensation droplets on caps to avoid Pseudomonas bacterial blotch.'
    applicability:
      conditions: 'Open collar bag setup on a tabletop versus misted grow tent; note the genuine supplier disagreement in RH targets.'
    quantity:
      property: chamber_relative_humidity
      unit: percent
      min: 85
      max: 95
      basis: 'North Spore specifies 85-95 percent fruitbody RH (and 85 percent in Yue et al.); Field & Forest specifies <65 percent ambient room RH when the 6-inch collar traps local humidity.'
    evidence:
    - source_id: ns-king-kit
      relation: supports
      locator: '95-100 percent primordia, 85-95 percent fruitbody RH and blotch warning'
    - source_id: yue-light-2022
      relation: supports
      locator: '85 percent air humidity maintained during growth management'
    - source_id: ff-king-rtf
      relation: contradicts
      locator: 'Advises <65 percent ambient humidity in collared RTF kit so excess moisture does not pool'
    - source_id: psu-blotch
      relation: supports
      locator: 'Bacterial blotch control: keep cap surface dry and avoid condensation'
  - id: spore-vent-ppe
    kind: recommendation
    statement: 'Vent enclosed fruiting tents outdoors through filtration or particulate scrubbing and wear a properly fitted NIOSH N95 or N100 particulate respirator when tending and picking enclosed Pleurotus crops to reduce inhaled spore allergens causing Hypersensitivity Pneumonitis.'
    applicability:
      conditions: 'Enclosed home grow tents, closets, basements, or commercial cropping rooms.'
    evidence:
    - source_id: psu-resp
      relation: supports
      locator: 'Mechanical exhaust blowers/fans and fitted N95 or N100 particulate respirators'
    - source_id: ccohs-hp
      relation: supports
      locator: 'Engineering local exhaust ventilation, replacement fresh air, and respirator program for respirable spores <=5 um'
    - source_id: rcr-mwl-2018
      relation: supports
      locator: 'Pleurotus basidiospores (1-5 um) emitted prior to full cap size cause Mushroom Workers Lung'
  relations:
  - predicate: applies_to
    target: /crops/king-oyster.md
---

# Establish King oyster mushroom (*Pleurotus eryngii*) substrate and fruiting collars

This procedure guides setup and fruiting initiation for [King oyster mushroom (*Pleurotus eryngii*)](../crops/king-oyster.md) from sterilized supplemented blocks or ready-to-fruit filter-patch bags.

## Biological context (not a plant crop)

<a id="fungi-not-plant"></a>
*Pleurotus eryngii* is a cultivated saprotrophic fungus grown from grain or sawdust spawn on sterile lignocellulosic substrate rather than a vascular plant grown from seed.[^cornell-indoor][^mycelia-eryngii]

Because wild *P. eryngii* colonizes weakened taproots of *Eryngium* and *Carduus* and runs slower than aggressive oyster strains (*P. ostreatus*), avoid open-air bulk straw pasteurization and inoculation—competitor molds readily overtake slow mycelium during exposed cooling.[^mycelia-eryngii] For shared home-tent shelf framing, see [indoor mushroom fruiting blocks](../systems/indoor-mushroom-fruiting-blocks.md).

## Substrate preparation and colonization

<a id="substrate-supplementation"></a>
Formulate supplemented hardwood sawdust, corncob, or aerated straw substrate at a C/N ratio of 30 to 40 with 10 to 20 percent wheat bran or oilseed meal, lime, and gypsum, hydrated to 65 to 70 percent moisture and sterilized at 121 °C for 2 hours in filter-patch bags before sterile inoculation.[^mycelia-eryngii][^yue-light-2022][^ff-king-spawn]

<a id="colonization-delay"></a>
Incubate inoculated blocks in the dark around 25 °C until fully colonized; pre-colonized un-opened blocks can be held in refrigeration for up to 4 weeks to delay pinning.[^yue-light-2022][^ff-king-tabletop] (By contrast, [pink oyster](../crops/pink-oyster.md) spawn and blocks suffer lethal chill damage below ~8–10 °C.)

## Top-fruiting collar opening

<a id="top-fruiting-collar"></a>
Initiate pins on the upper top surface with the bag top intact or with a 2 to 3 inch top seam slit (applying an optional 8 hour refrigerator chill if slow to pin), then cut the plastic away only after 0.5 to 1 inch pins appear, leaving a 4 to 6 inch plastic collar around the cluster.[^ff-king-rtf][^ns-king-kit]

In uniform bottle production, Asian commercial lines selectively trim excess primordia down to 3 or 4 well-spaced shoots to maximize dense central stem weight; home collar bags can let the strongest pins win or selectively cull crowded aborts once stipes clear 1 inch.[^mycelia-eryngii][^yue-light-2022]

## Temperature, CO2, humidity conflict resolution, and ventilation

<a id="cool-fruiting-temp"></a>
Fruit *P. eryngii* in cool conditions between 50 and 65 °F (10 to 18 °C) with 10 to 12 hours per day of light; ambient temperatures above 62 to 65 °F stall pinning and raise *Pseudomonas* bacterial blotch risk.[^ff-king-rtf][^ff-king-spawn][^ns-king-kit][^yue-light-2022]

<a id="co2-stipe-balance"></a>
Keep CO2 elevated inside the unvented bag pocket or around 3,000 ppm for the first 2 to 3 days of primordia elongation to stretch meaty stipes, then increase fresh air exchange to lower CO2 between 1,200 and 2,000 ppm until harvest.[^yue-light-2022][^ns-king-kit][^ff-king-rtf]

<a id="rh-conflict-surface-moisture"></a>
Maintain 85 to 95 percent chamber humidity for exposed fruitbodies in tents, or keep room humidity below 65 percent when relying on a 6-inch bag collar microclimate, and prevent condensation droplets on caps to avoid *Pseudomonas* bacterial blotch.[^ns-king-kit][^yue-light-2022][^ff-king-rtf][^psu-blotch]

Diagnose morphogenetic imbalance early: extra-tall thin stems capped with pinpoint buttons signal trapped excessive CO2 (trim the collar down and boost airflow), whereas sunken rust-brown or sticky streaking along caps and stipes indicates standing water condensation or temperatures above 62–65 °F promoting *Pseudomonas* blotch.[^ff-king-rtf][^psu-blotch]

## Tent exhaust hygiene and respiratory PPE

<a id="spore-vent-ppe"></a>
Vent enclosed fruiting tents outdoors through filtration or particulate scrubbing and wear a properly fitted NIOSH N95 or N100 particulate respirator when tending and picking enclosed *Pleurotus* crops to reduce inhaled spore allergens causing Hypersensitivity Pneumonitis.[^psu-resp][^ccohs-hp][^rcr-mwl-2018]

Follow the harvest protocol next: [Harvest King oyster mushrooms](../procedures/harvest-king-oyster.md).


[^cornell-indoor]: [Indoor Mushroom Production — Cornell Small Farms](https://smallfarms.cornell.edu/resources/indoor-production/).
[^mycelia-eryngii]: [How to grow Pleurotus eryngii – cardoncello? — Mycelia](https://mycelia.be/blog/how-to-grow-pleurotus-eryngii-cardoncello/).
[^ff-king-spawn]: [King Oyster (Pleurotus eryngii) Grain Spawn — Field & Forest Products](https://fieldforest.net/king-oyster-pleurotus-eryngii-grain-spawn/).
[^ff-king-rtf]: [How to Grow King Oyster from Ready to Fruit Blocks — Field & Forest Products](https://fieldforest.net/how-to-grow-king-oyster-from-ready-to-fruit-blocks/).
[^ff-king-tabletop]: [King Oyster Table Top Farm — Field & Forest Products](https://fieldforest.net/king-oyster-table-top-farm/).
[^ns-king-kit]: [Grow Your Own King Trumpets — North Spore](https://northspore.com/products/grow-your-own-king-trumpets).
[^yue-light-2022]: [Yue et al., Effect of Different Light Qualities and Intensities on Facility-Grown Pleurotus eryngii — Horticulturae (PMC9786600), 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9786600/).
[^psu-blotch]: [Basic IPM Practices for Organic Mushroom Farms: Bacterial and Viral Diseases of Mushrooms — Penn State Extension](https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms).
[^psu-resp]: [Farm Respiratory Hazards — Penn State Extension](https://extension.psu.edu/farm-respiratory-hazards).
[^ccohs-hp]: [Hypersensitivity Pneumonitis (Extrinsic Allergic Alveolitis) — CCOHS](https://www.ccohs.ca/oshanswers/diseases/CCOHS_alveolitis.pdf).
[^rcr-mwl-2018]: [Yalçın et al., Hypersensitivity Pneumonitis Caused by Oyster Mushrooms — Respiratory Case Reports, 2018](https://pdf.journalagent.com/respircase/pdfs/RCR_7_1_1_4.pdf).

---
type: Procedure
title: Establish choy sum
description: Singapore nursery/container branch and a separately scoped direct-sown field alternative.
status: draft
sources:
- id: sg-caixin
  title: GardeningSG NParks — Cai Xin, 18 July 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/cai-xin/
- id: uf-choy-sum
  title: Yanlin Wang and Guodong Liu — Production Guide for Choy Sum, UF/IFAS HS1380
  resource: https://ask.ifas.ufl.edu/publication/HS1380
- id: afcd-choy-sum
  title: Hong Kong AFCD Crop Development Division — 黃葉白菜、四九菜心及有稜絲瓜栽培, undated slides
  resource: https://www.afcd.gov.hk/tc_chi/agriculture/agr_useful/agr_useful_spe/files/common/white_cabbage_chinese_cabbage_silky_gourd_illustrations.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Singapore guidance uses roughly 4–5 hours of direct sun and well-drained loamy soil at
      least 10 cm deep.
    applicability:
      conditions: Singapore GardeningSG cai xin home-garden guidance; no named cultivar or indoor lighting
        specification.
    evidence:
    - source_id: sg-caixin
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: minimum_soil_depth
      unit: cm
      value: 10
      basis: Soil depth in pot, not external pot height; direct-sun hours separately stated.
  - id: nursery
    kind: recommendation
    statement: Sow individually in seedling mix; mist daily until damp and shelter seedlings from heat
      and heavy rain.
    applicability:
      conditions: Singapore GardeningSG cai xin home-garden guidance; no named cultivar or indoor lighting
        specification.
    evidence:
    - source_id: sg-caixin
      relation: supports
      locator: Sowing seeds
    quantity:
      property: nursery_misting_frequency
      unit: session/day
      value: 1
      basis: Source daily misting instruction; no fixed water volume.
  - id: transplant
    kind: recommendation
    statement: Transplant at four or more leaves, spacing plants 10–20 cm apart.
    applicability:
      conditions: Singapore GardeningSG cai xin home-garden guidance; no named cultivar or indoor lighting
        specification.
    evidence:
    - source_id: sg-caixin
      relation: supports
      locator: Transplanting
    quantity:
      property: plant_spacing
      unit: cm
      min: 10
      max: 20
      basis: Between transplanted plants; no separate row interval or pot count.
  - id: field
    kind: recommendation
    statement: UF specifies 0.6 cm sowing depth and, in sandy soils, 28 cm rows with 20–30 cm between
      plants.
    applicability:
      conditions: UF/IFAS choy sum field guidance; sandy-soil spacing, not a pot or hydroponic layout.
    evidence:
    - source_id: uf-choy-sum
      relation: supports
      locator: Cultivation, soil and planting paragraph
    quantity:
      property: sowing_depth
      unit: cm
      value: 0.6
      basis: Direct-sown field depth; sandy-soil row/plant spacing separately stated.
  - id: drainage
    kind: recommendation
    statement: Use raised beds where heavy rain or waterlogging threatens choy sum.
    applicability:
      conditions: UF/IFAS choy sum field guidance; sandy-soil spacing, not a pot or hydroponic layout.
    evidence:
    - source_id: uf-choy-sum
      relation: supports
      locator: Cultivation, raised beds
  - id: hk-season
    kind: recommendation
    statement: AFCD gives April–September sowing in Hong Kong for its 四九菜心 branch.
    applicability:
      conditions: Hong Kong AFCD 四九菜心 branch; slides name 45天油青菜心. Current seed equivalence unconfirmed;
        not all choy sum.
    evidence:
    - source_id: afcd-choy-sum
      relation: supports
      locator: PDF page 9, 基本栽種資料 (四九菜心); selection named on page 7
  - id: hk-thin
    kind: recommendation
    statement: Ten days after sowing, loosen soil and thin to approximately 15 cm plant spacing and 20
      cm rows.
    applicability:
      conditions: Hong Kong AFCD 四九菜心 branch; slides name 45天油青菜心. Current seed equivalence unconfirmed;
        not all choy sum.
    evidence:
    - source_id: afcd-choy-sum
      relation: supports
      locator: PDF page 9, 基本栽種資料 (四九菜心); selection named on page 7
    quantity:
      property: thinning_time_from_sowing
      unit: day
      value: 10
      basis: AFCD branch; approximate plant and row distances separately retained in statement.
  relations:
  - predicate: applies_to
    target: /crops/choy-sum.md
---

# Establish choy sum

Select labeled seed and decide whether leaves or flowering shoots are the desired harvest. Obtain the actual seed instructions, suitable medium, water, labels and a site where drainage can be checked. Resolve a local sowing season rather than transferring a Florida calendar to Singapore or a northern garden.

<a id="site"></a>
Singapore guidance uses roughly 4–5 hours of direct sun and well-drained loamy soil at least 10 cm deep.[^sg-caixin]

<a id="nursery"></a>
Sow individually in seedling mix; mist daily until damp and shelter seedlings from heat and heavy rain.[^sg-caixin]

<a id="transplant"></a>
Transplant at four or more leaves, spacing plants 10–20 cm apart.[^sg-caixin]

<a id="field"></a>
UF specifies 0.6 cm sowing depth and, in sandy soils, 28 cm rows with 20–30 cm between plants.[^uf-choy-sum]

<a id="drainage"></a>
Use raised beds where heavy rain or waterlogging threatens choy sum.[^uf-choy-sum]

## Implement one branch

For the Singapore nursery branch, obtain the actual packet's seed cover depth and germination temperature; neither is supplied by that page. Keep the source's moisture instruction responsive to the actual medium rather than adding a made-up daily volume. Use drainage holes for a pot; pot width/count and transplant placement depth remain setup decisions to resolve with nursery or cultivar instructions. A single row using the supported between-plant spacing is an editorial small-container layout, not a density trial.

For direct sowing in a field bed, the UF depth and spacing stay together. The Singapore sunlight, nutrient and harvest choices are not automatically a tested Florida package. Before using this alternate route, obtain a soil-test-based local nutrient/water plan. No borrowed cabbage fertilizer rate is adopted here.

Editorial follow-up: label sowing and transplant dates separately; inspect emergence, disappearance of seedlings, moisture and drainage. Do not interpret a damaged seedling as a failed germination. Record whether transplanted plants produce new leaves; investigate wilting with [care and harvest](care-and-harvest-choy-sum.md#wilt).

[Crop](../crops/choy-sum.md) · [Sources](../sources/choy-sum-research.md).


[^sg-caixin]: [GardeningSG NParks — Cai Xin, 18 July 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/cai-xin/).
[^uf-choy-sum]: [Yanlin Wang and Guodong Liu — Production Guide for Choy Sum, UF/IFAS HS1380](https://ask.ifas.ufl.edu/publication/HS1380).

## Hong Kong named-selection branch

These original English summaries translate AFCD's Chinese slides. Match seed identity to the named branch before using them; a similar English product name is not proof of equivalence. This branch remains partial: obtain nursery or direct-sowing depth, actual seed instructions, nutrient plan and watering inputs. Do not silently reuse the Florida depth as a Hong Kong-tested setting.

Maintain the plant-versus-row distinction below. [Side-shoot option](care-and-harvest-choy-sum.md#hk-side-shoots) belongs to this same branch.

<a id="hk-season"></a>
AFCD gives April–September sowing in Hong Kong for its 四九菜心 branch.[^afcd-choy-sum]

<a id="hk-thin"></a>
Ten days after sowing, loosen soil and thin to approximately 15 cm plant spacing and 20 cm rows.[^afcd-choy-sum]

[^afcd-choy-sum]: [Hong Kong AFCD Crop Development Division — 黃葉白菜、四九菜心及有稜絲瓜栽培, undated slides](https://www.afcd.gov.hk/tc_chi/agriculture/agr_useful/agr_useful_spe/files/common/white_cabbage_chinese_cabbage_silky_gourd_illustrations.pdf).

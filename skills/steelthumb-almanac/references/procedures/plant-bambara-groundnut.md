---
type: Procedure
title: Plan and sow Bambara groundnut
description: Seed identity and soil-specific establishment decisions; stand density remains a local input.
status: draft
sources:
- id: prota-bambara
  title: PROTA — Vigna subterranea, species account
  resource: https://prota.prota4u.org/protav8.asp?g=pe&p=Vigna+subterranea
- id: nrc-bambara
  title: National Research Council — Lost Crops of Africa II, Bambara Bean, 2006
  resource: https://www.nationalacademies.org/read/11763/chapter/4
- id: mpumalanga-bambara-2012
  title: Bambara Groundnut — Mpumalanga DARDLA, January 2012
  resource: https://dardlea.mpg.gov.za/documents/publications/tips/bambara_nuts.pdf
- id: daff-bambara-2016
  title: Bambara Groundnuts — Department of Agriculture, Forestry and Fisheries, 2016
  resource: https://www.nda.gov.za/phocadownloadpap/Brochures_and_Production_Guidelines/Bambara.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: PROTA favors full sun and well-drained light sandy loam for Bambara groundnut.
    applicability:
      conditions: Broad tropical crop synthesis; local soil and rainfall still matter.
    evidence:
    - source_id: prota-bambara
      relation: supports
      locator: Ecology
  - id: depth
    kind: descriptive
    statement: The NRC describes sowing two to four seeds per hole about 5 cm deep as a common practice.
    applicability:
      conditions: Historical broad practice, not a tested universal prescription.
    evidence:
    - source_id: nrc-bambara
      relation: supports
      locator: Printed p.62, Horticulture
    quantity:
      property: reported_sowing_depth
      unit: cm
      value: 5
      basis: About this depth; seed number retained in statement.
  - id: sand-depth
    kind: recommendation
    statement: For rainfed sandy soils, PROTA advises sowing at least 6 cm deep.
    applicability:
      conditions: Specific soil/water context; not a blanket replacement for other depths.
    evidence:
    - source_id: prota-bambara
      relation: supports
      locator: Propagation and planting
    quantity:
      property: minimum_sowing_depth
      unit: cm
      value: 6
      basis: At least this depth, rainfed sandy soil.
  - id: loose-soil
    kind: recommendation
    statement: The NRC emphasizes loose soil that allows developing fruit stalks to enter the ground.
    applicability:
      conditions: Soil-grown Bambara pod formation.
    evidence:
    - source_id: nrc-bambara
      relation: supports
      locator: Printed p.62, Horticulture
  - id: mpumalanga-layout
    kind: recommendation
    statement: Plant in November–December, with rows 50–70 cm apart and plants 10–20
      cm apart.
    applicability:
      conditions: Mpumalanga regional guidance, 2012.
    evidence:
    - source_id: mpumalanga-bambara-2012
      relation: supports
      locator: PDF p. 2, Lowveld Research Unit recommendations, row spacing and planting-time
        bullets
  - id: national-season
    kind: recommendation
    statement: Plant October to early December after good rainfall.
    applicability:
      conditions: DAFF South Africa, 2016; soil-grown Bambara.
    evidence:
    - source_id: daff-bambara-2016
      relation: supports
      locator: Printed p. 6 / PDF p. 12, Planting
  - id: national-sand-layout
    kind: recommendation
    statement: In sandy soil, sow 5–7.5 cm deep; space plants 10–15 cm in rows 45–90
      cm apart.
    applicability:
      conditions: DAFF South Africa, 2016; soil-grown Bambara.
    evidence:
    - source_id: daff-bambara-2016
      relation: supports
      locator: Printed p. 6 / PDF p. 12, Planting
  relations:
  - predicate: applies_to
    target: /crops/bambara-groundnut.md
---

# Plan and sow Bambara groundnut

Have authentic food-crop seed, a prepared site, access to water or a locally appropriate rainy-season plan, and local seed/extension instructions. Identify sole cropping versus intercropping. The published depth examples below retain their different scopes; select one for actual soil and seed, rather than averaging them.

<a id="site"></a>
PROTA favors full sun and well-drained light sandy loam for Bambara groundnut.[^prota-bambara]

<a id="depth"></a>
The NRC describes sowing two to four seeds per hole about 5 cm deep as a common practice.[^nrc-bambara]

<a id="sand-depth"></a>
For rainfed sandy soils, PROTA advises sowing at least 6 cm deep.[^prota-bambara]

<a id="loose-soil"></a>
The NRC emphasizes loose soil that allows developing fruit stalks to enter the ground.[^nrc-bambara]



## South African national sandy-soil branch

<a id="national-season"></a>
DAFF gives **October to early December, after good rainfall**.[^daff-bambara-2016]

<a id="national-sand-layout"></a>
For **sandy soil**, sow **5–7.5 cm deep**, with **10–15 cm between plants** and **45–90 cm between rows**.[^daff-bambara-2016]

This is a separate dated national branch. It does not resolve the regional leaflet's bilingual depth wording or justify averaging the different layouts. Select locally adapted seed and confirm that the actual seedbed moisture and soil match this branch. Seed count per station and thinning instructions still need confirmation; final plant spacing is not a multi-seed station specification.

Mark the chosen rows and plant positions, sow and cover at this branch's depth, and record the actual depth and soil condition. Observe emergence and failed positions using the checks below. Do not derive a seed-lot failure deadline from the guide's inconsistent germination intervals. The heavy-soil alternative and chemical treatment advice are not adopted into this sandy-soil branch.

## Mpumalanga regional branch

<a id="mpumalanga-layout"></a>
The regional leaflet gives **November–December planting**, **50–70 cm between rows** and **10–20 cm between plants**.[^mpumalanga-bambara-2012]

This is a dated regional recommendation, not a calendar for another hemisphere or every South African site. Select locally adapted seed and confirm soil moisture, sowing depth and station/thinning instructions before marking the layout. Plant-to-plant spacing does not imply a seed count per hole. Do not transplant the NRC's multi-seed practice into this branch without an explicit adaptation.

The source's depth instructions need reconciliation across its language panels; no unified depth is adopted here. Obtain local seed/extension confirmation rather than averaging it with the historical or rainfed-sand branches. Once those inputs are resolved, use the sow/cover/observe sequence below and the [regional care notes](care-for-bambara-groundnut.md#mpumalanga-hoe).

Before sowing, resolve row distance, final plants per station, thinning and nutrient requirements for the actual landrace and moisture regime. Those inputs are not fully specified by a generic depth example. Clear and prepare the selected seed positions, sow at the selected depth, cover and record the seed lot and conditions. Inspect emergence and seed-zone moisture; record whether failed positions are dry, crusted, persistently wet or disturbed before resowing. This sequence is an editorial application of the cited practices.

Do not automatically use soil from another field as an inoculant or assume nitrogen fixation meets every nutrient need. Obtain suitable local soil-test and inoculant guidance. No blanket fertilizer rate or irrigation volume is established here. A Nigerian accession trial used a shallower depth under its own conditions; see [regional evidence](../guides/bambara-groundnut-regional-selection.md), which does not turn that experiment into a universal recipe.

The route remains partial until local stand and moisture inputs are resolved. [Care](care-for-bambara-groundnut.md) · [Harvest](harvest-bambara-groundnut.md) · [Crop hub](../crops/bambara-groundnut.md).


[^prota-bambara]: [PROTA — Vigna subterranea, species account](https://prota.prota4u.org/protav8.asp?g=pe&p=Vigna+subterranea).
[^nrc-bambara]: [National Research Council — Lost Crops of Africa II, Bambara Bean, 2006](https://www.nationalacademies.org/read/11763/chapter/4).

[^mpumalanga-bambara-2012]: [Bambara Groundnut — Mpumalanga DARDLA, January 2012](https://dardlea.mpg.gov.za/documents/publications/tips/bambara_nuts.pdf).

[^daff-bambara-2016]: [Bambara Groundnuts — Department of Agriculture, Forestry and Fisheries, 2016](https://www.nda.gov.za/phocadownloadpap/Brochures_and_Production_Guidelines/Bambara.pdf).

[Historical Cameroon ridge and mound patterns](../guides/bambara-cameroon-patterns.md) provide separately attributed sowing counts. Do not borrow them to fill the missing seed/station input of a different regional branch.

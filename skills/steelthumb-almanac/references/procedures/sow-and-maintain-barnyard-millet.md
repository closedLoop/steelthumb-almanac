---
type: Procedure
title: Sow and maintain a regional barnyard-millet crop
description: Separate Indian field settings with species, cultivar, moisture and nutrient decisions retained.
status: draft
sources:
- id: iimr-barnyard
  title: 'Recommended package of practices: Barnyard Millet — ICAR-IIMR, undated'
  resource: https://www.millets.res.in/technologies/5-Recommended_Package_of_Practices-Barnyard_Millet.pdf
- id: iimr-gap
  title: Good Agricultural Practices Manual for Sustainable Millets Production in India — Gangaiah and
    Tara Satyavathi, December 2025
  resource: https://www.millets.res.in/pub/2026/GAP-English.pdf
- id: iimr-barnyard-leaflet
  title: Barnyard Millet, Millets Chalisa leaflet — ICAR-IIMR, undated
  resource: https://www.millets.res.in/farmer/2025/Millets_chalisa/English/11Millets_chalisa_Barnyard.pdf
- id: iwate-hie2001
  title: ひえの無農薬水田移植栽培技術 — Iwate Prefecture Northern Agricultural Research Institute, fiscal 2001
  resource: https://www.pref.iwate.jp/agri/_res/projects/project_agri/_page_/002/004/814/h13fukyu_09.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: The package gives September–October for rainfed Tamil Nadu crops and February–March for
      irrigated crops.
    applicability:
      conditions: ICAR-IIMR undated Indian barnyard-millet package; not a universal prescription for every
        Echinochloa.
    evidence:
    - source_id: iimr-barnyard
      relation: supports
      locator: PDF p. 1, Season
  - id: layout
    kind: recommendation
    statement: The package uses 25 cm rows with plants 10 cm apart.
    applicability:
      conditions: ICAR-IIMR undated Indian barnyard-millet package; not a universal prescription for every
        Echinochloa.
    evidence:
    - source_id: iimr-barnyard
      relation: supports
      locator: PDF p. 1, Spacing and seed rate
    quantity:
      property: row_spacing
      unit: cm
      value: 25
      basis: Within-row plant spacing separately 10 cm.
  - id: rate
    kind: recommendation
    statement: Its line-sowing seed rate is 8–10 kg/ha.
    applicability:
      conditions: ICAR-IIMR undated Indian barnyard-millet package; not a universal prescription for every
        Echinochloa.
    evidence:
    - source_id: iimr-barnyard
      relation: supports
      locator: PDF p. 1, Spacing and seed rate
    quantity:
      property: seed_rate
      unit: kg/ha
      min: 8
      max: 10
      basis: Line sowing; not the broadcast rate.
  - id: depth
    kind: recommendation
    statement: The 2025 manual specifies 3–4 cm sowing depth.
    applicability:
      conditions: ICAR-IIMR 2025 Indian barnyard-millet field synthesis; cultivar and species applicability
        must be confirmed for the seed lot.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 9, Seed rate and spacing, printed p. 103
    quantity:
      property: sowing_depth
      unit: cm
      min: 3
      max: 4
      basis: Manual field route, with 25 cm rows and 10 cm plants.
  - id: alternate-depth
    kind: recommendation
    statement: The leaflet instead describes drilling 2–3 cm deep.
    applicability:
      conditions: ICAR-IIMR undated Millets Chalisa barnyard leaflet; regional cultivar guidance includes
        Japanese-derived material.
    evidence:
    - source_id: iimr-barnyard-leaflet
      relation: supports
      locator: PDF p. 2, Method of sowing
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: Separate leaflet route; do not average with manual depth.
  - id: weed
    kind: recommendation
    statement: For line-sown crops, the package calls for two inter-cultivations and one hand-weeding.
    applicability:
      conditions: ICAR-IIMR undated Indian barnyard-millet package; not a universal prescription for every
        Echinochloa.
    evidence:
    - source_id: iimr-barnyard
      relation: supports
      locator: PDF pp. 1–2, Weed control
    quantity:
      property: intercultivation_count
      unit: operation
      value: 2
      basis: Line route, with one additional hand-weeding; dates unspecified.
  - id: drain
    kind: recommendation
    statement: Drain excess water after heavy rain.
    applicability:
      conditions: ICAR-IIMR 2025 Indian barnyard-millet field synthesis; cultivar and species applicability
        must be confirmed for the seed lot.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 9, Water management, printed p. 104
  - id: smut
    kind: descriptive
    statement: Grain smut affects individual grains, producing enlarged grey-black, fuzzy spore sacs.
    applicability:
      conditions: ICAR-IIMR 2025 Indian barnyard-millet field synthesis; cultivar and species applicability
        must be confirmed for the seed lot.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 9, Grain smut, printed p. 106
  - id: daruma-bed
    kind: recommendation
    statement: Use prepared nursery medium and a level tray-support surface.
    applicability:
      conditions: Iwate fiscal-2001 Daruma hie nursery for mechanized paddy transplanting; historical
        named-line conditions, not the Indian direct-sowing route.
    evidence:
    - source_id: iwate-hie2001
      relation: supports
      locator: PDF p. 1, cultivation-system table, ① seed preparation
  - id: daruma-emergence
    kind: descriptive
    statement: The report specifies heated emergence at 30°C for 40 hours, to a shoot length of 0.5 cm.
    applicability:
      conditions: Iwate fiscal-2001 Daruma hie nursery for mechanized paddy transplanting; historical
        named-line conditions, not the Indian direct-sowing route.
    evidence:
    - source_id: iwate-hie2001
      relation: supports
      locator: PDF p. 1, cultivation-system table, ② sowing and nursery
    quantity:
      property: heated_emergence_temperature
      unit: °C
      value: 30
      basis: Report emergence setting; sensor location unspecified. Forty hours and 0.5 cm shoot length
        are associated source conditions.
  - id: daruma-stage
    kind: descriptive
    statement: Its nursery target is 20–25 days and 2.5–3 leaves.
    applicability:
      conditions: Iwate fiscal-2001 Daruma hie nursery for mechanized paddy transplanting; historical
        named-line conditions, not the Indian direct-sowing route.
    evidence:
    - source_id: iwate-hie2001
      relation: supports
      locator: PDF p. 1, cultivation-system table, ② sowing and nursery
    quantity:
      property: nursery_interval
      unit: day
      min: 20
      max: 25
      basis: Daruma nursery period paired with 2.5–3 leaf stage; not a germination interval.
  - id: daruma-pool
    kind: recommendation
    statement: For pool nursery, add water after greening and keep its level below the sowing surface.
    applicability:
      conditions: Iwate fiscal-2001 Daruma hie nursery for mechanized paddy transplanting; historical
        named-line conditions, not the Indian direct-sowing route.
    evidence:
    - source_id: iwate-hie2001
      relation: supports
      locator: PDF p. 1, pool-nursery note below ②
  - id: daruma-quality
    kind: descriptive
    statement: Weak or over-aged seedlings suffer transplant injury; poor mats can collapse during machine
      loading.
    applicability:
      conditions: Iwate fiscal-2001 Daruma hie nursery for mechanized paddy transplanting; historical
        named-line conditions, not the Indian direct-sowing route.
    evidence:
    - source_id: iwate-hie2001
      relation: supports
      locator: PDF p. 1, cultivation-system table, ③ transplanting
  - id: daruma-north-calendar
    kind: descriptive
    statement: For northern Iwate, the calendar shows late-April sowing and mid- to late-May transplanting.
    applicability:
      conditions: Fiscal-2001 Iwate Daruma paddy-transplant calendar; historical regional window, not
        a current forecast or an Indian/Osaka recommendation.
    evidence:
    - source_id: iwate-hie2001
      relation: supports
      locator: PDF p. 2, Table 2, 県北部 row
  - id: daruma-central-calendar
    kind: descriptive
    statement: For central Iwate, it shows mid-May sowing and early- to mid-June transplanting.
    applicability:
      conditions: Fiscal-2001 Iwate Daruma paddy-transplant calendar; historical regional window, not
        a current forecast or an Indian/Osaka recommendation.
    evidence:
    - source_id: iwate-hie2001
      relation: supports
      locator: PDF p. 2, Table 2, 県央部 row
  - id: daruma-delayed-loss
    kind: descriptive
    statement: In the weak-seedling treatment, missing hills increased from 2.2% at transplanting to 58.1%
      nine days later.
    applicability:
      conditions: Historical Daruma trial, Takaie, Karumai, Iwate; unheated flat greenhouse nursery, 25-day
        seedlings, 50 g dry seed per nursery box, Yanmar RR-40 transplanter. Treatments also differed
        in age and sowing rate; not an isolated test of nursery type.
    evidence:
    - source_id: iwate-hie2001
      relation: supports
      locator: PDF p. 2, Table 3, treatment 2 and footnotes
    quantity:
      property: missing_hills_after_transplant
      unit: '%'
      value: 58.1
      basis: Treatment 2, nine days after transplanting; initial missing-hill rate 2.2%. Trial observation,
        not an expected household loss rate.
  relations:
  - predicate: applies_to
    target: /crops/barnyard-millet.md
---

# Sow and maintain a regional barnyard-millet crop

## Choose material and one regional route

Use labeled cultivated [barnyard millet](../crops/barnyard-millet.md). Match species and cultivar to local instructions rather than assuming a regional crop name resolves identity. Have a prepared bed, seed-lot germination guidance, local soil/nutrient plan and a way to respond to dry spells. Numerical light requirements, emergence conditions and the appropriate household seed count remain unresolved.

<a id="season"></a>
The package gives September–October for rainfed Tamil Nadu crops and February–March for irrigated crops.[^iimr-barnyard]

<a id="layout"></a>
The package uses 25 cm rows with plants 10 cm apart.[^iimr-barnyard]

<a id="rate"></a>
Its line-sowing seed rate is 8–10 kg/ha.[^iimr-barnyard]

<a id="depth"></a>
The 2025 manual specifies 3–4 cm sowing depth.[^iimr-gap]

Mark rows and use the chosen lot’s instructions to establish the stand. The package layout and newer manual depth are an explicit cross-publication combination, not a tested home-garden recipe. Confirm local applicability before sowing. Direct sowing is the route here; nursery transplanting requires separate establishment details.

## Preserve the alternate settings

<a id="alternate-depth"></a>
The leaflet instead describes drilling 2–3 cm deep.[^iimr-barnyard-leaflet]

The leaflet also offers different row widths. It does not explain a cultivar/soil rule that selects between its depth and the manual’s. Obtain the actual seed producer’s directions; do not average them or mix a biomass-oriented spacing claim into a grain-yield promise. See [source differences](../sources/barnyard-millet-research.md).

## Care and investigation

<a id="weed"></a>
For line-sown crops, the package calls for two inter-cultivations and one hand-weeding.[^iimr-barnyard]

<a id="drain"></a>
Drain excess water after heavy rain.[^iimr-gap]

<a id="smut"></a>
Grain smut affects individual grains, producing enlarged grey-black, fuzzy spore sacs.[^iimr-gap]

Keep crop rows identifiable when hoeing. Choose weed dates from observed pressure and local advice because the package provides counts rather than a calendar. Record soil moisture, rainfall and standing water. The field water guidance lacks an irrigation volume and establishment moisture trigger; obtain these for the actual soil and season. Likewise, choose nutrients from local soil analysis and product directions before treating the route as executable.

Inspect suspicious grains alongside normally filling grains and distinguish isolated spore sacs from a whole abnormal head or ordinary color change. Photograph the head and whole plant and seek local plant-pathology identification. Keep affected material apart from the food lot pending advice. Record whether later heads show the same signs. No pesticide dose or hot-water seed treatment is adopted here.

## Separate Daruma nursery evidence from Iwate

<a id="daruma-bed"></a>
Use prepared nursery medium and a level tray-support surface.[^iwate-hie2001]

<a id="daruma-emergence"></a>
The report specifies heated emergence at 30°C for 40 hours, to a shoot length of 0.5 cm.[^iwate-hie2001]

<a id="daruma-stage"></a>
Its nursery target is 20–25 days and 2.5–3 leaves.[^iwate-hie2001]

<a id="daruma-pool"></a>
For pool nursery, add water after greening and keep its level below the sowing surface.[^iwate-hie2001]

<a id="daruma-quality"></a>
Weak or over-aged seedlings suffer transplant injury; poor mats can collapse during machine loading.[^iwate-hie2001]

This is a named-line nursery branch, not a replacement for the Indian direct-sown settings above. Before attempting it, obtain current Daruma instructions, compatible trays and nursery medium, and the complete paddy transplant plan. The source assumes rice-nursery equipment and management knowledge. Tray dimensions, covering depth, emergence sensor position, later numerical temperature and field water depth are not resolved here; its grams-per-box rate is therefore withheld.

Inspect leaf stage, shoot length and mat integrity rather than transplanting by age alone. The report calls for cooler management than rice seedlings after greening/hardening to limit weak elongation, but supplies no numerical later temperature.[^iwate-hie2001] Treat weak growth or mat collapse as reasons to reassess nursery conditions and machine compatibility with a local adviser. Record the observations and later establishment separately. No household pool geometry, generalized paddy fertilizer recipe or guaranteed emergence time is supplied.

## Daruma regional timing and establishment follow-up

<a id="daruma-north-calendar"></a>
For northern Iwate, the calendar shows late-April sowing and mid- to late-May transplanting.[^iwate-hie2001]

<a id="daruma-central-calendar"></a>
For central Iwate, it shows mid-May sowing and early- to mid-June transplanting.[^iwate-hie2001]

<a id="daruma-delayed-loss"></a>
In the weak-seedling treatment, missing hills increased from 2.2% at transplanting to 58.1% nine days later.[^iwate-hie2001]

Use the calendar to frame questions for an Iwate adviser, then confirm the actual season, frost conditions and seed-lot directions. It does not resolve tray geometry, paddy water depth or a planting density for a home plot. Avoid combining one region’s sowing date with the other’s transplant date.

The reported loss illustrates why inspection should continue after planting. As an editorial observation plan, mark a fixed section, record planted and missing hills on planting day and again during establishment, and note collapsed mats, weak seedlings, water conditions and pest signs. A hill is a planting position, not an individual seedling. Seek diagnosis for ongoing losses; the trial cannot isolate nursery method from its other treatment differences or prescribe a repair for a new site.

Continue to [harvest](harvest-barnyard-millet.md). Controlled systems, pot dimensions and species-specific cold response remain research tasks.


[^iimr-barnyard]: [Recommended package of practices: Barnyard Millet — ICAR-IIMR, undated](https://www.millets.res.in/technologies/5-Recommended_Package_of_Practices-Barnyard_Millet.pdf).
[^iimr-gap]: [Good Agricultural Practices Manual for Sustainable Millets Production in India — Gangaiah and Tara Satyavathi, December 2025](https://www.millets.res.in/pub/2026/GAP-English.pdf).
[^iimr-barnyard-leaflet]: [Barnyard Millet, Millets Chalisa leaflet — ICAR-IIMR, undated](https://www.millets.res.in/farmer/2025/Millets_chalisa/English/11Millets_chalisa_Barnyard.pdf).

[^iwate-hie2001]: [ひえの無農薬水田移植栽培技術 — Iwate Prefecture Northern Agricultural Research Institute, fiscal 2001](https://www.pref.iwate.jp/agri/_res/projects/project_agri/_page_/002/004/814/h13fukyu_09.pdf).

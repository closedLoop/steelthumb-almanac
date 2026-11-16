---
type: Procedure
title: Establish sea buckthorn rows
description: Plant clonal sexed female and windward male cultivars in all-day sun, protect shallow Frankia-nodulated roots by skipping nitrogen and deep tillage, and contain suckering and shade stress.
status: draft
sources:
- id: unr-seaberry
  title: 'University of Nevada Cooperative Extension — Testing Seaberry as an Alternative Crop in Nevada'
  resource: https://extension.unr.edu/publication.aspx?PubID=2406
- id: uw-cias-seaberry
  title: 'UW-Madison CIAS Uncommon Fruit — Seaberry (Sea Buckthorn)'
  resource: https://uncommonfruit.cias.wisc.edu/seaberry-sea-buckthorn/
- id: omafra-seabuckthorn
  title: 'OMAFRA — Introduction to sea buckthorn'
  resource: https://www.ontario.ca/page/introduction-sea-buckthorn
- id: aafc-propagation
  title: 'Agriculture and Agri-Food Canada (Schroeder, 2017) — Sea Buckthorn Propagation Manual'
  resource: https://www.agrireseau.net/documents/Document_97710.pdf
- id: ndsu-seaberry
  title: 'NDSU Carrington Research Extension Center — Seaberry Update (2012)'
  resource: https://www.ag.ndsu.edu/carringtonrec/archive/documents/northernhardyfruitevaluationprojectrd/docs2012/seaberry-update
- id: liu-frankia
  title: 'Liu et al. (2024) — Frankia dominance and nodulation stability in sea buckthorn root nodules'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10915256/
- id: janceva-harvest
  title: 'Janceva et al. (2022) — Bioactive potential, dormancy, and whole-branch harvest in sea buckthorn'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8912587/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sexed-clonal-windward-grid
    kind: recommendation
    statement: 'Establish plantings strictly from vegetatively propagated clonal cultivars rather than seed (which segregates 50:50 and takes 3 to 5 years to reveal sex), spacing 1 compatible male per 6 to 8 female bushes (up to 1:2-4 in small yards), dispersed across the block and anchored upwind of prevailing spring wind.'
    quantity:
      property: male_to_female_planting_ratio_max_females
      value: 8
      unit: count
    applicability:
      conditions: 'Wind-pollinated orchard or hedge rows; isolate clonal cutting mother beds >= 300 m from males to keep female propagation clean.'
    evidence:
    - source_id: unr-seaberry
      relation: supports
      locator: 'Seaberry cultivation (<= 8 females/male, upwind placement)'
    - source_id: uw-cias-seaberry
      relation: supports
      locator: 'Observations (6-8 females per male dispersed uniformly)'
    - source_id: omafra-seabuckthorn
      relation: supports
      locator: 'Harvest Considerations (1 male per 7 females)'
    - source_id: aafc-propagation
      relation: supports
      locator: '50:50 seedling ratio, 5-yr flowering, and 300 m cutting-bed isolation'
  - id: full-sun-spacing-orientation
    kind: recommendation
    statement: 'Plant in an open full-sun exposure (bushes receiving under half a day of sun died within two years in Wisconsin trials) on well-drained sandy or gravelly loam, orienting shelterbelt/hedgerow rows north-south (`3 ft` in-row by `12 to 15 ft` alleys, or 600 to 1,000 orchard plants/acre), and irrigate during establishment and dry fruit-fill seasons where annual moisture drops below 400 mm.'
    quantity:
      property: minimum_annual_precipitation
      value: 400
      unit: mm
    applicability:
      conditions: 'Avoid late-spring bare-root planting in hot arid sites (UNR saw heavy June planting losses vs. early spring).'
    evidence:
    - source_id: uw-cias-seaberry
      relation: supports
      locator: 'Carandale observations (half-day shade mortality within 2 years)'
    - source_id: unr-seaberry
      relation: supports
      locator: 'Seaberry cultivation (north-south 3 ft x 12-15 ft, early spring vs. June failure)'
    - source_id: omafra-seabuckthorn
      relation: supports
      locator: 'Plant Characteristics (>= 400 mm precipitation) and 600-1000 plants/acre'
  - id: protect-frankia-skip-nitrogen
    kind: recommendation
    statement: 'Do not apply nitrogen fertilizer at planting or routinely in established blocks because Frankia symbionts (Frankia sp. EAN1pec) fix atmospheric nitrogen in root nodules and excess mineral N suppresses nodulation; apply phosphorus only if soil tests deficient, and avoid deep cultivation that severs shallow nodulated roots.'
    applicability:
      conditions: 'Pre-plant fertility and young-row weed control (prefer shallow surface mowing/mulching over deep tilling for the first 4-5 years until canopy shades out weeds).'
    evidence:
    - source_id: uw-cias-seaberry
      relation: supports
      locator: 'Discussion — No N fertilizer; low-P phosphorus amendment only'
    - source_id: unr-seaberry
      relation: supports
      locator: 'Desired growing conditions (excess N reduces N fixation)'
    - source_id: aafc-propagation
      relation: supports
      locator: 'Avoid deep tillage near shallow root system; seedling nodulation'
    - source_id: liu-frankia
      relation: supports
      locator: 'Host-specific Frankia sp. EAN1pec nodule colonization'
    - source_id: omafra-seabuckthorn
      relation: supports
      locator: 'Weed control (intensive 4-5 yr management, no herbicides registered in Ontario)'
  - id: sucker-and-escape-containment
    kind: recommendation
    statement: 'Verify state/provincial noxious-weed status before planting, maintain wide mowed grassed alleys or physical root barriers in sandy soils, pull or mow stray root suckers early (avoiding known heavy suckerers like Harvest Moon where unwanted), and keep mature canopies pruned around 6 ft while removing stray bird-seeded volunteers.'
    quantity:
      property: target_managed_bush_height
      value: 6
      unit: ft
    applicability:
      conditions: 'Essential in sandy/riparian prairies and coastal dunes; less aggressive in dense heavy silt-loam soils.'
    evidence:
    - source_id: ndsu-seaberry
      relation: supports
      locator: 'Aggressive root suckering and 40-50 ft bird-spread seedlings'
    - source_id: uw-cias-seaberry
      relation: qualifies
      locator: 'Discussion — Silt-loam non-suckering vs. Harvest Moon suckering and 6 ft height target'
    - source_id: janceva-harvest
      relation: supports
      locator: 'Dormant height and rejuvenation canopy management'
  relations:
  - predicate: applies_to
    target: /crops/sea-buckthorn.md
---

# Establish sea buckthorn rows

Site [sea buckthorn](../crops/sea-buckthorn.md) in full all-day sun with vegetatively sexed female and upwind male cultivars, protecting its shallow *Frankia*-nodulated roots and containing root suckers before they colonize adjacent beds.

## Clonal stock, sex ratio, and windward layout

<a id="sexed-clonal-windward-grid"></a>
Establish plantings strictly from vegetatively propagated clonal cultivars rather than seed (which segregates 50:50 and takes 3 to 5 years to reveal sex), spacing 1 compatible male per 6 to 8 female bushes (up to 1:2–4 in small yards),[^uw-cias-seaberry][^omafra-seabuckthorn][^aafc-propagation] dispersed across the block and anchored upwind of prevailing spring wind.[^unr-seaberry] For cutting beds, isolate female stock blocks >= 300 m from male bushes (note AAFC propagation practice keeps all buds on female hardwood cuttings while stripping lower buds to the top 2 buds on males).[^aafc-propagation]

## Sun exposure, planting timing, and spacing

<a id="full-sun-spacing-orientation"></a>
Plant in an open full-sun exposure (bushes receiving under half a day of sun died within two years in Wisconsin trials)[^uw-cias-seaberry] on well-drained sandy or gravelly loam, orienting shelterbelt/hedgerow rows north-south (`3 ft` in-row by `12 to 15 ft` alleys, or 600 to 1,000 orchard plants/acre),[^unr-seaberry][^omafra-seabuckthorn] planting early in spring before heat arrives, and irrigating during establishment and dry fruit-fill seasons where annual moisture drops below 400 mm.[^omafra-seabuckthorn][^unr-seaberry]

## Protecting Frankia nodulation and avoiding deep tillage

<a id="protect-frankia-skip-nitrogen"></a>
Do not apply nitrogen fertilizer at planting or routinely in established blocks because *Frankia* symbionts (*Frankia* sp. `EAN1pec`)[^liu-frankia] fix atmospheric nitrogen in root nodules and excess mineral N suppresses nodulation; apply phosphorus only if soil tests deficient,[^uw-cias-seaberry][^unr-seaberry] and avoid deep cultivation that severs shallow nodulated roots during the critical 4- to 5-year weed-control period.[^aafc-propagation][^omafra-seabuckthorn]

## Suckering containment and height control

<a id="sucker-and-escape-containment"></a>
Verify state/provincial noxious-weed status before planting, maintain wide mowed grassed alleys or physical root barriers in sandy soils, pull or mow stray root suckers early (avoiding known heavy suckerers like `Harvest Moon` where unwanted),[^uw-cias-seaberry] and keep mature canopies pruned around 6 ft[^uw-cias-seaberry][^janceva-harvest] while removing stray bird-seeded volunteers found up to 40–50 ft away.[^ndsu-seaberry]

[^unr-seaberry]: [University of Nevada Cooperative Extension — Testing Seaberry as an Alternative Crop in Nevada](https://extension.unr.edu/publication.aspx?PubID=2406).
[^uw-cias-seaberry]: [UW-Madison CIAS Uncommon Fruit — Seaberry (Sea Buckthorn)](https://uncommonfruit.cias.wisc.edu/seaberry-sea-buckthorn/).
[^omafra-seabuckthorn]: [OMAFRA — Introduction to sea buckthorn](https://www.ontario.ca/page/introduction-sea-buckthorn).
[^aafc-propagation]: [Agriculture and Agri-Food Canada (Schroeder, 2017) — Sea Buckthorn Propagation Manual](https://www.agrireseau.net/documents/Document_97710.pdf).
[^ndsu-seaberry]: [NDSU Carrington Research Extension Center — Seaberry Update (2012)](https://www.ag.ndsu.edu/carringtonrec/archive/documents/northernhardyfruitevaluationprojectrd/docs2012/seaberry-update).
[^liu-frankia]: [Liu et al. (2024) — Frankia dominance and nodulation stability in sea buckthorn root nodules](https://pmc.ncbi.nlm.nih.gov/articles/PMC10915256/).
[^janceva-harvest]: [Janceva et al. (2022) — Bioactive potential, dormancy, and whole-branch harvest in sea buckthorn](https://pmc.ncbi.nlm.nih.gov/articles/PMC8912587/).

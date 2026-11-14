---
type: Procedure
title: Care for sesame
description: Moisture, weeds and emergence checks with regional boundaries.
status: draft
sources:
- id: uf-sesame
  title: UF/IFAS Gardening Solutions — Sesame (revision unspecified)
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/sesame/
- id: tnau-sesame
  title: Tamil Nadu Agricultural University — Gingelly / Sesame crop management (March 2014)
  resource: https://agritech.tnau.ac.in/agriculture/2/oilseeds_gingelly.html
- id: texas-sesame
  title: Texas A&M AgriLife, San Angelo — Sesame Production Guide (historical guide discussing 2007 cultivars)
  resource: https://sanangelo.tamu.edu/agronomy/agronomy-publications/sesame-production-guide/
- id: sudan-sesame-extension
  title: Sudan Ministry of Agriculture and Forests, Agricultural Extension and Technology Transfer — الحزم
    التقنيه لمحصول السمسم (مروي - مطري), revision unspecified
  resource: https://ttea.gov.sd/sesame.html
- id: nc-sesame-2026
  title: David Suchoff, Shannon Henriquez Inoa, Brad Thompson and Willie Howell — Sesame Production Fact
    Sheet, NC State Extension (23 March 2026)
  resource: https://content.ces.ncsu.edu/sesame-production-fact-sheet
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wet-soil
    kind: descriptive
    statement: Sesame performs poorly in excessively moist soil; Florida cultivar selection must account
      for humid summer conditions.
    applicability:
      conditions: Florida guidance; not a quantified irrigation threshold.
    evidence:
    - source_id: uf-sesame
      relation: supports
      locator: Planting and Care, opening paragraph
  - id: flower-water
    kind: descriptive
    statement: Flowering is a critical period for adequate moisture in TNAU sesame guidance.
    applicability:
      conditions: Tamil Nadu field-grown sesame; confirm local cultivar, season and water regime. Not
        a container or global calendar.
    evidence:
    - source_id: tnau-sesame
      relation: supports
      locator: 10. Water management
  - id: weeds
    kind: recommendation
    statement: Control weeds before sesame enters rapid early growth, because young sesame competes poorly.
    applicability:
      conditions: Historical Texas field guidance; no pesticide program adopted.
    evidence:
    - source_id: texas-sesame
      relation: supports
      locator: Cultural Practices, early growth paragraph
  - id: crust
    kind: descriptive
    statement: A soil surface crust can prevent sesame seedlings from emerging.
    applicability:
      conditions: Field establishment risk, not proof of the cause of every missing stand.
    evidence:
    - source_id: texas-sesame
      relation: supports
      locator: Cultural Practices, packer-wheel/crust paragraph
  - id: sudan-thinning
    kind: recommendation
    statement: In western Sudan, weed and thin two weeks after sowing, retain two plants per station,
      and weed again two weeks later.
    applicability:
      conditions: Western Sudan sesame branch; not the TNAU line-sowing thinning rule.
    evidence:
    - source_id: sudan-sesame-extension
      relation: supports
      locator: مقاومة الحشائش — final western Sudan paragraph
    quantity:
      property: retained_plants_per_station
      unit: plant
      value: 2
      basis: Two retained plants at each station after first thinning.
  - id: normal-flower-fall
    kind: descriptive
    statement: Sesame flowers last one day and then fall; fallen blooms alone do not show failed production.
    applicability:
      conditions: NC State sesame description; inspect capsule development separately.
    evidence:
    - source_id: nc-sesame-2026
      relation: supports
      locator: Description, flowers paragraph
  - id: capsule-feeding
    kind: descriptive
    statement: Corn earworms can bore into developing sesame capsules and damage seed.
    applicability:
      conditions: North Carolina pest guidance; holes alone do not identify the insect.
    evidence:
    - source_id: nc-sesame-2026
      relation: supports
      locator: Disease and Insect Management, insect paragraph
  relations:
  - predicate: applies_to
    target: /crops/sesame.md
---

# Care for sesame

Retain the seed label, sowing depth, dates and recent rainfall or irrigation record. Use the regional method selected during [sowing](sow-sesame.md).

<a id="wet-soil"></a>
Sesame performs poorly in excessively moist soil; Florida cultivar selection must account for humid summer conditions.[^uf-sesame]

<a id="flower-water"></a>
Flowering is a critical period for adequate moisture in TNAU sesame guidance.[^tnau-sesame]

<a id="weeds"></a>
Control weeds before sesame enters rapid early growth, because young sesame competes poorly.[^texas-sesame]

<a id="crust"></a>
A soil surface crust can prevent sesame seedlings from emerging.[^texas-sesame]

## Investigate and act

Editorial inspection sequence: distinguish seeds that never emerged from established plants that wilted. Inspect the surface for crusting and the root zone for standing water or dryness; compare affected and unaffected patches. Review rainfall, irrigation and depth before attributing failure to seed quality. Do not infer that every wilted plant needs additional water. Obtain local diagnosis for damaged roots, lesions or continuing decline.

Remove competing weeds while avoiding crop injury; the specific hand-tool choice is an editorial home-scale adaptation of field weed control. Observe later emergence, weed return and flowering after any adjustment. These checks are not a validated disease differential. The source water advice does not establish a universal volume or frequency, and regional field schedules do not transfer to pots. Obtain product- and soil-specific nutrient inputs rather than assuming oilseed crops need no feeding.

[Harvest](harvest-sesame.md) · [Crop hub](../crops/sesame.md).


[^uf-sesame]: [UF/IFAS Gardening Solutions — Sesame (revision unspecified)](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/sesame/).
[^tnau-sesame]: [Tamil Nadu Agricultural University — Gingelly / Sesame crop management (March 2014)](https://agritech.tnau.ac.in/agriculture/2/oilseeds_gingelly.html).
[^texas-sesame]: [Texas A&M AgriLife, San Angelo — Sesame Production Guide (historical guide discussing 2007 cultivars)](https://sanangelo.tamu.edu/agronomy/agronomy-publications/sesame-production-guide/).

## Western Sudan thinning and weeding

<a id="sudan-thinning"></a>
In western Sudan, weed and thin two weeks after sowing, retain two plants per station, and weed again two weeks later.[^sudan-sesame-extension]

Pair this with the [western Sudan layout](../guides/sesame-sudan.md#western-layout). The stage-specific schedule is source guidance, not a guarantee of sufficient weed control. Record actual weed pressure and crop injury before further intervention; chemical products from the source are not adopted here.

[^sudan-sesame-extension]: [Sudan Ministry of Agriculture and Forests, Agricultural Extension and Technology Transfer — الحزم التقنيه لمحصول السمسم (مروي - مطري), revision unspecified](https://ttea.gov.sd/sesame.html).

## Distinguish flower turnover from capsule damage

<a id="normal-flower-fall"></a>
Sesame flowers last one day and then fall; fallen blooms alone do not show failed production.[^nc-sesame-2026]

<a id="capsule-feeding"></a>
Corn earworms can bore into developing sesame capsules and damage seed.[^nc-sesame-2026]

Editorial check: compare spent flowers with developing capsules, then inspect damaged capsules for feeding signs or an identifiable insect. Do not diagnose a pest from empty ground beneath flowering plants. Obtain local identification before choosing a response; no pesticide threshold or treatment is inferred here. Follow later capsule development to distinguish ongoing loss from normal flower turnover.

[^nc-sesame-2026]: [David Suchoff, Shannon Henriquez Inoa, Brad Thompson and Willie Howell — Sesame Production Fact Sheet, NC State Extension (23 March 2026)](https://content.ces.ncsu.edu/sesame-production-fact-sheet).

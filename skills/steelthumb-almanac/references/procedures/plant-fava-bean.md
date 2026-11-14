---
type: Procedure
title: Plant fava beans for food
description: Direct sow a selected regional soil route; retain partial dwarf-container coverage.
status: draft
sources:
- id: rhs-grow
  title: RHS Advice Team — How to grow broad beans
  resource: https://www.rhs.org.uk/vegetables/broad-beans/grow-your-own
- id: wcs-windsor
  title: West Coast Seeds — Windsor, BN150
  resource: https://www.westcoastseeds.com/products/windsor
- id: uc-fava
  title: UC Master Gardeners of Santa Clara County — Fava Beans
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/fava-beans
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose sunny, sheltered, well-drained ground.
    applicability:
      conditions: RHS UK home-garden broad beans; soil or specifically identified container branch.
    evidence:
    - source_id: rhs-grow
      relation: supports
      locator: Getting Started; Preparing The Ground
  - id: season
    kind: recommendation
    statement: Windsor instructions distinguish October–November sowing in mild-winter areas from February–May
      sowing elsewhere.
    applicability:
      conditions: West Coast Seeds Windsor BN150 instructions; regional adaptation requires local season
        and packet checks.
    evidence:
    - source_id: wcs-windsor
      relation: supports
      locator: All About Windsor — Timing
  - id: santa-clara
    kind: recommendation
    statement: For food pods in Santa Clara County, UC recommends February or August–September direct
      sowing, sometimes October depending on microclimate; sow 3–5 inches apart and thin to 8–10 inches.
    applicability:
      conditions: Santa Clara County food-pod production; not a universal Bay Area calendar.
    evidence:
    - source_id: uc-fava
      relation: supports
      locator: Planting
    quantity:
      property: final_plant_spacing
      unit: in
      min: 8
      max: 10
      basis: UC food-pod route; initial seed spacing 3–5 inches.
  - id: layout
    kind: recommendation
    statement: Windsor instructions place seed 5 cm deep and 15 cm apart, with 23 cm between paired rows
      and 1 m between sets of double rows.
    applicability:
      conditions: West Coast Seeds Windsor BN150 instructions; regional adaptation requires local season
        and packet checks.
    evidence:
    - source_id: wcs-windsor
      relation: supports
      locator: All About Windsor — Starting; How to Grow Beans — Step 2
    quantity:
      property: sowing_depth
      unit: cm
      value: 5
      basis: Supplier ground route; other layout dimensions retained in statement.
  - id: emergence
    kind: recommendation
    statement: The supplier gives 10–21 °C as optimal germination soil temperature and 10–14 days to emergence
      depending on conditions.
    applicability:
      conditions: West Coast Seeds Windsor BN150 instructions; regional adaptation requires local season
        and packet checks.
    evidence:
    - source_id: wcs-windsor
      relation: supports
      locator: All About Windsor — Timing and Starting
    quantity:
      property: germination_soil_temperature
      unit: degC
      min: 10
      max: 21
      basis: Supplier optimum, not minimum survival temperature; conditional emergence interval.
  - id: container
    kind: recommendation
    statement: For dwarf beans, RHS specifies a pot at least 40 cm wide, peat-free multipurpose or loam-based
      compost, seed 5 cm deep and 15 cm apart.
    applicability:
      conditions: RHS UK home-garden broad beans; soil or specifically identified container branch.
    evidence:
    - source_id: rhs-grow
      relation: supports
      locator: Sowing in containers; Planting in containers
    quantity:
      property: minimum_container_width
      unit: cm
      value: 40
      basis: Dwarf route; numeric pot depth unspecified.
  relations:
  - predicate: applies_to
    target: /crops/fava-bean.md
---

# Plant fava beans for food

Start with labeled food-purpose seed, a selected local sowing window, prepared soil, water and a way to mark plant/row spacing. Record cultivar, lot, sowing date and system. [Windsor](../cultivars/fava-windsor.md) supplies a named material route.

<a id="site"></a>
Choose sunny, sheltered, well-drained ground.[^rhs-grow]

<a id="season"></a>
Windsor instructions distinguish October–November sowing in mild-winter areas from February–May sowing elsewhere.[^wcs-windsor]

<a id="santa-clara"></a>
For food pods in Santa Clara County, UC recommends February or August–September direct sowing, sometimes October depending on microclimate; sow 3–5 inches apart and thin to 8–10 inches.[^uc-fava]

<a id="layout"></a>
Windsor instructions place seed 5 cm deep and 15 cm apart, with 23 cm between paired rows and 1 m between sets of double rows.[^wcs-windsor]

<a id="emergence"></a>
The supplier gives 10–21 °C as optimal germination soil temperature and 10–14 days to emergence depending on conditions.[^wcs-windsor]

<a id="container"></a>
For dwarf beans, RHS specifies a pot at least 40 cm wide, peat-free multipurpose or loam-based compost, seed 5 cm deep and 15 cm apart.[^rhs-grow]

## Choose and follow one route

For Windsor, use the supplier seasonal branch only after checking local frost and season suitability. Its instructions also call for compost-enriched ground and a broad-bean-compatible inoculant; follow the actual inoculant label.[^wcs-windsor] Retain the supplier row layout as a whole. The UC branch owns its different plant spacing; combining UC timing with supplier depth or care is an editorial adaptation, not a tested Santa Clara Windsor protocol. Santa Clara guidance does not establish Oakland dates.

After sowing, record emergence and soil moisture; if emergence is poor, inspect a few failed positions for absent versus rotted seed before resowing. This is a proposed observation step, not a pathogen diagnosis. Refer unexplained repeated loss to local plant-health advice. Continue with [care](care-for-fava-bean.md).

## Container boundary

The dwarf-pot inputs above do not specify depth or a complete cultivar-specific layout. Obtain numeric depth and a named dwarf packet before selecting a fabric bag. Width is not depth; Windsor is not assigned this branch. Pot care is linked in the care procedure, but this remains a partial setup route. Ground sowing, transplant production and recirculating systems are separate tasks; only direct sowing is completed here.

[Crop](../crops/fava-bean.md) · [Regional interpretation](../guides/fava-regional-evidence.md).


[^rhs-grow]: [RHS Advice Team — How to grow broad beans](https://www.rhs.org.uk/vegetables/broad-beans/grow-your-own).
[^wcs-windsor]: [West Coast Seeds — Windsor, BN150](https://www.westcoastseeds.com/products/windsor).
[^uc-fava]: [UC Master Gardeners of Santa Clara County — Fava Beans](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/fava-beans).

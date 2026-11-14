---
type: Procedure
title: Direct-sow head lettuce in Minnesota beds
description: Regional soil-bed establishment and care; exact cultivar and local nutrient plan remain required
  inputs.
status: draft
sources:
- id: umn-head2024
  title: Marissa Schuh and Jill MacKenzie — Growing lettuce, endive and radicchio in home gardens; University
    of Minnesota Extension, reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-lettuce-endive-and-radicchio
- id: umd-head2026
  title: University of Maryland Extension — Growing Lettuce in a Home Garden; updated 25 March 2026
  resource: https://extension.umd.edu/resource/growing-lettuce-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: For Minnesota beds, sow in workable spring soil or about three months before the first
      average fall frost.
    applicability:
      conditions: Head-harvest Lactuca sativa in Minnesota soil beds; regional extension guidance, cultivar
        and harvest size must be selected. Not a hydroponic or global calendar prescription.
    evidence:
    - source_id: umn-head2024
      relation: supports
      locator: Planting, Direct seeding
  - id: soil
    kind: recommendation
    statement: Use well-drained, moisture-retentive soil; base phosphorus and potassium additions on a
      soil test.
    applicability:
      conditions: Head-harvest Lactuca sativa in Minnesota soil beds; regional extension guidance, cultivar
        and harvest size must be selected. Not a hydroponic or global calendar prescription.
    evidence:
    - source_id: umn-head2024
      relation: supports
      locator: Soil testing and fertilizer
  - id: sow
    kind: recommendation
    statement: Sow ¼–½ inch deep with rows 18–30 inches apart.
    applicability:
      conditions: Head-harvest Lactuca sativa in Minnesota soil beds; regional extension guidance, cultivar
        and harvest size must be selected. Not a hydroponic or global calendar prescription.
    evidence:
    - source_id: umn-head2024
      relation: supports
      locator: Direct seeding
    quantity:
      property: sowing_depth
      unit: in
      min: 0.25
      max: 0.5
      basis: Seed depth; row distance is separately stated.
  - id: spacing
    kind: recommendation
    statement: Thin to 10–12 inches for full heads, or 6–8 inches for mini heads.
    applicability:
      conditions: Head-harvest Lactuca sativa in Minnesota soil beds; regional extension guidance, cultivar
        and harvest size must be selected. Not a hydroponic or global calendar prescription.
    evidence:
    - source_id: umn-head2024
      relation: supports
      locator: Plant spacing table, Radicchio/head lettuce rows
    quantity:
      property: full_head_plant_spacing
      unit: in
      min: 10
      max: 12
      basis: Full-size head plants; mini harvest is a separate choice.
  - id: water
    kind: recommendation
    statement: Check wetting depth with a trowel; shallow cultivation controls weeds without damaging
      plants.
    applicability:
      conditions: Head-harvest Lactuca sativa in Minnesota soil beds; regional extension guidance, cultivar
        and harvest size must be selected. Not a hydroponic or global calendar prescription.
    evidence:
    - source_id: umn-head2024
      relation: supports
      locator: Watering; Controlling weeds
  - id: bolt
    kind: descriptive
    statement: Long days and heat can trigger flowering stalks and bitter leaves.
    applicability:
      conditions: Head-harvest Lactuca sativa in Minnesota soil beds; regional extension guidance, cultivar
        and harvest size must be selected. Not a hydroponic or global calendar prescription.
    evidence:
    - source_id: umn-head2024
      relation: supports
      locator: Bolting
  - id: moisture
    kind: recommendation
    statement: Maryland advises frequent light watering, avoiding overwatering; overhead irrigation belongs
      in the morning.
    applicability:
      conditions: Maryland soil-grown lettuce advice, editorial care addition to the Minnesota bed route.
    evidence:
    - source_id: umd-head2026
      relation: supports
      locator: Growing and care of lettuce, Watering
  - id: light
    kind: recommendation
    statement: Maryland recommends full sun for early spring lettuce and afternoon shade for long-season
      crops.
    applicability:
      conditions: Maryland seasonal light guidance; not a measured greenhouse lighting target.
    evidence:
    - source_id: umd-head2026
      relation: supports
      locator: Growing and care of lettuce, siting paragraph
  relations:
  - predicate: applies_to
    target: /crops/head-lettuce.md
---

# Direct-sow head lettuce in Minnesota beds

Use labeled head-lettuce seed, a prepared bed, water, a trowel and thinning shears. Select the harvest size before sowing. Obtain a soil-test-based nutrient plan with an applicable product label; this procedure does not choose a fertilizer formulation or dose for an unknown soil. Calendar transfer outside Minnesota needs local evidence.

<a id="season"></a>
For Minnesota beds, sow in workable spring soil or about three months before the first average fall frost.[^umn-head2024]

<a id="soil"></a>
Use well-drained, moisture-retentive soil; base phosphorus and potassium additions on a soil test.[^umn-head2024]

<a id="sow"></a>
Sow ¼–½ inch deep with rows 18–30 inches apart.[^umn-head2024]

<a id="spacing"></a>
Thin to 10–12 inches for full heads, or 6–8 inches for mini heads.[^umn-head2024]

<a id="water"></a>
Check wetting depth with a trowel; shallow cultivation controls weeds without damaging plants.[^umn-head2024]

<a id="bolt"></a>
Long days and heat can trigger flowering stalks and bitter leaves.[^umn-head2024]

Use the seed packet to resolve cultivar-specific departures from the regional layout. Check emergence and remove surplus seedlings while small; do not regard dense baby-leaf planting as a full-head layout. The [harvest procedure](harvest-head-lettuce.md) owns readiness and cutting.

<a id="investigate"></a>
## Investigate and follow up

Editorial check: distinguish an elongating flowering stalk from a plant still making a compact leaf rosette. Record cultivar, sowing date, weather, moisture history and actual spacing. For delayed heading without a stalk, compare these with the selected type's instructions and maturity stage before diagnosing disease. For unexpected collapse or lesions, seek local plant-health diagnosis rather than assuming bolting. Record head formation or stalk development in subsequent observations and revise the next sowing's cultivar/season where local guidance supports it. No recovery of an already bolting head is promised.

The source's generic complete-fertilizer example does not override its soil-test advice. A soil/product plan is required; no dose is silently transferred to pots or soilless nutrient solution. [Source boundaries](../sources/head-lettuce-research.md).


[^umn-head2024]: [Marissa Schuh and Jill MacKenzie — Growing lettuce, endive and radicchio in home gardens; University of Minnesota Extension, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-lettuce-endive-and-radicchio).


[Head lettuce crop](../crops/head-lettuce.md).


## Supplemental care guidance

<a id="moisture"></a>
Maryland advises frequent light watering, avoiding overwatering; overhead irrigation belongs in the morning.[^umd-head2026]

<a id="light"></a>
Maryland recommends full sun for early spring lettuce and afternoon shade for long-season crops.[^umd-head2026]

These are explicitly Maryland care additions to the Minnesota establishment route. Adjust to observed soil moisture and local weather; no fixed irrigation volume is implied.

[^umd-head2026]: [University of Maryland Extension — Growing Lettuce in a Home Garden; updated 25 March 2026](https://extension.umd.edu/resource/growing-lettuce-home-garden).

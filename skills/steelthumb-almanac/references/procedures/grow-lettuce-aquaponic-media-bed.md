---
type: Procedure
title: Grow leaf lettuce in an established aquaponic media bed
description: Crop establishment and harvest after documented fish–plant system readiness.
status: draft
sources:
- id: fao-aquaponics-2014
  title: 'Small-scale aquaponic food production: Integrated fish and plant farming — Somerville, Cohen,
    Pantanella, Stankus and Lovatelli, FAO Technical Paper 589 (2014)'
  resource: https://gofarmhawaii.org/wp-content/uploads/2020/11/FAO-Small-Scale-Aquaponics.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seedling
    kind: recommendation
    statement: FAO’s lettuce example transplants seedlings around three weeks old when they have at least
      two to three true leaves.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: Appendix 1, Lettuce, p. 172
    quantity:
      property: example_transplant_age
      unit: week
      value: 3
      basis: Approximate seedling age accompanied by true-leaf readiness; not a fixed deadline under all
        conditions.
  - id: spacing
    kind: recommendation
    statement: FAO lists lettuce plant spacing of 18–30 cm, with cultivar and intended harvest type affecting
      the choice.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: Appendix 1, Lettuce, pp. 171–172; §8.3.6, p. 133
    quantity:
      property: plant_spacing
      unit: cm
      min: 18
      max: 30
      basis: Distance between plants; the source’s separate heads-per-area figure is not derived from
        every spacing in this range.
  - id: hardening
    kind: recommendation
    statement: Before transplanting, FAO describes hardening lettuce seedlings for 3–5 days by exposure
      to cooler conditions and direct sunlight.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: Appendix 1, Lettuce, p. 172
    quantity:
      property: hardening_duration
      unit: day
      min: 3
      max: 5
      basis: Source lettuce acclimation example; match exposure to the actual nursery and destination.
  - id: transplant
    kind: recommendation
    statement: Transplant at dusk; move the medium aside, position roots in contact with the wetted zone
      and backfill, keeping stems and leaves out of the water.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §8.3.3, pp. 129–130
  - id: warm-transplant
    kind: recommendation
    statement: For warm-weather lettuce transplanting, FAO uses light shade for 2–3 days to reduce transplant
      water stress.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: Appendix 1, Lettuce, p. 172
    quantity:
      property: post_transplant_shade_duration
      unit: day
      min: 2
      max: 3
      basis: Warm-weather establishment, not permanent shade or a fish-water temperature rule.
  - id: summer-choice
    kind: recommendation
    statement: As seasonal air and water temperatures rise, choose bolt-resistant summer lettuce cultivars;
      local planting seasons still matter in aquaponics.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: Appendix 1, Lettuce, p. 172; §8.3.5, p. 132
  - id: deficiency-check
    kind: recommendation
    statement: Before adding nutrients for an apparent deficiency, check pH for nutrient unavailability
      and review the balance between plant demand and fish feeding.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §8.3.5, p. 132
  - id: pest-removal
    kind: recommendation
    statement: Begin with mechanical pest removal before considering sprays, and keep any pest-treatment
      spray out of the aquaponic water.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §8.3.5, p. 132
  - id: pick
    kind: recommendation
    statement: Loose-leaf lettuce can be harvested by picking individual leaves while leaving the plant;
      begin when leaves are large enough to eat.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: Appendix 1, Lettuce, p. 172
  - id: whole-harvest
    kind: recommendation
    statement: When ending a lettuce planting in a media bed, remove the whole root system and return
      trapped growing medium to the bed.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §8.3.4, pp. 131–132
  - id: harvest-hygiene
    kind: recommendation
    statement: Use clean harvesting tools and containers, prevent aquaponic water from wetting edible
      leaves, then wash and chill the harvested crop promptly.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §8.3.4, p. 132
  - id: stagger
    kind: recommendation
    statement: Stagger planting and harvest rather than abruptly removing the entire plant crop, so nutrient
      uptake remains more consistent.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §8.3.4, p. 131
  relations:
  - predicate: applies_to
    target: /crops/leaf-lettuce.md
  - predicate: applies_to
    target: /systems/aquaponic-media-beds.md
---

# Grow leaf lettuce in an established aquaponic media bed

Use a labeled loose-leaf lettuce selection and an operating [aquaponic media bed](../systems/aquaponic-media-beds.md) that has passed the [readiness assessment](assess-aquaponic-media-bed-readiness.md). This crop procedure does not construct, cycle or stock the fish system. The [crop hub](../crops/leaf-lettuce.md) has separate soil and fertilizer-fed hydroponic routes; do not transfer their feed recipes into fish water.

## Plant into the established system

Start with healthy seedlings raised in a suitable soilless nursery medium and a record of their treatments. FAO prefers inert-media nursery starts over transplanting field-soil seedlings, because cleaning soil from roots can stress the plants and carry pathogens. Confirm nursery inputs are compatible with the fish system before transfer.[^fao-aquaponics-2014]

<a id="seedling"></a>
FAO’s lettuce example transplants seedlings around three weeks old when they have at least two to three true leaves.[^fao-aquaponics-2014]

<a id="spacing"></a>
FAO lists lettuce plant spacing of 18–30 cm, with cultivar and intended harvest type affecting the choice.[^fao-aquaponics-2014]

<a id="hardening"></a>
Before transplanting, FAO describes hardening lettuce seedlings for 3–5 days by exposure to cooler conditions and direct sunlight.[^fao-aquaponics-2014]

<a id="transplant"></a>
Transplant at dusk; move the medium aside, position roots in contact with the wetted zone and backfill, keeping stems and leaves out of the water.[^fao-aquaponics-2014]

<a id="warm-transplant"></a>
For warm-weather lettuce transplanting, FAO uses light shade for 2–3 days to reduce transplant water stress.[^fao-aquaponics-2014]

<a id="summer-choice"></a>
As seasonal air and water temperatures rise, choose bolt-resistant summer lettuce cultivars; local planting seasons still matter in aquaponics.[^fao-aquaponics-2014]

Use actual mature cultivar size to select spacing within the source range. The source’s 20–25 heads/m² figure is not a plant-count guarantee for every layout; no optimum density is inferred. Check moisture access after transplanting without burying the stem below the flood line. Observe establishment and inspect system readings after the new planting.

The FAO lettuce card and explanatory text give different temperature descriptions, including unqualified summary temperatures versus specific air and water observations. This route uses local season/cultivar selection and the fish–plant compatibility gate rather than collapsing those into one thermostat setting. A compatible measured operating range is a prerequisite; an uncontrolled hot or cold site has not passed this gate.

## Maintain plants without disrupting fish care

<a id="deficiency-check"></a>
Before adding nutrients for an apparent deficiency, check pH for nutrient unavailability and review the balance between plant demand and fish feeding.[^fao-aquaponics-2014]

<a id="pest-removal"></a>
Begin with mechanical pest removal before considering sprays, and keep any pest-treatment spray out of the aquaponic water.[^fao-aquaponics-2014]

Do not add a hydroponic fertilizer or foliar spray just because it is suitable for lettuce grown without fish. Have any supplement and its dose assessed for the actual fish, biofilter and water. A pale leaf alone does not identify a missing element. Compare new/old leaf symptoms with pH trends, recent feeding changes and crop load; confirm the cause before treatment. Unknown supplement compatibility leaves that intervention unresolved, not automatically safe.

For visible insects, inspect both leaf surfaces and remove observed pests mechanically; compare new damage at the next check. Keep fish care and crop diagnosis linked through the [monitoring procedure](assess-aquaponic-media-bed-readiness.md#monitoring). Wilt with loss of bed flow or fish distress needs a system check before assuming a leaf-only problem. Do not blindly increase fish feed to improve plant color.

## Pick and renew plantings

<a id="pick"></a>
Loose-leaf lettuce can be harvested by picking individual leaves while leaving the plant; begin when leaves are large enough to eat.[^fao-aquaponics-2014]

<a id="whole-harvest"></a>
When ending a lettuce planting in a media bed, remove the whole root system and return trapped growing medium to the bed.[^fao-aquaponics-2014]

<a id="harvest-hygiene"></a>
Use clean harvesting tools and containers, prevent aquaponic water from wetting edible leaves, then wash and chill the harvested crop promptly.[^fao-aquaponics-2014]

<a id="stagger"></a>
Stagger planting and harvest rather than abruptly removing the entire plant crop, so nutrient uptake remains more consistent.[^fao-aquaponics-2014]

Retain useful growing plants during leaf picking, then remove spent plants including roots. Plan replacements in stages and watch subsequent nitrogen trends and fish behavior. The source’s early-harvest age and commercial head weights do not establish yield or a repeat-picking count for the selected loose-leaf cultivar. The system remains biologically active during plant replacement; a hydroponic whole-container sanitize-and-refill procedure is not appropriate while fish and the functioning biofilter remain in it.

## Unfinished coverage

Seed-to-seedling nursery feeding, new aquaponic construction/cycling, chosen fish husbandry, crop-specific supplementation, pathogen treatment, edible-fish handling and regional performance need separate evidence. This is a usable crop-management branch only when its established-system inputs are available. [Source scope and conflicts](../sources/aquaponic-lettuce-research.md).


[^fao-aquaponics-2014]: [Small-scale aquaponic food production: Integrated fish and plant farming — Somerville, Cohen, Pantanella, Stankus and Lovatelli, FAO Technical Paper 589 (2014)](https://gofarmhawaii.org/wp-content/uploads/2020/11/FAO-Small-Scale-Aquaponics.pdf).

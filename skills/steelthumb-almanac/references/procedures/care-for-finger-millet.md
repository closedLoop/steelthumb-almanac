---
type: Procedure
title: Care for finger millet and investigate blast symptoms
description: Thin, weed and distinguish leaf/head symptoms with a follow-up plan.
status: draft
sources:
- id: nasarri-finger
  title: Wanyera et al. — NaSARRI Finger Millet Production Guide (Zenodo record dated 2021)
  resource: https://zenodo.org/records/13889222
- id: hope-finger
  title: Mgonja et al. 2013 — Integrated Blast and Weed Management and Microdosing in Finger Millet
  resource: https://oar.icrisat.org/7607/1/A-HOPE-Project.pdf
- id: lfsp-small-grains
  title: LFSP Zimbabwe — Production Guide for Small Grains; publication date unspecified
  resource: https://lfspzwcom.wordpress.com/wp-content/uploads/2017/05/training-manual-small-grains-with-page-numbers.pdf
- id: iimr-gap-2025
  title: Gangaiah B and C Tara Satyavathi — Good Agricultural Practices Manual for Sustainable Millets
    Production in India (December 2025), ICAR-IIMR
  resource: https://www.millets.res.in/pub/2026/GAP-English.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: weed
    kind: recommendation
    statement: Weed two weeks after emergence, then again two weeks later.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Weeding
    quantity:
      property: first_weeding_time
      unit: week
      value: 2
      basis: After emergence, not sowing; second operation two weeks after first.
  - id: thin
    kind: recommendation
    statement: At the second weeding, thin to 15 cm between plants.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Weeding
    quantity:
      property: final_in_row_spacing
      unit: cm
      value: 15
      basis: One retained plant at each position; source hand-width expression rendered numerically.
  - id: blast
    kind: descriptive
    statement: Blast leaf lesions can be spindle-shaped, with grey centers and brown margins; neck infection
      can damage grain formation.
    applicability:
      conditions: East African diagnostic orientation, not confirmation from a single symptom.
    evidence:
    - source_id: hope-finger
      relation: supports
      locator: Part 1, Blast characteristics and identification, printed pages 2–3 (PDF pages 10–11)
  - id: wet-work
    kind: recommendation
    statement: Avoid field work during rain or heavy dew; wash tools after use in blast-affected fields.
    applicability:
      conditions: East African finger millet blast hygiene.
    evidence:
    - source_id: hope-finger
      relation: supports
      locator: Part 1, Propagule dissemination control, printed page 6 (PDF page 14)
  - id: diseased-thresh
    kind: recommendation
    statement: Do not thresh or winnow diseased finger millet plants in the field.
    applicability:
      conditions: Blast-affected material; advice concerns pathogen dispersal, not food-lot clearance.
    evidence:
    - source_id: hope-finger
      relation: supports
      locator: Part 1, Field hygiene, printed page 7 (PDF page 15)
  - id: zimbabwe-thin
    kind: descriptive
    statement: LFSP thins finger millet to 10 cm at 2–3 weeks after germination or the 3–4-leaf stage.
    applicability:
      conditions: Zimbabwe finger millet grain guidance; source-specific conventional-row account, not the
        Ugandan route.
    evidence:
    - source_id: lfsp-small-grains
      relation: supports
      locator: Printed p. 13, Conventional method column
    quantity:
      property: final_in_row_spacing
      unit: cm
      value: 10
      basis: Individual retained plants; timing begins at germination, not sowing.
  - id: india-weed
    kind: recommendation
    statement: 'Hand-weed or hoe twice: start 20–25 days after sowing, then repeat 15 days later.'
    applicability:
      conditions: Indian direct-sown finger millet grain route; local cultivar and season required, not
        an African depth-conflict resolution.
    evidence:
    - source_id: iimr-gap-2025
      relation: supports
      locator: Printed p. 65, Weed management
    quantity:
      property: first_manual_weeding_time
      unit: day
      min: 20
      max: 25
      basis: After sowing; second round 15 days after first.
  - id: india-water
    kind: recommendation
    statement: During long dry spells, prioritize supplemental irrigation at tillering and flowering.
    applicability:
      conditions: Indian direct-sown finger millet grain route; local cultivar and season required, not
        an African depth-conflict resolution.
    evidence:
    - source_id: iimr-gap-2025
      relation: supports
      locator: Printed pp. 65–66, Water management and moisture conservation
  relations:
  - predicate: applies_to
    target: /crops/finger-millet.md
---

# Care for finger millet and investigate blast symptoms

Entry: a labeled stand with emergence date recorded. The [planting procedure](plant-finger-millet.md) owns the local nutrient and initial establishment decisions. Do not combine a product-rate plan with uncalibrated microdosing pinches from another source.

<a id="weed"></a>
Weed two weeks after emergence, then again two weeks later.[^nasarri-finger]

<a id="thin"></a>
At the second weeding, thin to 15 cm between plants.[^nasarri-finger]

<a id="blast"></a>
Blast leaf lesions can be spindle-shaped, with grey centers and brown margins; neck infection can damage grain formation.[^hope-finger]

<a id="wet-work"></a>
Avoid field work during rain or heavy dew; wash tools after use in blast-affected fields.[^hope-finger]

<a id="diseased-thresh"></a>
Do not thresh or winnow diseased finger millet plants in the field.[^hope-finger]

## Indian direct-sown care

Use this with the [Indian drill branch](plant-finger-millet.md#india-layout); preserve its sowing date and actual growth stage.

<a id="india-weed"></a>
Hand-weed or hoe twice: start 20–25 days after sowing, then repeat 15 days later.[^iimr-gap-2025]

<a id="india-water"></a>
During long dry spells, prioritize supplemental irrigation at tillering and flowering.[^iimr-gap-2025]

Check soil moisture and water availability before irrigation. The source's stage priorities do not supply a local application volume or frequency; resolve those from soil, weather and equipment. Record weeds and surviving crop before and after hoeing, and avoid confusing a sowing-based schedule with the Uganda emergence-based schedule. This remains regional guidance, not a tested combination with the East African blast protocol below.

## Zimbabwe thinning branch

<a id="zimbabwe-thin"></a>
LFSP thins finger millet to 10 cm at 2–3 weeks after germination or the 3–4-leaf stage.[^lfsp-small-grains]

Use this with the [Zimbabwe row-method branch](plant-finger-millet.md#zimbabwe-layout), once its depth conflict is resolved. Record emergence and leaf stage, inspect the stand before thinning, and measure the retained plants. Do not impose this spacing on the Uganda branch. If age and leaf stage diverge, obtain local crop-stage guidance; no equivalence is proven. Recheck the surviving stand and moisture afterward. These follow-up steps are editorial implementation, not measured transplant or thinning outcomes.

## Observe before assigning a cause

Editorial inspection sequence: distinguish a thin stand from a dense weedy stand, and leaf spots from a damaged neck or poorly filled head. Compare affected and nearby unaffected plants, record distribution and recent weather, and photograph lesions and whole heads. Missing grain alone is not a confirmed blast diagnosis; seek local plant-health assessment when the distinction is unclear.

Use the hygiene instructions above while arranging diagnosis. Keep suspect harvested material identifiable and separate pending advice; this is a review boundary, not a validated food-safety sorting method. Record recommended management and whether later leaves/heads show similar symptoms. No observation in this collection demonstrates a successful treatment.

Water management is still a gap: rain-onset sowing does not specify an irrigation amount during a failed rainy period. Obtain a soil- and stage-specific plan before treating the route as irrigated production. Chemical treatments, complete pest differentials and current cultivar resistance are not established by the historical blast handbook. [Harvest](harvest-finger-millet.md) · [Crop](../crops/finger-millet.md).


[^nasarri-finger]: [Wanyera et al. — NaSARRI Finger Millet Production Guide (Zenodo record dated 2021)](https://zenodo.org/records/13889222).
[^hope-finger]: [Mgonja et al. 2013 — Integrated Blast and Weed Management and Microdosing in Finger Millet](https://oar.icrisat.org/7607/1/A-HOPE-Project.pdf).

[^lfsp-small-grains]: [LFSP Zimbabwe — Production Guide for Small Grains](https://lfspzwcom.wordpress.com/wp-content/uploads/2017/05/training-manual-small-grains-with-page-numbers.pdf), printed p. 13.

[^iimr-gap-2025]: [Gangaiah B and C Tara Satyavathi (December 2025) — Good Agricultural Practices Manual for Sustainable Millets Production in India](https://www.millets.res.in/pub/2026/GAP-English.pdf), ICAR-IIMR, printed pp. 65–66.

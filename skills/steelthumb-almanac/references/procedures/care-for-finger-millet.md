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

## Observe before assigning a cause

Editorial inspection sequence: distinguish a thin stand from a dense weedy stand, and leaf spots from a damaged neck or poorly filled head. Compare affected and nearby unaffected plants, record distribution and recent weather, and photograph lesions and whole heads. Missing grain alone is not a confirmed blast diagnosis; seek local plant-health assessment when the distinction is unclear.

Use the hygiene instructions above while arranging diagnosis. Keep suspect harvested material identifiable and separate pending advice; this is a review boundary, not a validated food-safety sorting method. Record recommended management and whether later leaves/heads show similar symptoms. No observation in this collection demonstrates a successful treatment.

Water management is still a gap: rain-onset sowing does not specify an irrigation amount during a failed rainy period. Obtain a soil- and stage-specific plan before treating the route as irrigated production. Chemical treatments, complete pest differentials and current cultivar resistance are not established by the historical blast handbook. [Harvest](harvest-finger-millet.md) · [Crop](../crops/finger-millet.md).


[^nasarri-finger]: [Wanyera et al. — NaSARRI Finger Millet Production Guide (Zenodo record dated 2021)](https://zenodo.org/records/13889222).
[^hope-finger]: [Mgonja et al. 2013 — Integrated Blast and Weed Management and Microdosing in Finger Millet](https://oar.icrisat.org/7607/1/A-HOPE-Project.pdf).

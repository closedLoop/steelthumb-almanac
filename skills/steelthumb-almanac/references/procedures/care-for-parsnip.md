---
type: Procedure
title: Care for parsnip
description: Maintain the root crop and distinguish establishment or root-quality problems.
status: draft
sources:
- id: rhs-parsnip
  title: RHS Advice Team — How to grow parsnips
  resource: https://www.rhs.org.uk/vegetables/parsnips/grow-your-own
- id: isu-parsnip
  title: Aaron Steil, Iowa State University Extension — Growing Carrots and Parsnips (reviewed April 2023)
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-carrots-and-parsnips
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Water young plants in dry spells; maintain even soil moisture later to reduce splitting.
    applicability:
      conditions: Cultivated parsnip roots in UK outdoor soil; RHS route, not a global calendar.
    evidence:
    - source_id: rhs-parsnip
      relation: supports
      locator: Plant Care — Watering
  - id: weed
    kind: recommendation
    statement: Hand-weed carefully to avoid injuring root tops and increasing canker susceptibility.
    applicability:
      conditions: Cultivated parsnip roots in UK outdoor soil; RHS route, not a global calendar.
    evidence:
    - source_id: rhs-parsnip
      relation: supports
      locator: Plant Care — Weeding
  - id: handling
    kind: recommendation
    statement: Wear gloves, long sleeves and trousers while thinning, weeding or harvesting; parsnip contact
      can cause a rash, especially in bright sunlight.
    applicability:
      conditions: Handling cultivated parsnip foliage and roots; Iowa guidance.
    evidence:
    - source_id: isu-parsnip
      relation: supports
      locator: Potential Problems, contact paragraph
  - id: root-check
    kind: recommendation
    statement: For forked or twisted roots, investigate heavy or compacted soil; for cracks, investigate
      irregular moisture; for lush tops with poor roots, review crowding and nitrogen.
    applicability:
      conditions: Preliminary growing-condition checks, not a definitive diagnosis of every root defect.
    evidence:
    - source_id: isu-parsnip
      relation: supports
      locator: Potential Problems, first paragraph
  relations:
  - predicate: applies_to
    target: /crops/parsnip.md
---

# Care for parsnip

Use the [sowing route](sow-parsnip.md) and retain its bed and fertility record. Check soil moisture before watering; this procedure does not assign a universal irrigation volume or scheduled fertilizer dose.

<a id="water"></a>
Water young plants in dry spells; maintain even soil moisture later to reduce splitting.[^rhs-parsnip]

<a id="weed"></a>
Hand-weed carefully to avoid injuring root tops and increasing canker susceptibility.[^rhs-parsnip]

<a id="handling"></a>
Wear gloves, long sleeves and trousers while thinning, weeding or harvesting; parsnip contact can cause a rash, especially in bright sunlight.[^isu-parsnip]

<a id="root-check"></a>
For forked or twisted roots, investigate heavy or compacted soil; for cracks, investigate irregular moisture; for lush tops with poor roots, review crowding and nitrogen.[^isu-parsnip]

Separate a split root from a branched root and from a root with decay or tunnels. The first two trigger the condition checks above; unexplained lesions or larvae need crop-specific diagnosis before treatment. Record photographs, recent water history and affected plants. Adjust the identified growing constraint for remaining plants or the next sowing, then compare subsequent roots; existing damage is not promised repair.

The fertility decision remains with the soil-test route. Pest exclusion and a full canker/carrot-fly differential need a dedicated regional follow-up; no pesticide instruction is supplied. Proceed to [harvest](harvest-parsnip.md), using the handling protection above. [Crop card](../crops/parsnip.md).


[^rhs-parsnip]: [RHS Advice Team — How to grow parsnips](https://www.rhs.org.uk/vegetables/parsnips/grow-your-own).
[^isu-parsnip]: [Aaron Steil, Iowa State University Extension — Growing Carrots and Parsnips (reviewed April 2023)](https://yardandgarden.extension.iastate.edu/how-to/growing-carrots-and-parsnips).

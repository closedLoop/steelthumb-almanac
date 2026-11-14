---
type: Procedure
title: Propagate rosemary from stem-tip cuttings
description: An extension stem-tip method explicitly including rosemary, through individual potting.
status: draft
sources:
- id: illinois-rosemary
  title: Illinois Extension — Rosemary; publication date unspecified
  resource: https://extension.illinois.edu/herbs/rosemary
- id: isu-herbaceous-cuttings2025
  title: Aaron Steil, Iowa State — Propagating Herbaceous Plants from Stem Cuttings; reviewed October
    2025
  resource: https://yardandgarden.extension.iastate.edu/how-to/propagating-herbaceous-plants-stem-cuttings
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: route
    kind: recommendation
    statement: Illinois Extension favors stem cuttings over seed for starting rosemary.
    applicability:
      conditions: Rosemary propagation, Illinois extension guidance.
    evidence:
    - source_id: illinois-rosemary
      relation: supports
      locator: 'Growing: Tender Perennial, first paragraph'
  - id: prepare
    kind: recommendation
    statement: Cut a 2–4-inch stem tip with a clean sharp knife and strip leaves from its lower half.
    applicability:
      conditions: General Iowa State stem-tip method explicitly listing rosemary; no named cultivar or
        controlled-environment trial.
    evidence:
    - source_id: isu-herbaceous-cuttings2025
      relation: supports
      locator: How to Propagate, steps 1–2
    quantity:
      property: cutting_length
      unit: in
      min: 2
      max: 4
      basis: General stem-tip method listing rosemary.
  - id: root
    kind: recommendation
    statement: Insert the cut end into moist perlite, water lightly, cover the container with a clear
      plastic tent and keep it in indirect light.
    applicability:
      conditions: General Iowa State stem-tip method explicitly listing rosemary; no named cultivar or
        controlled-environment trial.
    evidence:
    - source_id: isu-herbaceous-cuttings2025
      relation: supports
      locator: How to Propagate, steps 4–7
  - id: inspect
    kind: recommendation
    statement: Keep the perlite moist, watering lightly as needed; remove discolored or moldy leaves and
      cuttings.
    applicability:
      conditions: General Iowa State stem-tip method explicitly listing rosemary; no named cultivar or
        controlled-environment trial.
    evidence:
    - source_id: isu-herbaceous-cuttings2025
      relation: supports
      locator: How to Propagate, step 8
  - id: pot
    kind: recommendation
    statement: Once roots reach at least one inch, transplant cuttings into individual containers and
      move them to good light.
    applicability:
      conditions: General Iowa State stem-tip method explicitly listing rosemary; no named cultivar or
        controlled-environment trial.
    evidence:
    - source_id: isu-herbaceous-cuttings2025
      relation: supports
      locator: Paragraph following step 8
    quantity:
      property: minimum_root_length_for_potting
      unit: in
      value: 1
      basis: General guidance; inspect root development, not elapsed time alone.
  relations:
  - predicate: applies_to
    target: /crops/rosemary.md
---

# Propagate rosemary from stem-tip cuttings

Use a labeled [culinary rosemary plant](../crops/rosemary.md), a clean sharp knife, moist perlite, a draining container and a clear bag. Record parent identity and cutting date. This is a young stem-tip route; mature woody branches and seed germination require separate instructions.

<a id="route"></a>
Illinois Extension favors stem cuttings over seed for starting rosemary.[^illinois-rosemary]

## Prepare and root

<a id="prepare"></a>
Cut a 2–4-inch stem tip with a clean sharp knife and strip leaves from its lower half.[^isu-herbaceous-cuttings2025]

<a id="root"></a>
Insert the cut end into moist perlite, water lightly, cover the container with a clear plastic tent and keep it in indirect light.[^isu-herbaceous-cuttings2025]

The source permits rooting hormone if available but gives no rosemary-specific formulation or dose. If using one, select a product labeled for the intended use and follow its directions; this page supplies no substitute concentration.

## Check and pot on

<a id="inspect"></a>
Keep the perlite moist, watering lightly as needed; remove discolored or moldy leaves and cuttings.[^isu-herbaceous-cuttings2025]

<a id="pot"></a>
Once roots reach at least one inch, transplant cuttings into individual containers and move them to good light.[^isu-herbaceous-cuttings2025]

Editorial follow-up: label each resulting plant and record root development, losses and subsequent growth. Distinguish dry medium from visible mold before intervening; do not interpret a cutting remaining green as proof of rooting. Avoid repeatedly disturbing developing roots. Obtain local propagation advice for persistent losses rather than adding an unsupported fungicide recipe.

Select a suitable draining potting medium for the next stage; the [established-plant route](plant-rosemary.md) describes UK outdoor/container planting, not a tested newly rooted cutting mix. Keep the new plant under observation before outdoor planting. Local weather, hardening, and the transition from a humidity tent require adjustment; a fixed acclimation schedule is not established here.

## Evidence boundaries

Iowa State explicitly includes rosemary in this general method. Its 4–6-week expectation concerns most cuttings collectively, not a rosemary deadline or success rate. Its placement of rosemary under an annuals heading does not change the crop's perennial botanical identity. Numeric rooting temperature, humidity, insertion depth, cultivar response and hydroponic/aeroponic transfer remain unresolved. [Inspected source notes](../sources/rosemary-research.md).


[^illinois-rosemary]: [Illinois Extension — Rosemary; publication date unspecified](https://extension.illinois.edu/herbs/rosemary).
[^isu-herbaceous-cuttings2025]: [Aaron Steil, Iowa State — Propagating Herbaceous Plants from Stem Cuttings; reviewed October 2025](https://yardandgarden.extension.iastate.edu/how-to/propagating-herbaceous-plants-stem-cuttings).

---
type: Procedure
title: Harvest stevia leaves
description: Selective leaf collection with a distinct pre-flowering supplier route.
status: draft
sources:
- id: jss-stevia
  title: Johnny’s Selected Seeds — Stevia, product 2305
  resource: https://www.johnnyseeds.com/herbs/stevia/stevia-herb-seed-2305.html
- id: uky-stevia
  title: Cheryl Kaiser and Matt Ernst — Stevia, CCD-CP-55, August 2017, University of Kentucky
  resource: https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-055_stevia.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: Pick leaves from established plants in the morning before flowering.
    applicability:
      conditions: Johnny’s product 2305, unnamed open-pollinated Stevia rebaudiana; annual growing route.
    evidence:
    - source_id: jss-stevia
      relation: supports
      locator: Harvest
  - id: continued
    kind: recommendation
    statement: Leaves may be collected during the season once the plant is established.
    applicability:
      conditions: Johnny’s product 2305, unnamed open-pollinated Stevia rebaudiana; annual growing route.
    evidence:
    - source_id: jss-stevia
      relation: supports
      locator: Harvest
  relations:
  - predicate: applies_to
    target: /crops/stevia.md
---

# Harvest stevia leaves

Use identified established stevia, clean collection vessels and a selected leaf-use or processing plan. This task does not supply a medicinal dose, commercial formulation or validated shelf life.

<a id="stage"></a>
Pick leaves from established plants in the morning before flowering.[^jss-stevia]

<a id="continued"></a>
Leaves may be collected during the season once the plant is established.[^jss-stevia]

Editorial physical action: support a stem and gently detach selected sound leaves, or use clean snips for a small leafy tip. Keep enough foliage for continued growth; no exact repeat-picking fraction or interval is established by the inspected instructions. Record the amount removed and observe subsequent growth before repeating a substantial harvest.

Kentucky's 2017 commercial profile instead describes mature plants at the onset of bloom and includes whole-crop harvest.[^uky-stevia] That is a different harvest route from this supplier's selective pre-flowering collection. Neither route establishes identical flavor or compound content for all seed-grown plants. Do not combine ground-level cutting with an assumed repeat-picking schedule.

If growth slows after picking, review harvest intensity, moisture and weather before increasing frequency. Follow the [transplant care checks](grow-stevia-transplants.md) and observe recovery. Damaged or discolored leaves need assessment; their appearance alone cannot identify a disease or establish suitability for use.

The sources describe drying and extraction in outline, but measured drying endpoints and storage conditions have not been established here. Fresh leaves, dried leaf powder and purified commercial ingredients remain distinct products. [Stevia](../crops/stevia.md) · [Source differences](../sources/stevia-research.md).


[^jss-stevia]: [Johnny’s Selected Seeds — Stevia, product 2305](https://www.johnnyseeds.com/herbs/stevia/stevia-herb-seed-2305.html).

[^uky-stevia]: [Kaiser and Ernst, Stevia, 2017](https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-055_stevia.pdf).

---
type: Procedure
title: Pick culinary sage leaves
description: Physical fresh picking with recovery monitoring.
status: draft
sources:
- id: rhs-sage
  title: RHS Advice Team — How to Grow Sage; date unspecified
  resource: https://www.rhs.org.uk/herbs/sage/grow-your-own
- id: johnnys-common-sage
  title: 'Johnny''s Selected Seeds — Common Sage (Salvia officinalis) from Seed: Key Growing Information;
    date unspecified'
  resource: https://www.johnnyseeds.com/growers-library/herbs/sage/sage-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pick
    kind: recommendation
    statement: Pick individual sage leaves or whole young shoots as needed.
    applicability:
      conditions: RHS UK culinary sage guidance, Salvia officinalis; outdoor-ready young plants, not other
        species called sage.
    evidence:
    - source_id: rhs-sage
      relation: supports
      locator: Harvesting
  - id: first-year
    kind: recommendation
    statement: Johnny’s allows individual leaves to be picked in the first year once sage plants are established.
    applicability:
      conditions: Supplier common sage route; establishment is required, no fixed maturity date.
    evidence:
    - source_id: johnnys-common-sage
      relation: supports
      locator: Harvest, first sentence
  - id: later-cut
    kind: recommendation
    statement: In the second and later years, Johnny’s advises cutting stems to within six inches of the
      plant base as flowers begin opening.
    applicability:
      conditions: Supplier common sage larger-harvest branch; not a removed-stem length.
    evidence:
    - source_id: johnnys-common-sage
      relation: supports
      locator: Harvest, second sentence
    quantity:
      property: retained_stem_height
      unit: in
      value: 6
      basis: Height above plant base after cutting, second and later years.
  relations:
  - predicate: applies_to
    target: /crops/sage.md
---

# Pick culinary sage leaves

Use labeled [culinary sage](../crops/sage.md) with usable leafy growth. Have a clean cutting tool available for shoots.

<a id="pick"></a>
Pick individual sage leaves or whole young shoots as needed.[^rhs-sage]

Editorial implementation: remove the selected leaf or snip the chosen shoot without pulling the plant from its medium. Record the amount harvested and observe recovery before another substantial picking. No numerical maximum fraction or commercial yield is established here; the supplier branch below distinguishes first-year picking from later stem cutting. A nursery seedling is not automatically ready for repeated harvest.

If recovery is poor, use [care and decline checks](tend-culinary-sage.md) before cutting more. Drying, freezing, shelf life and preservation require their own evidence; a fresh-picking procedure does not establish those controls. No year-round production guarantee is made. [Sources](../sources/sage-research.md).


[^rhs-sage]: [RHS Advice Team — How to Grow Sage; date unspecified](https://www.rhs.org.uk/herbs/sage/grow-your-own).

## Supplier age and cutting branch

<a id="first-year"></a>
Johnny’s allows individual leaves to be picked in the first year once sage plants are established.[^johnnys-common-sage]

<a id="later-cut"></a>
In the second and later years, Johnny’s advises cutting stems to within six inches of the plant base as flowers begin opening.[^johnnys-common-sage]

Retained height is not the length to remove. Check where the cut would fall on the actual plant; do not turn it into a command to cut indiscriminately into bare wood against the [pruning caution](tend-culinary-sage.md#prune). If these constraints cannot both be met, use individual-leaf picking and seek crop-specific advice before a severe cut.

RHS describes seed-grown sage needing at least a year to reach harvest size, whereas this supplier permits established first-year leaf picking. Stock, growing conditions and intended harvest scale are not matched between sources, so the difference remains unresolved. Do not turn either statement into a universal calendar deadline. Record the actual plant stage and recovery. The supplier's drying instructions do not establish a preservation protocol here.

[^johnnys-common-sage]: [Johnny's Selected Seeds — Common Sage (Salvia officinalis) from Seed: Key Growing Information; date unspecified](https://www.johnnyseeds.com/growers-library/herbs/sage/sage-key-growing-information.html).

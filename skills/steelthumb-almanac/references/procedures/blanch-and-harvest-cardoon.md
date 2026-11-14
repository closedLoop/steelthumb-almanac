---
type: Procedure
title: Blanch and harvest cardoon stalks
description: Light exclusion followed by basal cutting, with readiness and postharvest limits retained.
status: draft
sources:
- id: johnnys-porto-cardoon
  title: Johnny’s Selected Seeds — Porto Spineless cardoon, product 1749.11
  resource: https://www.johnnyseeds.com/vegetables/cardoon/porto-spineless-cardoon-seed-1749.11.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wrap
    kind: recommendation
    statement: Tie stalks upright with twine and wrap with black plastic or newspaper to exclude light;
      blanch for 3–4 weeks in cool weather.
    applicability:
      conditions: Johnny’s Porto Spineless cardoon growing instructions; seed nursery and field transplant
        branch.
    evidence:
    - source_id: johnnys-porto-cardoon
      relation: supports
      locator: Blanching
    quantity:
      property: light_exclusion_duration
      unit: week
      min: 3
      max: 4
      basis: During cool weather; horticultural blanching of growing stalks.
  - id: cut
    kind: recommendation
    statement: After blanching, cut at the stalk bases so the stalks remain together.
    applicability:
      conditions: Johnny’s Porto Spineless cardoon growing instructions; seed nursery and field transplant
        branch.
    evidence:
    - source_id: johnnys-porto-cardoon
      relation: supports
      locator: Harvest
  relations:
  - predicate: applies_to
    target: /crops/cardoon.md
---

# Blanch and harvest cardoon stalks

## Purpose and prerequisites

Harvest [cardoon](../crops/cardoon.md) stalks using the [Porto Spineless](../cultivars/cardoon-porto-spineless.md) supplier branch. Have twine, opaque wrapping and a sharp cutting tool. Here, blanching means excluding light while the crop grows. It does not replace cooking or establish that harvested stalks are ready to eat raw.

The supplier starts this task after three months of growing but does not clearly state whether that interval begins at sowing or transplanting. Confirm readiness with current stock-specific instructions rather than assigning that ambiguous interval to a calendar. The inspected source does not specify a minimum stalk size.

## Exclude light and cut

<a id="wrap"></a>
Tie stalks upright with twine and wrap with black plastic or newspaper to exclude light; blanch for 3–4 weeks in cool weather.[^johnnys-porto-cardoon]

<a id="cut"></a>
After blanching, cut at the stalk bases so the stalks remain together.[^johnnys-porto-cardoon]

## Observe and follow up

Editorial observation plan: record wrapping date, weather, condition before wrapping and condition at harvest. Distinguish incomplete light exclusion from physical deterioration; if wrapping fails or stalks deteriorate, record the failure rather than counting elapsed weeks as proof of success. Ventilation, moisture monitoring under wraps and a response to decay require further guidance before a fully reproducible blanching protocol is claimed.

This is a single cutting task; repeat harvest and crown recovery are not guaranteed. Cooking, peeling, storage and preservation need separate instructions. Do not transfer the [globe-artichoke bud-cutting task](harvest-globe-artichoke.md) to these leaf stalks. [Inspection notes](../sources/cardoon-research.md).


[^johnnys-porto-cardoon]: [Johnny’s Selected Seeds — Porto Spineless cardoon, product 1749.11](https://www.johnnyseeds.com/vegetables/cardoon/porto-spineless-cardoon-seed-1749.11.html).

---
type: Procedure
title: Harvest fenugreek leaves or thinning greens
description: Young leafy harvest with explicit limits on repeated cutting.
status: draft
sources:
- id: uc-fenugreek
  title: UC Master Gardeners of Santa Clara County — Fenugreek
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/fenugreek
- id: tnau-fenugreek
  title: TNAU Agritech — Fenugreek production guidance
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_fenugreek.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: young
    kind: recommendation
    statement: Harvest young fenugreek shoots and leaves for vegetable use.
    applicability:
      conditions: Santa Clara County home-garden leaf purpose.
    evidence:
    - source_id: uc-fenugreek
      relation: supports
      locator: Harvesting
  - id: thinnings
    kind: recommendation
    statement: TNAU uses seedlings removed during thinning at 20–25 days after sowing as greens.
    applicability:
      conditions: TNAU Tamil Nadu fenugreek soil-crop guidance; no container or worldwide calendar inferred.
    evidence:
    - source_id: tnau-fenugreek
      relation: supports
      locator: Aftercultivation; Crop duration and harvest
    quantity:
      property: thinning_age
      unit: day
      min: 20
      max: 25
      basis: Days after sowing; young thinnings, not mature seed or guaranteed repeat-cut maturity.
  - id: regrow
    kind: recommendation
    statement: For a later seed harvest, allow the remaining plants to regrow and flower.
    applicability:
      conditions: Dual-purpose intent; no quantified cutting penalty or guaranteed seed yield.
    evidence:
    - source_id: uc-fenugreek
      relation: supports
      locator: Harvesting
  relations:
  - predicate: applies_to
    target: /crops/fenugreek.md
---

# Harvest fenugreek leaves or thinning greens


## Purpose and prerequisites

Use identified [fenugreek](../crops/fenugreek.md) grown for edible leaves. Have clean collecting equipment, and identify whether these are surplus seedlings or plants intended to remain. This is not a raw-sprout or tray-microgreen procedure.

## Harvest decisions

<a id="young"></a>
Harvest young fenugreek shoots and leaves for vegetable use.[^uc-fenugreek]

<a id="thinnings"></a>
TNAU uses seedlings removed during thinning at 20–25 days after sowing as greens.[^tnau-fenugreek]

<a id="regrow"></a>
For a later seed harvest, allow the remaining plants to regrow and flower.[^uc-fenugreek]

For the thinning branch, gently remove surplus seedlings to achieve the chosen source spacing and keep the remaining plants undisturbed. For shoots/leaves, use a clean cutting tool to detach the desired young growth. These physical implementations are editorial; the inspected sources do not establish a universal residual height, number of leaves to retain or repeated-cut interval. Leave enough growing tissue for the intended continuation and obtain cultivar-specific cutting guidance before planning repeated market harvests.

## Follow-up

Record the kind of harvest and inspect retained plants for new growth; do not interpret a removed seedling as a repeat-cut plant. If leaf production slows as flowers appear, decide whether to finish the leaf crop or retain plants for [seed](harvest-fenugreek-seed.md). A quantified combined leaf/seed production plan remains unresearched. Food preparation, leaf dehydration and refrigerated shelf life require separate guidance.


[^uc-fenugreek]: [UC Master Gardeners of Santa Clara County — Fenugreek](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/fenugreek).
[^tnau-fenugreek]: [TNAU Agritech — Fenugreek production guidance](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_fenugreek.html).

## UK first-cut alternative

The [UK leaf-cut task](harvest-fenugreek-leaves-uk.md) adds source-specific readiness and qualitative residual-stem guidance. It does not establish universal repeat-cut settings; [methi identity and regrowth wording](../sources/fenugreek-uk-leaf-research.md#regrowth) remain important.

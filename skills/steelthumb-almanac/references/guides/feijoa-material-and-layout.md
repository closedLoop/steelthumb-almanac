---
type: Guide
title: Choose feijoa material and layout
description: Separate pollination, maturity and planting geometry when planning a fruiting planting.
status: draft
sources:
- id: waimea-brochure
  title: Waimea Nurseries — Feijoa Varieties for Fruit Growers
  resource: https://commercial.waimeanurseries.co.nz/assets/Uploads/Comm-Feijoas/WAIMEA-Feijoa-Brochure.pdf
- id: waimea-apollo
  title: Waimea Nurseries — FEIJOA Apollo
  resource: https://www.waimeanurseries.co.nz/home-gardeners/products/fruit-trees/feijoas/apollo-/
- id: ifas-feijoa
  title: Folta, Huff and Sarkhosh — Growing Feijoa Fruit in Florida, HS1424
  resource: https://ask.ifas.ufl.edu/publication/HS1424
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: local-flowering
    kind: recommendation
    statement: Waimea’s commercial brochure advises checking local flowering times when choosing cross-pollinating
      varieties.
    applicability:
      conditions: New Zealand commercial nursery guidance; not a compatibility trial.
    evidence:
    - source_id: waimea-brochure
      relation: supports
      locator: Page 2 — Selection of Varieties to Plant, Pollination
  - id: apollo
    kind: descriptive
    statement: Waimea describes Apollo as partly self-fertile and benefiting from another nearby variety.
    applicability:
      conditions: Supplier description of Apollo in New Zealand; no quantified gain.
    evidence:
    - source_id: waimea-apollo
      relation: supports
      locator: Apollo description
  - id: overlap
    kind: descriptive
    statement: Waimea’s Apollo page says the long flowering season generally allows combinations of varieties
      to cross-pollinate.
    applicability:
      conditions: Broad nursery description; local flowering qualification from its brochure remains applicable.
    evidence:
    - source_id: waimea-apollo
      relation: supports
      locator: Pollination
  - id: canopy
    kind: recommendation
    statement: Waimea recommends an open canopy that allows pollinating birds to move through the plant.
    applicability:
      conditions: New Zealand bird-pollinated garden setting; not an instruction to introduce bird species.
    evidence:
    - source_id: waimea-apollo
      relation: supports
      locator: Pollination
  - id: early
    kind: recommendation
    statement: Waimea recommends early-maturing selections for colder New Zealand sites where autumn cold
      can interrupt fruit maturation.
    applicability:
      conditions: Maturity selection in New Zealand; early harvest is not evidence of early flowering.
    evidence:
    - source_id: waimea-brochure
      relation: supports
      locator: Page 2 — Site Location/Region
  - id: plants
    kind: recommendation
    statement: IFAS reports typical between-plant spacing of 2–4 m, depending on hedge versus individual-tree
      design.
    applicability:
      conditions: Florida-oriented crop guidance; reported approximate metric range, not an optimized
        universal layout.
    evidence:
    - source_id: ifas-feijoa
      relation: supports
      locator: Spacing, Training, Pruning
    quantity:
      property: plant_spacing
      unit: m
      min: 2
      max: 4
      basis: IFAS approximate metric range; choose within a locally assessed hedge/tree design.
  - id: rows
    kind: recommendation
    statement: IFAS reports commonly used row spacing of 4–5 m.
    applicability:
      conditions: Florida-oriented multirow planting guidance; not spacing within a home hedge.
    evidence:
    - source_id: ifas-feijoa
      relation: supports
      locator: Spacing, Training, Pruning
    quantity:
      property: row_spacing
      unit: m
      min: 4
      max: 5
      basis: IFAS approximate metric row spacing.
---

# Choose feijoa material and layout

Before buying or planting, distinguish three decisions: which plants exchange pollen, whether their fruit matures in your climate, and how much room their maintained shape needs. This guide supplements the [nursery growing task](../procedures/grow-feijoa-fruit.md).

## Select material

<a id="local-flowering"></a>
Waimea’s commercial brochure advises checking local flowering times when choosing cross-pollinating varieties.[^waimea-brochure]

<a id="apollo"></a>
Waimea describes Apollo as partly self-fertile and benefiting from another nearby variety.[^waimea-apollo]

<a id="overlap"></a>
Waimea’s Apollo page says the long flowering season generally allows combinations of varieties to cross-pollinate.[^waimea-apollo]

<a id="canopy"></a>
Waimea recommends an open canopy that allows pollinating birds to move through the plant.[^waimea-apollo]

<a id="early"></a>
Waimea recommends early-maturing selections for colder New Zealand sites where autumn cold can interrupt fruit maturation.[^waimea-brochure]

The two Waimea statements differ in specificity. Treat the broad overlap statement as a nursery expectation, and check the actual stock and local flowering window as its brochure recommends. A list ordered by harvest month cannot prove flowering overlap. No exact pair is guaranteed here, and two names alone do not establish that pollination occurred. Retain cultivar/propagation labels and record flowering dates after planting.

For a single-plant space, review the [existing Unique qualification](../procedures/grow-feijoa-fruit.md#self-fertility) with the supplier. Apollo's partial self-fertility is not equivalent to reliably cropping alone. For colder sites, ask about local fruit maturation as well as plant survival; do not import New Zealand month names into a northern-hemisphere calendar.

## Choose geometry

<a id="plants"></a>
IFAS reports typical between-plant spacing of 2–4 m, depending on hedge versus individual-tree design.[^ifas-feijoa]

<a id="rows"></a>
IFAS reports commonly used row spacing of 4–5 m.[^ifas-feijoa]

These source ranges provide planning context, not a one-size planting prescription. Choose hedge or individual-tree form first, obtain the cultivar's expected managed spread, then mark plant centres and access space on the ground before digging. For a small home planting, row spacing applies only if there are rows. Confirm the layout with the nursery where local evidence or mature-size information is missing. Keep the [planting-hole width](../procedures/grow-feijoa-fruit.md#hole) separate from plant-centre distances.

A tightly sheared ornamental hedge is not equivalent to an open fruiting canopy. Retain bird access where locally relevant, while planning later fruit protection without assuming that a netted flowering plant receives the same pollination. No net-mesh prescription, bird introduction, tree density/yield calculation or maximum pollen-transfer distance follows from these sources.

## Check the result

Record chosen form, spacing, cultivars, flowering overlap and subsequent set separately. If flowers overlap but set remains poor, inspect pollinator access and plant condition rather than changing spacing blindly. If fruit sets but cannot mature before cold, review maturity selection. If branches block access, seek form-specific pruning guidance before major removal. Nursery recommendations are not measured garden outcomes.

Container geometry, hand-pollination methods, protected-system pollinator management and local compatible-pair trials remain open. [Crop](../crops/feijoa.md) · [Source audit](../sources/feijoa-layout-research.md).


[^waimea-brochure]: [Waimea Nurseries — Feijoa Varieties for Fruit Growers](https://commercial.waimeanurseries.co.nz/assets/Uploads/Comm-Feijoas/WAIMEA-Feijoa-Brochure.pdf).
[^waimea-apollo]: [Waimea Nurseries — FEIJOA Apollo](https://www.waimeanurseries.co.nz/home-gardeners/products/fruit-trees/feijoas/apollo-/).
[^ifas-feijoa]: [Folta, Huff and Sarkhosh — Growing Feijoa Fruit in Florida, HS1424](https://ask.ifas.ufl.edu/publication/HS1424).

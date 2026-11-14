---
type: Procedure
title: Pick wild rocket leaves repeatedly
description: Distributed leaf picking and a perennial-specific flowering response.
status: draft
sources:
- id: rhs-wild-rocket
  title: RHS Advice Team — How to grow rocket
  resource: https://www.rhs.org.uk/vegetables/rocket/grow-your-own
- id: rhs-shop-wild
  title: RHS Plants — Rocket wild, seed product SD30000205
  resource: https://www.rhsplants.co.uk/plants/_/rocket-wild/classid.2000007332/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pick
    kind: recommendation
    statement: Pick a few leaves from each plant along the row rather than heavily stripping one plant.
    applicability:
      conditions: RHS UK garden guidance for Diplotaxis tenuifolia; separate from annual Eruca salad rocket.
    evidence:
    - source_id: rhs-wild-rocket
      relation: supports
      locator: Harvesting — cut-and-come-again paragraph
  - id: flower
    kind: recommendation
    statement: Wild rocket continues producing edible leaves after flowering; trim sprawling plants to
      encourage new leaves.
    applicability:
      conditions: RHS UK garden guidance for Diplotaxis tenuifolia; separate from annual Eruca salad rocket.
    evidence:
    - source_id: rhs-wild-rocket
      relation: supports
      locator: Plant Care — Flowering, wild rocket paragraph
  - id: crown
    kind: recommendation
    statement: Leave the central crown intact when picking leaves.
    applicability:
      conditions: RHS Plants wild rocket stock; crown-preserving leaf harvest.
    evidence:
    - source_id: rhs-shop-wild
      relation: supports
      locator: Sowing instructions — picking paragraph
  relations:
  - predicate: applies_to
    target: /crops/wild-rocket.md
---

# Pick wild rocket leaves repeatedly

Use identified [wild rocket](../crops/wild-rocket.md) with developed leaves. This is individual-leaf picking, distinct from the supplier’s whole-row knife-cutting route. The retail crown instruction supplements RHS advice; this combination is editorial, not a comparative trial.

<a id="pick"></a>
Pick a few leaves from each plant along the row rather than heavily stripping one plant.[^rhs-wild-rocket]

<a id="flower"></a>
Wild rocket continues producing edible leaves after flowering; trim sprawling plants to encourage new leaves.[^rhs-wild-rocket]

<a id="crown"></a>
Leave the central crown intact when picking leaves.[^rhs-shop-wild]

## Follow up

Record leaf production after each picking and any trimming. Do not remove a healthy plant merely because it flowers: first verify identity, then distinguish flowering from wilting, tissue damage or failure to regrow. For poor recovery, review how many leaves were removed, crown damage and moisture; investigate persistent decline locally. No number of cuts, harvest mass or regrowth interval is guaranteed.

Winter production, perennial renewal, food handling and storage need separate evidence. [Source scope](../sources/wild-rocket-research.md) records the annual supplier label and dense-cutting alternative without resolving them by assumption.


[^rhs-wild-rocket]: [RHS Advice Team — How to grow rocket](https://www.rhs.org.uk/vegetables/rocket/grow-your-own).
[^rhs-shop-wild]: [RHS Plants — Rocket wild, seed product SD30000205](https://www.rhsplants.co.uk/plants/_/rocket-wild/classid.2000007332/).

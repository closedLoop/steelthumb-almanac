---
type: Cultivar
title: Imperial Star globe artichoke
description: Named green selection for a first-year flower-bud production branch.
status: draft
sources:
- id: johnnys-imperial-star
  title: Johnny’s Selected Seeds — Imperial Star artichoke, product 2120.51
  resource: https://www.johnnyseeds.com/vegetables/artichokes/imperial-star-artichoke-seed-2120.51.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Johnny’s lists Imperial Star as an open-pollinated green artichoke bred for annual production
      and first-year buds from seed.
    applicability:
      conditions: Johnny’s Imperial Star seed, product 2120.51; supplier characterization, not guaranteed
        flowering.
    evidence:
    - source_id: johnnys-imperial-star
      relation: supports
      locator: Quick Facts — Hybrid Status; product description
  relations:
  - predicate: cultivar_of
    target: /crops/globe-artichoke.md
---

# Imperial Star globe artichoke

<a id="identity"></a>
Johnny’s lists Imperial Star as an open-pollinated green artichoke bred for annual production and first-year buds from seed.[^johnnys-imperial-star]

A selection within [globe artichoke](../crops/globe-artichoke.md). Follow the [named starting branch](../procedures/start-imperial-star-artichoke.md) and retain lot identity. Annual production is the intended cropping method here, not proof that the plant cannot persist for multiple years.

The supplier's annual quick-fact label and perennial-in-mild-regions description use different lifecycle contexts. No universal winter-survival limit or guaranteed bud count is adopted. The [RHS perennial establishment gate](../sources/globe-artichoke-research.md#perennial-gate) is not applied to cancel this first-year production purpose.

The supplier gives a transplant-based maturity estimate, but a calendar estimate does not replace cold treatment or the [closed-bud harvest cue](../procedures/harvest-globe-artichoke.md). Comparative yield, disease resistance and regional winter performance still need trial evidence.


[^johnnys-imperial-star]: [Johnny’s Selected Seeds — Imperial Star artichoke, product 2120.51](https://www.johnnyseeds.com/vegetables/artichokes/imperial-star-artichoke-seed-2120.51.html).

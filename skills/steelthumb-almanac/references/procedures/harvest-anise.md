---
type: Procedure
title: Collect anise seed-spice harvest
description: Keep differing maturity cues explicit and collect mature heads.
status: draft
sources:
- id: johnnys-anise
  title: 'Johnny’s Selected Seeds — Anise: Key Growing Information; date unspecified'
  resource: https://www.johnnyseeds.com/growers-library/herbs/anise/anise-key-growing-information.html
- id: ifas-spring-herbs
  title: UF/IFAS — Spring Herbs, Anise section; date unspecified
  resource: https://sfyl.ifas.ufl.edu/lawn-and-garden/spring-herbs/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: supplier-cue
    kind: recommendation
    statement: Johnny’s advises seed harvest when fruit tips become grey, before blackening, and describes
      at least 130 days of growth before seed maturity.
    applicability:
      conditions: Johnny’s anise direct-seeding instructions; supplier route, no named cultivar or trial
        location specified.
    evidence:
    - source_id: johnnys-anise
      relation: supports
      locator: HARVEST
    quantity:
      property: reported_minimum_growth_duration
      unit: days
      value: 130
      basis: Supplier lower-bound wording; start event not explicit and no local harvest guarantee.
  - id: florida-cue
    kind: recommendation
    statement: UF/IFAS Spring Herbs advises harvesting brown anise seeds and separating them from umbels,
      drying the heads first if separation requires it.
    applicability:
      conditions: Florida home-herb advice; differs from supplier grey-tip cue.
    evidence:
    - source_id: ifas-spring-herbs
      relation: supports
      locator: Anise
  relations:
  - predicate: applies_to
    target: /crops/anise.md
---

# Collect anise seed-spice harvest

For botanically labeled [anise](../crops/anise.md). Prepare clean scissors, a collection tray and a clean drying surface. Match the intended seed source and regional guidance before applying a maturity cue.

<a id="supplier-cue"></a>
Johnny’s advises seed harvest when fruit tips become grey, before blackening, and describes at least 130 days of growth before seed maturity.[^johnnys-anise]

<a id="florida-cue"></a>
UF/IFAS Spring Herbs advises harvesting brown anise seeds and separating them from umbels, drying the heads first if separation requires it.[^ifas-spring-herbs]

Editorial collection method: inspect heads individually, clip a selected head over the tray, and retain its lot identity. Separate detachable fruits from the head by gentle rubbing over a clean surface; where the chosen guidance calls for drying first, keep the material ventilated and revisit separation. This small-scale handling sequence is an adaptation, not a tested optimization.

Do not blend the two colour descriptions into one supposedly verified stage. If uncertain, obtain the seed supplier's maturity guidance and record photos and recent weather. UF/IFAS HS541 also describes an earlier commercial harvest followed by ripening in bundled plants; that is a distinct process, not proof that any immature head will yield usable spice.

Drying duration, target moisture and long-term storage conditions are not established by this task. Obtain a food-spice drying protocol before sealed storage. Exclude unexplained mouldy or damaged material pending assessment. Record maturity distribution, separation losses and remaining heads; revisit the latter rather than assuming all ripen together. [Care](tend-anise.md) · [Sources](../sources/anise-research.md).


[^johnnys-anise]: [Johnny’s Selected Seeds — Anise: Key Growing Information; date unspecified](https://www.johnnyseeds.com/growers-library/herbs/anise/anise-key-growing-information.html).
[^ifas-spring-herbs]: [UF/IFAS — Spring Herbs, Anise section; date unspecified](https://sfyl.ifas.ufl.edu/lawn-and-garden/spring-herbs/).

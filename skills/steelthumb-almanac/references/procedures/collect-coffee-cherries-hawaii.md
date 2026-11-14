---
type: Procedure
title: Collect coffee cherries for Hawaiian wet processing
description: Cultivar-aware selection and prompt delivery to the chosen pulping operation.
status: draft
sources:
- id: hawaii-coffee
  title: H. C. Bittenbender and Virginia Easton Smith — Growing Coffee in Hawaii, revised March 2008
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/coffee08.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: yellow
    kind: descriptive
    statement: Yellow Caturra and Yellow Catuai remain yellow at full ripeness rather than turning red.
    applicability:
      conditions: Hawaiian coffee harvest and processing guidance, March 2008; selected ripe-cherry wet-processing
        route.
    evidence:
    - source_id: hawaii-coffee
      relation: supports
      locator: p. 32, Harvesting
  - id: squeeze
    kind: recommendation
    statement: Fruit whose seed cannot be squeezed out by hand is too immature for pulping.
    applicability:
      conditions: Hawaiian coffee harvest and processing guidance, March 2008; selected ripe-cherry wet-processing
        route.
    evidence:
    - source_id: hawaii-coffee
      relation: supports
      locator: p. 32, Harvesting
  - id: select
    kind: recommendation
    statement: Hand-pick ripe cherries separately from immature, overripe and tree-dried fruit.
    applicability:
      conditions: Hawaiian coffee harvest and processing guidance, March 2008; selected ripe-cherry wet-processing
        route.
    evidence:
    - source_id: hawaii-coffee
      relation: supports
      locator: p. 32, Harvesting
  - id: prompt
    kind: recommendation
    statement: For this wet-processing route, plan to pulp on the harvest day.
    applicability:
      conditions: Hawaiian coffee harvest and processing guidance, March 2008; selected ripe-cherry wet-processing
        route.
    evidence:
    - source_id: hawaii-coffee
      relation: supports
      locator: p. 35, Care of harvested coffee before pulping
  relations:
  - predicate: applies_to
    target: /crops/coffee.md
---

# Collect coffee cherries for Hawaiian wet processing

Begin with identified fruiting coffee, its expected ripe color, clean collection vessels and an arranged same-day processing destination. Confirm that the destination accepts the lot size and can separate material by condition. This collection task does not operate or set up a pulper.

<a id="yellow"></a>
Yellow Caturra and Yellow Catuai remain yellow at full ripeness rather than turning red.[^hawaii-coffee]

<a id="squeeze"></a>
Fruit whose seed cannot be squeezed out by hand is too immature for pulping.[^hawaii-coffee]

<a id="select"></a>
Hand-pick ripe cherries separately from immature, overripe and tree-dried fruit.[^hawaii-coffee]

<a id="prompt"></a>
For this wet-processing route, plan to pulp on the harvest day.[^hawaii-coffee]

Editorial sequence: inspect several cherries across the plant, record color and gently test a sample for pulp release. Yellow color alone cannot distinguish fully ripe from overripe yellow-fruited coffee. The source describes overripe cherries as soft and brown with seeds readily felt where pulp has deteriorated. Select a sound ripe lot, support the branch and detach individual cherries without stripping all fruit indiscriminately. Leave immature fruit for later picking, and keep rejected material out of the selected processing lot. Arrange its disposal or separate handling with current local pest guidance.

Record picking time and transfer the selected lot to the processor promptly. The manual's processing summary and detailed chapter give different preferred time windows; this procedure chooses the shared same-day action and does not interpret its longer maximum interval as a guarantee that delayed fruit remains suitable.

If a lot contains hard fruit that will not release its seeds, recheck cultivar and maturity selection before pulping. If the processor reports nicked beans, investigate both fruit condition and machine adjustment; the manual describes both as possible contributors. Record the findings and inspect the next lot after the confirmed cause is corrected. [Coffee](../crops/coffee.md) · [Processing decisions](../guides/coffee-wet-processing-decisions.md) · [Sources](../sources/hawaii-coffee-research.md).


[^hawaii-coffee]: [H. C. Bittenbender and Virginia Easton Smith — Growing Coffee in Hawaii, revised March 2008](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/coffee08.pdf).

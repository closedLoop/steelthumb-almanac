---
type: Procedure
title: Harvest yardlong-bean pods
description: Immature-stage selection and careful physical picking across explicitly separate source contexts.
status: draft
sources:
- id: uf-long
  title: Liu, Wang, Li, Dinkins, Wells and Khatri — Long Bean—an Asian Vegetable Emerging in Florida,
    HS1268
  resource: https://ask.ifas.ufl.edu/publication/HS1268
- id: uf-lester
  title: 'William Lester — Growing Summer Vegetables in Hernando County: Yard Long Beans, 31 July 2023'
  resource: https://blogs.ifas.ufl.edu/hernandoco/2023/07/31/growing-summer-vegetables-in-hernando-county-yard-long-beans/
- id: lk-long
  title: Sri Lanka Department of Agriculture, HORDI — Yard Long Bean, English
  resource: https://doa.gov.lk/hordi-crop-yard-long-bean/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: Harvest yardlong beans as immature pods before the seeds fully mature.
    applicability:
      conditions: Tender-pod purpose; not dried seed collection.
    evidence:
    - source_id: uf-long
      relation: supports
      locator: Harvesting
  - id: action
    kind: recommendation
    statement: Use scissors or fingers to detach yardlong pods carefully, picking regularly.
    applicability:
      conditions: West Central Florida hand-harvest guidance.
    evidence:
    - source_id: uf-lester
      relation: supports
      locator: Harvesting
  - id: frequency
    kind: recommendation
    statement: HORDI advises harvesting both bush and vine yardlong types every two days.
    applicability:
      conditions: Sri Lankan active cropping guidance; not first-harvest timing.
    evidence:
    - source_id: lk-long
      relation: supports
      locator: Harvesting
    quantity:
      property: harvest_interval
      unit: day
      value: 2
      basis: HORDI bush/vine tender-pod crop.
  relations:
  - predicate: applies_to
    target: /crops/yardlong-bean.md
---

# Harvest yardlong-bean pods

Use known food-crop stock, accessible supports, a harvest container and scissors if needed. This tender-pod task combines UF stage/hand-action guidance with the separately attributed Sri Lankan picking interval; it is not a tested combined production protocol.

<a id="stage"></a>
Harvest yardlong beans as immature pods before the seeds fully mature.[^uf-long]

<a id="action"></a>
Use scissors or fingers to detach yardlong pods carefully, picking regularly.[^uf-lester]

<a id="frequency"></a>
HORDI advises harvesting both bush and vine yardlong types every two days.[^lk-long]

Inspect tenderness and seed development across pickings. Editorial handling: support the pod while detaching to avoid pulling the vine; inspect the attachment and change hand placement if tearing occurs. Pod length varies by cultivar and source, so the common name is not an instruction to wait for a yard-long pod. Nor is green color universal: [Red Noodle](../cultivars/yardlong-bean-red-noodle.md) is red-podded. The source-specific interval may require more frequent attention where pods advance rapidly; HS1268 describes daily picking in its Florida context.[^uf-long]

This collection records cooked immature-pod use at the [crop hub](../crops/yardlong-bean.md#purpose). It does not validate raw consumption, seedling edibility, a cooking duration, refrigerated storage life or preservation. Keep those food-process questions separate from garden harvest readiness. [Care](care-for-yardlong-bean.md) · [Source differences](../sources/yardlong-bean-research.md).


[^uf-long]: [Liu, Wang, Li, Dinkins, Wells and Khatri — Long Bean—an Asian Vegetable Emerging in Florida, HS1268](https://ask.ifas.ufl.edu/publication/HS1268).
[^uf-lester]: [William Lester — Growing Summer Vegetables in Hernando County: Yard Long Beans, 31 July 2023](https://blogs.ifas.ufl.edu/hernandoco/2023/07/31/growing-summer-vegetables-in-hernando-county-yard-long-beans/).
[^lk-long]: [Sri Lanka Department of Agriculture, HORDI — Yard Long Bean, English](https://doa.gov.lk/hordi-crop-yard-long-bean/).

---
type: Procedure
title: Inspect purchased paddy straw mushroom spawn
description: Thai extension quality checks before using a labeled cultivated spawn batch.
status: draft
sources:
- id: doae-basket-leaflet
  title: Thailand Department of Agricultural Extension — basket-mushroom leaflet; publication date unspecified,
    hosted April 2020
  resource: https://esc.doae.go.th/wp-content/uploads/2020/04/basket-mushroom.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: colonization
    kind: recommendation
    statement: Select spawn whose mycelium has colonized the bag, without other moulds or insect damage.
    applicability:
      conditions: Thai extension straw-mushroom basket method; source common name เห็ดฟาง, labeled cultivated
        spawn, not wild identification.
    evidence:
    - source_id: doae-basket-leaflet
      relation: supports
      locator: PDF p. 2, หัวเชื้อเห็ดฟาง, items 1 and 3
  - id: condition
    kind: recommendation
    statement: Reject spawn showing ammonia smell, collapsed or yellowing mycelium with droplets, or mushrooms
      already forming in the bag.
    applicability:
      conditions: Thai extension straw-mushroom basket method; source common name เห็ดฟาง, labeled cultivated
        spawn, not wild identification.
    evidence:
    - source_id: doae-basket-leaflet
      relation: supports
      locator: PDF p. 2, หัวเชื้อเห็ดฟาง, items 2, 4 and 6
  - id: substrate
    kind: recommendation
    statement: The spawn substrate should hold together and should not be mushy, sodden or waterlogged.
    applicability:
      conditions: Thai extension straw-mushroom basket method; source common name เห็ดฟาง, labeled cultivated
        spawn, not wild identification.
    evidence:
    - source_id: doae-basket-leaflet
      relation: supports
      locator: PDF p. 2, หัวเชื้อเห็ดฟาง, items 7–8
  relations:
  - predicate: applies_to
    target: /crops/paddy-straw-mushroom.md
---

# Inspect purchased paddy straw mushroom spawn

Use this task when selecting or receiving labeled [paddy straw mushroom](../crops/paddy-straw-mushroom.md) spawn. Retain supplier, species/strain, batch and production information. These visible quality checks cannot authenticate species or prove absence of contamination.

## Inspect before inoculating

<a id="colonization"></a>
Select spawn whose mycelium has colonized the bag, without other moulds or insect damage.[^doae-basket-leaflet]

<a id="condition"></a>
Reject spawn showing ammonia smell, collapsed or yellowing mycelium with droplets, or mushrooms already forming in the bag.[^doae-basket-leaflet]

<a id="substrate"></a>
The spawn substrate should hold together and should not be mushy, sodden or waterlogged.[^doae-basket-leaflet]

Inspect packaging and visible contents first; do not deliberately inhale from a suspect bag to perform an odour test. Record any odour already apparent during normal handling. Editorial response: set an abnormal batch aside from planned inoculation and ask the supplier to identify the problem or replace it. Do not trim away visible mould and declare the remainder clean. No chemical treatment or recovery method is established here.

Document what was observed, whether the batch was used or withheld, and the later supplier response separately. Apparently acceptable spawn still needs the chosen method's storage/use instructions; this task does not define transport temperature or universal shelf life. Continue with the selected [Thai basket](../guides/paddy-straw-mushroom-thai-baskets.md), [Odisha bed](build-paddy-straw-mushroom-bed-odisha.md) or [prepared-compost](treat-paddy-straw-mushroom-compost.md) branch only after its missing setup inputs are resolved. [Source notes](../sources/paddy-straw-mushroom-research.md).


[^doae-basket-leaflet]: [Thailand Department of Agricultural Extension — basket-mushroom leaflet; publication date unspecified, hosted April 2020](https://esc.doae.go.th/wp-content/uploads/2020/04/basket-mushroom.pdf).

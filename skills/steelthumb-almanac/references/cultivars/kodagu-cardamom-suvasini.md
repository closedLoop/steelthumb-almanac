---
type: Cultivar
title: Kodagu Cardamom-Suvasini
description: Named small-cardamom selection with regional adoption and propagation scope.
status: draft
sources:
- id: iisr-suvasini
  title: ICAR-IISR — Kodagu Cardamom-Suvasini
  resource: https://spices.res.in/pages/kodagu-cardamom-suvasini-small-cardamom
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: Kodagu Cardamom-Suvasini is a Malabar-type selection released in 1997 for Karnataka cardamom-growing
      tracts.
    applicability:
      conditions: Institutional cultivar record, not worldwide adaptation.
    evidence:
    - source_id: iisr-suvasini
      relation: supports
      locator: Attribute table — Plant Type, Year of Release, Areas of Adoption
  - id: clonal
    kind: recommendation
    statement: IISR recommends clonal planting material for Kodagu Cardamom-Suvasini.
    applicability:
      conditions: Preserve named selection; seedlings are not automatically identical.
    evidence:
    - source_id: iisr-suvasini
      relation: supports
      locator: Specific Recommendations
  - id: fruit-clock
    kind: recommendation
    statement: The Suvasini record gives 112 days from flowering to fruit.
    applicability:
      conditions: Not days from planting to first crop; fruit endpoint not further defined.
    evidence:
    - source_id: iisr-suvasini
      relation: supports
      locator: Attribute table — Maturity Group
    quantity:
      property: flower_to_fruit_interval
      unit: day
      value: 112
      basis: From flowering to fruit in cultivar record.
  relations:
  - predicate: cultivar_of
    target: /crops/cardamom.md
---

# Kodagu Cardamom-Suvasini

<a id="selection"></a>
Kodagu Cardamom-Suvasini is a Malabar-type selection released in 1997 for Karnataka cardamom-growing tracts.[^iisr-suvasini]

<a id="clonal"></a>
IISR recommends clonal planting material for Kodagu Cardamom-Suvasini.[^iisr-suvasini]

<a id="fruit-clock"></a>
The Suvasini record gives 112 days from flowering to fruit.[^iisr-suvasini]

The publisher recommends its high-production management package. This collection does not claim the general [Malabar establishment branch](../procedures/establish-and-care-for-small-cardamom.md) reproduces the cultivar's recorded yield. Obtain traceable clonal stock and current local management advice. Yield, oil composition and tolerance claims require their underlying trials before comparative performance is asserted.

Use [capsule condition](../procedures/harvest-small-cardamom-capsules.md#maturity), not the cultivar clock alone, to select harvest. [Small cardamom hub](../crops/cardamom.md).


[^iisr-suvasini]: [ICAR-IISR — Kodagu Cardamom-Suvasini](https://spices.res.in/pages/kodagu-cardamom-suvasini-small-cardamom).

---
type: Cultivar
title: Panchami black pepper
description: Named regional selection with clonal and drought constraints.
status: draft
sources:
- id: iisr-panchami
  title: ICAR-IISR — Panchami (Black Pepper)
  resource: https://www.spices.res.in/pages/panchami-black-pepper
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: Panchami was released in 1991 as a selection from Aimpiriyan, for pepper-growing tracts
      of Kerala and Karnataka.
    applicability:
      conditions: Institutional cultivar description.
    evidence:
    - source_id: iisr-panchami
      relation: supports
      locator: Attribute table — Year, Pedigree, Areas of Adoption
  - id: clonal
    kind: recommendation
    statement: Use clonal planting material for Panchami.
    applicability:
      conditions: Preserve named selection; seedlings are not equivalent.
    evidence:
    - source_id: iisr-panchami
      relation: supports
      locator: Specific Recommendations
  - id: drought
    kind: descriptive
    statement: IISR cautions that Panchami may be unsuitable for drought-prone areas.
    applicability:
      conditions: Suitability warning, not quantified drought tolerance.
    evidence:
    - source_id: iisr-panchami
      relation: supports
      locator: Specific Recommendations
  relations:
  - predicate: cultivar_of
    target: /crops/black-pepper.md
---

# Panchami black pepper

<a id="selection"></a>
Panchami was released in 1991 as a selection from Aimpiriyan, for pepper-growing tracts of Kerala and Karnataka.[^iisr-panchami]

<a id="clonal"></a>
Use clonal planting material for Panchami.[^iisr-panchami]

<a id="drought"></a>
IISR cautions that Panchami may be unsuitable for drought-prone areas.[^iisr-panchami]

The record places Panchami in a late maturity group but supplies no universal planting-to-harvest interval. Obtain traceable stock and the applicable regional IISR management package. Published yield and fruit-set numbers are not transferred into a household prediction: the underlying comparative trials were not inspected.

Confirm whether the supplied clone is a climbing or lateral-branch bush plant. Neither the [Panniyur 1 field layout](../procedures/establish-black-pepper-on-living-supports.md) nor a generic [Singapore pot route](../procedures/grow-black-pepper-vine-in-a-pot.md) establishes Panchami performance. [Crop hub](../crops/black-pepper.md).


[^iisr-panchami]: [ICAR-IISR — Panchami (Black Pepper)](https://www.spices.res.in/pages/panchami-black-pepper).

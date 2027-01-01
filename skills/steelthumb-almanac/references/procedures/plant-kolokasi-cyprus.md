---
type: Procedure
title: Plant kolokasi using Cyprus field guidance
description: A regional cormel planting task with explicit hand-scale adaptation and
  unresolved later care.
status: draft
sources:
- id: cyprus-kolokasi-2020
  title: Θέκλα Κωνσταντίνου (Thekla Konstantinou), Department of Agriculture — Η καλλιέργεια
    του κολοκασιού, Αγρότης 479 (2020), pp.10–11
  resource: https://www.moa.gov.cy/moa/da/da.nsf/All/D5EF3A461DC7484EC22588250023CE96/%24file/479.pdf?OpenElement=
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rotation
    kind: recommendation
    statement: Choose ground without taro for four years.
    applicability:
      conditions: Cyprus soil-grown culinary taro; 2020 Department of Agriculture
        field guidance, with hand-planting adaptation.
    evidence:
    - source_id: cyprus-kolokasi-2020
      relation: supports
      locator: p.10, Εδαφοκλιματικές απαιτήσεις
  - id: stock
    kind: recommendation
    statement: Cormels (poulles) can be planted directly.
    applicability:
      conditions: Cyprus soil-grown culinary taro; 2020 Department of Agriculture
        field guidance, with hand-planting adaptation.
    evidence:
    - source_id: cyprus-kolokasi-2020
      relation: supports
      locator: p.10, Φύτευση
  - id: season
    kind: recommendation
    statement: Local planting runs from late February through late April.
    applicability:
      conditions: Cyprus soil-grown culinary taro; 2020 Department of Agriculture
        field guidance, with hand-planting adaptation.
    evidence:
    - source_id: cyprus-kolokasi-2020
      relation: supports
      locator: p.10, Φύτευση
  - id: layout
    kind: recommendation
    statement: Space furrows 75–80 cm apart and plants 30 cm apart.
    applicability:
      conditions: Cyprus soil-grown culinary taro; 2020 Department of Agriculture
        field guidance, with hand-planting adaptation.
    evidence:
    - source_id: cyprus-kolokasi-2020
      relation: supports
      locator: p.10, Φύτευση
    quantity:
      property: furrow_spacing
      unit: cm
      min: 75
      max: 80
      basis: Between furrows; within-row spacing separately 30 cm.
  - id: depth
    kind: recommendation
    statement: The mechanized method plants about 5 cm deep.
    applicability:
      conditions: Cyprus soil-grown culinary taro; 2020 Department of Agriculture
        field guidance, with hand-planting adaptation.
    evidence:
    - source_id: cyprus-kolokasi-2020
      relation: supports
      locator: p.10, Φύτευση, continuation in second column
    quantity:
      property: planting_depth
      unit: cm
      value: 5
      basis: Reported machine placement; not later earthing-up height.
  - id: water
    kind: recommendation
    statement: Water after planting; avoid ponding in furrows.
    applicability:
      conditions: Cyprus soil-grown culinary taro; 2020 Department of Agriculture
        field guidance, with hand-planting adaptation.
    evidence:
    - source_id: cyprus-kolokasi-2020
      relation: supports
      locator: p.11, Ανάγκες σε νερό
  - id: nutrition
    kind: recommendation
    statement: Base fertilization on preplant soil analysis and agronomist advice.
    applicability:
      conditions: Cyprus soil-grown culinary taro; 2020 Department of Agriculture
        field guidance, with hand-planting adaptation.
    evidence:
    - source_id: cyprus-kolokasi-2020
      relation: supports
      locator: p.11, Λίπανση
  relations:
  - predicate: applies_to
    target: /crops/taro.md
---

# Plant kolokasi using Cyprus field guidance

Use identified culinary [taro](../crops/taro.md) stock from a known grower. Retain the selection name, source and intended corm/cormel harvest. This is a Cyprus field branch, not a calendar for every Mediterranean site or a claim that a garden qualifies for a protected product name.

Before preparing the bed, confirm local seasonal suitability, irrigation availability and a soil-based nutrition plan with the stock supplier or agricultural adviser. Have cormels, measuring tools, labels, prepared ground and irrigation ready. Hand planting below is an editorial adaptation of field instructions, not a tested home-garden method.

## Select material and lay out the bed

<a id="rotation"></a>
Choose ground without taro for four years.[^cyprus-kolokasi-2020]

<a id="stock"></a>
Cormels (poulles) can be planted directly.[^cyprus-kolokasi-2020]

Select this whole-cormel branch. Obtain planting orientation and acceptable stock condition from the supplying grower before starting; the inspected text does not resolve those details. Do not substitute ornamental nursery material or silently adopt a cut-corm preparation method.

<a id="season"></a>
Local planting runs from late February through late April.[^cyprus-kolokasi-2020]

<a id="layout"></a>
Space furrows 75–80 cm apart and plants 30 cm apart.[^cyprus-kolokasi-2020]

<a id="depth"></a>
The mechanized method plants about 5 cm deep.[^cyprus-kolokasi-2020]

Mark positions and place each cormel using the supplier-confirmed orientation. Applying the reported placement by hand is the adaptation. Confirm how the supplying grower measures depth before covering; the article does not specify a top-versus-base datum. Record the datum actually used. This task does not instruct tractor operation.

## Establish and observe

<a id="water"></a>
Water after planting; avoid ponding in furrows.[^cyprus-kolokasi-2020]

<a id="nutrition"></a>
Base fertilization on preplant soil analysis and agronomist advice.[^cyprus-kolokasi-2020]

Label planting date and stock. Editorial follow-up: record emergence, soil wetness and irrigation. If water stands, check drainage and irrigation delivery before repeating watering; if emergence fails, compare stock condition, placement and temperature history with the supplier. These are investigation prompts, not a validated rescue recipe. No universal watering volume or emergence deadline is supplied.

The task ends at planting and establishment observation. A separate [earthing-up task](earth-up-kolokasi-cyprus.md) covers one later operation. Obtain local later-care instructions before starting a full crop cycle. [Cyprus context and task boundaries](../guides/kolokasi-cyprus.md) and [source limitations](../sources/taro-cyprus-research.md) identify the next work. The Hawaiʻi planting/harvest branch remains separate.


[^cyprus-kolokasi-2020]: [Θέκλα Κωνσταντίνου (Thekla Konstantinou), Department of Agriculture — Η καλλιέργεια του κολοκασιού, Αγρότης 479 (2020), pp.10–11](https://www.moa.gov.cy/moa/da/da.nsf/All/D5EF3A461DC7484EC22588250023CE96/%24file/479.pdf?OpenElement=).

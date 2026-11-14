---
type: Cultivar
title: ARC-NE-2 nectarine
description: South African nectarine selection with model-specific chilling and fruit-use descriptors.
status: draft
sources:
- id: culdevco-arc-ne-2
  title: Culdevco — Nectarine Cultivar Info ARC-NE-2
  resource: https://culdevco.co.za/nectarine-cultivar-info-arc-ne-2/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Culdevco identifies ARC-NE-2 as nectarine selection S4C-22-8 from ARC Infruitec-Nietvoorbij.
    applicability:
      conditions: Culdevco original ARC-NE-2 cultivar sheet; advisory descriptor, not independent local
        garden performance.
    evidence:
    - source_id: culdevco-arc-ne-2
      relation: supports
      locator: General
  - id: purpose
    kind: descriptive
    statement: The sheet lists both drying and fresh-market use for ARC-NE-2.
    applicability:
      conditions: Culdevco original ARC-NE-2 cultivar sheet; advisory descriptor, not independent local
        garden performance.
    evidence:
    - source_id: culdevco-arc-ne-2
      relation: supports
      locator: General — Usage
  - id: chill
    kind: descriptive
    statement: The listed chilling requirement is medium, 400–600 Infruitec Chilling Units.
    applicability:
      conditions: Culdevco original ARC-NE-2 cultivar sheet; advisory descriptor, not independent local
        garden performance.
    evidence:
    - source_id: culdevco-arc-ne-2
      relation: supports
      locator: Tree Characteristics — Chilling requirement
    quantity:
      property: chilling_requirement
      unit: Infruitec Chilling Units
      min: 400
      max: 600
      basis: Cultivar-sheet model-specific descriptor; not ordinary hours below a temperature threshold.
  - id: compatibility
    kind: descriptive
    statement: Culdevco describes ARC-NE-2 as self-compatible.
    applicability:
      conditions: Culdevco original ARC-NE-2 cultivar sheet; advisory descriptor, not independent local
        garden performance.
    evidence:
    - source_id: culdevco-arc-ne-2
      relation: supports
      locator: Tree Thinning — Pollinator
  relations:
  - predicate: cultivar_of
    target: /crops/nectarine.md
---

# ARC-NE-2 nectarine

<a id="identity"></a>
Culdevco identifies ARC-NE-2 as nectarine selection S4C-22-8 from ARC Infruitec-Nietvoorbij.[^culdevco-arc-ne-2]

<a id="purpose"></a>
The sheet lists both drying and fresh-market use for ARC-NE-2.[^culdevco-arc-ne-2]

<a id="chill"></a>
The listed chilling requirement is medium, 400–600 Infruitec Chilling Units.[^culdevco-arc-ne-2]

<a id="compatibility"></a>
Culdevco describes ARC-NE-2 as self-compatible.[^culdevco-arc-ne-2]

This [nectarine](../crops/nectarine.md) page preserves the source selection code. Verify both scion and rootstock with the nursery before obtaining material. A cultivar descriptor does not establish present nursery availability or propagation rights.

## Match the climate evidence before planting

Editorial decision record: retain the chilling-model name alongside the numeric value. Obtain local weather accumulation calculated with that same model and season definition, plus nursery advice for the supplied rootstock. Do not compare this range directly with a label expressed in chilling hours or chill portions, or silently convert it by treating units as equivalent. The inspected sheet does not provide the model formula or a validated conversion.

The sheet qualifies its marked bloom, harvest and soluble-solids figures as observations at Bien Donne, Simondium, Western Cape. Those figures are not adopted as a calendar or maturity threshold for another site.[^culdevco-arc-ne-2] Obtain a locally matched flowering and ripening assessment, including frost exposure, before interpreting a chill match as sufficient proof of suitability.

## Reachable tasks and limits

The [ground-planting task](../procedures/plant-bare-root-nectarine.md) is California-scoped, and the [harvest task](../procedures/harvest-nectarines.md) uses UK fresh-use guidance; neither is an ARC-NE-2 trial or completed South African protocol. For set failure, the [care guide](../guides/nectarine-care-and-fruit-problems.md) separates flowering, initial set and later loss. Self-compatibility alone does not show adequate pollen transfer or survival of blooms.

Drying purpose does not supply drying maturity, preparation or a preservation method. Regional planting/training, rootstock compatibility, irrigation, thinning, harvest and container/soilless routes remain open. [Source inspection and next evidence](../sources/nectarine-south-africa-research.md).


[^culdevco-arc-ne-2]: [Culdevco — Nectarine Cultivar Info ARC-NE-2](https://culdevco.co.za/nectarine-cultivar-info-arc-ne-2/).

## Interpreting the climate requirement

Use the [chilling-model comparison guide](../guides/interpret-fruit-tree-chilling-models.md) before comparing this requirement with local weather totals. Model implementation and accumulation dates still need confirmation from the cultivar and climate-data providers.

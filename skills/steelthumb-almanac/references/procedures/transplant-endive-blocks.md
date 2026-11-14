---
type: Procedure
title: Transplant endive soil blocks
description: Supplier-specific planting depth, spacing and establishment care for Italian endive transplants.
status: draft
sources:
- id: ortomio-endive
  title: Orto Mio — Indivia Scarola
  resource: https://www.ortomio.it/piante-da-orto/indivia-scarola
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: spacing
    kind: recommendation
    statement: Space plants 25–35 cm apart within rows, with 40 cm between rows; use wider spacing for
      vigorous varieties.
    applicability:
      conditions: Italian Orto Mio endive/escarole guidance; purchased Orto Mio soil-block transplants,
        region-appropriate labeled variety.
    evidence:
    - source_id: ortomio-endive
      relation: supports
      locator: TRAPIANTO — Distanze
    quantity:
      property: within_row_spacing
      unit: cm
      min: 25
      max: 35
      basis: Supplier layout; between-row spacing is 40 cm.
  - id: depth
    kind: recommendation
    statement: Leave at least one-third of the Orto Mio seedling soil block above the soil surface.
    applicability:
      conditions: Italian Orto Mio endive/escarole guidance; purchased Orto Mio soil-block transplants,
        region-appropriate labeled variety.
    evidence:
    - source_id: ortomio-endive
      relation: supports
      locator: TRAPIANTO — Tecnica
    quantity:
      property: minimum_exposed_block_fraction
      unit: fraction
      value: 0.3333333333333333
      basis: Fraction of supplied soil block projecting above ground, not root pruning or a depth in cm.
  - id: shade
    kind: recommendation
    statement: After summer transplanting, provide shade material or fleece for 5–7 days.
    applicability:
      conditions: Italian Orto Mio endive/escarole guidance; purchased Orto Mio soil-block transplants,
        region-appropriate labeled variety.
    evidence:
    - source_id: ortomio-endive
      relation: supports
      locator: TRAPIANTO — Protezione
    quantity:
      property: post_transplant_shade_duration
      unit: day
      min: 5
      max: 7
      basis: Summer supplier route.
  - id: water
    kind: recommendation
    statement: Allow the soil surface to dry before watering again; avoid waterlogging.
    applicability:
      conditions: Italian Orto Mio endive/escarole guidance; purchased Orto Mio soil-block transplants,
        region-appropriate labeled variety.
    evidence:
    - source_id: ortomio-endive
      relation: supports
      locator: IRRIGAZIONE
  - id: heads
    kind: recommendation
    statement: Near harvest, water the soil without wetting the heads.
    applicability:
      conditions: Italian Orto Mio endive/escarole guidance; purchased Orto Mio soil-block transplants,
        region-appropriate labeled variety.
    evidence:
    - source_id: ortomio-endive
      relation: supports
      locator: IRRIGAZIONE
  relations:
  - predicate: applies_to
    target: /crops/endive.md
---

# Transplant endive soil blocks

## Select the route

Start with purchased, labeled Orto Mio endive or escarole soil-block plants ready for planting. Select the variety and regional window using the [Italian guide](../guides/endive-italy.md). Have a prepared drained bed, water and summer shade material. This procedure does not raise seedlings from seed. Its block-depth instruction is specific to this supplier’s planting material; ordinary plugs, bare-root plants and the Benefine/Eros seed routes require their own planting guidance.

## Plant and establish

<a id="spacing"></a>
Space plants 25–35 cm apart within rows, with 40 cm between rows; use wider spacing for vigorous varieties.[^ortomio-endive]

<a id="depth"></a>
Leave at least one-third of the Orto Mio seedling soil block above the soil surface.[^ortomio-endive]

<a id="shade"></a>
After summer transplanting, provide shade material or fleece for 5–7 days.[^ortomio-endive]

<a id="water"></a>
Allow the soil surface to dry before watering again; avoid waterlogging.[^ortomio-endive]

<a id="heads"></a>
Near harvest, water the soil without wetting the heads.[^ortomio-endive]

## Check establishment

Editorial follow-up: record planting date, variety, block position, moisture and shade removal. If plants wilt, compare a dry surface with persistently wet soil and inspect for damaged basal tissue before changing irrigation. The source gives no fixed water volume, diagnostic test or rescue treatment; persistent decline needs local diagnosis. Do not interpret the surface-drying instruction as permission to desiccate the entire block.

Continue with [care](care-for-endive.md), [optional blanching](blanch-endive.md) and [harvest](harvest-endive.md); those pages retain their source and regional differences. Fertilizer choice and rate require the actual soil/product information. No exact establishment date or survival rate is established here.

[Crop hub](../crops/endive.md) · [Source scope](../sources/endive-research.md).


[^ortomio-endive]: [Orto Mio — Indivia Scarola](https://www.ortomio.it/piante-da-orto/indivia-scarola).

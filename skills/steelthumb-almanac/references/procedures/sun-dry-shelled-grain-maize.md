---
type: Procedure
title: Sun-dry partially dried shelled maize on a sheet
description: FAO smallholder drying actions with local conditions and endpoint requirements left explicit.
status: draft
sources:
- id: fao-maize-marketing1999
  title: Andrew W. Shepherd — A guide to maize marketing for extension officers, FAO, 1999, chapter 5
  resource: https://www.fao.org/4/x0530e/x0530e05.htm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: layer
    kind: recommendation
    statement: Spread the partially dried, shelled maize on a plastic sheet in a layer no deeper than
      5 cm.
    applicability:
      conditions: FAO 1999 extension guide for Eastern and Southern Africa; sun-drying shelled maize after
        partial drying on the cob. Site/weather suitability and storage acceptance require local guidance;
        no pesticide instructions adopted.
    evidence:
    - source_id: fao-maize-marketing1999
      relation: supports
      locator: Drying — principles and practice; Sun-drying shelled maize on a plastic sheet, step 1
    quantity:
      property: maximum_grain_layer_depth
      unit: cm
      value: 5
      basis: Maximum depth of shelled grain on the sheet, not whole-cob depth or a drying-time guarantee.
  - id: rake
    kind: recommendation
    statement: Move the maize from side to side with a rake while it dries.
    applicability:
      conditions: FAO 1999 extension guide for Eastern and Southern Africa; sun-drying shelled maize after
        partial drying on the cob. Site/weather suitability and storage acceptance require local guidance;
        no pesticide instructions adopted.
    evidence:
    - source_id: fao-maize-marketing1999
      relation: supports
      locator: Sun-drying shelled maize on a plastic sheet, step 2
  - id: night
    kind: recommendation
    statement: At night, protect the grain by folding the sheet; the guide also shows gathering and tying
      the sheet to carry the grain indoors.
    applicability:
      conditions: FAO 1999 extension guide for Eastern and Southern Africa; sun-drying shelled maize after
        partial drying on the cob. Site/weather suitability and storage acceptance require local guidance;
        no pesticide instructions adopted.
    evidence:
    - source_id: fao-maize-marketing1999
      relation: supports
      locator: Sun-drying shelled maize on a plastic sheet, steps 3–5
  - id: protect
    kind: recommendation
    statement: Plan an on-farm drying arrangement that protects maize from rain, termites, rodents and
      other animals.
    applicability:
      conditions: FAO 1999 extension guide for Eastern and Southern Africa; sun-drying shelled maize after
        partial drying on the cob. Site/weather suitability and storage acceptance require local guidance;
        no pesticide instructions adopted.
    evidence:
    - source_id: fao-maize-marketing1999
      relation: supports
      locator: Box 4 — On-farm drying, items 3–4
  relations:
  - predicate: applies_to
    target: /crops/maize-grain.md
---

# Sun-dry partially dried shelled maize on a sheet

## Purpose and prerequisites

Continue drying a maize lot that has already been partially dried on the cob and shelled. This starting point differs from harvesting fresh ears or putting newly mature wet grain into a container. Use a suitable sheet, rake, protected indoor holding space and access to a crop-calibrated moisture meter with its manual. Keep lot identity.

The source does not give a universal starting moisture, suitable daily weather window, raking frequency or elapsed drying time for this sheet method. Resolve local weather and the intended storage target before relying on it for a crop. If suitable drying conditions or timely protected handling are unavailable, arrange an appropriate local dryer rather than assuming more days outdoors will suffice.

## Prepare and operate the drying area

<a id="protect"></a>
Plan an on-farm drying arrangement that protects maize from rain, termites, rodents and other animals.[^fao-maize-marketing1999]

<a id="layer"></a>
Spread the partially dried, shelled maize on a plastic sheet in a layer no deeper than 5 cm.[^fao-maize-marketing1999]

<a id="rake"></a>
Move the maize from side to side with a rake while it dries.[^fao-maize-marketing1999]

<a id="night"></a>
At night, protect the grain by folding the sheet; the guide also shows gathering and tying the sheet to carry the grain indoors.[^fao-maize-marketing1999]

The overnight arrangement is temporary handling during drying, not a sealed-storage procedure. Editorial check: note rain or rewetting, grain-layer uniformity and differences between sampled areas. Retain those observations when deciding whether the planned method is working.

## Measure progress and decide the next step

Use the [grain-moisture method](../methods/measure-grain-moisture.md), retaining location-specific samples where uneven drying is suspected. Compare results with a documented local storage requirement; do not use elapsed sunshine hours, appearance or this layer-depth limit as proof that drying is complete.

The source gives a general below-13% storage statement elsewhere but does not supply the sampling method, duration/temperature scope or explicit moisture basis needed for a complete storage protocol here. That statement is not substituted for a locally qualified endpoint. [Drying decision guide](../guides/grain-maize-drying.md) explains why the Minnesota bin endpoint also remains a separate context.

Food-quality acceptance, packaging, monitoring during storage and preparation remain separate tasks. [Crop](../crops/maize-grain.md) · [Shelling and winnowing](shell-and-winnow-grain-maize.md) · [Sources](../sources/maize-grain-research.md).


[^fao-maize-marketing1999]: [Andrew W. Shepherd — A guide to maize marketing for extension officers, FAO, 1999, chapter 5](https://www.fao.org/4/x0530e/x0530e05.htm).

---
type: Guide
title: 'Swedish oilseed flax: establishment evidence'
description: Historical organic field settings and supplier seedbed guidance with local gaps.
status: draft
sources:
- id: jv-flax-2004
  title: 'Olof Bågenholm — Lin, in Jordbruksverket Ekologisk växtodling: Oljeväxter och Lin (2004), pages
    9–14'
  resource: https://www2.jordbruksverket.se/webdav/files/SJV/trycksaker/Pdf_ovrigt/p8_15_3.pdf
- id: svenska-foder-flax
  title: Svenska Foder — Oljelin, cultivation tips (revision unspecified)
  resource: https://www.svenskafoder.se/vaxtodling/utsade/varutsade/oljelin/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depth
    kind: descriptive
    statement: The Swedish organic guide gives a sowing depth of 1–2 cm in a fine, moist seedbed.
    applicability:
      conditions: Historical 2004 Swedish organic oilseed-flax field guidance; current cultivar and local
        conditions require confirmation.
    evidence:
    - source_id: jv-flax-2004
      relation: supports
      locator: Page 11, Jordbearbetning och sådd
    quantity:
      property: sowing_depth
      unit: cm
      min: 1
      max: 2
      basis: Regional historical field depth, not a universal home or pot setting.
  - id: rows
    kind: descriptive
    statement: The guide pairs 12 cm rows with weed harrowing and 24 cm rows with inter-row cultivation.
    applicability:
      conditions: Historical 2004 Swedish organic oilseed-flax field guidance; current cultivar and local
        conditions require confirmation.
    evidence:
    - source_id: jv-flax-2004
      relation: supports
      locator: Page 11, Jordbearbetning och sådd
    quantity:
      property: interrow_cultivation_row_spacing
      unit: cm
      value: 24
      basis: For inter-row cultivation; separate harrowing layout is 12 cm.
  - id: stand
    kind: descriptive
    statement: The guide targets approximately 750 established plants per square metre, adjusting seed
      quantity for establishment and weed-harrowing losses.
    applicability:
      conditions: Historical 2004 Swedish organic oilseed-flax field guidance; current cultivar and local
        conditions require confirmation.
    evidence:
    - source_id: jv-flax-2004
      relation: supports
      locator: Page 11, prose below cultivar table
    quantity:
      property: desired_stand
      unit: plant/m2
      value: 750
      basis: Approximate final stand, not seeds per square metre.
  - id: temperature
    kind: descriptive
    statement: The guide associates rapid establishment with soil temperature around 8°C and warns against
      sowing into frozen ground.
    applicability:
      conditions: Historical 2004 Swedish organic oilseed-flax field guidance; current cultivar and local
        conditions require confirmation.
    evidence:
    - source_id: jv-flax-2004
      relation: supports
      locator: Page 11, Jordbearbetning och sådd
    quantity:
      property: establishment_soil_temperature
      unit: °C
      value: 8
      basis: Approximate condition in this account; not a universal germination minimum.
  - id: supplier-seedbed
    kind: recommendation
    statement: Svenska Foder recommends relatively shallow sowing in fine soil with good moisture.
    applicability:
      conditions: Swedish supplier guidance; numerical depth and revision unspecified.
    evidence:
    - source_id: svenska-foder-flax
      relation: supports
      locator: Odlingstips för Oljelin — Såbädd
---

# Swedish oilseed flax: establishment evidence

Use this regional evidence before choosing a [sowing method](../procedures/sow-flax.md). The government booklet explicitly belongs to the 2004 organic-cropping course binder. A recent search crawl is not a new edition.

<a id="depth"></a>
The Swedish organic guide gives a sowing depth of 1–2 cm in a fine, moist seedbed.[^jv-flax-2004]

<a id="rows"></a>
The guide pairs 12 cm rows with weed harrowing and 24 cm rows with inter-row cultivation.[^jv-flax-2004]

<a id="stand"></a>
The guide targets approximately 750 established plants per square metre, adjusting seed quantity for establishment and weed-harrowing losses.[^jv-flax-2004]

<a id="temperature"></a>
The guide associates rapid establishment with soil temperature around 8°C and warns against sowing into frozen ground.[^jv-flax-2004]

<a id="supplier-seedbed"></a>
Svenska Foder recommends relatively shallow sowing in fine soil with good moisture.[^svenska-foder-flax]

## Choosing an executable method

The row geometry depends on the weed-control equipment. It is not a menu of interchangeable densities: establish the intended final stand, seed-lot germination and expected field losses before calculating sowing quantity. The text's final stand is distinct from both NDSU's target and BBGP's one-seed-per-inch layout. No conversion is used to hide differences between those methods.

The supplier advice corroborates qualitative seedbed preparation but does not update or validate every historical numerical setting. Confirm the current named oilseed cultivar, local sowing window and soil conditions with regional guidance. The old cultivar list is not a current availability list. Home hand-weeding and container production need their own layout; the mechanical field layout alone does not establish them.

Inspect [care guidance](../procedures/care-for-flax.md) within its North Dakota/PNW scope rather than assuming it completes Swedish irrigation, nutrition or diagnosis. The [hand-harvest method](../procedures/harvest-flax.md) is also a separately scoped source route. Obtain local harvest/drying instructions before treating this as a full Swedish production package.

[Crop hub](../crops/flax.md) · [Sources](../sources/flax-research.md).


[^jv-flax-2004]: [Olof Bågenholm — Lin, in Jordbruksverket Ekologisk växtodling: Oljeväxter och Lin (2004), pages 9–14](https://www2.jordbruksverket.se/webdav/files/SJV/trycksaker/Pdf_ovrigt/p8_15_3.pdf).
[^svenska-foder-flax]: [Svenska Foder — Oljelin, cultivation tips (revision unspecified)](https://www.svenskafoder.se/vaxtodling/utsade/varutsade/oljelin/).

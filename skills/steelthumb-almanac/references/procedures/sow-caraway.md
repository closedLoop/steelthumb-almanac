---
type: Procedure
title: Sow biennial caraway
description: Direct sowing for a temperate seed crop; source-specific layout and unresolved establishment
  inputs retained.
status: draft
sources:
- id: rhs-herbs
  title: 'Herbs: growing — RHS'
  resource: https://www.rhs.org.uk/herbs/growing
- id: wcs-caraway
  title: Caraway HR1179 — West Coast Seeds
  resource: https://www.westcoastseeds.com/products/caraway
- id: umd-caraway
  title: Caraway — University of Maryland Extension, February 2023
  resource: https://extension.umd.edu/resource/caraway
- id: umd-herb-care
  title: Care of Herbs and Starting Herbs from Seed — UMD Extension, February 2023
  resource: https://extension.umd.edu/resource/care-herbs-and-starting-herbs-seed
- id: johnny-caraway
  title: Caraway — Key Growing Information, Johnny’s Selected Seeds
  resource: https://www.johnnyseeds.com/growers-library/herbs/caraway/caraway-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: For caraway, RHS recommends full sun and fertile, well-drained soil, including heavier
      soils.
    applicability:
      conditions: UK caraway garden guidance.
    evidence:
    - source_id: rhs-herbs
      relation: supports
      locator: Guide to growing herbs — Caraway
  - id: season
    kind: recommendation
    statement: Direct-sow in early autumn; for spring sowing, direct placement avoids disturbing the taproot.
    applicability:
      conditions: Canadian supplier HR1179 biennial caraway; cultivar unnamed.
    evidence:
    - source_id: wcs-caraway
      relation: supports
      locator: Timing
  - id: depth
    kind: recommendation
    statement: Sow caraway 5 mm–1 cm deep.
    applicability:
      conditions: Canadian supplier HR1179 biennial caraway; cultivar unnamed.
    evidence:
    - source_id: wcs-caraway
      relation: supports
      locator: Starting
    quantity:
      property: sowing_depth
      unit: mm
      min: 5
      max: 10
      basis: Metric supplier depth; 1 cm expressed as 10 mm.
  - id: spacing
    kind: recommendation
    statement: Thin to 8–12 inches between plants in rows 3 feet apart.
    applicability:
      conditions: Maryland home-garden guidance for biennial Carum carvi; not an annual-selection trial.
    evidence:
    - source_id: umd-caraway
      relation: supports
      locator: Culture
    quantity:
      property: plant_spacing
      unit: in
      min: 8
      max: 12
      basis: Maryland row-grown caraway; row distance retained separately.
  - id: seedbed
    kind: recommendation
    statement: Prepare a fine, slightly moistened seedbed; cover and firm seed, then water with a fine
      mist.
    applicability:
      conditions: Maryland general herb guidance, explicitly including biennial caraway; application to
        this seed crop is a disclosed synthesis.
    evidence:
    - source_id: umd-herb-care
      relation: supports
      locator: Sowing herb seeds
  - id: johnny-layout
    kind: recommendation
    statement: Johnny’s sows ¼ inch deep, one seed per inch, in 18-inch rows; thin to 4–8 inches.
    applicability:
      conditions: Johnny’s biennial Carum carvi supplier guidance; cultivar unspecified, separate from
        Maryland/WCS synthesis.
    evidence:
    - source_id: johnny-caraway
      relation: supports
      locator: Sowing
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Supplier direct-sown layout; sowing density and mature plant/row spacing retained separately.
  - id: johnny-emergence
    kind: recommendation
    statement: Johnny’s lists 10–14 days to germination without specifying temperature.
    applicability:
      conditions: Johnny’s biennial Carum carvi supplier guidance; cultivar unspecified, separate from
        Maryland/WCS synthesis.
    evidence:
    - source_id: johnny-caraway
      relation: supports
      locator: Days to germination
    quantity:
      property: germination_interval
      unit: day
      min: 10
      max: 14
      basis: Supplier expectation; temperature unspecified, not a failure deadline.
  relations:
  - predicate: applies_to
    target: /crops/caraway.md
---

# Sow biennial caraway

## Prepare

Obtain labeled biennial [caraway](../crops/caraway.md) planting seed and retain the lot, intended use and sowing date. Have a prepared bed, row markers and a fine watering rose. Confirm locally appropriate sowing timing and the packet's emergence/moisture instructions. This procedure combines UK site guidance, Canadian supplier depth and Maryland layout; it is an editorial home-garden route, not one tested protocol.

<a id="site"></a>
For caraway, RHS recommends full sun and fertile, well-drained soil, including heavier soils.[^rhs-herbs]

<a id="season"></a>
Direct-sow in early autumn; for spring sowing, direct placement avoids disturbing the taproot.[^wcs-caraway]

<a id="depth"></a>
Sow caraway 5 mm–1 cm deep.[^wcs-caraway]

<a id="spacing"></a>
Thin to 8–12 inches between plants in rows 3 feet apart.[^umd-caraway]

<a id="seedbed"></a>
Prepare a fine, slightly moistened seedbed; cover and firm seed, then water with a fine mist.[^umd-herb-care]

Use the depth claim when covering the seed. The supplier's rounded inch equivalents are not exact conversions. Its separate close spacing for root production is not adopted as the seed-crop layout. The Maryland row width is retained rather than silently converted into an intensive-bed spacing.

## Separate supplier layout

<a id="johnny-layout"></a>
Johnny’s sows ¼ inch deep, one seed per inch, in 18-inch rows; thin to 4–8 inches.[^johnny-caraway]

<a id="johnny-emergence"></a>
Johnny’s lists 10–14 days to germination without specifying temperature.[^johnny-caraway]

This alternative supplies a sowing density and emergence expectation, but differs materially from Maryland's row/plant layout. Choose the directions for the actual seed and site; do not average the spacings. Neither source establishes a universally optimal density. Confirm moisture and temperature instructions with the supplier before treating the interval as a diagnostic deadline.

## Follow-up and remaining inputs

Check that the seedbed does not crust or remain waterlogged, record emergence and thinning, and follow the actual seed packet for watering frequency. An emergence temperature remains unestablished; the separate supplier interval above has no defined temperature basis. If germination fails, check the lot, actual depth and moisture history before repeating; persistent failure needs supplier or extension diagnosis. The sources do not establish a rescue treatment.

The original regional synthesis still lacks sowing density; the supplier alternative supplies its own. Container depth/volume, number per pot and nutrient plan need further evidence. Field plant spacing does not supply those values. Continue with [care and seed harvest](care-and-harvest-caraway.md); see [source boundaries](../sources/caraway-research.md).


[^rhs-herbs]: [Herbs: growing — RHS](https://www.rhs.org.uk/herbs/growing).
[^wcs-caraway]: [Caraway HR1179 — West Coast Seeds](https://www.westcoastseeds.com/products/caraway).
[^umd-caraway]: [Caraway — University of Maryland Extension, February 2023](https://extension.umd.edu/resource/caraway).
[^umd-herb-care]: [Care of Herbs and Starting Herbs from Seed — UMD Extension, February 2023](https://extension.umd.edu/resource/care-herbs-and-starting-herbs-seed).

[^johnny-caraway]: [Caraway — Key Growing Information, Johnny’s Selected Seeds](https://www.johnnyseeds.com/growers-library/herbs/caraway/caraway-key-growing-information.html).

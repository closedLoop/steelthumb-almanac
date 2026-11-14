---
type: Crop
title: Stevia
description: Sweet-leaf crop with a supplier-scoped seed and annual transplant route.
status: draft
sources:
- id: rhs-stevia
  title: RHS — Stevia rebaudiana
  resource: https://www.rhs.org.uk/plants/109100/stevia-rebaudiana/details
- id: uky-stevia
  title: Cheryl Kaiser and Matt Ernst — Stevia, CCD-CP-55, August 2017, University of Kentucky
  resource: https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-055_stevia.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Stevia rebaudiana is a leaf crop in Asteraceae.
    applicability:
      conditions: Cultivated Stevia rebaudiana, not every species in the genus.
    evidence:
    - source_id: rhs-stevia
      relation: supports
      locator: Description; Botanical Details — Family
  - id: material
    kind: descriptive
    statement: Vegetatively propagated plants from a reliable source provide more consistent leaf-compound
      profiles than variable seed-grown material.
    applicability:
      conditions: Kentucky 2017 extension synthesis; underlying cited trials not independently inspected.
    evidence:
    - source_id: uky-stevia
      relation: supports
      locator: p. 2, Greenhouse-Grown Transplants; Field-Grown
  - id: products
    kind: descriptive
    statement: Whole leaves and crude leaf extracts are different products from purified rebaudioside-A
      ingredients.
    applicability:
      conditions: Kentucky 2017 extension synthesis; underlying cited trials not independently inspected.
    evidence:
    - source_id: uky-stevia
      relation: supports
      locator: p. 3, Harvest and storage
---

# Stevia

<a id="identity"></a>
Stevia rebaudiana is a leaf crop in Asteraceae.[^rhs-stevia]

<a id="material"></a>
Vegetatively propagated plants from a reliable source provide more consistent leaf-compound profiles than variable seed-grown material.[^uky-stevia]

<a id="products"></a>
Whole leaves and crude leaf extracts are different products from purified rebaudioside-A ingredients.[^uky-stevia]

Retain species, seed lot or clone, supplier and intended leaf product. Johnny’s item 2305 is sold under the species name; no named cultivar is inferred. Seed-grown plants need not have identical flavor or chemical composition. This collection does not identify wild plants, prescribe a medicinal use or assign a sugar-equivalence dose.

## Quick reference

| Decision | Supported route |
| --- | --- |
| Start | [Sow indoors](../procedures/start-stevia-from-seed.md), with germination uncertainty retained |
| Plant out | [After frost and with suitable warmth](../procedures/grow-stevia-transplants.md#timing) |
| Ground spacing | [Supplier spacing](../procedures/grow-stevia-transplants.md#spacing) |
| Pot | [Minimum width](../procedures/grow-stevia-transplants.md#pot); depth, volume and plant count unresolved |
| Light/water/feed | [Transplant care](../procedures/grow-stevia-transplants.md); avoid assuming a high-nitrogen feed improves leaf quality |
| Harvest | [Established-plant picking before flowering](../procedures/harvest-stevia-leaves.md#stage) |
| Failure | Germination checks and moisture/pest referral in the owning procedures |

This initial route treats stevia as an annual. Perennial overwintering, named clones, Paraguay and other regional production methods, full container geometry, hydroponics/aquaponics/aeroponics and validated drying/extraction remain open. A leaf harvest is not evidence of a standardized commercial sweetener or a health benefit. [Source audit](../sources/stevia-research.md).


[^rhs-stevia]: [RHS — Stevia rebaudiana](https://www.rhs.org.uk/plants/109100/stevia-rebaudiana/details).
[^uky-stevia]: [Cheryl Kaiser and Matt Ernst — Stevia, CCD-CP-55, August 2017, University of Kentucky](https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-055_stevia.pdf).

## Ontario annual branch

[Single whole-crop harvest](../procedures/harvest-stevia-ontario-annual.md) and [regional evidence decisions](../guides/stevia-regional-evidence.md) distinguish annual production and local pest observations from selective leaf picking. [Ontario source limits](../sources/ontario-stevia-research.md).

## Hydroponic research

An [ebb-and-flow study](../systems/stevia-ebb-and-flow.md) documents controlled cultivation, with an [evidence review](../guides/stevia-hydroponic-evidence.md) retaining missing operational inputs and conflicting result descriptions. It does not yet supply a complete hydroponic procedure. [Source audit](../sources/stevia-hydroponic-research.md).

The [Taiwan recirculating trial](../guides/stevia-recirculating-trial.md) adds reported solution pH/EC and identifies changing light exposure and stand density. These settings do not fill another study's missing methods without testing the combination.

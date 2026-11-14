---
type: Procedure
title: Root aibika cuttings in potting mix
description: Supplier-specific nursery propagation with final-site and rooting-readiness gaps.
status: draft
sources:
- id: greenharvest-aibika
  title: Green Harvest — Aibika Growing Information; publication date unspecified, inspected September
    28, 2026
  resource: https://greenharvest.com.au/blogs/growing-information/aibika-growing-information
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: warmth
    kind: recommendation
    statement: Take cuttings when soil temperature is at least 25 °C under Green Harvest’s guidance.
    applicability:
      conditions: Green Harvest Australian supplier guidance for aibika cuttings; cultivar unnamed, not
        a tested global optimum.
    evidence:
    - source_id: greenharvest-aibika
      relation: supports
      locator: Planting details — Recommended Planting Time
    quantity:
      property: minimum_soil_temperature
      unit: degC
      value: 25
      basis: Supplier timing threshold, not ambient temperature or a frost-hardiness claim.
  - id: cutting
    kind: recommendation
    statement: Use cuttings 10–20 cm long for the supplier’s potting-mix route.
    applicability:
      conditions: Green Harvest Australian supplier guidance for aibika cuttings; cultivar unnamed, not
        a tested global optimum.
    evidence:
    - source_id: greenharvest-aibika
      relation: supports
      locator: Planting details — Planting Depth
    quantity:
      property: cutting_length
      unit: cm
      min: 10
      max: 20
      basis: Supplier nursery cuttings, distinct from longer direct-field material.
  - id: placement
    kind: recommendation
    statement: Bury half of each cutting in potting mix and keep the mix moist.
    applicability:
      conditions: Green Harvest Australian supplier guidance for aibika cuttings; cultivar unnamed, not
        a tested global optimum.
    evidence:
    - source_id: greenharvest-aibika
      relation: supports
      locator: Planting details — Planting Depth
    quantity:
      property: buried_fraction
      unit: fraction
      value: 0.5
      basis: Fraction of cutting length in potting mix; no fixed centimetre depth.
  - id: site
    kind: recommendation
    statement: Provide full sun or partial shade, ample water and fertile mulched soil for growing plants.
    applicability:
      conditions: Green Harvest Australian supplier guidance for aibika cuttings; cultivar unnamed, not
        a tested global optimum.
    evidence:
    - source_id: greenharvest-aibika
      relation: supports
      locator: Plant Description
  - id: spacing
    kind: recommendation
    statement: Green Harvest specifies 60 cm between plants.
    applicability:
      conditions: Green Harvest Australian supplier guidance for aibika cuttings; cultivar unnamed, not
        a tested global optimum.
    evidence:
    - source_id: greenharvest-aibika
      relation: supports
      locator: Planting details — Spacing
    quantity:
      property: plant_spacing
      unit: cm
      value: 60
      basis: Supplier plant interval; no separate row width or mature container volume.
  relations:
  - predicate: applies_to
    target: /crops/aibika.md
---

# Root aibika cuttings in potting mix

Use this task for identified cultivated [aibika](../crops/aibika.md) planting stock. It ends with observation of establishment; the source does not provide a measured rooting-success rate. Retain supplier and plant identity. Obtain cuttings, potting mix, a suitable nursery container and a soil-temperature measurement before starting. Exact nursery dimensions and cutting-node requirements remain unspecified in this supplier source.

## Prepare and place

<a id="warmth"></a>
Take cuttings when soil temperature is at least 25 °C under Green Harvest’s guidance.[^greenharvest-aibika]

<a id="cutting"></a>
Use cuttings 10–20 cm long for the supplier’s potting-mix route.[^greenharvest-aibika]

<a id="placement"></a>
Bury half of each cutting in potting mix and keep the mix moist.[^greenharvest-aibika]

Editorial implementation: label each cutting and record placement date, measured soil temperature and its initial condition. Do not substitute a short warm-air forecast for a soil reading. Keep the source’s moist-medium instruction as the care target; it supplies no fixed irrigation volume or frequency.

## Plan the final position

<a id="site"></a>
Provide full sun or partial shade, ample water and fertile mulched soil for growing plants.[^greenharvest-aibika]

<a id="spacing"></a>
Green Harvest specifies 60 cm between plants.[^greenharvest-aibika]

The supplier does not specify when a cutting is sufficiently rooted for transplanting, rootball handling, final planting depth or a fertilizer rate. Obtain those inputs before treating this nursery task as a complete field-establishment route. A spacing interval does not determine pot size. The longer direct-field cuttings in the [PROSEA source notes](../sources/aibika-research.md) are a separate practice, not values to average with this nursery branch.

## Check establishment

Editorial observation plan: distinguish no new growth from growth followed by decline. Record medium moisture, measured temperature, visible stem damage and the sequence of changes. New shoots alone are not documented rooting-readiness criteria in this source. Refer failed cuttings to the supplier with those records before changing hormones, fertilizer or media; no rescue chemical or diagnostic certainty is supported here. Compare the condition of replacement material under the corrected, documented conditions.

After final establishment is separately resolved, use the [young-tip harvest task](harvest-aibika-tips.md). This link joins two sources editorially; it is not a trial of a combined protocol.


[^greenharvest-aibika]: [Green Harvest — Aibika Growing Information; publication date unspecified, inspected September 28, 2026](https://greenharvest.com.au/blogs/growing-information/aibika-growing-information).

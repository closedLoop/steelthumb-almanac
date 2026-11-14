---
type: Procedure
title: 'Grow yardlong beans: Singapore soil and container branch'
description: Direct-sowing layout and tropical care, with packet depth and product dose required.
status: draft
sources:
- id: sg-long
  title: GardeningSG — Long Bean, 19 July 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/long-bean/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sun
    kind: recommendation
    statement: Select a site with at least 6 hours of direct sunlight daily.
    applicability:
      conditions: Singapore GardeningSG long-bean soil or container guidance; named cultivar unspecified.
    evidence:
    - source_id: sg-long
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: minimum_direct_sunlight
      unit: h/day
      value: 6
      basis: Preferred Singapore site; not a universal indoor light integral.
  - id: medium
    kind: recommendation
    statement: Use loamy soil with a rooting depth of at least 30 cm in pots, or grow in ground.
    applicability:
      conditions: Singapore GardeningSG long-bean soil or container guidance; named cultivar unspecified.
    evidence:
    - source_id: sg-long
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: minimum_container_rooting_depth
      unit: cm
      value: 30
      basis: Loamy soil depth; no container width or volume stated.
  - id: spacing
    kind: recommendation
    statement: Direct sow into pots or ground about 15–30 cm apart.
    applicability:
      conditions: Singapore GardeningSG long-bean soil or container guidance; named cultivar unspecified.
    evidence:
    - source_id: sg-long
      relation: supports
      locator: Sowing seeds
    quantity:
      property: sowing_spacing
      unit: cm
      min: 15
      max: 30
      basis: Singapore direct-sowing positions; not Florida bed spacing.
  - id: feed
    kind: descriptive
    statement: GardeningSG advises a high-potassium and phosphorus fertilizer monthly after the first
      flower.
    applicability:
      conditions: Singapore GardeningSG long-bean soil or container guidance; named cultivar unspecified.
    evidence:
    - source_id: sg-long
      relation: supports
      locator: Growing, fertilising paragraph
    quantity:
      property: feeding_interval
      unit: month
      value: 1
      basis: After first flower; selected product dose not specified by this source.
  relations:
  - predicate: applies_to
    target: /crops/yardlong-bean.md
---

# Grow yardlong beans: Singapore soil and container branch

Prepare labeled long-bean seed, a drained bed or pot, loamy medium, water and a tall sturdy trellis. Before sowing obtain the packet's depth and final plant spacing, and before feeding obtain a suitable product rate. The crop page does not establish numeric sowing depth; the generic linked seed guide also lacks a crop-specific value. Do not silently substitute Florida settings.

<a id="sun"></a>
Select a site with at least 6 hours of direct sunlight daily.[^sg-long]

<a id="medium"></a>
Use loamy soil with a rooting depth of at least 30 cm in pots, or grow in ground.[^sg-long]

<a id="spacing"></a>
Direct sow into pots or ground about 15–30 cm apart.[^sg-long]

<a id="feed"></a>
GardeningSG advises a high-potassium and phosphorus fertilizer monthly after the first flower.[^sg-long]

Mark planting positions using the supported spacing and actual container footprint; the resulting count is an editorial layout, not an optimum supported by a trial. Ensure drainage and trellis stability before sowing. GardeningSG calls for light daily watering until the soil is damp during establishment; adjust to actual moisture and rain rather than continuing into waterlogging.[^sg-long] Record emergence and any seedling loss; contact the supplier with seed-lot and moisture records if emergence fails.

The source recommends regular watering, mulch, a tall sturdy trellis and removal of dead leaves/vines for light and ventilation.[^sg-long] Follow [care and diagnosis](care-for-yardlong-bean.md) and [pod harvest](harvest-yardlong-bean-pods.md); their cross-regional diagnostic/hand-action additions are labeled editorial synthesis. No optimal fertilizer concentration, pot width, support anchorage, fixed irrigation volume or fabric stability is established here. This is a route with explicit packet/product/site inputs, not a complete universal container recipe. [Crop hub](../crops/yardlong-bean.md).


[^sg-long]: [GardeningSG — Long Bean, 19 July 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/long-bean/).

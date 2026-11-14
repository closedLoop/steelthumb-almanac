---
type: Procedure
title: Care for hyacinth bean
description: Support and site care with preliminary flowering and plant-health checks.
status: draft
sources:
- id: nc-lablab
  title: NC State Extension Plant Toolbox — Lablab purpureus, undated
  resource: https://plants.ces.ncsu.edu/plants/lablab-purpureus/common-name/lablab/
- id: tnau-lablab
  title: Tamil Nadu Agricultural University — Lab lab, updated December 2022
  resource: https://agritech.tnau.ac.in/horticulture/horti_vegetables_lab%20lab.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: NC State recommends sun, moist well-drained soil and a sturdy trellis for climbing hyacinth
      bean.
    applicability:
      conditions: Climbing garden plants, not a support requirement for bush cultivars.
    evidence:
    - source_id: nc-lablab
      relation: supports
      locator: Description
  - id: pandal-support
    kind: recommendation
    statement: TNAU trains climbing vines up stakes onto a pandal 2 m high.
    applicability:
      conditions: Tamil Nadu pandal branch; structural load capacity is not specified.
    evidence:
    - source_id: tnau-lablab
      relation: supports
      locator: After cultivation
    quantity:
      property: pandal_height
      unit: m
      value: 2
      basis: Regional support height, not minimum container height.
  - id: weeds
    kind: recommendation
    statement: TNAU advises hoeing and weeding when needed.
    applicability:
      conditions: Soil-grown lablab; no herbicide instruction adopted.
    evidence:
    - source_id: tnau-lablab
      relation: supports
      locator: After cultivation
  relations:
  - predicate: applies_to
    target: /crops/hyacinth-bean.md
---

# Care for hyacinth bean

Use the chosen establishment branch, seed identity and local growing conditions. Inspect the plant and root zone before changing care.

<a id="site"></a>
NC State recommends sun, moist well-drained soil and a sturdy trellis for climbing hyacinth bean.[^nc-lablab]

<a id="pandal-support"></a>
TNAU trains climbing vines up stakes onto a pandal 2 m high.[^tnau-lablab]

<a id="weeds"></a>
TNAU advises hoeing and weeding when needed.[^tnau-lablab]

Editorial routine: inspect soil moisture, irrigation/rainfall and drainage, then adjust watering to maintain the stated site condition. Inspect attachments as the vine grows and guide growth onto the support. Neither an irrigation volume nor a universal watering interval is established here. Soil fertility and product-specific inputs still require local evidence.

<a id="investigate"></a>
## Investigate and follow up

Distinguish a vigorous plant that has not flowered from one that flowers but sets few pods. For the first, check seed identity, sowing date, local season and the [daylength-selection evidence](../crops/hyacinth-bean.md#singapore-selection); daylength is a candidate explanation, not a diagnosis from appearance. For the second, record flowering dates, weather, root-zone condition and visible damage before seeking local crop advice. Check subsequent flowers and pods after any change.

Record holes/feeding damage separately from leaf discoloration or surface growth; photograph affected and unaffected plants and seek identification before treatment. The source lists do not provide an inspected diagnostic key or current locally applicable pesticide program. No chemical treatment or nutrient cure follows automatically from these observations.

This is a preliminary investigation workflow, not complete pest/disease diagnosis. [Harvest](harvest-hyacinth-bean-pods.md) · [Crop](../crops/hyacinth-bean.md) · [Source limitations](../sources/hyacinth-bean-research.md).


[^nc-lablab]: [NC State Extension Plant Toolbox — Lablab purpureus, undated](https://plants.ces.ncsu.edu/plants/lablab-purpureus/common-name/lablab/).
[^tnau-lablab]: [Tamil Nadu Agricultural University — Lab lab, updated December 2022](https://agritech.tnau.ac.in/horticulture/horti_vegetables_lab%20lab.html).

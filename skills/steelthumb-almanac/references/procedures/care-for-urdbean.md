---
type: Procedure
title: Care for urdbean
description: Moisture and non-herbicide weed management with diagnostic limits.
status: draft
sources:
- id: tnau-urd
  title: Tamil Nadu Agricultural University — Blackgram crop production, undated
  resource: https://agritech.tnau.ac.in/CropProduction/Pulses/pulses_blackgram.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Prioritize moisture at flowering and pod formation; avoid standing water throughout growth.
    applicability:
      conditions: Tamil Nadu soil-grown blackgram; no universal irrigation interval.
    evidence:
    - source_id: tnau-urd
      relation: supports
      locator: Water Management
  - id: weeds
    kind: recommendation
    statement: Without herbicides, TNAU schedules hand weeding at 15 and 30 days after sowing.
    applicability:
      conditions: Regional non-herbicide branch.
    evidence:
    - source_id: tnau-urd
      relation: supports
      locator: Weed Management
    quantity:
      property: first_hand_weeding
      unit: day
      value: 15
      basis: After sowing; second operation at day 30 retained in statement.
  relations:
  - predicate: applies_to
    target: /crops/urdbean.md
---

# Care for urdbean

Start with the actual cultivar, production system, sowing date and soil/amendment record. Inspect plants and the root zone before deciding what to change.

<a id="water"></a>
Prioritize moisture at flowering and pod formation; avoid standing water throughout growth.[^tnau-urd]

<a id="weeds"></a>
Without herbicides, TNAU schedules hand weeding at 15 and 30 days after sowing.[^tnau-urd]

Editorial investigation: for weak growth or poor pod set, distinguish a dry root zone from persistent saturation and record the crop stage, rainfall and irrigation history. Inspect for visible insects, leaf patterns, stem damage and differences between affected and unaffected patches. These observations organize a referral; this page does not diagnose yellow mosaic, nutrient deficiency or root disease from colour alone.

Resolve recurring damage with local crop-health advice. Record proposed action separately from observation, then inspect subsequent growth and pods. No automatic foliar nutrient, growth regulator or pesticide treatment is established. Soil-specific fertility and product-specific microbial treatment remain inputs requiring evidence. Continue [harvest](harvest-urdbean.md); [crop](../crops/urdbean.md).


[^tnau-urd]: [Tamil Nadu Agricultural University — Blackgram crop production, undated](https://agritech.tnau.ac.in/CropProduction/Pulses/pulses_blackgram.html).

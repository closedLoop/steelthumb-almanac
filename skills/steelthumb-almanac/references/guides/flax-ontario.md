---
type: Guide
title: 'Ontario flax: field establishment and harvest cues'
description: Scoped Ontario field settings with distinct swathing and combining endpoints.
status: draft
sources:
- id: ontario-pub811-flax
  title: Ontario Ministry of Agriculture, Food and Rural Affairs — Agronomy Guide for Field Crops, chapter
    7, Flax, pp. 177–178 (2022-hosted PDF)
  resource: https://www.ontario.ca/files/2022-10/omafra-agronomy-guide-for-field-crops-chapter-7-en-2022-10-13.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: drilled-rows
    kind: descriptive
    statement: Ontario’s guide places drilled flax rows 15–20 cm apart.
    applicability:
      conditions: Ontario field-scale oilseed flax; historical guide hosted in 2022, not a container or
        soilless protocol.
    evidence:
    - source_id: ontario-pub811-flax
      relation: supports
      locator: Printed page 177, Planting
    quantity:
      property: row_spacing
      unit: cm
      min: 15
      max: 20
      basis: Drilled field rows.
  - id: depth-limit
    kind: descriptive
    statement: The guide limits sowing depth to 2.5 cm where spring soil moisture is adequate; deeper
      planting can delay emergence in cool, wet conditions.
    applicability:
      conditions: Ontario field-scale oilseed flax; historical guide hosted in 2022, not a container or
        soilless protocol.
    evidence:
    - source_id: ontario-pub811-flax
      relation: supports
      locator: Printed page 177, Planting
    quantity:
      property: maximum_sowing_depth
      unit: cm
      value: 2.5
      basis: Maximum under the stated spring-moisture assumption.
  - id: mass-seed-rate
    kind: descriptive
    statement: Its field seed rate is 35–50 kg/ha; rates above 50 kg/ha combined with high nitrogen can
      increase lodging.
    applicability:
      conditions: Ontario field-scale oilseed flax; historical guide hosted in 2022, not a container or
        soilless protocol.
    evidence:
    - source_id: ontario-pub811-flax
      relation: supports
      locator: Printed page 177, Planting
    quantity:
      property: seed_mass_per_area
      unit: kg/ha
      min: 35
      max: 50
      basis: Mass of seed sown, not final plant density.
  - id: swathing-cue
    kind: descriptive
    statement: For swathing before combining, the guide uses approximately 90% leaf fall and dark-brown
      seeds.
    applicability:
      conditions: Ontario field-scale oilseed flax; historical guide hosted in 2022, not a container or
        soilless protocol.
    evidence:
    - source_id: ontario-pub811-flax
      relation: supports
      locator: Printed page 178, Swathing
    quantity:
      property: leaf_fall_at_swathing
      unit: '%'
      value: 90
      basis: Approximate proportion of leaves fallen; not proportion of brown bolls.
  - id: combine-cue
    kind: descriptive
    statement: For combining, it calls for dry straw and seeds that rattle within the bolls.
    applicability:
      conditions: Ontario field-scale oilseed flax; historical guide hosted in 2022, not a container or
        soilless protocol.
    evidence:
    - source_id: ontario-pub811-flax
      relation: supports
      locator: Printed page 178, continuation of Swathing
---

# Ontario flax: field establishment and harvest cues

This guide records a field-production package. Choose oilseed planting material before applying it; obtain current local cultivar and season advice. The linked PDF is hosted in a 2022 directory; that path alone does not establish its original publication date or currency.

<a id="drilled-rows"></a>
Ontario’s guide places drilled flax rows 15–20 cm apart.[^ontario-pub811-flax]

<a id="depth-limit"></a>
The guide limits sowing depth to 2.5 cm where spring soil moisture is adequate; deeper planting can delay emergence in cool, wet conditions.[^ontario-pub811-flax]

<a id="mass-seed-rate"></a>
Its field seed rate is 35–50 kg/ha; rates above 50 kg/ha combined with high nitrogen can increase lodging.[^ontario-pub811-flax]

<a id="swathing-cue"></a>
For swathing before combining, the guide uses approximately 90% leaf fall and dark-brown seeds.[^ontario-pub811-flax]

<a id="combine-cue"></a>
For combining, it calls for dry straw and seeds that rattle within the bolls.[^ontario-pub811-flax]

## Applying the evidence

Do not convert seed mass to a plant count without seed-lot mass, germination and anticipated establishment losses. The row interval is not within-row spacing. Record planting depth and subsequent emergence separately; a maximum depth is not an instruction to plant every seed at that depth.

Keep the two harvest endpoints separate. Leaf fall is not interchangeable with the brown-boll proportion in the [North Dakota harvest guidance](../procedures/harvest-flax.md). This source concerns swathing and combining; the linked Pacific Northwest hand-cutting and threshing route remains an adaptation requiring local evaluation in Ontario.

The PDF's storage percentage lacks an explicit wet/dry basis and calibrated measurement method in the inspected passage. This guide therefore supplies no numerical storage target. Current cultivar selection, weather-based sowing decisions, soil-test nutrition, irrigation, small-scale threshing and measured food-seed storage remain open. No container, hydroponic, aeroponic or aquaponic recipe is inferred.

[Crop hub](../crops/flax.md) · [Sowing procedure](../procedures/sow-flax.md) · [Care and investigation](../procedures/care-for-flax.md) · [Source inspection](../sources/flax-research.md).


[^ontario-pub811-flax]: [Ontario Ministry of Agriculture, Food and Rural Affairs — Agronomy Guide for Field Crops, chapter 7, Flax, pp. 177–178 (2022-hosted PDF)](https://www.ontario.ca/files/2022-10/omafra-agronomy-guide-for-field-crops-chapter-7-en-2022-10-13.pdf).

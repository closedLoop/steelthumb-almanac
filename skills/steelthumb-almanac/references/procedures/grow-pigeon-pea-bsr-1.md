---
type: Procedure
title: Grow BSR 1 pigeon pea in a Tamil Nadu garden
description: Named perennial garden establishment, with missing depth and product grade kept as inputs.
status: draft
sources:
- id: tnau-redgram
  title: 'Tamil Nadu Agricultural University — Crop Production: Pulses: Redgram, undated'
  resource: https://agritech.tnau.ac.in/agriculture/CropProduction/Pulses/pulses_redgram.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: descriptive
    statement: TNAU specifies June–July planting for its perennial BSR 1 branch.
    applicability:
      conditions: TNAU BSR 1 perennial kitchen-garden branch in Tamil Nadu; in-ground pits, not containers.
    evidence:
    - source_id: tnau-redgram
      relation: supports
      locator: PERENNIAL REDGRAM, Season
  - id: pits
    kind: recommendation
    statement: Space garden pits 90 cm apart and fill with soil mixed with well-decomposed manure or compost.
    applicability:
      conditions: TNAU BSR 1 perennial kitchen-garden branch in Tamil Nadu; in-ground pits, not containers.
    evidence:
    - source_id: tnau-redgram
      relation: supports
      locator: PERENNIAL REDGRAM, Pit Size
    quantity:
      property: pit_spacing
      unit: cm
      value: 90
      basis: Garden branch; not the separate bund-spacing instruction.
  - id: sow
    kind: recommendation
    statement: Sow two or three seeds per pit and water; retain one plant once seedlings reach six inches
      tall.
    applicability:
      conditions: TNAU BSR 1 perennial kitchen-garden branch in Tamil Nadu; in-ground pits, not containers.
    evidence:
    - source_id: tnau-redgram
      relation: supports
      locator: PERENNIAL REDGRAM, Planting methods
    quantity:
      property: thinning_plant_height
      unit: in
      value: 6
      basis: Retain one plant per pit; source gives no numerical pit or sowing depth.
  - id: water
    kind: recommendation
    statement: Irrigate BSR 1 according to need in this garden route.
    applicability:
      conditions: TNAU BSR 1 perennial kitchen-garden branch in Tamil Nadu; in-ground pits, not containers.
    evidence:
    - source_id: tnau-redgram
      relation: supports
      locator: PERENNIAL REDGRAM, Irrigation
  relations:
  - predicate: applies_to
    target: /cultivars/pigeon-pea-bsr-1.md
  - predicate: applies_to
    target: /crops/pigeon-pea.md
---

# Grow BSR 1 pigeon pea in a Tamil Nadu garden

Use labeled [BSR 1 seed](../cultivars/pigeon-pea-bsr-1.md), a drained sunny in-ground site, compost/manure, water and local planting advice. Confirm the actual sowing depth and nutrient plan with the seed supplier or extension before planting. No pot size or local winter survival is established by this branch.

<a id="season"></a>
TNAU specifies June–July planting for its perennial BSR 1 branch.[^tnau-redgram]

<a id="pits"></a>
Space garden pits 90 cm apart and fill with soil mixed with well-decomposed manure or compost.[^tnau-redgram]

<a id="sow"></a>
Sow two or three seeds per pit and water; retain one plant once seedlings reach six inches tall.[^tnau-redgram]

<a id="water"></a>
Irrigate BSR 1 according to need in this garden route.[^tnau-redgram]

TNAU supplies a per-pit urea and superphosphate example, but does not identify the superphosphate grade in this section; this page does not convert it into a nutrient dose. Obtain soil-based local advice and the actual product label. Do not borrow the field-transplanting bag size as a permanent growing container: nursery and mature-plant systems are different tasks.

Editorial follow-up: inspect emergence, retain the strongest plant when at the source's stage, and monitor root-zone moisture through flowering and pod filling without leaving stagnant water. The general TNAU water-management section warns against stagnation.[^tnau-redgram] Use [care and symptom checks](care-for-pigeon-pea.md), recognizing that its Kenyan diagnostic material is an editorial addition, not a BSR 1 trial. Harvest [green peas](harvest-green-pigeon-peas.md) or [dry grain](harvest-dry-pigeon-peas.md) according to purpose; those physical actions are cross-regional guidance.

The source leaves pruning severity after harvest unspecified. Obtain a BSR 1 regrowth instruction before making a ratoon cut; no cut height is invented. [Crop hub](../crops/pigeon-pea.md) · [Source boundaries](../sources/pigeon-pea-research.md).


[^tnau-redgram]: [Tamil Nadu Agricultural University — Crop Production: Pulses: Redgram, undated](https://agritech.tnau.ac.in/agriculture/CropProduction/Pulses/pulses_redgram.html).

---
type: Procedure
title: Plant turmeric rhizomes
description: Florida container and separate Tamil Nadu field establishment branches.
status: draft
sources:
- id: iisr-turmeric
  title: 'ICAR-IISR — Turmeric: Good Agricultural Practices, September 2019'
  resource: https://spices.res.in/storage/app/public/pdfs/TURMERIC/1ENG.pdf
- id: uf-turmeric
  title: Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374
  resource: https://ask.ifas.ufl.edu/publication/EP638
- id: tnau-turmeric
  title: TNAU Agritech — Turmeric crop guidance
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_turmeric.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Use healthy, disease-free rhizomes for planting.
    applicability:
      conditions: Turmeric planting-stock selection.
    evidence:
    - source_id: iisr-turmeric
      relation: supports
      locator: PDF page 6, Seed rate
  - id: presprout
    kind: recommendation
    statement: Presprout on humid medium near 82°F; avoid temperatures above 86°F and excess wetness.
    applicability:
      conditions: Curcuma longa rhizome production; Florida UF/IFAS container guidance.
    evidence:
    - source_id: uf-turmeric
      relation: supports
      locator: Pre-sprouting can provide an early start
    quantity:
      property: presprouting_medium_temperature
      unit: degF
      value: 82
      basis: Approximate medium temperature; separate upper warning retained.
  - id: season
    kind: recommendation
    statement: Plant in spring when average soil exceeds 70°F and nighttime soil does not fall below 50°F.
    applicability:
      conditions: Curcuma longa rhizome production; Florida UF/IFAS container guidance.
    evidence:
    - source_id: uf-turmeric
      relation: supports
      locator: Planting, Soil, and Irrigation
    quantity:
      property: average_soil_temperature_threshold
      unit: degF
      value: 70
      basis: Average must exceed this; retain night condition.
  - id: container
    kind: recommendation
    statement: Plant three rhizomes per 15-US-gallon container in 8 inches of coarse, draining, water-retentive
      medium.
    applicability:
      conditions: Curcuma longa rhizome production; Florida UF/IFAS container guidance.
    evidence:
    - source_id: uf-turmeric
      relation: supports
      locator: Planting, Soil, and Irrigation, container paragraphs
    quantity:
      property: container_volume
      unit: US gal
      value: 15
      basis: Three rhizomes; 8 inches refers to medium depth.
  - id: pot-depth
    kind: recommendation
    statement: Plant container rhizomes about 2 inches deep.
    applicability:
      conditions: Curcuma longa rhizome production; Florida UF/IFAS container guidance.
    evidence:
    - source_id: uf-turmeric
      relation: supports
      locator: Planting, Soil, and Irrigation, opening
    quantity:
      property: planting_depth
      unit: in
      value: 2
      basis: Rhizome stock, not tissue-culture crown.
  - id: field-depth
    kind: recommendation
    statement: TNAU specifies 25–30 g rhizomes, 4 cm planting depth and 45 × 15 cm spacing.
    applicability:
      conditions: Turmeric field production in Tamil Nadu; local soil, season and cultivar selection required.
    evidence:
    - source_id: tnau-turmeric
      relation: supports
      locator: Spacing
    quantity:
      property: planting_depth
      unit: cm
      value: 4
      basis: Field branch; stock mass and row/plant spacing retained separately in statement.
  - id: field-season
    kind: recommendation
    statement: TNAU places turmeric planting in May–June in friable, well-drained red loam.
    applicability:
      conditions: Turmeric field production in Tamil Nadu; local soil, season and cultivar selection required.
    evidence:
    - source_id: tnau-turmeric
      relation: supports
      locator: Soil and climate; Season
  relations:
  - predicate: applies_to
    target: /crops/turmeric.md
---

# Plant turmeric rhizomes

Choose one branch and record planting purpose, cultivar/stock identity and site. The container branch needs a draining nursery container, fresh medium, a thermometer, water and prepared rhizome stock with viable buds. Obtain prepared planting pieces and handling instructions from the supplier; a cutting or chemical seed-treatment protocol is not supplied here.

## Container branch

<a id="stock"></a>
Use healthy, disease-free rhizomes for planting.[^iisr-turmeric]

<a id="presprout"></a>
Presprout on humid medium near 82°F; avoid temperatures above 86°F and excess wetness.[^uf-turmeric]

<a id="season"></a>
Plant in spring when average soil exceeds 70°F and nighttime soil does not fall below 50°F.[^uf-turmeric]

<a id="container"></a>
Plant three rhizomes per 15-US-gallon container in 8 inches of coarse, draining, water-retentive medium.[^uf-turmeric]

<a id="pot-depth"></a>
Plant container rhizomes about 2 inches deep.[^uf-turmeric]

Protect emerging roots and shoots when moving presprouted pieces. Record sprouting and final planting dates separately; no uniform emergence date is promised. Begin the [active-growth care task](care-for-turmeric.md) and inspect stock condition if emergence fails rather than assuming more water is required.

## Tamil Nadu field branch

<a id="field-depth"></a>
TNAU specifies 25–30 g rhizomes, 4 cm planting depth and 45 × 15 cm spacing.[^tnau-turmeric]

<a id="field-season"></a>
TNAU places turmeric planting in May–June in friable, well-drained red loam.[^tnau-turmeric]

The field branch needs a local soil-test-based fertility and irrigation plan before use. It does not inherit the container feed concentration. The [production guide](../guides/turmeric-production-boundaries.md) describes other Indian regional evidence without combining incompatible layouts. Applying either branch to another climate or a fabric bag remains an adaptation.

[Crop hub](../crops/turmeric.md) · [Source scope](../sources/turmeric-research.md).


[^iisr-turmeric]: [ICAR-IISR — Turmeric: Good Agricultural Practices, September 2019](https://spices.res.in/storage/app/public/pdfs/TURMERIC/1ENG.pdf).
[^uf-turmeric]: [Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374](https://ask.ifas.ufl.edu/publication/EP638).
[^tnau-turmeric]: [TNAU Agritech — Turmeric crop guidance](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_turmeric.html).

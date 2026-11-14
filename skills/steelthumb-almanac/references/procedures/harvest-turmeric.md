---
type: Procedure
title: Harvest turmeric rhizomes
description: Recognize maturity, lift and clean rhizomes, then select their intended use.
status: draft
sources:
- id: tnau-turmeric
  title: TNAU Agritech — Turmeric crop guidance
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_turmeric.html
- id: uf-turmeric
  title: Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374
  resource: https://ask.ifas.ufl.edu/publication/EP638
- id: iisr-turmeric
  title: 'ICAR-IISR — Turmeric: Good Agricultural Practices, September 2019'
  resource: https://spices.res.in/storage/app/public/pdfs/TURMERIC/1ENG.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: recommendation
    statement: TNAU describes lodging, yellowing and drying as maturity signs; lift rhizomes with a spade
      or digging fork.
    applicability:
      conditions: Turmeric field production in Tamil Nadu; local soil, season and cultivar selection required.
    evidence:
    - source_id: tnau-turmeric
      relation: supports
      locator: Harvest
  - id: wash
    kind: recommendation
    statement: After lifting, wash off soil and trim stems and roots.
    applicability:
      conditions: Curcuma longa rhizome production; Florida UF/IFAS container guidance.
    evidence:
    - source_id: uf-turmeric
      relation: supports
      locator: Harvest and Postharvest Handling
  - id: indian-duration
    kind: recommendation
    statement: ICAR-IISR gives a general harvest window of 7–9 months, depending on variety and sowing
      time.
    applicability:
      conditions: Indian turmeric production; named cultivar durations may differ.
    evidence:
    - source_id: iisr-turmeric
      relation: supports
      locator: PDF page 19, Harvest and post harvest management
    quantity:
      property: general_crop_duration
      unit: month
      min: 7
      max: 9
      basis: Regional expectation, not an endpoint based solely on elapsed time.
  relations:
  - predicate: applies_to
    target: /crops/turmeric.md
---

# Harvest turmeric rhizomes

Have a digging tool, clean trimming tool, washing water and a clean shaded handling area. Identify which plants are intended for food and which will supply planting stock; postharvest treatments must follow the intended purpose.

<a id="maturity"></a>
TNAU describes lodging, yellowing and drying as maturity signs; lift rhizomes with a spade or digging fork.[^tnau-turmeric]

<a id="wash"></a>
After lifting, wash off soil and trim stems and roots.[^uf-turmeric]

<a id="indian-duration"></a>
ICAR-IISR gives a general harvest window of 7–9 months, depending on variety and sowing time.[^iisr-turmeric]

For a container, freeing the medium and supporting the rhizome mass before lifting is an editorial adaptation of the soil harvest action. Record cultivar, both planting dates if presprouted, rhizome condition and harvested mass if measured. Premature decline requires the [care investigation](care-for-turmeric.md); a calendar or yellow leaves alone cannot establish a sound mature crop.

This task ends at cleaned fresh rhizomes. Select fresh culinary use or a separately researched dried-spice process; do not treat the ginger storage page as turmeric storage evidence. The [production guide](../guides/turmeric-production-boundaries.md) distinguishes drying from retaining viable planting stock. No storage-life, shelf-stability or yield guarantee is supplied.

[Crop hub](../crops/turmeric.md) · [Suvarna duration](../cultivars/turmeric-suvarna.md).


[^tnau-turmeric]: [TNAU Agritech — Turmeric crop guidance](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_turmeric.html).
[^uf-turmeric]: [Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374](https://ask.ifas.ufl.edu/publication/EP638).
[^iisr-turmeric]: [ICAR-IISR — Turmeric: Good Agricultural Practices, September 2019](https://spices.res.in/storage/app/public/pdfs/TURMERIC/1ENG.pdf).

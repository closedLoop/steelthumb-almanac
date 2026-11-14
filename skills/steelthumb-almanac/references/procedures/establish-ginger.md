---
type: Procedure
title: Establish ginger from planting rhizomes
description: Presprout and establish a Florida container crop from prepared healthy planting stock.
status: draft
sources:
- id: tnau-ginger
  title: 'TNAU — Horticulture: Spice crops: Ginger, May 2014'
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_ginger.html
- id: uf-ginger
  title: Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374
  resource: https://ask.ifas.ufl.edu/publication/EP638
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Choose healthy, disease-free planting rhizomes and provide drainage.
    applicability:
      conditions: Ginger planting material and drainage; no chemical treatment adopted.
    evidence:
    - source_id: tnau-ginger
      relation: supports
      locator: Diseases — Soft rot
  - id: sprout
    kind: recommendation
    statement: Presprout on humid medium near 82°F; avoid temperatures above 86°F and excessive wetness.
    applicability:
      conditions: Edible ginger, Zingiber officinale; UF/IFAS Florida container guidance, not a universal
        climate recipe.
    evidence:
    - source_id: uf-ginger
      relation: supports
      locator: Choose high quality rhizomes; sprouting paragraphs
    quantity:
      property: presprouting_medium_temperature
      unit: degF
      value: 82
      basis: Approximate medium temperature; 86°F is the separate upper warning in the statement.
  - id: season
    kind: recommendation
    statement: Plant in spring after average soil temperature exceeds 70°F, with nighttime soil not falling
      below 50°F.
    applicability:
      conditions: Edible ginger, Zingiber officinale; UF/IFAS Florida container guidance, not a universal
        climate recipe.
    evidence:
    - source_id: uf-ginger
      relation: supports
      locator: Planting, Soil, and Irrigation, opening paragraph
    quantity:
      property: average_soil_temperature_threshold
      unit: degF
      value: 70
      basis: Above this average; also retain nighttime condition.
  - id: depth
    kind: recommendation
    statement: Plant rhizomes about 2 inches deep.
    applicability:
      conditions: Edible ginger, Zingiber officinale; UF/IFAS Florida container guidance, not a universal
        climate recipe.
    evidence:
    - source_id: uf-ginger
      relation: supports
      locator: Planting, Soil, and Irrigation, opening paragraph
    quantity:
      property: rhizome_planting_depth
      unit: in
      value: 2
      basis: Rhizomes; not tissue-culture crowns.
  - id: container
    kind: recommendation
    statement: Use three rhizomes per 15-US-gallon container with 8 inches of coarse, draining, water-retentive
      medium.
    applicability:
      conditions: Edible ginger, Zingiber officinale; UF/IFAS Florida container guidance, not a universal
        climate recipe.
    evidence:
    - source_id: uf-ginger
      relation: supports
      locator: Planting, Soil, and Irrigation, container paragraphs
    quantity:
      property: container_volume
      unit: US gal
      value: 15
      basis: Three rhizomes; 8 inches is medium depth, not container height.
  relations:
  - predicate: applies_to
    target: /crops/ginger.md
---

# Establish ginger from planting rhizomes

## Prepare

Use labeled culinary ginger planting stock, a draining nursery container, fresh suitable medium, a medium thermometer and a warm presprouting space. Obtain prepared planting pieces with viable buds from the supplier; cutting, chemical disinfection and tissue-culture acclimation are not supplied here. Record stock source and preparation instructions. Choose baby or mature harvest before setting the season.

## Establish

<a id="stock"></a>
Choose healthy, disease-free planting rhizomes and provide drainage.[^tnau-ginger]

<a id="sprout"></a>
Presprout on humid medium near 82°F; avoid temperatures above 86°F and excessive wetness.[^uf-ginger]

<a id="season"></a>
Plant in spring after average soil temperature exceeds 70°F, with nighttime soil not falling below 50°F.[^uf-ginger]

<a id="depth"></a>
Plant rhizomes about 2 inches deep.[^uf-ginger]

<a id="container"></a>
Use three rhizomes per 15-US-gallon container with 8 inches of coarse, draining, water-retentive medium.[^uf-ginger]

Presprouting precedes final planting; move sprouted material carefully and record both dates. Inspect emergence and the condition of the planting material before expanding the batch. A soft or discolored piece calls for investigation, not an assumption that additional water is needed. Use the linked [care procedure](care-for-ginger.md) after establishment.

The source is guidance from Florida. Applying this configuration to another climate, a fabric bag or a continuously heated room is an adaptation requiring environmental records. The [regional guide](../guides/ginger-regional-routes.md) keeps field layouts separate. Failed sprouting needs supplier/plant-health diagnosis if material or conditions do not explain it; no guaranteed emergence day is promised.

[Crop hub](../crops/ginger.md) · [Source notes](../sources/ginger-research.md).


[^tnau-ginger]: [TNAU — Horticulture: Spice crops: Ginger, May 2014](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_ginger.html).
[^uf-ginger]: [Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374](https://ask.ifas.ufl.edu/publication/EP638).

---
type: Procedure
title: Clean and boil culinary ulluco
description: Whole-tuber cooking with an observable texture endpoint.
status: draft
sources:
- id: veg-nz-classification
  title: 'Vegetables.co.nz — Fresh New Zealand Grown Vegetables: Classification, preparation and cookery
    methods; acknowledges The New Zealand Chef, Lesley Christensen-Yule and Lindsay Neill, Edify 2017'
  resource: https://www.vegetables.co.nz/assets/Vegetables-co-nz/resources/Classification-poster.pdf
- id: nestle-ec-melloco
  title: Recetas Nestlé Ecuador — ¿A qué sabe el Melloco y de dónde viene?
  resource: https://www.recetasnestle.com.ec/escuela-de-sabor/coccion-y-tecnica/melloco
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: clean
    kind: recommendation
    statement: Wash the tubers, remove grit from the eyes with a knife tip, and rinse again; peeling is
      unnecessary.
    applicability:
      conditions: Identified culinary ulluco/melloco tubers; ordinary cooking guidance, not a wild-plant
        identification or preservation protocol.
    evidence:
    - source_id: veg-nz-classification
      relation: supports
      locator: PDF page 1, Tubers table, Earth gems (ulluco), Preparation column
  - id: boil
    kind: recommendation
    statement: Boil whole melloco tubers in water with a pinch of salt.
    applicability:
      conditions: Identified culinary ulluco/melloco tubers; ordinary cooking guidance, not a wild-plant
        identification or preservation protocol.
    evidence:
    - source_id: nestle-ec-melloco
      relation: supports
      locator: Cómo se prepara el melloco, Métodos de cocción, Hervido
  - id: time
    kind: recommendation
    statement: The cooking guide gives an approximate boiling time of 15–20 minutes.
    applicability:
      conditions: Identified culinary ulluco/melloco tubers; ordinary cooking guidance, not a wild-plant
        identification or preservation protocol.
    evidence:
    - source_id: nestle-ec-melloco
      relation: supports
      locator: Métodos de cocción, Hervido
    quantity:
      property: approximate_boiling_time
      unit: minute
      min: 15
      max: 20
      basis: Publisher estimate for whole tubers; check the stated texture endpoint, not time alone.
  - id: endpoint
    kind: recommendation
    statement: Check that a fork can penetrate the tuber while it retains slight resistance.
    applicability:
      conditions: Identified culinary ulluco/melloco tubers; ordinary cooking guidance, not a wild-plant
        identification or preservation protocol.
    evidence:
    - source_id: nestle-ec-melloco
      relation: supports
      locator: Métodos de cocción, Hervido
  relations:
  - predicate: applies_to
    target: /crops/ulluco.md
---

# Clean and boil culinary ulluco

Use positively identified culinary [ulluco](../crops/ulluco.md), also sold as melloco or Earth gems in the cited sources. This method is for food stock, not chemically treated planting tubers or unidentified wild material. Have clean water, a saucepan, a knife for cleaning, a fork, a heat source and a strainer.

The cleaning directions and Ecuadorian boiling method are combined editorially; neither publisher tested this Almanac procedure. Follow the sequence below.

<a id="clean"></a>
Wash the tubers, remove grit from the eyes with a knife tip, and rinse again; peeling is unnecessary.[^veg-nz-classification]

<a id="boil"></a>
Boil whole melloco tubers in water with a pinch of salt.[^nestle-ec-melloco]

<a id="time"></a>
The cooking guide gives an approximate boiling time of 15–20 minutes.[^nestle-ec-melloco]

<a id="endpoint"></a>
Check that a fork can penetrate the tuber while it retains slight resistance.[^nestle-ec-melloco]

## Finish and check

Editorial implementation: use enough water to keep the tubers submerged during boiling, check a representative large tuber with the fork, and continue cooking and rechecking if its center is still hard. Drain and serve when the stated texture is reached. Record tuber size, actual time and texture if comparing later batches. The source does not promise potato-like disintegration or a universal time for every size and altitude.

The [harvest procedure’s no-wash instruction](harvest-ulluco-andes.md#wash) concerns storage before preparation; it does not replace kitchen cleaning. Reject questionable stock rather than relying on boiling to repair unknown spoilage or contamination. This page supplies no holding-time, refrigeration, freezing, canning, therapeutic or nutrient-retention claim. Preparation of leaves, processed products and unfamiliar accessions requires separate evidence.

[Source inspection and reuse notes](../sources/ulluco-research.md).


[^veg-nz-classification]: [Vegetables.co.nz — Fresh New Zealand Grown Vegetables: Classification, preparation and cookery methods; acknowledges The New Zealand Chef, Lesley Christensen-Yule and Lindsay Neill, Edify 2017](https://www.vegetables.co.nz/assets/Vegetables-co-nz/resources/Classification-poster.pdf).
[^nestle-ec-melloco]: [Recetas Nestlé Ecuador — ¿A qué sabe el Melloco y de dónde viene?](https://www.recetasnestle.com.ec/escuela-de-sabor/coccion-y-tecnica/melloco).

---
type: Procedure
title: Harvest and clean lentils
description: Hand-scale grain removal with explicit drying and storage limits.
status: draft
sources:
- id: go-lentil
  title: Garden Organic — Lentils growing guide
  resource: https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/how-to-grow-lentils
- id: go-lentil-trial
  title: Garden Organic — Home grown lentils, 2019 members’ experiment
  resource: https://www.gardenorganic.org.uk/home-grown-lentils
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: whole-plant
    kind: recommendation
    statement: For hand-scale harvest, remove yellowing plants, dry them, then shake them in a sack to
      release seed.
    applicability:
      conditions: Garden Organic UK grain-harvest method; not a measured storage-drying endpoint.
    evidence:
    - source_id: go-lentil
      relation: supports
      locator: Harvesting and storing lentils
  - id: pods
    kind: recommendation
    statement: Alternatively, handpick brown pods and open them, with further drying indoors if needed
      to contain losses.
    applicability:
      conditions: Garden Organic UK small-scale pod harvest.
    evidence:
    - source_id: go-lentil
      relation: supports
      locator: Harvesting and storing lentils
  - id: clean
    kind: recommendation
    statement: Sieve out coarse plant debris and winnow the lentils.
    applicability:
      conditions: Cleaning harvested grain; no food-grade or storage-moisture certification.
    evidence:
    - source_id: go-lentil
      relation: supports
      locator: Harvesting and storing lentils
  - id: uneven
    kind: descriptive
    statement: UK experiment participants found lower pods drying and spilling seed while upper pods were
      still unripe.
    applicability:
      conditions: 2019 Flora/Anicia garden observations; not a universal harvest date.
    evidence:
    - source_id: go-lentil-trial
      relation: supports
      locator: Results — Yields, pod maturity paragraph
  relations:
  - predicate: applies_to
    target: /crops/lentil.md
---

# Harvest and clean lentils

Use the identified cultivated grain crop, a collection container, sack and suitable sieve. Choose individual pod picking or the whole-plant method according to observed maturity. Inspect both lower and upper pods.

<a id="whole-plant"></a>
For hand-scale harvest, remove yellowing plants, dry them, then shake them in a sack to release seed.[^go-lentil]

<a id="pods"></a>
Alternatively, handpick brown pods and open them, with further drying indoors if needed to contain losses.[^go-lentil]

<a id="clean"></a>
Sieve out coarse plant debris and winnow the lentils.[^go-lentil]

<a id="uneven"></a>
UK experiment participants found lower pods drying and spilling seed while upper pods were still unripe.[^go-lentil-trial]

Record shattered or unfilled pods separately from recovered seed and record harvesting time; this makes the small-scale labor tradeoff visible. A hand-cleaned lot is not automatically dry enough for sealed storage. The inspected guides use different mechanized harvest-moisture contexts; obtain a lentil-calibrated measurement method and complete drying/storage specification before packing for long keeping. Visible mould or unexplained discoloration needs assessment, not an assumption that cleaning makes it edible.

This task ends at recovered grain. Cooking, sprouting, commercial grading, long-term packaging and chemical desiccation are outside the authored route. [Crop card](../crops/lentil.md) · [Source limits](../sources/lentil-research.md).


[^go-lentil]: [Garden Organic — Lentils growing guide](https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/how-to-grow-lentils).
[^go-lentil-trial]: [Garden Organic — Home grown lentils, 2019 members’ experiment](https://www.gardenorganic.org.uk/home-grown-lentils).

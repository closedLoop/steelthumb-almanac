---
type: Procedure
title: Sow grain lentils
description: Select seed and establish a scoped spring field-style grain crop.
status: draft
sources:
- id: go-lentil
  title: Garden Organic — Lentils growing guide
  resource: https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/how-to-grow-lentils
- id: nrcs-lentil
  title: Pavek and McGee — USDA NRCS Plant Guide for lentil (January 2016)
  resource: https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_lecu2.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: recommendation
    statement: Use whole, dry, viable lentils rather than split seed; imported food-stock varieties may
      not suit the local growing season.
    applicability:
      conditions: UK home-growing material selection; verify actual seed lot and cultivar.
    evidence:
    - source_id: go-lentil
      relation: supports
      locator: Tips for growing lentils
  - id: site
    kind: recommendation
    statement: Choose a sunny, freely draining site without shading from other plants.
    applicability:
      conditions: UK garden guidance.
    evidence:
    - source_id: go-lentil
      relation: supports
      locator: Sowing and growing lentils
  - id: season
    kind: recommendation
    statement: For spring varieties, the NRCS guide starts planting when soil reaches 40°F.
    applicability:
      conditions: US NRCS field-production synthesis for cultivated grain lentil; local cultivar and soil
        advice required.
    evidence:
    - source_id: nrcs-lentil
      relation: supports
      locator: PDF page 3, Planting Guidelines
    quantity:
      property: spring_sowing_soil_temperature
      unit: °F
      value: 40
      basis: Soil temperature for spring varieties; not a universal frost-free date.
  - id: layout
    kind: recommendation
    statement: The NRCS field layout uses 6–12-inch rows, about 10 seeds per square foot and 1–2-inch
      sowing depth.
    applicability:
      conditions: US NRCS field-production synthesis for cultivated grain lentil; local cultivar and soil
        advice required.
    evidence:
    - source_id: nrcs-lentil
      relation: supports
      locator: PDF page 3, Planting Guidelines, final paragraph
    quantity:
      property: sowing_depth
      unit: in
      min: 1
      max: 2
      basis: Field grain-seeding depth; density is seed count per area, not final plant stand.
  - id: inoculation
    kind: recommendation
    statement: Where lentils, peas or vetch were not recently grown, NRCS advises inoculating lentil seed
      with Rhizobium leguminosarum.
    applicability:
      conditions: US NRCS field-production synthesis for cultivated grain lentil; local cultivar and soil
        advice required.
    evidence:
    - source_id: nrcs-lentil
      relation: supports
      locator: PDF page 3, Planting Guidelines, inoculation paragraph
  - id: fertility
    kind: recommendation
    statement: Base phosphorus and potassium additions on soil tests and local recommendations.
    applicability:
      conditions: US NRCS field-production synthesis for cultivated grain lentil; local cultivar and soil
        advice required.
    evidence:
    - source_id: nrcs-lentil
      relation: supports
      locator: PDF page 3, Planting Guidelines, fertility paragraph
  relations:
  - predicate: applies_to
    target: /crops/lentil.md
---

# Sow grain lentils

Use a labeled cultivar suited to the local season, prepared soil, measuring tools and a soil thermometer. Obtain an inoculant labeled for lentil, with its current application and handling directions, when the condition below applies. This is a field-guidance adaptation for a small bed, not a tested garden layout.

<a id="material"></a>
Use whole, dry, viable lentils rather than split seed; imported food-stock varieties may not suit the local growing season.[^go-lentil]

<a id="site"></a>
Choose a sunny, freely draining site without shading from other plants.[^go-lentil]

<a id="season"></a>
For spring varieties, the NRCS guide starts planting when soil reaches 40°F.[^nrcs-lentil]

<a id="layout"></a>
The NRCS field layout uses 6–12-inch rows, about 10 seeds per square foot and 1–2-inch sowing depth.[^nrcs-lentil]

<a id="inoculation"></a>
Where lentils, peas or vetch were not recently grown, NRCS advises inoculating lentil seed with Rhizobium leguminosarum.[^nrcs-lentil]

<a id="fertility"></a>
Base phosphorus and potassium additions on soil tests and local recommendations.[^nrcs-lentil]

The seed-area target is not a weight rate: do not infer grams without seed size and germination data. A small-bed application preserves the specified seed density and row interval; it does not validate performance at a new scale. Consult local crop guidance for sowing date, soil moisture and cultivar before applying this spring branch elsewhere.

Garden Organic also describes UK May direct sowing, but its guide omits sowing depth and has ambiguous spacing wording; it is retained as a research lead rather than silently completed with the US depth. Its module method likewise needs module depth/size and transplant layout clarification. [Source notes](../sources/lentil-research.md).

Record material, inoculant, sowing date and emergence. Investigate missing plants versus emerged damaged seedlings before resowing. Continue with [care](care-for-lentil.md). [Crop card](../crops/lentil.md).


[^go-lentil]: [Garden Organic — Lentils growing guide](https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/how-to-grow-lentils).
[^nrcs-lentil]: [Pavek and McGee — USDA NRCS Plant Guide for lentil (January 2016)](https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_lecu2.pdf).

For Indian fields following rice, use the [rice-fallow sequence guide](../guides/lentil-india-rice-fallow.md) to distinguish relay from sequential establishment before choosing a sowing method.

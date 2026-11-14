---
type: Procedure
title: Sow and establish chickpea
description: Supplier nursery method with explicit regional and spacing limitations.
status: draft
sources:
- id: wcs-chickpea
  title: West Coast Seeds — How to Grow Chickpeas (30 March 2021)
  resource: https://www.westcoastseeds.com/blogs/wcs-academy/how-to-grow-chickpeas
- id: go-chickpea
  title: Garden Organic — Chickpeas growing guide
  resource: https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/chickpeas
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: start
    kind: recommendation
    statement: Start indoors about four weeks before the local average last frost; sow one seed per cell
      or transplantable pot, 1 cm deep, without pre-soaking.
    applicability:
      conditions: West Coast Seeds garden guidance; labeled cultivated chickpea, local frost date required.
    evidence:
    - source_id: wcs-chickpea
      relation: supports
      locator: Timing; Starting
    quantity:
      property: nursery_sowing_depth
      unit: cm
      value: 1
      basis: Supplier metric instruction; timing is before average last frost, not transplant.
  - id: plant-out
    kind: recommendation
    statement: Transplant at a height of at least 10 cm, keeping roots undisturbed.
    applicability:
      conditions: West Coast Seeds garden guidance; labeled cultivated chickpea, local frost date required.
    evidence:
    - source_id: wcs-chickpea
      relation: supports
      locator: Growing
    quantity:
      property: minimum_transplant_height
      unit: cm
      value: 10
      basis: Seedling height; local outdoor readiness must also be assessed.
  - id: site
    kind: recommendation
    statement: Use full sun and rich, moisture-retentive soil; space plants 15 cm apart so they support
      one another.
    applicability:
      conditions: West Coast Seeds garden guidance; labeled cultivated chickpea, local frost date required.
    evidence:
    - source_id: wcs-chickpea
      relation: supports
      locator: Growing
    quantity:
      property: plant_spacing
      unit: cm
      value: 15
      basis: Supplier plant-to-plant distance; row spacing is not specified.
  - id: uk-hardening
    kind: recommendation
    statement: Garden Organic lets module-grown seedlings reach four to five true leaves before hardening
      off and planting out.
    applicability:
      conditions: UK module route; a leaf-stage criterion separate from the supplier height criterion.
    evidence:
    - source_id: go-chickpea
      relation: supports
      locator: Sowing and growing chickpeas
    quantity:
      property: transplant_true_leaf_count
      unit: leaf
      min: 4
      max: 5
      basis: True leaves; UK alternative readiness guidance.
  relations:
  - predicate: applies_to
    target: /crops/chickpea.md
---

# Sow and establish chickpea

Have labeled planting seed, seed-raising medium, cells or transplantable pots, water and a sunny prepared bed. Use the supplier method below as a named route. Choosing nursery medium and applying UK hardening guidance to that route are editorial adaptations; retain current seed/medium instructions.

<a id="start"></a>
Start indoors about four weeks before the local average last frost; sow one seed per cell or transplantable pot, 1 cm deep, without pre-soaking.[^wcs-chickpea]

<a id="plant-out"></a>
Transplant at a height of at least 10 cm, keeping roots undisturbed.[^wcs-chickpea]

<a id="site"></a>
Use full sun and rich, moisture-retentive soil; space plants 15 cm apart so they support one another.[^wcs-chickpea]

<a id="uk-hardening"></a>
Garden Organic lets module-grown seedlings reach four to five true leaves before hardening off and planting out.[^go-chickpea]

The source does not specify a between-row distance. For a small trial, a single accessible row retains its plant spacing without inventing a multirow yield optimum; this is an editorial layout, not a replicated trial. Exact nursery temperature, medium nutrient supply and local transplant weather require packet/local guidance. Do not move seedlings outdoors solely because they reached the height threshold.

For poor emergence, distinguish unsprouted seed from eaten seedlings and record moisture and cold exposure before resowing. Investigate seed-lot viability if necessary. The UK guide's direct-sowing layout is a separate alternative with missing depth; it is not combined into this nursery route. Continue with [care](care-for-chickpea.md). [Crop card](../crops/chickpea.md).


[^wcs-chickpea]: [West Coast Seeds — How to Grow Chickpeas (30 March 2021)](https://www.westcoastseeds.com/blogs/wcs-academy/how-to-grow-chickpeas).
[^go-chickpea]: [Garden Organic — Chickpeas growing guide](https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/chickpeas).

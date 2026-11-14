---
type: Procedure
title: Harvest green or dry chickpeas
description: Separate fresh green-pod picking from mature-seed recovery.
status: draft
sources:
- id: go-chickpea
  title: Garden Organic — Chickpeas growing guide
  resource: https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/chickpeas
- id: wcs-chickpea
  title: West Coast Seeds — How to Grow Chickpeas (30 March 2021)
  resource: https://www.westcoastseeds.com/blogs/wcs-academy/how-to-grow-chickpeas
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: green
    kind: recommendation
    statement: Pick green pods when the developing peas can be felt through them; wear gloves because
      plant secretions can irritate skin.
    applicability:
      conditions: UK green-seed harvest; readiness cue is not a dry-grain endpoint.
    evidence:
    - source_id: go-chickpea
      relation: supports
      locator: Harvest and storage
  - id: dry
    kind: recommendation
    statement: For dry seed, wait for plants to brown, finish drying on a flat surface and collect seed
      as the dry pods split.
    applicability:
      conditions: West Coast Seeds dry-seed route; no measured storage moisture supplied.
    evidence:
    - source_id: wcs-chickpea
      relation: supports
      locator: Harvest
  relations:
  - predicate: applies_to
    target: /crops/chickpea.md
---

# Harvest green or dry chickpeas

Use your labeled cultivated crop and a collection container. Select the green or dry endpoint; picking immature pods does not produce dry grain. Have gloves for handling and a clean flat drying surface if attempting dry seed.

<a id="green"></a>
Pick green pods when the developing peas can be felt through them; wear gloves because plant secretions can irritate skin.[^go-chickpea]

<a id="dry"></a>
For dry seed, wait for plants to brown, finish drying on a flat surface and collect seed as the dry pods split.[^wcs-chickpea]

For the dry route, moving brown plants to the drying surface is the practical handling step implied by the supplier; the source does not specify cutting versus lifting. Retain clean recovered seed separately from debris or visibly damaged material. Monitor moisture and mould; this page does not certify a lot as food-safe.

No numeric harvest date is adopted because the inspected sources differ on timing and purpose. The [California grain-quality ranges](../guides/chickpea-california.md#harvest-moisture) distinguish harvest from warehouse storage. A calibrated household measurement/drying method, packaging and storage duration still need a complete grain-storage source. Cooking, freezing, canning and raw sprout use are not established by a green-pod picking recommendation. [Care checks](care-for-chickpea.md) · [Crop card](../crops/chickpea.md).


[^go-chickpea]: [Garden Organic — Chickpeas growing guide](https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/chickpeas).
[^wcs-chickpea]: [West Coast Seeds — How to Grow Chickpeas (30 March 2021)](https://www.westcoastseeds.com/blogs/wcs-academy/how-to-grow-chickpeas).

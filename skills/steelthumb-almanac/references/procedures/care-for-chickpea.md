---
type: Procedure
title: Care for chickpea
description: Manage moisture and investigate empty pods or plant decline.
status: draft
sources:
- id: rhs-chickpea
  title: RHS — Cicer arietinum
  resource: https://www.rhs.org.uk/plants/157692/cicer-arietinum/details
- id: wcs-chickpea
  title: West Coast Seeds — How to Grow Chickpeas (30 March 2021)
  resource: https://www.westcoastseeds.com/blogs/wcs-academy/how-to-grow-chickpeas
- id: victoria-chickpea
  title: Agriculture Victoria — Growing chickpea in Victoria (17 July 2026)
  resource: https://agriculture.vic.gov.au/crops-and-horticulture/grains-pulses-and-cereals/growing-grains-pulses-and-cereals/growing-chickpea-in-victoria
- id: go-chickpea
  title: Garden Organic — Chickpeas growing guide
  resource: https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/chickpeas
- id: ucanr-chickpea-2019
  title: Long, Leinfelder-Miles et al. — Garbanzo Bean (Chickpea) Production in California, UC ANR 8634
    (March 2019)
  resource: https://beans.ucdavis.edu/sites/g/files/dgvnsk13961/files/inline-files/315099.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: moisture
    kind: descriptive
    statement: RHS describes moist but well-drained growing conditions for chickpea.
    applicability:
      conditions: RHS UK cultivated chickpea profile; not an irrigation-volume target.
    evidence:
    - source_id: rhs-chickpea
      relation: supports
      locator: Growing Conditions — Moisture
  - id: weed-water
    kind: recommendation
    statement: Hand-weed carefully while plants establish and avoid overhead watering.
    applicability:
      conditions: West Coast Seeds garden guidance; labeled cultivated chickpea, local frost date required.
    evidence:
    - source_id: wcs-chickpea
      relation: supports
      locator: Growing
  - id: fertility
    kind: recommendation
    statement: Use soil testing or agronomic advice, including soil pH and fertilizer history, when planning
      chickpea nutrient inputs.
    applicability:
      conditions: Victorian field guidance used as a soil-assessment principle, not a dose transfer.
    evidence:
    - source_id: victoria-chickpea
      relation: supports
      locator: Fertilisers
  - id: blind-pods
    kind: descriptive
    statement: Cold nights can produce empty chickpea pods; later flowers may set seed as conditions improve.
    applicability:
      conditions: UK garden observation; not a complete differential for every empty pod.
    evidence:
    - source_id: go-chickpea
      relation: supports
      locator: Harvest and storage
  - id: disease-check
    kind: descriptive
    statement: Victoria describes ascochyta as black stem lesions with wilting, and botrytis as soft collar
      rot followed by grey mould.
    applicability:
      conditions: Regional scouting clues; symptoms alone do not confirm a pathogen.
    evidence:
    - source_id: victoria-chickpea
      relation: supports
      locator: Diseases
  - id: flowering-water
    kind: descriptive
    statement: Inadequate soil moisture during flowering can cause blossom failure and empty chickpea
      pods.
    applicability:
      conditions: UC ANR 2019 California commercial field production; not a pot watering threshold or
        diagnosis of an individual plant.
    evidence:
    - source_id: ucanr-chickpea-2019
      relation: supports
      locator: pp. 9–10, Irrigation management
  relations:
  - predicate: applies_to
    target: /crops/chickpea.md
---

# Care for chickpea

Retain the [sowing record](sow-chickpea.md), seed identity and recent weather. Check moisture and drainage before choosing a watering action; no calendar or universal dose is established.

<a id="moisture"></a>
RHS describes moist but well-drained growing conditions for chickpea.[^rhs-chickpea]

<a id="weed-water"></a>
Hand-weed carefully while plants establish and avoid overhead watering.[^wcs-chickpea]

<a id="fertility"></a>
Use soil testing or agronomic advice, including soil pH and fertilizer history, when planning chickpea nutrient inputs.[^victoria-chickpea]

<a id="blind-pods"></a>
Cold nights can produce empty chickpea pods; later flowers may set seed as conditions improve.[^go-chickpea]

<a id="disease-check"></a>
Victoria describes ascochyta as black stem lesions with wilting, and botrytis as soft collar rot followed by grey mould.[^victoria-chickpea]

<a id="flowering-water"></a>
Inadequate soil moisture during flowering can cause blossom failure and empty chickpea pods.[^ucanr-chickpea-2019]

Distinguish a plant with flowers but empty pods from one wilting with stem-base damage. Review recent cold and soil-moisture history in the first case; inspect for lesions, decay and pest evidence in the second and seek local diagnosis. Record later pod filling separately from existing empty pods. Do not apply a fungicide based on this abbreviated symptom comparison.

Sources differ on low-fertility versus rich-soil growing, and on rotation intervals; see [source notes](../sources/chickpea-research.md). Obtain local disease-history and inoculant guidance before repeating chickpeas in a bed. Container nutrients, irrigation thresholds and a complete disease rotation remain unresolved. Proceed to [harvest](harvest-chickpea.md). [Crop card](../crops/chickpea.md).


[^rhs-chickpea]: [RHS — Cicer arietinum](https://www.rhs.org.uk/plants/157692/cicer-arietinum/details).
[^wcs-chickpea]: [West Coast Seeds — How to Grow Chickpeas (30 March 2021)](https://www.westcoastseeds.com/blogs/wcs-academy/how-to-grow-chickpeas).
[^victoria-chickpea]: [Agriculture Victoria — Growing chickpea in Victoria (17 July 2026)](https://agriculture.vic.gov.au/crops-and-horticulture/grains-pulses-and-cereals/growing-grains-pulses-and-cereals/growing-chickpea-in-victoria).
[^go-chickpea]: [Garden Organic — Chickpeas growing guide](https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/chickpeas).

[^ucanr-chickpea-2019]: [Long, Leinfelder-Miles et al. — Garbanzo Bean (Chickpea) Production in California, UC ANR 8634 (March 2019)](https://beans.ucdavis.edu/sites/g/files/dgvnsk13961/files/inline-files/315099.pdf).

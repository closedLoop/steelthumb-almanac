---
type: Procedure
title: Care for rice bean and investigate leaf symptoms
description: Drainage and support observations with a bounded rust investigation.
status: draft
sources:
- id: libird-rice
  title: Kamal Khadka and Barun Dev Acharya — Cultivation Practices of Ricebean, LI-BIRD, 2009
  resource: https://libird.org/wp-content/uploads/2022/04/Ricebean_Booklet_English.pdf
- id: assam-rice-2009
  title: Assam Agricultural University and Department of Agriculture, Assam — Package of Practices for
    Kharif Crops of Assam, 2009; KVK Dibrugarh-hosted copy
  resource: https://kvkdibrugarh.aau.ac.in/pp/kharif.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: drainage
    kind: recommendation
    statement: Provide drainage; rice bean is susceptible to waterlogging.
    applicability:
      conditions: Nepal practices described in 2009; local landrace and season matter.
    evidence:
    - source_id: libird-rice
      relation: supports
      locator: Printed page 16, Drainage
  - id: support
    kind: descriptive
    statement: The guide describes stakes for sole-cropped rice bean.
    applicability:
      conditions: Nepal practices described in 2009; local landrace and season matter.
    evidence:
    - source_id: libird-rice
      relation: supports
      locator: Printed page 16, Intercultural Operations
  - id: rust
    kind: descriptive
    statement: Rust-associated leaf pustules change from whitish to reddish-brown, especially beneath
      leaves.
    applicability:
      conditions: Nepal practices described in 2009; local landrace and season matter.
    evidence:
    - source_id: libird-rice
      relation: supports
      locator: Printed page 19, Rust
  - id: assam-weeding
    kind: descriptive
    statement: The 2009 Assam grain package calls for one weeding 20–25 days after sowing.
    applicability:
      conditions: Historical 2009 grain package, Central Brahmaputra Valley Zone only; RBL 4, RBL 5 and
        Beziamah context, requiring current local confirmation.
    evidence:
    - source_id: assam-rice-2009
      relation: supports
      locator: KVK copy, printed p. 80 / PDF page 45, Interculture
    quantity:
      property: historical_weeding_time_after_sowing
      unit: day
      basis: Historical regional timing counted from sowing; not a claim that later weed checks are unnecessary.
      min: 20
      max: 25
  relations:
  - predicate: applies_to
    target: /crops/rice-bean.md
---

# Care for rice bean and investigate leaf symptoms

<a id="drainage"></a>
Provide drainage; rice bean is susceptible to waterlogging.[^libird-rice]

<a id="support"></a>
The guide describes stakes for sole-cropped rice bean.[^libird-rice]

<a id="rust"></a>
Rust-associated leaf pustules change from whitish to reddish-brown, especially beneath leaves.[^libird-rice]

Have the planting record, photographs and access to regional plant-health advice. Editorial checks: inspect the root zone after rainfall, record any standing water and review the drainage arrangement. Check that the support suits the actual plant habit and does not obstruct picking. Numerical support dimensions, irrigation volumes, fertilizer rates and a current weed schedule are not established here; a historical Assam timing is retained below.

For leaf decline, inspect both surfaces, record crop stage and compare affected and apparently healthy plants. Raised spots, diffuse yellowing and mature pods are different observations. Photograph changes and seek diagnosis before treatment; the symptom description alone cannot identify the pathogen. Record the recommended action and follow new symptoms on subsequent visits. Existing damaged leaves do not demonstrate whether an intervention succeeded.

Historical chemical recipes are not carried into this procedure. Soil moisture and nutrient history remain diagnostic inputs, not a reason to assume every yellow leaf has the same cause. [Harvest-stage comparison](harvest-rice-bean.md) · [Crop hub](../crops/rice-bean.md).


[^libird-rice]: [Kamal Khadka and Barun Dev Acharya — Cultivation Practices of Ricebean, LI-BIRD, 2009](https://libird.org/wp-content/uploads/2022/04/Ricebean_Booklet_English.pdf).

## Assam grain-branch weed check

<a id="assam-weeding"></a>The 2009 Assam grain package calls for one weeding 20–25 days after sowing.[^assam-rice-2009]

For a locally confirmed Assam plan, compare crop age and actual weed pressure before arranging the operation. Identify rice-bean plants before removing competing growth and avoid damage to their roots. Recheck the stand and new weeds afterward; the historical single operation does not establish weed-free conditions for the remaining season. This timing is separate from Nepal intercrop care and does not prescribe a herbicide.


[^assam-rice-2009]: [Assam Agricultural University and Department of Agriculture, Assam — Package of Practices for Kharif Crops of Assam, 2009; KVK Dibrugarh-hosted copy](https://kvkdibrugarh.aau.ac.in/pp/kharif.pdf).

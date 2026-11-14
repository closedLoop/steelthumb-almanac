---
type: Procedure
title: Care for horse gram and investigate decline
description: Regional weed care plus distinct pod and root symptom checks.
status: draft
sources:
- id: tnau-horse
  title: TNAU — Horsegram crop production
  resource: https://agritech.tnau.ac.in/agriculture/pulses_horsegram.html
- id: cazri-horse
  title: D. Kumar, compiler/editor — Production Technology for Horse Gram in India, CAZRI, April 2007
  resource: https://cazri.res.in/English/publications/KrishiKosh/113-(PRODUCTION%20TECHNOGY%20).pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: weeds
    kind: recommendation
    statement: TNAU recommends one weeding and hoeing at 25–30 days after sowing.
    applicability:
      conditions: Tamil Nadu regional branch; observe actual weed pressure.
    evidence:
    - source_id: tnau-horse
      relation: supports
      locator: Weed Management
    quantity:
      property: weeding_time
      unit: day
      min: 25
      max: 30
      basis: Days after sowing, not after emergence.
  - id: pod-lesions
    kind: descriptive
    statement: CAZRI describes anthracnose-associated pod lesions becoming brown, enlarged and depressed
      with dark centres.
    applicability:
      conditions: Historical symptom description; visual appearance alone does not establish the pathogen.
    evidence:
    - source_id: cazri-horse
      relation: supports
      locator: PDF page 21, printed page 15, Anthracnose — Symptoms
  - id: root-decline
    kind: descriptive
    statement: CAZRI describes dry-root-rot patches with yellowing, wilting and fibrous root or basal-stem
      tissue bearing black powdery material.
    applicability:
      conditions: Horse gram during flowering/pod formation; not a diagnosis from yellowing alone.
    evidence:
    - source_id: cazri-horse
      relation: supports
      locator: PDF page 22, printed page 16, Dry root rot — Symptoms
  relations:
  - predicate: applies_to
    target: /crops/horse-gram.md
---

# Care for horse gram and investigate decline

Keep planting, cultivar, soil, rainfall and intervention records. Inspect weeds and crop stage; retain access between rows for hand work. Water amounts and feeding require site-specific guidance rather than a fixed schedule inferred from drought tolerance.

<a id="weeds"></a>
TNAU recommends one weeding and hoeing at 25–30 days after sowing.[^tnau-horse]

<a id="pod-lesions"></a>
CAZRI describes anthracnose-associated pod lesions becoming brown, enlarged and depressed with dark centres.[^cazri-horse]

<a id="root-decline"></a>
CAZRI describes dry-root-rot patches with yellowing, wilting and fibrous root or basal-stem tissue bearing black powdery material.[^cazri-horse]

Editorial investigation: for declining plants, compare roots/collars, pod surfaces and both leaf surfaces with nearby healthy plants. Record whether symptoms occur in patches and whether pods are already mature. Pod lesions and damaged basal tissue warrant different diagnostic questions from uniform foliage senescence. Photograph representative affected organs and obtain local plant-health assessment before treatment. Record any recommended action and revisit the patch for new symptoms; do not count old lesions as new infection or promise recovery of damaged grain.

The seed-production source's blanket magnesium treatment for any chlorosis is not used here: yellowing alone does not establish a deficiency. Crop-stage, root-zone moisture, nutrient history and tissue damage must inform assessment. Current disease-specific interventions, resistant cultivar fit, irrigation and nutrition remain unresolved. The old bulletin's pesticide recipes are not current local prescriptions. [Harvest-stage comparison](harvest-horse-gram.md) · [Crop hub](../crops/horse-gram.md) · [Source scope](../sources/horse-gram-research.md).


[^tnau-horse]: [TNAU — Horsegram crop production](https://agritech.tnau.ac.in/agriculture/pulses_horsegram.html).
[^cazri-horse]: [D. Kumar, compiler/editor — Production Technology for Horse Gram in India, CAZRI, April 2007](https://cazri.res.in/English/publications/KrishiKosh/113-(PRODUCTION%20TECHNOGY%20).pdf).

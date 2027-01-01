---
type: Procedure
title: Collect mature rice-bean pods
description: Stage-based pod collection with unresolved drying and storage endpoints.
status: draft
sources:
- id: libird-rice
  title: Kamal Khadka and Barun Dev Acharya — Cultivation Practices of Ricebean, LI-BIRD, 2009
  resource: https://libird.org/wp-content/uploads/2022/04/Ricebean_Booklet_English.pdf
- id: prota-rice
  title: R. Rajerison — Vigna umbellata, PROTA, 2006; Pl@ntUse hosted monograph
  resource: https://plantuse.plantnet.org/en/Vigna_umbellata_(PROTA)
- id: assam-rice-2009
  title: Assam Agricultural University and Department of Agriculture, Assam — Package of Practices for
    Kharif Crops of Assam, 2009; KVK Dibrugarh-hosted copy
  resource: https://kvkdibrugarh.aau.ac.in/pp/kharif.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: collect
    kind: recommendation
    statement: Collect mature brown pods in repeated pickings, preferably morning or late afternoon to
      limit shattering.
    applicability:
      conditions: Nepal practices described in 2009; local landrace and season matter.
    evidence:
    - source_id: libird-rice
      relation: supports
      locator: Printed page 17, Harvesting
  - id: threshing-practice
    kind: descriptive
    statement: PROTA describes sun-drying rice-bean seeds and hand threshing.
    applicability:
      conditions: Descriptive traditional practice; no measured food-storage endpoint supplied.
    evidence:
    - source_id: prota-rice
      relation: supports
      locator: Handling after harvest
  - id: brown-pods
    kind: recommendation
    statement: LI-BIRD places harvest readiness at approximately 75% brown pods.
    applicability:
      conditions: Nepal grain-purpose guidance, 2009; approximate pod-colour cue, not grain moisture or
        a universal maturity date.
    evidence:
    - source_id: libird-rice
      relation: supports
      locator: Printed p. 17, Section 7.6 Harvesting, first paragraph; visually checked PDF page 19
    quantity:
      property: brown_pod_fraction_at_harvest_readiness
      value: 75
      unit: percent
      basis: Approximate proportion of pods brown; not percentage grain moisture.
  - id: assam-pods
    kind: descriptive
    statement: The Assam package starts harvest when 75% of pods are mature, darkish and brittle under
      slight pressure.
    applicability:
      conditions: Historical 2009 grain package, Central Brahmaputra Valley Zone only; RBL 4, RBL 5 and
        Beziamah context, requiring current local confirmation.
    evidence:
    - source_id: assam-rice-2009
      relation: supports
      locator: KVK copy, printed p. 80 / PDF page 45, Harvesting
    quantity:
      property: historical_mature_pod_fraction_at_harvest
      unit: percent
      basis: Regional pod-stage cue, not grain moisture or a storage endpoint.
      value: 75
  relations:
  - predicate: applies_to
    target: /crops/rice-bean.md
---

# Collect mature rice-bean pods

<a id="brown-pods"></a>LI-BIRD places harvest readiness at approximately 75% brown pods.[^libird-rice]

Assess pod colour across the planting before choosing a picking pass. This cue does not make every pod ready at once; retain immature pods for later inspection.

<a id="collect"></a>
Collect mature brown pods in repeated pickings, preferably morning or late afternoon to limit shattering.[^libird-rice]

Prepare labeled containers and a clean collecting surface. Editorial hand-scale execution: inspect pods across the planting, gently detach mature pods into the container and leave immature pods for reassessment. Record collection date and condition for each lot. This is a disclosed physical adaptation of the source's pod-picking instruction.

Obtain a suitable drying and threshing plan before processing the collected lot. This page does not establish a measured final grain moisture, sealed-storage conditions, shelf life or complete cooking method. Do not treat elapsed sun-drying days as a verified storage endpoint. The source's local seed-storage additives are not adopted for household food grain.

If leaf decline precedes pod maturity, use the [care investigation](care-for-rice-bean.md). Keep unexpectedly moldy or otherwise suspect material separate for assessment; redrying is not established here as restoration of food suitability. [Crop hub](../crops/rice-bean.md) · [Source limits](../sources/rice-bean-research.md).


[^libird-rice]: [Kamal Khadka and Barun Dev Acharya — Cultivation Practices of Ricebean, LI-BIRD, 2009](https://libird.org/wp-content/uploads/2022/04/Ricebean_Booklet_English.pdf).

[^prota-rice]: [R. Rajerison — Vigna umbellata, PROTA, 2006; Pl@ntUse hosted monograph](https://plantuse.plantnet.org/en/Vigna_umbellata_(PROTA)).

<a id="threshing-practice"></a>
PROTA describes sun-drying rice-bean seeds and hand threshing.[^prota-rice]

This additional handling description does not establish a safe sealed-storage moisture or a drying duration. Record measured conditions and seek a food-grain storage protocol before packaging.

## Assam grain-branch maturity check

<a id="assam-pods"></a>The Assam package starts harvest when 75% of pods are mature, darkish and brittle under slight pressure.[^assam-rice-2009]

Check pods across the planting, including apparently early and late patches. Use a collecting surface when testing brittle pods so any released seed is retained. The pressure check is a maturity observation, not a test of safe grain moisture. Keep this historical regional cue distinct from Nepal's brown-pod wording and record actual condition at picking. Neither cue resolves drying or sealed storage.


[^assam-rice-2009]: [Assam Agricultural University and Department of Agriculture, Assam — Package of Practices for Kharif Crops of Assam, 2009; KVK Dibrugarh-hosted copy](https://kvkdibrugarh.aau.ac.in/pp/kharif.pdf).

---
type: Procedure
title: Harvest mature urdbean pods
description: Readiness and selective picking, with postharvest decisions explicitly incomplete.
status: draft
sources:
- id: tnau-stage
  title: Tamil Nadu Agricultural University — Crop Harvesting Criteria, undated
  resource: https://agritech.tnau.ac.in/agriculture/agri_cropharvesting.html
- id: tnau-urd
  title: Tamil Nadu Agricultural University — Blackgram crop production, undated
  resource: https://agritech.tnau.ac.in/CropProduction/Pulses/pulses_blackgram.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: For black gram, TNAU identifies brown or black pods with hard seeds as harvest signs.
    applicability:
      conditions: Mature seed harvest; not a measured storage endpoint.
    evidence:
    - source_id: tnau-stage
      relation: supports
      locator: Criteria for harvesting, Blackgram/Greengram row
  - id: pick
    kind: recommendation
    statement: TNAU’s rice-fallow branch allows picking mature pods followed by drying and processing.
    applicability:
      conditions: Source-specific selective-picking route; complete postharvest method absent.
    evidence:
    - source_id: tnau-urd
      relation: supports
      locator: Rice-fallows, Harvesting
  relations:
  - predicate: applies_to
    target: /crops/urdbean.md
---

# Harvest mature urdbean pods

Have clean collection containers, the cultivar record and a protected drying arrangement planned. Inspect several plants rather than inferring whole-crop readiness from one pod.

<a id="stage"></a>
For black gram, TNAU identifies brown or black pods with hard seeds as harvest signs.[^tnau-stage]

<a id="pick"></a>
TNAU’s rice-fallow branch allows picking mature pods followed by drying and processing.[^tnau-urd]

Editorial sequence: identify mature pods, collect the selected batch and keep it labeled by cultivar and date; revisit immature pods later. Before processing, obtain an urdbean-specific drying and threshing method and a measured moisture endpoint appropriate to food storage. The inspected crop page names drying/processing without enough operating detail to complete those tasks.

This procedure ends at collection and planning the next operation. It does not establish a drying duration, sealed-storage moisture target, cooking method or safe use of damaged seed. Seed-production certification thresholds from an inaccessible page are not silently imported as food-storage instructions. [Sources](../sources/urdbean-research.md) · [Crop](../crops/urdbean.md).


[^tnau-stage]: [Tamil Nadu Agricultural University — Crop Harvesting Criteria, undated](https://agritech.tnau.ac.in/agriculture/agri_cropharvesting.html).
[^tnau-urd]: [Tamil Nadu Agricultural University — Blackgram crop production, undated](https://agritech.tnau.ac.in/CropProduction/Pulses/pulses_blackgram.html).

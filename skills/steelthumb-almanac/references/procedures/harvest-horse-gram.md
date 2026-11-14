---
type: Procedure
title: Harvest mature horse-gram grain
description: Stage-based whole-plant collection and seed extraction, with storage limits.
status: draft
sources:
- id: tnau-seed
  title: TNAU Department of Seed Science and Technology — Horsegram seed production
  resource: https://agritech.tnau.ac.in/seed_certification/seed_pul_horsegram.html
- id: tnau-horse
  title: TNAU — Horsegram crop production
  resource: https://agritech.tnau.ac.in/agriculture/pulses_horsegram.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: TNAU identifies yellowish-brown pods as physiologically mature and recommends harvesting
      when 75–80% have matured.
    applicability:
      conditions: Seed-production maturity guidance used as an explicitly disclosed grain-collection cue;
        not a food-storage endpoint.
    evidence:
    - source_id: tnau-seed
      relation: supports
      locator: Harvesting
    quantity:
      property: mature_pod_fraction
      unit: '%'
      min: 75
      max: 80
      basis: Fraction of pods matured in the seed-production source.
  - id: collect
    kind: recommendation
    statement: Harvest mature whole plants, thresh the pods and extract the seed.
    applicability:
      conditions: Tamil Nadu grain collection; handling does not establish safe storage or cooking.
    evidence:
    - source_id: tnau-horse
      relation: supports
      locator: Harvesting
  - id: rain
    kind: recommendation
    statement: Avoid exposing mature pods to rain or very moist weather during harvest.
    applicability:
      conditions: Source warns of seed-coat discolouration; colour alone does not establish food safety.
    evidence:
    - source_id: tnau-seed
      relation: supports
      locator: Harvesting
  relations:
  - predicate: applies_to
    target: /crops/horse-gram.md
---

# Harvest mature horse-gram grain

Have labels, cutting tools, a clean collecting surface and a protected drying area. Record cultivar and sowing date, but use the actual pod stage rather than exporting a source's maturity duration.

<a id="stage"></a>
TNAU identifies yellowish-brown pods as physiologically mature and recommends harvesting when 75–80% have matured.[^tnau-seed]

<a id="collect"></a>
Harvest mature whole plants, thresh the pods and extract the seed.[^tnau-horse]

<a id="rain"></a>
Avoid exposing mature pods to rain or very moist weather during harvest.[^tnau-seed]

Editorial hand-scale sequence: inspect pods across the planting, record the approximate mature proportion, then cut mature plants near their bases and collect them over a clean surface. The cutting method is a disclosed adaptation of TNAU's whole-plant instruction. Keep lots separate, dry sufficiently for threshing, and separate the seed. A specific drying duration, threshing force and final food-grain moisture endpoint are not established here; obtain suitable measured drying and storage guidance before sealing a batch.

For premature leaf yellowing without mature pods or for lesions on pods, return to the [care investigation](care-for-horse-gram.md). Record collection losses and examine the batch for damaged or contaminated material. Unexpected odor, mold or heating calls for assessment; sorting or redrying is not established as restoration of food suitability.

The seed-production storage durations aim at planting-seed management and are not copied as household food shelf-life guarantees. Soaking/cooking, sprouting, dal processing and food composition need separate evidence. [Crop hub](../crops/horse-gram.md) · [Source limitations](../sources/horse-gram-research.md).


[^tnau-seed]: [TNAU Department of Seed Science and Technology — Horsegram seed production](https://agritech.tnau.ac.in/seed_certification/seed_pul_horsegram.html).
[^tnau-horse]: [TNAU — Horsegram crop production](https://agritech.tnau.ac.in/agriculture/pulses_horsegram.html).

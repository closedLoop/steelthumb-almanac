---
type: Procedure
title: Sow Takinogawa Long burdock and maintain the young crop
description: One supplier sowing branch with disclosed supplemental care.
status: draft
sources:
- id: pinetree-burdock
  title: Pinetree Garden Seeds — Takinogawa Long burdock, W416
  resource: https://www.superseeds.com/products/takinogawa-long-burdock-120-days
- id: hv-burdock
  title: Happy Valley Seeds — How to Grow Burdock in Australia
  resource: https://www.happyvalleyseeds.com.au/pages/how-to-grow-burdock
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil
    kind: recommendation
    statement: Prepare rich, well-drained, deep loose soil for Takinogawa Long roots.
    applicability:
      conditions: Pinetree stock; no exact bed depth supplied.
    evidence:
    - source_id: pinetree-burdock
      relation: supports
      locator: Description
  - id: temperature
    kind: recommendation
    statement: Pinetree directs spring sowing when soil reaches 65 °F.
    applicability:
      conditions: Soil threshold for this supplier route, not a global spring date.
    evidence:
    - source_id: pinetree-burdock
      relation: supports
      locator: Sowing Outdoors
    quantity:
      property: sowing_soil_temperature
      unit: degF
      value: 65
      basis: Supplier outdoor sowing threshold.
  - id: depth
    kind: recommendation
    statement: Sow ½ inch deep; Pinetree suggests overnight soaking to aid germination.
    applicability:
      conditions: Pinetree Takinogawa Long instructions.
    evidence:
    - source_id: pinetree-burdock
      relation: supports
      locator: Seed Sowing Depth
    quantity:
      property: sowing_depth
      unit: in
      value: 0.5
      basis: Supplier direct-sowing depth.
  - id: spacing
    kind: recommendation
    statement: Pinetree specifies sowing 3–4 inches apart.
    applicability:
      conditions: Initial sowing spacing; no explicit final thinning or row width.
    evidence:
    - source_id: pinetree-burdock
      relation: supports
      locator: Sowing Outdoors
    quantity:
      property: sowing_spacing
      unit: in
      min: 3
      max: 4
      basis: Supplier sowing interval, not inferred final stand.
  - id: water
    kind: recommendation
    statement: Keep the seedbed evenly moist through emergence and avoid waterlogging during growth.
    applicability:
      conditions: Supplemental Australian supplier care, not a tested Pinetree package.
    evidence:
    - source_id: hv-burdock
      relation: supports
      locator: Sowing Seeds; Care by growth stage
  - id: weed
    kind: recommendation
    statement: Hand-weed or hoe while young burdock is establishing.
    applicability:
      conditions: Supplemental Australian supplier guidance.
    evidence:
    - source_id: hv-burdock
      relation: supports
      locator: Care by growth stage
  relations:
  - predicate: applies_to
    target: /crops/burdock.md
---

# Sow Takinogawa Long burdock and maintain the young crop

Use labeled Pinetree W416 [burdock](../crops/burdock.md) seed, a soil thermometer, measuring tools, water and prepared ground. Choose an accessible bed for eventual deep digging. Before establishing a full planting, obtain the packet's final stand and row-spacing instructions and a local soil-test nutrient plan.

<a id="soil"></a>
Prepare rich, well-drained, deep loose soil for Takinogawa Long roots.[^pinetree-burdock]

<a id="temperature"></a>
Pinetree directs spring sowing when soil reaches 65 °F.[^pinetree-burdock]

<a id="depth"></a>
Sow ½ inch deep; Pinetree suggests overnight soaking to aid germination.[^pinetree-burdock]

<a id="spacing"></a>
Pinetree specifies sowing 3–4 inches apart.[^pinetree-burdock]

<a id="water"></a>
Keep the seedbed evenly moist through emergence and avoid waterlogging during growth.[^hv-burdock]

<a id="weed"></a>
Hand-weed or hoe while young burdock is establishing.[^hv-burdock]

Editorial sequence: prepare and label the planting, check soil temperature, soak if following that supplier option, then sow, cover and water gently. Record lot, depth and sowing date. Soaking is a supplier option, not an assured improvement: [a Western Australian summer trial](../guides/burdock-western-australia-trials.md#priming) found no significant benefit under its conditions. Inspect moisture and emergence. Final thinning is unresolved; do not silently treat the initial seed interval as a proven final layout. Nutrient quantities and later feeding require site/product evidence; no generic fertilizer dose is supplied.

<a id="investigate"></a>
## Investigate patchy emergence

Compare measured soil temperature and actual sowing depth with this route. Inspect whether the surface dried or stayed saturated and examine an affected seed. Restore suitable moisture and observe subsequent emergence before deciding to reseed. Include bed shape in that inspection: [regional trial evidence](../guides/burdock-western-australia-trials.md#bed-shape) shows why emergence on hot sandy hills should not be assumed equivalent to a flat bed. This is an editorial diagnostic sequence, not proof of a particular pathogen. Supplemental supplier advice associates patchy emergence with cold or dry seedbeds.[^hv-burdock]

For short or forked roots, record obstructions, compaction and feeding history rather than promise a nutrient cure. Bed-depth and regional trial evidence need fuller review. Follow [harvest](harvest-burdock-roots.md); [sources](../sources/burdock-research.md) preserve alternative supplier settings.


[^pinetree-burdock]: [Pinetree Garden Seeds — Takinogawa Long burdock, W416](https://www.superseeds.com/products/takinogawa-long-burdock-120-days).
[^hv-burdock]: [Happy Valley Seeds — How to Grow Burdock in Australia](https://www.happyvalleyseeds.com.au/pages/how-to-grow-burdock).

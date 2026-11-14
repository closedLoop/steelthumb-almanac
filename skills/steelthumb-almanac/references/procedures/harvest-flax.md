---
type: Procedure
title: Harvest seed flax
description: Distinct maturity cues and a small-scale cutting and threshing method.
status: draft
sources:
- id: ndsu-flax
  title: NDSU Extension — Flax Production for Oil and Seed in North Dakota, A1038 (revised September 2026)
  resource: https://www.ndsu.edu/agriculture/extension/publications/flax-production-oil-and-seed-north-dakota
- id: bbgp-flax
  title: 'Backyard Beans and Grains Project / Resilient Seeds — Growing Info Sheet: Flax (revision unspecified)'
  resource: https://www.resilientseeds.com/uploads/7/1/8/6/7186781/flax.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ndsu-maturity
    kind: recommendation
    statement: NDSU recommends harvest when 90% of bolls are brown; stems may remain green.
    applicability:
      conditions: NDSU North Dakota seed-flax field guidance, September 2026; confirm local cultivar and
        growing conditions.
    evidence:
    - source_id: ndsu-flax
      relation: supports
      locator: Harvesting and Storage, opening paragraph
    quantity:
      property: brown_bolls_at_harvest
      unit: '%'
      value: 90
      basis: Proportion of bolls, not seed moisture.
  - id: hand-cut
    kind: recommendation
    statement: In BBGP’s hand route, wait for brown, dry pods and stalks, hold a bundle and cut with a
      scythe or serrated tool.
    applicability:
      conditions: BBGP Pacific Northwest small-scale seed-flax guidance; cultivar and revision unspecified,
        not a replicated global result.
    evidence:
    - source_id: bbgp-flax
      relation: supports
      locator: Page 1, Harvest
  - id: hand-thresh
    kind: recommendation
    statement: Lay bundles on a tarp and tread the pods to release seed; winnow with a steady fan on a
      windless day.
    applicability:
      conditions: BBGP Pacific Northwest small-scale seed-flax guidance; cultivar and revision unspecified,
        not a replicated global result.
    evidence:
    - source_id: bbgp-flax
      relation: supports
      locator: Page 1, Threshing
  relations:
  - predicate: applies_to
    target: /crops/flax.md
---

# Harvest seed flax

Select a method that fits the actual cultivar, climate and available equipment. For hand recovery have a cutting tool, collection tarp and a suitable seed-cleaning space. Clean collection equipment is an editorial handling prerequisite.

<a id="ndsu-maturity"></a>
NDSU recommends harvest when 90% of bolls are brown; stems may remain green.[^ndsu-flax]

<a id="hand-cut"></a>
In BBGP’s hand route, wait for brown, dry pods and stalks, hold a bundle and cut with a scythe or serrated tool.[^bbgp-flax]

<a id="hand-thresh"></a>
Lay bundles on a tarp and tread the pods to release seed; winnow with a steady fan on a windless day.[^bbgp-flax]

The maturity cues differ: the NDSU field method does not require all stems to dry, while BBGP's hand method waits for dry stalks. Do not silently combine them. NDSU discusses straight combining or swathing followed by pickup combining; full machine settings are outside this hand procedure.

Editorial follow-up: examine recovered seed for damage and foreign material and record remaining seed in pods after threshing. Adjust the physical recovery approach to minimize loss; no fixed recovery percentage is established. Seed is recovered, not certified ready for food storage. BBGP's elapsed drying/storage practice is not a measured household endpoint, and the NDSU commercial moisture advice has not been adopted here. Food preparation, drying calibration, contamination assessment, packaging and shelf life remain open.

[Crop hub](../crops/flax.md) · [Source scope](../sources/flax-research.md).


[^ndsu-flax]: [NDSU Extension — Flax Production for Oil and Seed in North Dakota, A1038 (revised September 2026)](https://www.ndsu.edu/agriculture/extension/publications/flax-production-oil-and-seed-north-dakota).
[^bbgp-flax]: [Backyard Beans and Grains Project / Resilient Seeds — Growing Info Sheet: Flax (revision unspecified)](https://www.resilientseeds.com/uploads/7/1/8/6/7186781/flax.pdf).

[Ontario field guidance](../guides/flax-ontario.md) keeps drilled sowing settings and mechanized harvest endpoints separate.

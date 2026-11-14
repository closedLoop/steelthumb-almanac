---
type: Procedure
title: Harvest parsley leaves
description: Use leaf size and outer-stalk selection for physical harvest.
status: draft
sources:
- id: umd-parsley
  title: University of Maryland Extension — Parsley (updated 2023-02-20)
  resource: https://extension.umd.edu/resource/parsley
- id: umn-parsley
  title: University of Minnesota Extension — Growing parsley in home gardens
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-parsley
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: Maryland Extension harvests parsley when leaves reach a usable size.
    applicability:
      conditions: Leaf-purpose crop; no fixed maturity day.
    evidence:
    - source_id: umd-parsley
      relation: supports
      locator: Harvesting
  - id: cut
    kind: recommendation
    statement: Minnesota Extension recommends snipping stalks close to the ground, beginning with the
      outer stalks.
    applicability:
      conditions: Repeated leaf harvest; no entire-crown removal or specified cutting interval.
    evidence:
    - source_id: umn-parsley
      relation: supports
      locator: Quick facts — harvesting
  relations:
  - predicate: applies_to
    target: /crops/parsley.md
---

# Harvest parsley leaves

## Select and cut

Use correctly labeled cultivated parsley, clean scissors and a collection container. Assess usable leaves rather than count days from an unspecified starting event.

<a id="ready"></a>
Maryland Extension harvests parsley when leaves reach a usable size.[^umd-parsley]

<a id="cut"></a>
Minnesota Extension recommends snipping stalks close to the ground, beginning with the outer stalks.[^umn-parsley]

Take the outer-stalk route while leaving the center to observe subsequent growth; do not reinterpret this as uprooting the plant. Record which plant was cut and whether new usable leaves follow. If flowering replaces leaf growth, use the [life-cycle investigation](care-for-parsley.md#second-year).

This procedure ends with fresh leaf harvest. Drying, freezing, commercial cold storage, seed harvest and root-parsley lifting need their own process evidence. No number of harvests, harvest weight or regrowth period is promised. [Crop hub](../crops/parsley.md) · [Sources](../sources/parsley-research.md).


[^umd-parsley]: [University of Maryland Extension — Parsley (updated 2023-02-20)](https://extension.umd.edu/resource/parsley).
[^umn-parsley]: [University of Minnesota Extension — Growing parsley in home gardens](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-parsley).

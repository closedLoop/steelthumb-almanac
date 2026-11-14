---
type: Procedure
title: Harvest lima beans for shelling or dry seed
description: Two seed-harvest stages with physical handling and explicit food-processing gaps.
status: draft
sources:
- id: il-beans
  title: 'University of Illinois Extension — Beans: Hort Answers, undated'
  resource: https://web.extension.illinois.edu/hortanswers/plantdetail.cfm?PlantID=287&PlantTypeID=9
- id: umn-beans
  title: Marissa Schuh and Jill MacKenzie — Growing beans in home gardens, reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-beans
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fresh
    kind: recommendation
    statement: For fresh limas, sample plump, firm pods to check cultivar-specific readiness before the
      seeds become overmature.
    applicability:
      conditions: Fresh shelling; not edible whole-pod harvest.
    evidence:
    - source_id: il-beans
      relation: supports
      locator: Harvest Time, lima paragraph
  - id: dry
    kind: recommendation
    statement: For dry limas, let pods dry completely before threshing.
    applicability:
      conditions: Dry seed purpose; storage moisture acceptance is separate.
    evidence:
    - source_id: umn-beans
      relation: supports
      locator: Other kinds of beans, Lima beans
  - id: raw
    kind: recommendation
    statement: Do not eat lima beans raw.
    applicability:
      conditions: Food lima seed; source warning, not a complete preparation protocol.
    evidence:
    - source_id: umn-beans
      relation: supports
      locator: Other kinds of beans, Lima beans
  relations:
  - predicate: applies_to
    target: /crops/lima-bean.md
---

# Harvest lima beans for shelling or dry seed

Choose fresh shelling or dry grain before picking. Use known food-crop plants, a clean container and the actual cultivar's expected seed appearance. Color alone is not a universal maturity criterion across landraces.

<a id="fresh"></a>
For fresh limas, sample plump, firm pods to check cultivar-specific readiness before the seeds become overmature.[^il-beans]

<a id="dry"></a>
For dry limas, let pods dry completely before threshing.[^umn-beans]

<a id="raw"></a>
Do not eat lima beans raw.[^umn-beans]

Editorial physical sequence: support the branch, detach selected pods gently, open the pod seam and remove the seeds. For dry pods, hand shell a small harvest and separate pod fragments from seed; larger threshing equipment needs its own settings. Inspect sample seeds for damage and reassess the next picking against the chosen purpose. These handling steps are practical editorial implementation, not a published comparative trial.

This page ends at harvested seed, not a ready-to-eat dish. Obtain a lima-specific preparation method for the cultivar and fresh/dry state. No soaking or boiling duration, sealed-storage moisture limit, refrigeration life, canning or freezing protocol is established here. The common-bean procedure does not automatically validate processing of lima landraces. [Care](care-for-lima-bean.md) · [Crop hub](../crops/lima-bean.md) · [Sources](../sources/lima-bean-research.md).


[^il-beans]: [University of Illinois Extension — Beans: Hort Answers, undated](https://web.extension.illinois.edu/hortanswers/plantdetail.cfm?PlantID=287&PlantTypeID=9).
[^umn-beans]: [Marissa Schuh and Jill MacKenzie — Growing beans in home gardens, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-beans).

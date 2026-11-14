---
type: Procedure
title: Harvest snow peas
description: Recognize flat-pod readiness and separate picking from preservation tasks.
status: draft
sources:
- id: umn-peas
  title: Cindy Tong, Marissa Schuh and Jill MacKenzie — Growing peas in home gardens, reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-peas
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: recommendation
    statement: Pick at the cultivar’s full pod length while seeds remain tiny traces.
    applicability:
      conditions: Snow-pea-specific instruction, not shelling or snap-pea maturity.
    evidence:
    - source_id: umn-peas
      relation: supports
      locator: Harvest and storage, Snow peas
  - id: strings
    kind: recommendation
    statement: Remove fibrous pod strings where present and cool the harvest promptly.
    applicability:
      conditions: Fresh snow peas; no preservation process specified.
    evidence:
    - source_id: umn-peas
      relation: supports
      locator: Harvest and storage, Snow peas
  relations:
  - predicate: applies_to
    target: /crops/snow-pea.md
---

# Harvest snow peas

Have the seed packet or cultivar description available to interpret pod size. Inspect the crop repeatedly as pods develop, choosing by stage rather than a universal pod length or sowing-to-harvest date.

<a id="readiness"></a>
Pick at the cultivar’s full pod length while seeds remain tiny traces.[^umn-peas]

<a id="strings"></a>
Remove fibrous pod strings where present and cool the harvest promptly.[^umn-peas]

Editorial handling sequence: identify ready pods, detach without pulling over the support or plant, inspect the collected pods, and transfer promptly to cooling. Recheck younger pods on later visits. Where pods are already tough or strongly swollen, revise the next picking stage rather than applying the sugar-snap readiness test.

This procedure ends at fresh harvest and prompt cooling. Washing, cooking, validated storage duration, freezing and other preservation require maintained food-handling instructions; no room-temperature holding allowance is established here. Record actual cultivar and stage if evaluating quality. [Crop](../crops/snow-pea.md) · [Care](care-for-snow-pea.md).


[^umn-peas]: [Cindy Tong, Marissa Schuh and Jill MacKenzie — Growing peas in home gardens, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-peas).

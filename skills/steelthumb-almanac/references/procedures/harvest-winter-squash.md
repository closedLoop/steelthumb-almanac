---
type: Procedure
title: Harvest mature winter squash
description: Select mature fruit and cut it for type-specific postharvest handling.
status: draft
sources:
- id: osu-squash-storage
  title: Nellie Oehler and Jared Hibbard-Swanson — Preserving pumpkins and winter squash, SP 50-767, revised
    November 2024
  resource: https://extension.oregonstate.edu/catalog/sp-50-767-preserving-pumpkins-winter-squash
- id: isu-winter-squash
  title: Iowa State Extension — What is the proper way to harvest and store winter squash?, updated December
    3, 2024
  resource: https://yardandgarden.extension.iastate.edu/faq/what-proper-way-harvest-and-store-winter-squash
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: recommendation
    statement: Harvest mature fruit with a firm, colored exterior and rind resistant to a fingernail scratch.
    applicability:
      conditions: Cultivar-appropriate color; no single color for every winter squash.
    evidence:
    - source_id: osu-squash-storage
      relation: supports
      locator: Harvesting
  - id: frost
    kind: recommendation
    statement: Harvest before the first frost; freezing exposure reduces keeping quality.
    applicability:
      conditions: Oregon postharvest guidance; local frost forecast supplies timing.
    evidence:
    - source_id: osu-squash-storage
      relation: supports
      locator: Harvesting
  - id: cut
    kind: recommendation
    statement: Cut fruit from the vine with shears, retaining a one-inch stem and avoiding cuts or bruises.
    applicability:
      conditions: Iowa State winter-squash route; not a universal pumpkin stem specification.
    evidence:
    - source_id: isu-winter-squash
      relation: supports
      locator: Harvesting
    quantity:
      property: retained_stem_length
      unit: in
      value: 1
      basis: Stem left attached to harvested fruit.
  relations:
  - predicate: applies_to
    target: /crops/winter-squash.md
---

# Harvest mature winter squash

Use the planted [winter-squash](../crops/winter-squash.md) identity, sharp shears and a collection surface that permits gentle handling. Check local frost forecasts while inspecting fruit.

<a id="maturity"></a>
Harvest mature fruit with a firm, colored exterior and rind resistant to a fingernail scratch.[^osu-squash-storage]

<a id="frost"></a>
Harvest before the first frost; freezing exposure reduces keeping quality.[^osu-squash-storage]

<a id="cut"></a>
Cut fruit from the vine with shears, retaining a one-inch stem and avoiding cuts or bruises.[^isu-winter-squash]

Keep cultivar labels with collected fruit so the next task can distinguish acorn from other types. Editorial sorting: note maturity, injury and freezing history; do not count every collected fruit as suitable for long storage. Inspect questionable fruit before food use rather than assuming curing makes it sound.

Proceed to [curing and storage](cure-store-winter-squash.md). An immature crop facing frost is an unresolved salvage decision, not a promise of ripening after cutting. Poor fruit development leads back to the [care investigation](care-for-winter-squash.md#investigate). [Sources](../sources/winter-squash-research.md).


[^osu-squash-storage]: [Nellie Oehler and Jared Hibbard-Swanson — Preserving pumpkins and winter squash, SP 50-767, revised November 2024](https://extension.oregonstate.edu/catalog/sp-50-767-preserving-pumpkins-winter-squash).
[^isu-winter-squash]: [Iowa State Extension — What is the proper way to harvest and store winter squash?, updated December 3, 2024](https://yardandgarden.extension.iastate.edu/faq/what-proper-way-harvest-and-store-winter-squash).

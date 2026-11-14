---
type: Procedure
title: Establish and care for sansho
description: Dormant nursery-tree field route with moisture and pollen planning.
status: draft
sources:
- id: nibn-culture
  title: NIBN Medicinal Plant Database — Sansho cultivation
  resource: https://mpdb.nibn.go.jp/mpdb-bin/view_cultivation_data.cgi?id=74&lang=ja
- id: nibn-sansho
  title: NIBN Medicinal Plant Database — Sansho plant record
  resource: https://mpdb.nibn.go.jp/mpdb-bin/view_plant_data.cgi?id=34&lang=ja
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: plant-time
    kind: recommendation
    statement: Plant nursery sansho after autumn leaf fall or before spring budbreak.
    applicability:
      conditions: Japanese dormant planting route; local frozen or saturated soil still needs assessment.
    evidence:
    - source_id: nibn-culture
      relation: supports
      locator: 播種，定植および育苗 — 定植
  - id: spacing
    kind: recommendation
    statement: The Japanese cultivation record places field planting positions 4 m apart.
    applicability:
      conditions: Field route, not container size or a proved high-density leaf system.
    evidence:
    - source_id: nibn-culture
      relation: supports
      locator: 播種，定植および育苗 — 定植
    quantity:
      property: plant_spacing
      unit: m
      value: 4
      basis: Distance between field planting positions; row geometry not specified.
  - id: dry-summer
    kind: recommendation
    statement: Use shade cloth when summer conditions would otherwise dry the plants excessively.
    applicability:
      conditions: Conditional moisture-stress response, not a universal fixed shade percentage.
    evidence:
    - source_id: nibn-culture
      relation: supports
      locator: 管理
  - id: prune
    kind: recommendation
    statement: Thin crowded branches during winter dormancy and avoid excessive pruning.
    applicability:
      conditions: Japanese dormant season; preserve tree vigor.
    evidence:
    - source_id: nibn-culture
      relation: supports
      locator: 管理
  - id: site
    kind: recommendation
    statement: Sansho needs fertile soil with moderate moisture retention.
    applicability:
      conditions: Avoid sites that dry severely in summer.
    evidence:
    - source_id: nibn-sansho
      relation: supports
      locator: 生態的特徴; 土壌適正
  - id: pollen
    kind: recommendation
    statement: Include male plants in a fruit-producing planting.
    applicability:
      conditions: Regional production guidance; exact minimal home collection not established.
    evidence:
    - source_id: nibn-culture
      relation: supports
      locator: 播種，定植および育苗 — 定植, male planting provision
  relations:
  - predicate: applies_to
    target: /crops/sansho.md
---

# Establish and care for sansho

Start with healthy identified culinary nursery trees. Record selection, rootstock, known sex and planting history. Choose a site with water access and room for harvest, and obtain a local soil assessment before selecting amendments. The initial task starts with established grafted stock; making rootstocks and grafts is not covered here.

<a id="plant-time"></a>
Plant nursery sansho after autumn leaf fall or before spring budbreak.[^nibn-culture]

<a id="spacing"></a>
The Japanese cultivation record places field planting positions 4 m apart.[^nibn-culture]

<a id="dry-summer"></a>
Use shade cloth when summer conditions would otherwise dry the plants excessively.[^nibn-culture]

<a id="prune"></a>
Thin crowded branches during winter dormancy and avoid excessive pruning.[^nibn-culture]

<a id="site"></a>
Sansho needs fertile soil with moderate moisture retention.[^nibn-sansho]

<a id="pollen"></a>
Include male plants in a fruit-producing planting.[^nibn-culture]

Editorial planting sequence: mark positions, prepare soil around the intact nursery root system, remove the container and plant at the previous soil level. Keep a documented graft above the soil, backfill and water to settle. The database's large prepared pits are not instructions to bury the stem; its fixed lime and manure recipe is not copied without soil context.

Monitor the root zone during establishment and summer dry periods. Supply water when needed while preserving drainage; no universal litre-per-tree schedule is established. Check recent moisture and exposure before attributing wilting to disease. Inspect leaves, shoots and collars for pests or progressive damage; persistent decline needs local diagnosis. Record interventions and subsequent growth separately.

Use restrained pruning for access and branch spacing. Rootstock shoots and uncertain branch identity need resolving before culinary harvest. Record flowering overlap and fruit set, rather than treating male presence as proof of successful pollination. Lack of fruit does not prevent a healthy identified plant from providing young foliage.

The medicinal-plant database's preferred climate and RHS ornamental hardiness statements differ substantially in purpose and range. Neither becomes a worldwide planting-temperature rule. Container overwintering and greenhouse forcing need separate evidence. [Harvest](harvest-sansho-leaves-and-fruit.md) · [Crop](../crops/sansho.md).


[^nibn-culture]: [NIBN Medicinal Plant Database — Sansho cultivation](https://mpdb.nibn.go.jp/mpdb-bin/view_cultivation_data.cgi?id=74&lang=ja).
[^nibn-sansho]: [NIBN Medicinal Plant Database — Sansho plant record](https://mpdb.nibn.go.jp/mpdb-bin/view_plant_data.cgi?id=34&lang=ja).

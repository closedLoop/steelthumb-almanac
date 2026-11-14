---
type: Cultivar
title: Budo sansho
description: Japanese fruit-oriented selection with clonal identity requirements.
status: draft
sources:
- id: nibn-sansho
  title: NIBN Medicinal Plant Database — Sansho plant record
  resource: https://mpdb.nibn.go.jp/mpdb-bin/view_plant_data.cgi?id=34&lang=ja
- id: nibn-culture
  title: NIBN Medicinal Plant Database — Sansho cultivation
  resource: https://mpdb.nibn.go.jp/mpdb-bin/view_cultivation_data.cgi?id=74&lang=ja
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: traits
    kind: descriptive
    statement: Budo sansho resembles Asakura sansho but has thicker fruit peel that separates readily
      from the seed.
    applicability:
      conditions: Named cultivated selection; qualitative description, not a yield trial.
    evidence:
    - source_id: nibn-sansho
      relation: supports
      locator: 形態的特徴 — ブドウザンショウ
  - id: clone
    kind: recommendation
    statement: The cultivation database uses grafting to retain selected sansho lines because seedlings
      are variable.
    applicability:
      conditions: Keep scion and rootstock identities separate.
    evidence:
    - source_id: nibn-culture
      relation: supports
      locator: 繁殖
  relations:
  - predicate: cultivar_of
    target: /crops/sansho.md
---

# Budo sansho

<a id="traits"></a>
Budo sansho resembles Asakura sansho but has thicker fruit peel that separates readily from the seed.[^nibn-sansho]

<a id="clone"></a>
The cultivation database uses grafting to retain selected sansho lines because seedlings are variable.[^nibn-culture]

The English label here represents ブドウザンショウ, also written ぶどう山椒. Keep the supplier's original label and provenance; do not assign an unknown seedling to this selection based on cluster appearance. A rootstock name is not the culinary scion name.

Obtain stock-specific sex, bearing history and pollen advice rather than assuming every named plant fruits alone. Comparative yields, disease resistance, mature container geometry and performance outside the source region remain unverified. [Crop](../crops/sansho.md) · [Field care](../procedures/establish-and-care-for-sansho.md) · [Sources](../sources/sansho-research.md).


[^nibn-sansho]: [NIBN Medicinal Plant Database — Sansho plant record](https://mpdb.nibn.go.jp/mpdb-bin/view_plant_data.cgi?id=34&lang=ja).
[^nibn-culture]: [NIBN Medicinal Plant Database — Sansho cultivation](https://mpdb.nibn.go.jp/mpdb-bin/view_cultivation_data.cgi?id=74&lang=ja).

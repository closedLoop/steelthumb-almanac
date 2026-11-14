---
type: Procedure
title: 'Plant peanut: Utah and Chiba branches'
description: Direct sowing with regional layouts and explicit seed-versus-stand distinctions.
status: draft
sources:
- id: usu-peanut
  title: Taun Beddes and Dan Drost — Peanuts in the Garden, USU Extension, May 2020
  resource: https://extension.usu.edu/yardandgarden/research/peanuts-in-the-garden
- id: chiba-peanut
  title: 'Chiba Prefecture — 落花生: 旬鮮図鑑 (Peanut crop guide)'
  resource: https://www.pref.chiba.lg.jp/ryuhan/pbmgm/zukan/kome/rakkase.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: utah-sow
    kind: recommendation
    statement: USU sows four seeds per mound, 18 inches apart in rows 24 inches apart, 1½ inches deep,
      above 65°F soil temperature.
    applicability:
      conditions: Utah direct-seed route; four is the initial seed count, not a specified final stand.
    evidence:
    - source_id: usu-peanut
      relation: supports
      locator: Planting and Spacing
    quantity:
      property: sowing_depth
      unit: in
      value: 1.5
      basis: Compound Utah layout; soil-temperature threshold and other values retained in statement.
  - id: chiba-season
    kind: recommendation
    statement: Chiba’s general crop guide sows from mid-May to early June.
    applicability:
      conditions: Chiba regional calendar; not a global season.
    evidence:
    - source_id: chiba-peanut
      relation: supports
      locator: 落花生の栽培, 播種
  - id: chiba-sow
    kind: recommendation
    statement: Chiba sows 1–2 shelled seeds about 3 cm deep, with rows 60–70 cm and stations 27–30 cm
      apart; Satonoka uses about 20 cm stations.
    applicability:
      conditions: General Chiba example, with named cultivar exception; not a complete Oomasari Neo package.
    evidence:
    - source_id: chiba-peanut
      relation: supports
      locator: 落花生の栽培, 播種
    quantity:
      property: sowing_depth
      unit: cm
      value: 3
      basis: Approximate depth; rows, stations and seed counts retained in statement.
  relations:
  - predicate: applies_to
    target: /crops/peanut.md
---

# Plant peanut: Utah and Chiba branches

Obtain labeled planting seed for the selected food purpose and season. Prepare a sunny, draining bed, water access and a soil-informed nutrient plan. Choose one regional branch; retain actual sowing date, cultivar, seed count and layout.

## Utah direct sowing

<a id="utah-sow"></a>
USU sows four seeds per mound, 18 inches apart in rows 24 inches apart, 1½ inches deep, above 65°F soil temperature.[^usu-peanut]

Measure soil temperature at the planting site. Sow and cover at the stated depth, label the row and inspect emergence. The source does not specify final thinning for its multiple-seed mounds; resolve that with the selected seed supplier. Do not substitute an individual-plant spacing from another region for mound spacing.

## Chiba direct sowing

<a id="chiba-season"></a>
Chiba’s general crop guide sows from mid-May to early June.[^chiba-peanut]

<a id="chiba-sow"></a>
Chiba sows 1–2 shelled seeds about 3 cm deep, with rows 60–70 cm and stations 27–30 cm apart; Satonoka uses about 20 cm stations.[^chiba-peanut]

Shell planting material, mark the chosen cultivar's stations, sow and cover. Count emergence separately from the initial seed count. The cited overview is a regional example; a current cultivar packet should resolve final stands and any cultivar-specific changes before use. Do not automatically transfer the Satonoka exception to Neo.

For a separately documented seedling alternative, see [Hokkaido](../guides/peanut-hokkaido.md). USU's direct-seed-only wording does not erase that regional evidence. Keep each starting method's steps together.

After sowing, inspect moisture and missing stations before resowing. Continue [care](care-for-peanut.md) and [harvest](harvest-peanut.md). Complete nutrient/inoculant product instructions remain local inputs. [Crop hub](../crops/peanut.md).


[^usu-peanut]: [Taun Beddes and Dan Drost — Peanuts in the Garden, USU Extension, May 2020](https://extension.usu.edu/yardandgarden/research/peanuts-in-the-garden).
[^chiba-peanut]: [Chiba Prefecture — 落花生: 旬鮮図鑑 (Peanut crop guide)](https://www.pref.chiba.lg.jp/ryuhan/pbmgm/zukan/kome/rakkase.html).

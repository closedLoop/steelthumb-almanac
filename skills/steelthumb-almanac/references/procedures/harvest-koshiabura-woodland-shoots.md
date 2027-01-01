---
type: Procedure
title: Harvest koshiabura woodland shoots
description: Select established trees and cut spring shoots while preserving neighboring buds.
status: draft
sources:
- id: ffpri-koshiabura2011
  title: 新潟県森林研究所 — コシアブラ; FFPRI forest-production manual, January 2011, pp. 43–46
  resource: https://www.ffpri.go.jp/pubs/various/documents/tokuyou-manual.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: first-harvest
    kind: descriptive
    statement: The manual starts harvest in the third planting year and withholds harvest until tree height
      exceeds 1 m.
    applicability:
      conditions: Niigata Forest Research Institute woodland-grown koshiabura, FFPRI 2011; established
        trees, not forcing cut branches or a container recipe.
    evidence:
    - source_id: ffpri-koshiabura2011
      relation: supports
      locator: Printed p. 44, section 2-6
    quantity:
      property: tree_height_before_first_harvest
      value: 1
      unit: m
      basis: Tree must exceed this threshold; not shoot length or cut height. Third planting year is the
        earliest stated start.
  - id: bud-cut
    kind: descriptive
    statement: It cuts spring shoots after leaf-stalk elongation, preserving adjacent unopened buds.
    applicability:
      conditions: Niigata Forest Research Institute woodland-grown koshiabura, FFPRI 2011; established
        trees, not forcing cut branches or a container recipe.
    evidence:
    - source_id: ffpri-koshiabura2011
      relation: supports
      locator: Printed p. 44 section 2-6; p. 45 figure 2
  - id: branch-breakage
    kind: descriptive
    statement: The manual warns that pulling downward can break branches at their bases.
    applicability:
      conditions: Niigata Forest Research Institute woodland-grown koshiabura, FFPRI 2011; established
        trees, not forcing cut branches or a container recipe.
    evidence:
    - source_id: ffpri-koshiabura2011
      relation: supports
      locator: Printed p. 44, section 2-6
  relations:
  - predicate: applies_to
    target: /crops/koshiabura.md
---

# Harvest koshiabura woodland shoots

## Before starting

Use established, identified cultivated [koshiabura](../crops/koshiabura.md) in the woodland branch. Have clean scissors and a collection container. This task covers reachable shoots from a stable standing position; access to taller trees and pruning for access require a separate plan. Tool hygiene and this access boundary are editorial implementation.

<a id="first-harvest"></a>
1. Wait until **the third planting year** and tree height **exceeds 1 m**.[^ffpri-koshiabura2011] Height alone does not establish health or readiness; pause on declining trees.

<a id="bud-cut"></a>
2. Select spring shoots after leaf-stalk elongation. Cut with scissors while **preserving adjacent unopened buds**.[^ffpri-koshiabura2011] Inspect the intended cut before closing the blades. Do not interpret the source diagram as permission to remove all buds or as a guaranteed yield progression.

<a id="branch-breakage"></a>
3. Avoid pulling branches downward: they can break at their bases.[^ffpri-koshiabura2011] Leave unreachable shoots for a separately planned access task.

## Follow-up and food handoff

Record which shoots were cut and whether retained buds subsequently grow. Inspect cut sites for damage; suspend further harvesting if growth declines and use the [site/decline investigation](../guides/koshiabura-site-evidence.md#decline). These recording and referral steps are editorial, not a validated recovery schedule. No repeat interval, sustainable harvest fraction or yield guarantee is supplied.

The task ends at collection. Obtain a complete culinary preparation separately; the [food-use context](../crops/koshiabura.md#culinary-context) is not a recipe or storage endpoint. [Evidence inspection](../sources/koshiabura-research.md).

[^ffpri-koshiabura2011]: [新潟県森林研究所 — コシアブラ; FFPRI forest-production manual, January 2011, pp. 43–46](https://www.ffpri.go.jp/pubs/various/documents/tokuyou-manual.pdf).

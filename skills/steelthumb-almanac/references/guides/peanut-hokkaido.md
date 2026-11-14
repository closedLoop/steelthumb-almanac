---
type: Guide
title: 'Peanut in Hokkaido: seedling and tunnel alternative'
description: Short-season regional orientation without inventing a complete protected-system protocol.
status: draft
sources:
- id: hokkaido-peanut
  title: JA Group Hokkaido, from Sapporo agriculture department material — 落花生, undated
  resource: https://ja-dosanko.jp/agriculture/charenge/no4/rakkasei/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: start
    kind: recommendation
    statement: In late April–early May, JA Hokkaido sows fertilized nursery medium in 6 cm pots, transplanting
      at 2–3 true leaves.
    applicability:
      conditions: Hokkaido/Sapporo seedling branch; nursery pots, not final production containers.
    evidence:
    - source_id: hokkaido-peanut
      relation: supports
      locator: タネまき・苗づくり・植え付け, first bullet
    quantity:
      property: nursery_pot_diameter
      unit: cm
      value: 6
      basis: Diameter only; pot depth, seed count and sowing depth absent.
  - id: tunnel
    kind: descriptive
    statement: JA Hokkaido uses a nonwoven tunnel after planting to advance growth.
    applicability:
      conditions: Regional season-extension advice; no greenhouse climate settings.
    evidence:
    - source_id: hokkaido-peanut
      relation: supports
      locator: タネまき・苗づくり・植え付け, fourth bullet
  - id: earth
    kind: recommendation
    statement: At flowering and peg extension, JA Hokkaido removes mulch and earths up across a 20–30
      cm width.
    applicability:
      conditions: Hokkaido bed route; width, not mound height.
    evidence:
    - source_id: hokkaido-peanut
      relation: supports
      locator: 土寄せ
    quantity:
      property: earthing_width
      unit: cm
      min: 20
      max: 30
      basis: Horizontal width at the plant base; not depth.
---

# Peanut in Hokkaido: seedling and tunnel alternative

<a id="start"></a>
In late April–early May, JA Hokkaido sows fertilized nursery medium in 6 cm pots, transplanting at 2–3 true leaves.[^hokkaido-peanut]

<a id="tunnel"></a>
JA Hokkaido uses a nonwoven tunnel after planting to advance growth.[^hokkaido-peanut]

<a id="earth"></a>
At flowering and peg extension, JA Hokkaido removes mulch and earths up across a 20–30 cm width.[^hokkaido-peanut]

The publisher attributes this material to Sapporo's agriculture department. It keeps seedlings warm indoors and waters as needed. Seed depth/count, nursery temperature, hardening, final transplant geometry and tunnel opening/removal rules are not established by the adopted text. Obtain those inputs from local nursery advice before implementing this alternative.

The article's direct-sowing branch is a different starting method. Its calendar images were not interpreted and provide no adopted dates beyond the prose. A nursery-pot diameter is not evidence for growing a complete peanut crop in that pot. A nonwoven tunnel does not establish a controlled greenhouse, hydroponic or aquaponic route.

USU's direct-seed-only statement differs from this explicit seedling method. Preserve the regional alternatives; no comparison trial was inspected to establish which is better. The Hokkaido fertilizer table's component amounts and formulated-product amount do not reconcile arithmetically, so no feeding dose is adopted. Its broad no-control-needed pest statement is not treated as a guarantee.

Choose the actual cultivar and local advice, then use the [crop hub](../crops/peanut.md), [care](../procedures/care-for-peanut.md) and purpose-specific [harvest](../procedures/harvest-peanut.md) to identify remaining decisions. [Source notes](../sources/peanut-research.md).


[^hokkaido-peanut]: [JA Group Hokkaido, from Sapporo agriculture department material — 落花生, undated](https://ja-dosanko.jp/agriculture/charenge/no4/rakkasei/).

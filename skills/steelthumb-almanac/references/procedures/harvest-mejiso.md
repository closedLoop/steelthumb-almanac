---
type: Procedure
title: Harvest green and red mejiso
description: Purpose-specific true-leaf stages and scissor collection for already established food-shoot
  trays.
status: draft
sources:
- id: ja-sakai-shiso
  title: JA Sakai — シソ, 家庭菜園; revision unspecified
  resource: https://www.ja-sakai.or.jp/katei-post/siso/
- id: osaka-mejiso2026
  title: Osaka Prefecture — なにわの伝統野菜, 芽紫蘇 entry; updated 26 June 2026
  resource: https://www.pref.osaka.lg.jp/o120090/nosei/naniwanonousanbutu/dentou.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: green-stage
    kind: recommendation
    statement: Harvest green mejiso before true leaves appear.
    applicability:
      conditions: JA Sakai household mejiso tray illustration; green and red shiso seedling purposes,
        unspecified cultivar and seed lot. Not mature-leaf or perilla-oilseed production.
    evidence:
    - source_id: ja-sakai-shiso
      relation: supports
      locator: つま物や汁の実に簡単な芽ジソ作り, bottom caption 青芽
  - id: red-stage
    kind: recommendation
    statement: Harvest red mejiso around the stage when two true leaves have emerged.
    applicability:
      conditions: JA Sakai household mejiso tray illustration; green and red shiso seedling purposes,
        unspecified cultivar and seed lot. Not mature-leaf or perilla-oilseed production.
    evidence:
    - source_id: ja-sakai-shiso
      relation: supports
      locator: Same illustration, bottom caption 赤芽（むらめ）
    quantity:
      property: red_mejiso_true_leaf_stage
      value: 2
      unit: leaf
      basis: Approximate red-shoot stage, excluding cotyledons; not the green-shoot harvest cue.
  - id: cut
    kind: recommendation
    statement: Collect the shoots by cutting with scissors.
    applicability:
      conditions: JA Sakai household mejiso tray illustration; green and red shiso seedling purposes,
        unspecified cultivar and seed lot. Not mature-leaf or perilla-oilseed production.
    evidence:
    - source_id: ja-sakai-shiso
      relation: supports
      locator: Same illustration, step 3
  relations:
  - predicate: applies_to
    target: /crops/shiso.md
---

# Harvest green or red mejiso

Start with authenticated [shiso](../crops/shiso.md) seedlings already grown for food-shoot use under a documented [tray plan](../guides/mejiso-osaka-planning.md). Keep stock, green/red purpose and growing record. This task covers stage selection and physical collection; it does not commission the nursery or establish raw-food safety.

Have clean scissors and a clean collection container ready, with an appropriate food-handling plan. Use the separate [microgreen water and handling reference](../guides/microgreen-water-and-handling.md) to resolve that handoff. It is general guidance, not a shiso-specific validated process.

## Select the correct stage

<a id="green-stage"></a>
Harvest green mejiso before true leaves appear.[^ja-sakai-shiso]

<a id="red-stage"></a>
Harvest red mejiso around the stage when two true leaves have emerged.[^ja-sakai-shiso]

Distinguish the cotyledons from newly emerging true leaves before selecting shoots. If uncertain, obtain a supplier or grower demonstration; do not replace the visible stage with an arbitrary number of days after sowing. The two color-purpose cues are not interchangeable, and the red cue is not an instruction to wait for two pairs of true leaves.

## Cut and inspect

<a id="cut"></a>
Collect the shoots by cutting with scissors.[^ja-sakai-shiso]

The source supplies no numerical cutting height. As an editorial handling adaptation, hold the selected shoots so the scissors and collected material stay clear of the medium; stop if soil or medium is being pulled into the cut crop. Resolve tray access or tool positioning before continuing. A cleaner-looking cut is not proof of microbial safety.

Keep collection lots distinct and inspect for unexpected material or visible deterioration under the food-handling plan. Record the stage and any handling problem; do not treat the presence of shoots as proof that earlier growing choices were effective. No repeat-cut yield, regrowth schedule, storage lifespan, washing kill step or preservation method is established here. [Source scope and alternative supplier guidance](../sources/mejiso-osaka-research.md).


[^ja-sakai-shiso]: [JA Sakai — シソ, 家庭菜園; revision unspecified](https://www.ja-sakai.or.jp/katei-post/siso/).
[^osaka-mejiso2026]: [Osaka Prefecture — なにわの伝統野菜, 芽紫蘇 entry; updated 26 June 2026](https://www.pref.osaka.lg.jp/o120090/nosei/naniwanonousanbutu/dentou.html).

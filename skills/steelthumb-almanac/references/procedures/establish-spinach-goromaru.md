---
type: Procedure
title: Sow and thin Kanjime Goromaru spinach
description: Named-stock outdoor establishment with source-specific season, depth and thinning stages.
status: draft
sources:
- id: sakata-goromaru-feature
  title: Sakata 園芸通信 — 寒締め吾郎丸 cultivation feature; 12 September 2023
  resource: https://sakata-tsushin.com/yomimono/tokushu/detail_858/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: For cold-conditioned cultivation, Sakata gives early–mid October sowing in warm districts
      and mid–late September in cool or highland districts.
    applicability:
      conditions: Sakata’s 2023 named Kanjime Goromaru outdoor garden guidance; Japanese climate categories,
        not a validated container or global calendar.
    evidence:
    - source_id: sakata-goromaru-feature
      relation: supports
      locator: まき時期
  - id: grooves
    kind: recommendation
    statement: Make level-bottomed grooves 1 cm deep and about 3 cm wide, with 15–20 cm between rows.
    applicability:
      conditions: Sakata’s 2023 named Kanjime Goromaru outdoor garden guidance; Japanese climate categories,
        not a validated container or global calendar.
    evidence:
    - source_id: sakata-goromaru-feature
      relation: supports
      locator: 種まき — まき溝
  - id: sow
    kind: recommendation
    statement: Place seeds 1–2 cm apart, cover with about 1 cm of soil, press lightly and water thoroughly;
      prevent drying until emergence.
    applicability:
      conditions: Sakata’s 2023 named Kanjime Goromaru outdoor garden guidance; Japanese climate categories,
        not a validated container or global calendar.
    evidence:
    - source_id: sakata-goromaru-feature
      relation: supports
      locator: 種まき — 種のまき方
  - id: thin
    kind: recommendation
    statement: Thin to about 3 cm at one to two true leaves, then about 6 cm at three to four true leaves.
    applicability:
      conditions: Sakata’s 2023 named Kanjime Goromaru outdoor garden guidance; Japanese climate categories,
        not a validated container or global calendar.
    evidence:
    - source_id: sakata-goromaru-feature
      relation: supports
      locator: 発芽後の管理 — 間引き
  relations:
  - predicate: applies_to
    target: /crops/spinach.md
---

# Sow and thin Kanjime Goromaru spinach

Use labeled [寒締め吾郎丸 seed](../cultivars/spinach-kanjime-goromaru.md) in a prepared outdoor bed for [annual spinach](../crops/spinach.md). Start only after resolving local soil preparation, drainage, fertility and the actual packet’s sowing window. This task ends at the thinned stand, not at a validated winter crop.

## Establish the stand

<a id="season"></a>
For cold-conditioned cultivation, Sakata gives early–mid October sowing in warm districts and mid–late September in cool or highland districts.[^sakata-goromaru-feature]

<a id="grooves"></a>
Make level-bottomed grooves 1 cm deep and about 3 cm wide, with 15–20 cm between rows.[^sakata-goromaru-feature]

<a id="sow"></a>
Place seeds 1–2 cm apart, cover with about 1 cm of soil, press lightly and water thoroughly; prevent drying until emergence.[^sakata-goromaru-feature]

<a id="thin"></a>
Thin to about 3 cm at one to two true leaves, then about 6 cm at three to four true leaves.[^sakata-goromaru-feature]

Treat the climate labels as supplier categories, not a mapping of every locality. Confirm the local season before choosing a date; cold conditioning here supplies no exposure temperature or duration. Measure and label the rows, record the seed lot and sowing date, and distinguish initial seed placement from retained-plant spacing. These recording steps are editorial.

## Follow up

Inspect emergence and compare gaps with placement, moisture and seed-lot information before resowing. Do not turn a source’s approximate emergence time into a deadline for every soil temperature. Check true leaves before each thinning pass and record the retained spacing.

This is the 2023 feature’s layout. Keep the [2024 interview spacing](../cultivars/spinach-kanjime-goromaru.md#spacing) and [Asahikawa planter route](establish-spinach-asahikawa-planter.md) separate; no averaged spacing or silent container transfer. Local post-emergence irrigation and nutrient plans remain prerequisites. The feature’s unspecified organic compound fertilizer does not establish a transferable nutrient recipe.

Continue to the [named-stock harvest task](harvest-spinach-goromaru.md). [Source review](../sources/spinach-goromaru-research.md).

[^sakata-goromaru-feature]: [Sakata 園芸通信 — 寒締め吾郎丸 cultivation feature; 12 September 2023](https://sakata-tsushin.com/yomimono/tokushu/detail_858/).

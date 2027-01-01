---
type: Procedure
title: 'Divide and replant myoga: Saku Asama spring branch'
description: Pre-bud-growth rhizome division and a separately scoped single-row bed
  layout.
status: draft
sources:
- id: saku-myoga2022
  title: 中嶋 信幸, JA Saku Asama — ミョウガ, 家庭菜園便利帖, JAHOO vol. 272, October 2022, printed
    pp. 8–9 (PDF p. 5)
  resource: https://www.ja-sakuasama.iijan.or.jp/hubfs/JAHOO-2022-10%E6%9C%88%E5%8F%B7.pdf
- id: gunma-myoga
  title: Gunma Prefecture, Gunma Agrinet — みょうが（家庭菜園サポート）, undated HTML, inspected
    31 December 2026
  resource: https://aic.pref.gunma.jp/vegetable/myouga
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: spring-stage
    kind: recommendation
    statement: Divide before buds start growing; the article places spring lifting
      in late March to early April.
    applicability:
      conditions: Dormant cultivated Zingiber mioga for bed replanting; spring branch
        of JA Saku Asama October 2022 guidance, not Osaka-specific or a planter recipe.
    evidence:
    - source_id: saku-myoga2022
      relation: supports
      locator: Printed p. 8, 株分けと定植, first paragraph
  - id: division-length
    kind: recommendation
    statement: Lift the clump and cut rhizomes into 15–20 cm pieces.
    applicability:
      conditions: Dormant cultivated Zingiber mioga for bed replanting; spring branch
        of JA Saku Asama October 2022 guidance, not Osaka-specific or a planter recipe.
    evidence:
    - source_id: saku-myoga2022
      relation: supports
      locator: Printed p. 8, 株分けと定植, first paragraph
    quantity:
      property: rhizome_division_length
      unit: cm
      min: 15
      max: 20
      basis: Length of planting rhizome, not planting depth.
  - id: division-buds
    kind: recommendation
    statement: Retain three to four new buds on each planting piece.
    applicability:
      conditions: Dormant cultivated Zingiber mioga for bed replanting; spring branch
        of JA Saku Asama October 2022 guidance, not Osaka-specific or a planter recipe.
    evidence:
    - source_id: saku-myoga2022
      relation: supports
      locator: Printed p. 8, 株分けと定植, first paragraph
    quantity:
      property: buds_per_division
      unit: count
      min: 3
      max: 4
      basis: New buds in prose; diagram separately labels nodes.
  - id: bed-width
    kind: recommendation
    statement: Use beds 50–60 cm wide for the single-row branch.
    applicability:
      conditions: Dormant cultivated Zingiber mioga for bed replanting; spring branch
        of JA Saku Asama October 2022 guidance, not Osaka-specific or a planter recipe.
    evidence:
    - source_id: saku-myoga2022
      relation: supports
      locator: Printed p. 8, 株分けと定植, second paragraph
    quantity:
      property: bed_width
      unit: cm
      min: 50
      max: 60
      basis: 畝幅 for selected single-row layout; not two-row bed width.
  - id: station-spacing
    kind: recommendation
    statement: Space planting stations 20–30 cm apart.
    applicability:
      conditions: Dormant cultivated Zingiber mioga for bed replanting; spring branch
        of JA Saku Asama October 2022 guidance, not Osaka-specific or a planter recipe.
    evidence:
    - source_id: saku-myoga2022
      relation: supports
      locator: Printed p. 8, 株分けと定植, second paragraph
    quantity:
      property: planting_station_spacing
      unit: cm
      min: 20
      max: 30
      basis: 株間; each station contains the separately stated number of pieces.
  - id: place-pieces
    kind: recommendation
    statement: Place two to three pieces at each station, slightly separated, with
      buds upward.
    applicability:
      conditions: Dormant cultivated Zingiber mioga for bed replanting; spring branch
        of JA Saku Asama October 2022 guidance, not Osaka-specific or a planter recipe.
    evidence:
    - source_id: saku-myoga2022
      relation: supports
      locator: Printed p. 8, 株分けと定植, second paragraph
    quantity:
      property: rhizome_pieces_per_station
      unit: count
      min: 2
      max: 3
      basis: Pieces at a planting station, not buds or one piece per station.
  - id: cover
    kind: recommendation
    statement: Cover with approximately 10 cm of soil.
    applicability:
      conditions: Dormant cultivated Zingiber mioga for bed replanting; spring branch
        of JA Saku Asama October 2022 guidance, not Osaka-specific or a planter recipe.
    evidence:
    - source_id: saku-myoga2022
      relation: supports
      locator: Printed p. 8, 株分けと定植, second paragraph, 覆土
    quantity:
      property: soil_cover
      unit: cm
      value: 10
      basis: Approximate cover thickness from this source; not hole depth.
  - id: dry-weather
    kind: recommendation
    statement: During the source’s June–July dry conditions, irrigate to keep the straw or rice-hull mulch
      moist.
    applicability:
      conditions: Dormant cultivated Zingiber mioga for bed replanting; spring branch
        of JA Saku Asama October 2022 guidance, not Osaka-specific or a planter recipe.
    evidence:
    - source_id: saku-myoga2022
      relation: supports
      locator: Printed p. 8, 定植後の管理, 灌水; June–July dry conditions
  relations:
  - predicate: applies_to
    target: /crops/myoga.md
---

# Divide and replant myoga: Saku Asama spring branch

Use this task for known cultivated [myoga](../crops/myoga.md), not culinary ginger. It selects the single-row spring branch from JA Saku Asama. The crop must be dormant enough for the source’s pre-bud-growth stage; its calendar is regional guidance, not a worldwide planting window.

## Prepare before lifting

Have a suitable prepared bed, local soil-test/nutrient plan, clean digging and cutting tools, length measure, mulch, irrigation access and labels for planting material. The article favors moist, organic-rich ground in partial shade.[^saku-myoga2022] Its unspecified compound-fertilizer formulation is not an executable nutrient recipe here. Confirm local bed preparation before lifting stock; this task does not supply missing product doses.

Inspect stock identity and condition first. Gunma emphasizes disease-free planting rhizomes.[^gunma-myoga] Editorial stop: if rot or unexplained decline is suspected, do not multiply and distribute that clump; seek local diagnosis and clean material. Division is not a demonstrated cure. Visual inspection alone cannot certify disease-free stock.

## Lift and divide

<a id="spring-stage"></a>
Divide before buds start growing; the article places spring lifting in late March to early April.[^saku-myoga2022]

<a id="division-length"></a>
Lift the clump and cut rhizomes into 15–20 cm pieces.[^saku-myoga2022]

<a id="division-buds"></a>
Retain three to four new buds on each planting piece.[^saku-myoga2022]

Keep pieces labeled and prepare them for replanting in the arranged bed. The source’s drawing counts nodes, while the prose counts new buds; use the prose criterion rather than treating those counts as interchangeable. If bud identity or viability is unclear, obtain an experienced grower’s assessment before cutting.

## Place in the prepared bed

<a id="bed-width"></a>
Use beds 50–60 cm wide for the single-row branch.[^saku-myoga2022]

<a id="station-spacing"></a>
Space planting stations 20–30 cm apart.[^saku-myoga2022]

<a id="place-pieces"></a>
Place two to three pieces at each station, slightly separated, with buds upward.[^saku-myoga2022]

<a id="cover"></a>
Cover with approximately 10 cm of soil.[^saku-myoga2022]

Keep these settings together. The [Saga bed route](plant-myoga-bed.md) has different stock/layout instructions, and its hole depth is not the same measurement as this cover thickness. Do not substitute planter groove depth. The two-row alternative in the Saku article is outside this chosen layout.

## Monitor establishment

<a id="dry-weather"></a>
During the source’s June–July dry conditions, irrigate to keep the straw or rice-hull mulch moist.[^saku-myoga2022]

Editorial follow-up: mark planting date, positions, stock source and actual dimensions. Check moisture and emergence rather than assuming a fixed emergence deadline; the source does not provide one. If growth is uneven, compare moisture and planting depth between affected and unaffected positions before disturbing more roots. Refer persistent failure or suspect decay for diagnosis. Review new growth after any justified change.

[Bud harvest](harvest-myoga-buds.md) remains a separate task. Do not apply a shoot-forcing harvest fraction to newly divided material. Exact irrigation volume, local winter protection, ongoing nutrition and recovery yield are unresolved.

## Renewal boundaries

This is a division-and-replanting task, not a universal schedule for removing part of every established bed. The source’s later thinning passages differ in timing and geometry; the [renewal source comparison](../sources/myoga-renewal-research.md) keeps those uncertainties and Gunma’s gradual-renewal branch separate. Osaka, other climates, containers and controlled-water systems need their own assessments.


[^saku-myoga2022]: [中嶋 信幸, JA Saku Asama — ミョウガ, 家庭菜園便利帖, JAHOO vol. 272, October 2022, printed pp. 8–9 (PDF p. 5)](https://www.ja-sakuasama.iijan.or.jp/hubfs/JAHOO-2022-10%E6%9C%88%E5%8F%B7.pdf).

[^gunma-myoga]: [Gunma Prefecture, Gunma Agrinet — みょうが（家庭菜園サポート）, undated HTML, inspected 31 December 2026](https://aic.pref.gunma.jp/vegetable/myouga).

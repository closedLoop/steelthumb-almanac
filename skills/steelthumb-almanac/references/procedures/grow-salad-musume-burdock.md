---
type: Procedure
title: Grow loose-seed Salad Musume burdock
description: Japanese supplier layout, stage-based thinning and careful short-root harvest.
status: draft
sources:
- id: takii-salad-musume
  title: Takii — サラダむすめ, cultivar てがる, crop catalog
  resource: https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000216
- id: takii-burdock-manual
  title: Takii — ゴボウ栽培マニュアル, burdock cultivation manual
  resource: https://www.takii.co.jp/tsk/manual/burdock.html
- id: takii-root-guide
  title: Takii — 人気の葉根菜の育て方 第2回, burdock section
  resource: https://shop.takii.co.jp/simages/shop/selection/konsai1607.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bed
    kind: recommendation
    statement: For Salad Musume, Takii specifies a 60–70 cm bed width with a single sown row.
    applicability:
      conditions: Loose-seed continuous-row option; alternative spot sowing not combined.
    evidence:
    - source_id: takii-salad-musume
      relation: supports
      locator: 栽培の要点
    quantity:
      property: bed_width
      unit: cm
      min: 60
      max: 70
      basis: One row; source 畝幅, not asserted as bed-centre spacing.
  - id: cover
    kind: recommendation
    statement: Cover burdock seed lightly, just enough to hide it.
    applicability:
      conditions: Takii general burdock manual; no numerical depth inferred.
    evidence:
    - source_id: takii-burdock-manual
      relation: supports
      locator: 播種
  - id: thin
    kind: recommendation
    statement: Thin row-sown burdock first after cotyledons open, then to about 10 cm at two or three
      true leaves.
    applicability:
      conditions: General Takii manual supplement to the named loose-seed row route.
    evidence:
    - source_id: takii-burdock-manual
      relation: supports
      locator: 間引きと追肥
    quantity:
      property: retained_spacing
      unit: cm
      value: 10
      basis: Approximate final spacing at 2–3 true leaves.
  - id: weeds
    kind: recommendation
    statement: Weed frequently while burdock is establishing slowly.
    applicability:
      conditions: Early growth; prevent competition without disturbing crop roots.
    evidence:
    - source_id: takii-burdock-manual
      relation: supports
      locator: 間引きと追肥
  - id: feed-stage
    kind: recommendation
    statement: Takii times side-dressing with final thinning and again around five or six true leaves.
    applicability:
      conditions: Timing only; product and soil-specific amounts remain inputs.
    evidence:
    - source_id: takii-burdock-manual
      relation: supports
      locator: 間引きと追肥
  - id: earth-up
    kind: recommendation
    statement: When cultivating and earthing up, leave the growing point uncovered.
    applicability:
      conditions: Light soil movement toward the root collar.
    evidence:
    - source_id: takii-burdock-manual
      relation: supports
      locator: 間引きと追肥
  - id: dig
    kind: recommendation
    statement: Even short-rooted burdock should be dug deeply alongside before lifting.
    applicability:
      conditions: Physical harvest action; do not pull against resistant soil.
    evidence:
    - source_id: takii-root-guide
      relation: supports
      locator: ゴボウ — 4. 収穫
  relations:
  - predicate: applies_to
    target: /crops/burdock.md
---

# Grow loose-seed Salad Musume burdock

Use labeled [Salad Musume / Tegaru](../cultivars/salad-musume-burdock.md) [burdock](../crops/burdock.md) loose seed, prepared deep drained ground, water and digging tools. Confirm the packet's local sowing window and soil-test nutrient plan. This is an editorial combination of the named catalog layout and Takii's general burdock manual; it is not a trial of this combined recipe. It does not apply to seed tape.

<a id="bed"></a>
For Salad Musume, Takii specifies a 60–70 cm bed width with a single sown row.[^takii-salad-musume]

<a id="cover"></a>
Cover burdock seed lightly, just enough to hide it.[^takii-burdock-manual]

<a id="thin"></a>
Thin row-sown burdock first after cotyledons open, then to about 10 cm at two or three true leaves.[^takii-burdock-manual]

<a id="weeds"></a>
Weed frequently while burdock is establishing slowly.[^takii-burdock-manual]

<a id="feed-stage"></a>
Takii times side-dressing with final thinning and again around five or six true leaves.[^takii-burdock-manual]

<a id="earth-up"></a>
When cultivating and earthing up, leave the growing point uncovered.[^takii-burdock-manual]

<a id="dig"></a>
Even short-rooted burdock should be dug deeply alongside before lifting.[^takii-root-guide]

Editorial sequence: prepare a loose, accessible bed, mark its single row, distribute seed and lightly cover. Keep the seedbed from drying during emergence, then thin by observed leaf stage. The seed number per length remains a packet input. The supplier advises deep, drained ground; a measured minimum depth for this short selection and a complete pot/box geometry are still missing. Do not assign it the long-root manual's depth automatically.

Use the chosen product's label and local nutrient interpretation at the stated feeding stages. Numeric nitrogen values in the general manual are nutrient quantities, not grams of any arbitrary fertilizer; this procedure does not supply a universal dose. Inspect moisture and drainage throughout growth. [Existing care](sow-care-takinogawa-burdock.md#water) is a separately sourced qualitative aid, not a transfer of that stock's spacing.

## Check establishment and harvest

For sparse emergence, examine drying, crusting and burial depth before adding seed or nutrients; record whether a moisture/depth correction improves subsequent emergence. [Western Australian evidence](../guides/burdock-western-australia-trials.md) qualifies any assumption that soaking always improves results. For harvest, use the named cultivar's approximate size/time as inspection cues, excavate beside a sample root, lift gently and examine usable condition before lifting the full planting.

Protected systems, container geometry, exact irrigation and Japanese local seasonal calendars need additional inspection. [Source scope](../sources/burdock-research.md).


[^takii-salad-musume]: [Takii — サラダむすめ, cultivar てがる, crop catalog](https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000216).
[^takii-burdock-manual]: [Takii — ゴボウ栽培マニュアル, burdock cultivation manual](https://www.takii.co.jp/tsk/manual/burdock.html).
[^takii-root-guide]: [Takii — 人気の葉根菜の育て方 第2回, burdock section](https://shop.takii.co.jp/simages/shop/selection/konsai1607.html).

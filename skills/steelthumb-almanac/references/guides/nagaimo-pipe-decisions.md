---
type: Guide
title: Choose evidence for nagaimo pipe cultivation
description: Distinguish buried pipe methods, yam identity, incompatible fill directions and reported
  failures.
status: draft
sources:
- id: ymmfarm-pipe
  title: Yamamu Farm — Yam pipe cultivation
  resource: https://ymmfarm.com/cultivation/veg/yam/
- id: masada-jinenjo
  title: Masada Shizen Farm — Jinenjo Clever Pipe guide
  resource: https://jinenjyo.net/pages/72/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fill-disagreement
    kind: descriptive
    statement: Yamamu Farm directs filling the pipe completely.
    applicability:
      conditions: Grower guide combining nagaimo and jinenjo; differs from supplier nagaimo branch.
    evidence:
    - source_id: ymmfarm-pipe
      relation: supports
      locator: クレバーパイプへ土入れ
  - id: outcome
    kind: descriptive
    statement: Yamamu Farm reports misshapen short-form nagaimo and suggests uneven filling as a possible
      cause.
    applicability:
      conditions: Published grower account; suggested cause is untested, not a general failure rate.
    evidence:
    - source_id: ymmfarm-pipe
      relation: supports
      locator: 収穫, final photo caption and discussion
  - id: species-boundary
    kind: descriptive
    statement: Masada’s detailed pipe guide specifies jinenjo planting stock.
    applicability:
      conditions: Manufacturer jinenjo method, not a nagaimo-specific instruction set.
    evidence:
    - source_id: masada-jinenjo
      relation: supports
      locator: 'Materials list and step 6: 一本種'
---

# Choose evidence for nagaimo pipe cultivation


A buried pipe is an alternative tuber-growing arrangement to investigate, not evidence that a balcony pot or fabric bag is suitable. Start with the [crop's identity and regional restrictions](../crops/chinese-yam.md). Use the [supplier-specific bed-preparation task](../procedures/prepare-nagaimo-pipe-bed.md) only with the matching equipment and a compatible plan for the remaining season.

## Do not merge the fill instructions

<a id="fill-disagreement"></a>
Yamamu Farm directs filling the pipe completely.[^ymmfarm-pipe]

<a id="outcome"></a>
Yamamu Farm reports misshapen short-form nagaimo and suggests uneven filling as a possible cause.[^ymmfarm-pipe]

The preparation task preserves its own supplier branch. The grower's uncertain explanation does not establish causation or justify selecting a new fill percentage. Before execution, obtain instructions for the exact crop and model; do not average conflicting settings. A future comparison would need stock identity, soil properties, fill/compaction method, irrigation, observed shape and damaged/undamaged harvest counts. No such comparison is supplied here.

## Keep species-specific routes separate

<a id="species-boundary"></a>
Masada’s detailed pipe guide specifies jinenjo planting stock.[^masada-jinenjo]

The manufacturer's original page was read through planting, maintenance and harvest. Its directions are a future evidence lead for a separately identified jinenjo collection. They do not close the nagaimo irrigation or nutrition gaps merely because the equipment name matches.

## Remaining route decisions

| Decision | Current evidence boundary / next action |
| --- | --- |
| Equipment and bed geometry | Supported by the linked supplier preparation task; no optimum or comparative performance demonstrated |
| Planting | [Receiver alignment and cover](../procedures/plant-nagaimo-pipe-bed.md) now documented; stock preparation and local season still need confirmation |
| Whole-season care | Inspect a compatible local watering/fertility/support plan; avoid combining species-specific recipes |
| Harvest | [Supplier readiness and pipe opening](../procedures/harvest-nagaimo-pipes.md) documented; local seasonal transfer and storage remain unresolved |
| Container / hydroponic transfer | Unresolved; require actual rooting space, medium or solution, drainage and support evidence |
| Escapes | Pipe burial is not a tested control for bulbils or tuber fragments; retain regional restrictions |

[Inspected sources](../sources/chinese-yam-research.md). Published outside experience is summarized as source evidence, not converted into an Almanac field report or invented outcome.


[^ymmfarm-pipe]: [Yamamu Farm — Yam pipe cultivation](https://ymmfarm.com/cultivation/veg/yam/).
[^masada-jinenjo]: [Masada Shizen Farm — Jinenjo Clever Pipe guide](https://jinenjyo.net/pages/72/).

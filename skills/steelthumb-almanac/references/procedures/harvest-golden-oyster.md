---
type: Procedure
title: Harvest cultivated golden oysters
description: Supplier harvest mechanics and culinary cue, with food-storage and preservation
  gaps explicit.
status: draft
sources:
- id: ns-fruiting-booklet
  title: North Spore Fruiting Block Instruction Booklet — Golden Oyster and general
    care sections
  resource: https://cdn.shopify.com/s/files/1/2418/8179/files/FruitingBlockBookletUpdated.pdf?v=1675891153
- id: kinokkusu-tamogi-logs
  title: Kinokkusu — たもぎたけの自然栽培・原木栽培法 (short-log instructions in body)
  resource: https://www.kinokkusu.co.jp/saibai/sa-g-tamo.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ns-stage
    kind: recommendation
    statement: Harvest just before the caps flatten, removing the cluster gently to
      limit breakage.
    applicability:
      conditions: Existing labeled North Spore golden oyster prepared block; regional
        growing/disposal suitability and matching lot instructions must be resolved
        first.
    evidence:
    - source_id: ns-fruiting-booklet
      relation: supports
      locator: Printed p. 5 (PDF p. 4), Golden Oyster, Harvest notes
  - id: ns-remove
    kind: recommendation
    statement: The booklet’s general harvesting method twists the cluster from its
      base; a knife or scissors is an alternative.
    applicability:
      conditions: North Spore general prepared-block harvest instructions applied
        to its cultivated golden oyster.
    evidence:
    - source_id: ns-fruiting-booklet
      relation: supports
      locator: Printed p. 16 (PDF p. 9), Harvesting
  - id: ns-cooking-cue
    kind: recommendation
    statement: The golden-oyster section recommends cooking until released liquid
      has evaporated and browning begins.
    applicability:
      conditions: Existing labeled North Spore golden oyster prepared block; regional
        growing/disposal suitability and matching lot instructions must be resolved
        first.
    evidence:
    - source_id: ns-fruiting-booklet
      relation: supports
      locator: Printed p. 5 (PDF p. 4), Golden Oyster, Flavor
  - id: kinokkusu-log-stage
    kind: recommendation
    statement: For its short-log route, Kinokkusu recommends harvesting when caps
      are about eight-tenths open.
    applicability:
      conditions: Kinokkusu Japanese tamogitake short-log plug-spawn route; locally
        suitable site, identified wood and confirmed compatible product required.
    evidence:
    - source_id: kinokkusu-tamogi-logs
      relation: supports
      locator: 7 収穫
  relations:
  - predicate: applies_to
    target: /crops/golden-oyster.md
---

# Harvest cultivated golden oysters

Use this page only for identified, cultivated [golden oyster](../crops/golden-oyster.md) from a labeled block following its [matched instructions](establish-golden-oyster.md), or the separately identified Japanese log branch below. It is not a wild-mushroom identification key. Resolve uncertain identity or abnormal growth with an appropriate expert before food use; a yellow cap alone does not establish identity.

## North Spore prepared-block harvest

<a id="ns-stage"></a>
Harvest just before the caps flatten, removing the cluster gently to limit breakage.[^ns-fruiting-booklet]

<a id="ns-remove"></a>
The booklet’s general harvesting method twists the cluster from its base; a knife or scissors is an alternative.[^ns-fruiting-booklet]

Use the readiness cue rather than a universal diameter or a combined 7–21-day calendar. Record harvest date and actual mass; those are editorial recordkeeping steps, not expected yields. The source does not establish a measured packing density or a species-specific cold-storage deadline.

## Japanese short-log branch

<a id="kinokkusu-log-stage"></a>
For its short-log route, Kinokkusu recommends harvesting when caps are about eight-tenths open.[^kinokkusu-tamogi-logs]

This is a visual developmental description (傘が８分開き), not a measured 80% cap diameter or a fixed cap size. The supplier says fully opened caps keep less well and break more readily.[^kinokkusu-tamogi-logs] Obtain the log-route picking technique and food-handling method locally; the prepared-block twisting method above is not automatically prescribed for wood. Start from [the matched log care sequence](care-for-golden-oyster-logs-japan.md).

## Cooking and storage boundary

<a id="ns-cooking-cue"></a>
The golden-oyster section recommends cooking until released liquid has evaporated and browning begins.[^ns-fruiting-booklet]

This is a culinary cue, not a validated time/temperature process or a complete recipe. Obtain a method appropriate to the mushroom quantity, piece size and heat delivery before serving. Household refrigeration limits, preservation, packaging and market handling still need species-appropriate evidence; genus-level shelf-life summaries are not a golden-oyster safety deadline.

For used prepared blocks, consult [spent-block disposal planning](dispose-golden-oyster-blocks.md). For Japanese logs, confirm local spent-wood handling; the Canadian kit advice does not supply that route. Keep food and culture records separate. [Source notes](../sources/golden-oyster-research.md).

[^ns-fruiting-booklet]: [North Spore Fruiting Block Instruction Booklet — Golden Oyster and general care sections](https://cdn.shopify.com/s/files/1/2418/8179/files/FruitingBlockBookletUpdated.pdf?v=1675891153).

[^kinokkusu-tamogi-logs]: [Kinokkusu, Japanese tamogitake log cultivation](https://www.kinokkusu.co.jp/saibai/sa-g-tamo.html), section 7.

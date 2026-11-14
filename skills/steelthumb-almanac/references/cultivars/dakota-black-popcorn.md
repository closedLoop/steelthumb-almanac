---
type: Cultivar
title: Dakota Black popcorn
description: Named supplier ground route with scoped maturity and container limits.
status: draft
sources:
- id: baker-creek-dakota
  title: Baker Creek — Dakota Black Popcorn (undated product and growing guidance)
  resource: https://www.rareseeds.com/corn-dakota-black-popcorn
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Baker Creek describes Dakota Black as popcorn with dark reddish-black ears.
    applicability:
      conditions: Baker Creek Dakota Black popcorn instructions; supplier claims without disclosed trial
        location or independent validation.
    evidence:
    - source_id: baker-creek-dakota
      relation: supports
      locator: Description
  - id: site
    kind: recommendation
    statement: The supplier specifies full sun and rich, well-draining soil.
    applicability:
      conditions: Baker Creek Dakota Black popcorn instructions; supplier claims without disclosed trial
        location or independent validation.
    evidence:
    - source_id: baker-creek-dakota
      relation: supports
      locator: Growing Tips
  - id: layout
    kind: recommendation
    statement: Sow 1–2 inches deep, about 12 inches apart, with rows 18–24 inches apart in a block of
      four to six rows; thin to the strongest plant per spacing.
    applicability:
      conditions: Baker Creek Dakota Black popcorn instructions; supplier claims without disclosed trial
        location or independent validation.
    evidence:
    - source_id: baker-creek-dakota
      relation: supports
      locator: How to Sow and Plant
    quantity:
      property: sowing_depth
      unit: in
      min: 1
      max: 2
      basis: Supplier cultivar route; not a texture-specific depth formula.
  - id: maturity-estimate
    kind: descriptive
    statement: Baker Creek estimates about 85 days from planting to harvest for Dakota Black.
    applicability:
      conditions: Baker Creek Dakota Black popcorn instructions; supplier claims without disclosed trial
        location or independent validation.
    evidence:
    - source_id: baker-creek-dakota
      relation: supports
      locator: FAQ, How long does it take for Dakota Black popcorn to mature?
    quantity:
      property: estimated_planting_to_harvest
      unit: day
      value: 85
      basis: Supplier approximation without trial location or weather basis; not guaranteed.
  - id: container-limit
    kind: descriptive
    statement: Baker Creek does not recommend growing Dakota Black in containers.
    applicability:
      conditions: Baker Creek Dakota Black popcorn instructions; supplier claims without disclosed trial
        location or independent validation.
    evidence:
    - source_id: baker-creek-dakota
      relation: supports
      locator: FAQ, Can I grow Dakota Black popcorn in containers?
  relations:
  - predicate: cultivar_of
    target: /crops/popcorn.md
---

# Dakota Black popcorn

<a id="identity"></a>
Baker Creek describes Dakota Black as popcorn with dark reddish-black ears.[^baker-creek-dakota]

<a id="site"></a>
The supplier specifies full sun and rich, well-draining soil.[^baker-creek-dakota]

<a id="layout"></a>
Sow 1–2 inches deep, about 12 inches apart, with rows 18–24 inches apart in a block of four to six rows; thin to the strongest plant per spacing.[^baker-creek-dakota]

<a id="maturity-estimate"></a>
Baker Creek estimates about 85 days from planting to harvest for Dakota Black.[^baker-creek-dakota]

<a id="container-limit"></a>
Baker Creek does not recommend growing Dakota Black in containers.[^baker-creek-dakota]

## Select and establish

Retain the actual seed packet and lot. Check local season length and the packet's starting conditions before using the estimate. The supplier does not provide a location-specific maturity trial; this is not evidence that the crop will mature in Sweden, Ontario or every other region.

Keep this cultivar's spacing package separate from the [Minnesota general route](../procedures/sow-popcorn.md#layout). Its wider within-row spacing is not a reason to average both recommendations. Record the chosen layout and surviving stand. Exact emergence expectations and seed-lot performance remain packet inputs.

The container statement is supplier advice for this cultivar, not proof that all popcorn is impossible in pots. Do not transfer the [On Deck sweet-corn container setup](on-deck-sweet-corn.md) to Dakota Black: crop purpose and cultivar differ.

## Care, harvest and investigation

[Outdoor popcorn care](../procedures/care-for-popcorn.md) and [harvest/drying assessment](../procedures/harvest-popcorn.md) provide explicitly regional extension steps. Combining them with this supplier layout is an editorial route, not a tested package. Complete local nitrogen/product and pollen-isolation planning before planting. The source's seed-saving isolation statement is not adopted as an eating-quality guarantee or a complete seed-saving procedure.

For failure to mature, record planting date, actual silking date, weather and kernel/husk condition. Compare observed maturity with the supplier estimate; an overrun alone does not diagnose disease. Seek a locally trialed cultivar/season package for the next planting. For poor popping, retain crop identity and drying observations and use the linked assessment; do not infer safe storage from popping quality.

[Crop hub](../crops/popcorn.md) · [Inspected sources](../sources/popcorn-research.md). Regional trials, containers, protected/soilless culture and measured food storage remain open.


[^baker-creek-dakota]: [Baker Creek — Dakota Black Popcorn (undated product and growing guidance)](https://www.rareseeds.com/corn-dakota-black-popcorn).

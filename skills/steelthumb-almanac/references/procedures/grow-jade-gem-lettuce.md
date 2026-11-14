---
type: Procedure
title: Grow Jade Gem lettuce for small heads
description: Supplier seed-to-head sequence with labeled fertilizer input and explicit container limitations.
status: draft
sources:
- id: renee-jade-gem
  title: Renee's Garden — Heirloom Container Lettuce, Jade Gem Organic, SKU 3037
  resource: https://www.reneesgarden.com/collections/lettuces/products/lettuce-container-organic-jade-gem
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Start Jade Gem outdoors in cool spring conditions, in full sun and fertile, well-drained
      soil.
    applicability:
      conditions: Renee's Garden Jade Gem seed, supplier outdoor growing instructions; no assumed equivalence
        with Little Gem or other seed lots.
    evidence:
    - source_id: renee-jade-gem
      relation: supports
      locator: Start seeds outdoors
  - id: sow
    kind: recommendation
    statement: Sow ¼ inch deep and 1 inch apart, then thin to 8 inches between plants.
    applicability:
      conditions: Renee's Garden Jade Gem seed, supplier outdoor growing instructions; no assumed equivalence
        with Little Gem or other seed lots.
    evidence:
    - source_id: renee-jade-gem
      relation: supports
      locator: Start seeds outdoors
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Outdoor seed covering depth; initial and final spacing separately stated.
  - id: water
    kind: recommendation
    statement: Keep the soil evenly moist without saturation; in heat, provide afternoon shade and check
      water daily.
    applicability:
      conditions: Renee's Garden Jade Gem seed, supplier outdoor growing instructions; no assumed equivalence
        with Little Gem or other seed lots.
    evidence:
    - source_id: renee-jade-gem
      relation: supports
      locator: Start seeds outdoors; Growing notes
  - id: feed
    kind: recommendation
    statement: The supplier calls for liquid fertilizer every two weeks.
    applicability:
      conditions: Renee's Garden Jade Gem seed, supplier outdoor growing instructions; no assumed equivalence
        with Little Gem or other seed lots.
    evidence:
    - source_id: renee-jade-gem
      relation: supports
      locator: Growing notes
    quantity:
      property: feeding_interval
      unit: week
      value: 2
      basis: Supplier interval, not nutrient concentration or dose.
  - id: ready
    kind: recommendation
    statement: Harvest when the small heads are solid and filled out; remove overmature plants that begin
      bolting.
    applicability:
      conditions: Renee's Garden Jade Gem seed, supplier outdoor growing instructions; no assumed equivalence
        with Little Gem or other seed lots.
    evidence:
    - source_id: renee-jade-gem
      relation: supports
      locator: Harvest and use
  relations:
  - predicate: applies_to
    target: /crops/head-lettuce.md
---

# Grow Jade Gem lettuce for small heads

Use labeled [Jade Gem seed](../cultivars/lettuce-jade-gem.md), a prepared soil bed, water and a fertilizer labeled for the selected growing arrangement. Read the fertilizer's concentration, application and medium instructions before planting; the interval below cannot supply a product dose. This is a named-stock branch of [head lettuce](../crops/head-lettuce.md), separate from the Minnesota regional layout.

<a id="site"></a>
Start Jade Gem outdoors in cool spring conditions, in full sun and fertile, well-drained soil.[^renee-jade-gem]

<a id="sow"></a>
Sow ¼ inch deep and 1 inch apart, then thin to 8 inches between plants.[^renee-jade-gem]

<a id="water"></a>
Keep the soil evenly moist without saturation; in heat, provide afternoon shade and check water daily.[^renee-jade-gem]

<a id="feed"></a>
The supplier calls for liquid fertilizer every two weeks.[^renee-jade-gem]

<a id="ready"></a>
Harvest when the small heads are solid and filled out; remove overmature plants that begin bolting.[^renee-jade-gem]

Thin carefully as seedlings develop. The supplier does not specify a row distance here: choose a bed arrangement that preserves its final plant spacing and record that layout as an editorial choice. Do not replace it with the listed pot counts without resolving the [container discrepancy](../sources/head-lettuce-research.md#jade-layout).

For physical cutting, use the separately sourced [whole-head harvest action](harvest-head-lettuce.md#cut). This is an explicit combination of the supplier's readiness cue with Minnesota's cutting instruction, not a claim that the supplier specifies a cut height or a second head.

Editorial follow-up: record emergence, thinning, recent heat, root-zone moisture and any elongating central stalk. Distinguish bolting from a short plant that has not yet filled its head; compare actual spacing and plant stage before changing feed. Apply the source's removal instruction to bolting plants and record results of the next cool-season sowing. Collapsing seedlings, lesions or persistent unexplained decline require local diagnosis. No quantitative irrigation volume or bolting-reversal treatment is supplied.


[^renee-jade-gem]: [Renee's Garden — Heirloom Container Lettuce, Jade Gem Organic, SKU 3037](https://www.reneesgarden.com/collections/lettuces/products/lettuce-container-organic-jade-gem).

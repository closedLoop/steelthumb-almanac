---
type: Source
title: Head lettuce research sources
description: Inspected regional extension guidance, distinct harvest purposes and remaining system gaps.
status: draft
sources:
- id: umn-head2024
  title: Marissa Schuh and Jill MacKenzie — Growing lettuce, endive and radicchio in home gardens; University
    of Minnesota Extension, reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-lettuce-endive-and-radicchio
- id: umd-head2026
  title: University of Maryland Extension — Growing Lettuce in a Home Garden; updated 25 March 2026
  resource: https://extension.umd.edu/resource/growing-lettuce-home-garden
- id: rhs-head
  title: RHS Advice Team — How to grow lettuce
  resource: https://www.rhs.org.uk/vegetables/lettuce/grow-your-own
- id: renee-jade-gem
  title: Renee's Garden — Heirloom Container Lettuce, Jade Gem Organic, SKU 3037
  resource: https://www.reneesgarden.com/collections/lettuces/products/lettuce-container-organic-jade-gem
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: containers
    kind: recommendation
    statement: RHS specifies containers at least 30 cm wide and deep, using peat-free multipurpose compost,
      for lettuce transplants.
    applicability:
      conditions: UK container transplant guidance; exact cultivar layout and feed product still needed.
    evidence:
    - source_id: rhs-head
      relation: supports
      locator: Planting
    quantity:
      property: minimum_container_width
      unit: cm
      value: 30
      basis: Width minimum; depth minimum also 30 cm.
---

# Head lettuce research sources

Inspected 2026-09-28: Minnesota original page, soil/fertilizer, lettuce types, direct sowing, HTML spacing table, watering, bolting and harvest; Maryland original planting/type/care/harvest sections; RHS original identity, sowing, planting, care and harvest sections. The listed dates are page review/update dates, not growing trials. Linked videos, diagnostic pages and supplier packets were not inspected.

The [crop hub](../crops/head-lettuce.md) links to a [Minnesota bed procedure](../procedures/sow-head-lettuce-minnesota.md) and [type-specific harvest](../procedures/harvest-head-lettuce.md). Guidance is regional extension advice, not a controlled comparison or field outcome.

## Regional differences

Minnesota and RHS use different row-layout conventions; no optimum is inferred. Maryland describes crisphead as difficult in its warming season, while RHS describes comparative bolting resistance. These are not used to rank all crisphead cultivars universally. Named stock, seasonal trial evidence and the intended comparison are needed to resolve that question. Minnesota soil-test advice and a generic fertilizer example coexist; this collection requires a local nutrient plan rather than applying the example universally.

## Container lead with supported dimensions

<a id="containers"></a>
RHS specifies containers at least 30 cm wide and deep, using peat-free multipurpose compost, for lettuce transplants.[^rhs-head]

This identifies a usable geometry constraint, not a completed pot route. Obtain exact head-cultivar spacing, medium nutrient content and a labeled feeding plan before choosing count and fertilizer. Fabric-specific drainage, winter protection, greenhouse ventilation and head-harvest performance in hydroponic/aquaponic/aeroponic systems remain unreviewed. No automatic transfer from the existing leaf-lettuce routes.

No underlying comparative trials, market-yield estimate, nutrition analysis or personal garden observations were adopted. Original summaries only; no source images or tables reproduced.


[^umn-head2024]: [Marissa Schuh and Jill MacKenzie — Growing lettuce, endive and radicchio in home gardens; University of Minnesota Extension, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-lettuce-endive-and-radicchio).
[^umd-head2026]: [University of Maryland Extension — Growing Lettuce in a Home Garden; updated 25 March 2026](https://extension.umd.edu/resource/growing-lettuce-home-garden).
[^rhs-head]: [RHS Advice Team — How to grow lettuce](https://www.rhs.org.uk/vegetables/lettuce/grow-your-own).


<a id="jade-layout"></a>
## Jade Gem stock and container discrepancy

Inspected 2026-09-28: fetched original supplier HTML after web-reader failure and read product identity, Start seeds outdoors, Growing notes, Harvest and use, and Container Growing. Added [Jade Gem](../cultivars/lettuce-jade-gem.md) and its [outdoor procedure](../procedures/grow-jade-gem-lettuce.md). No customer review, yield promise, video or linked article was used as evidence.

The page gives final thinning at 8 inches but separately lists three full heads in an 8-inch pot, plus other container counts. Their geometric relationship and container depth are not explained; counts are not adopted as a verified layout. Ask the supplier which spacing convention and head size those counts assume before using them. No inference that listed pots are fabric trials.

Also inspected UC ANR's original *Growing Lettuce in Containers* (27 August 2025; article by Nanelle Jones-Sullivan): <https://ucanr.edu/node/161680/printable/print>. It describes a shallower general lettuce container than the RHS transplant example and advises following container fertilizer labels. It does not authenticate Jade Gem pot counts or establish a head-specific nutrient recipe. No additional quantitative instruction adopted from this article.

[^renee-jade-gem]: [Renee's Garden — Heirloom Container Lettuce, Jade Gem Organic, SKU 3037](https://www.reneesgarden.com/collections/lettuces/products/lettuce-container-organic-jade-gem).

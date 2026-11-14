---
type: Guide
title: Japanese apricot material and crop-load decisions
description: Harvest purpose, frost-site choice and bounded thinning evidence.
status: draft
sources:
- id: ja-nagano-2020
  title: JA Green Nagano — EverGreen November 2020, p. 14, apricot column
  resource: https://www.ja-grn.iijan.or.jp/hubfs/EverGreen/docs/2020/202011evergreen.pdf
- id: naro-apricot-2014
  title: Hideaki Yaegaki and colleagues — New Apricot Cultivars Ohisamacot and Nikonicot, Bulletin NARO
    Institute of Fruit Tree Science 18:1–12 (2014)
  resource: https://www.naro.go.jp/publicity_report/publication/archive/files/kakenhou18-1nikoniko.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: purpose
    kind: descriptive
    statement: Nagano guidance distinguishes processing-oriented Yamagata 3 and Niigata Omi, fresh-use
      Harcot, and dual-purpose Shinshu Omi.
    applicability:
      conditions: JA Green Nagano November 2020 regional guidance; names and intended fruit use, not preservation
        instructions.
    evidence:
    - source_id: ja-nagano-2020
      relation: supports
      locator: p. 14, cultivar boxes, 食味
  - id: frost-site
    kind: recommendation
    statement: Avoid cold-air pathways and frost-collecting hollows when selecting an apricot site.
    applicability:
      conditions: JA Green Nagano regional orchard advice; local frost assessment still needed.
    evidence:
    - source_id: ja-nagano-2020
      relation: supports
      locator: p. 14, あんずについて〈全般〉
  - id: trial-thinning
    kind: descriptive
    statement: The Tsukuba trial thinned in May to one fruit per 5–6 cm, aiming to prevent mature fruits
      from touching.
    applicability:
      conditions: Trial management during 2005–2008; Ohisamacot, Nikonicot, Heiwa and Harcot; not a universal
        calendar or optimized spacing.
    evidence:
    - source_id: naro-apricot-2014
      relation: supports
      locator: pp. 3–4, 育成地における特性
    quantity:
      property: retained_fruit_spacing
      unit: cm
      min: 5
      max: 6
      basis: One fruit per interval in the Tsukuba trial; May timing belongs to that site.
---

# Japanese apricot material and crop-load decisions

Start with the [apricot identity](../crops/apricot.md), then labeled cultivar and intended fruit use. This guide concerns apricot, not a general route for plants marketed as Japanese plum or ume.

<a id="purpose"></a>
Nagano guidance distinguishes processing-oriented Yamagata 3 and Niigata Omi, fresh-use Harcot, and dual-purpose Shinshu Omi.[^ja-nagano-2020]

<a id="frost-site"></a>
Avoid cold-air pathways and frost-collecting hollows when selecting an apricot site.[^ja-nagano-2020]

<a id="trial-thinning"></a>
The Tsukuba trial thinned in May to one fruit per 5–6 cm, aiming to prevent mature fruits from touching.[^naro-apricot-2014]

## Use evidence without exporting the trial calendar

[Ohisamacot](../cultivars/ohisamacot-apricot.md) and [Nikonicot](../cultivars/nikonicot-apricot.md) link their own identity and set evidence. Editorial workflow: record scion/rootstock, bloom, fruit set and retained fruit distribution; ask the regional nursery or extension adviser to resolve thinning stage and removal technique for that tree. The trial spacing is a documented management treatment, not a comparison proving the best crop load. Do not thin a frost-depleted tree merely because the calendar says May.

When fruit stays small, distinguish a heavily set branch from sparse set or general decline. Record size, load and moisture before changing management, then follow remaining fruit through harvest. This guide does not establish an independent causal diagnosis or a complete thinning procedure.

## Remaining route decisions

Resolve nursery planting level, spacing, support and training before establishment. The [existing care guide](apricot-care-and-fruit-set.md) and [harvest task](../procedures/harvest-apricots.md) retain their source regions; they are not silently relabeled Japanese protocols. Fresh/processing purpose does not authorize a drying, canning or kernel-use method. Pot, greenhouse and soilless routes require separate evidence. [Inspected sources and limitations](../sources/apricot-japan-research.md).


[^ja-nagano-2020]: [JA Green Nagano — EverGreen November 2020, p. 14, apricot column](https://www.ja-grn.iijan.or.jp/hubfs/EverGreen/docs/2020/202011evergreen.pdf).
[^naro-apricot-2014]: [Hideaki Yaegaki and colleagues — New Apricot Cultivars Ohisamacot and Nikonicot, Bulletin NARO Institute of Fruit Tree Science 18:1–12 (2014)](https://www.naro.go.jp/publicity_report/publication/archive/files/kakenhou18-1nikoniko.pdf).

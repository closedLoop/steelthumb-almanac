---
type: Procedure
title: Fit fruit bags to Kawanakajima Hakuto peaches
description: JA Green Nagano branch-cutout bag method with product-specific closure and later removal
  decisions.
status: draft
sources:
- id: nagano-bag
  title: JA Green Nagano — 川中島白桃, 7 袋掛け
  resource: https://www.ja-grn.iijan.or.jp/hubfs/栽培マニュアル・剪定/202206改訂川中島白桃版_袋掛け.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: select
    kind: recommendation
    statement: Use bags sized for the cultivar and fruit enlargement; the single-layer option uses water-repellent
      paper.
    applicability:
      conditions: JA Green Nagano guidance for Kawanakajima Hakuto peach; regional advisory instructions,
        not global cultivar performance.
    evidence:
    - source_id: nagano-bag
      relation: supports
      locator: PDF page 1, (1) もも袋掛け
  - id: clean
    kind: recommendation
    statement: Remove adhering flower remains before enclosing fruit.
    applicability:
      conditions: JA Green Nagano guidance for Kawanakajima Hakuto peach; regional advisory instructions,
        not global cultivar performance.
    evidence:
    - source_id: nagano-bag
      relation: supports
      locator: PDF page 1, opening paragraphs
  - id: order
    kind: recommendation
    statement: Work from high to low and from the inner canopy outward; avoid touching already fitted
      bags.
    applicability:
      conditions: JA Green Nagano guidance for Kawanakajima Hakuto peach; regional advisory instructions,
        not global cultivar performance.
    evidence:
    - source_id: nagano-bag
      relation: supports
      locator: PDF page 1, opening paragraphs
  - id: open
    kind: recommendation
    statement: Expand the bag, centre the fruit inside, and place the branch in its V-shaped cutout.
    applicability:
      conditions: JA Green Nagano guidance for Kawanakajima Hakuto peach; regional advisory instructions,
        not global cultivar performance.
    evidence:
    - source_id: nagano-bag
      relation: supports
      locator: PDF page 1, (2) 袋かけの方法, diagram step 1
  - id: close
    kind: recommendation
    statement: Bring the fastener side forward, overlap the other side, fold it forward around the fastener,
      then fold the fastener back.
    applicability:
      conditions: JA Green Nagano guidance for Kawanakajima Hakuto peach; regional advisory instructions,
        not global cultivar performance.
    evidence:
    - source_id: nagano-bag
      relation: supports
      locator: PDF page 1, (2) 袋かけの方法, diagram steps 2–4
  relations:
  - predicate: applies_to
    target: /crops/peach.md
---

# Fit fruit bags to Kawanakajima Hakuto peaches

For this [peach](../crops/peach.md) task, use fruit on an identified [Kawanakajima Hakuto tree](../cultivars/kawanakajima-hakuto-peach.md), appropriately selected fruit bags and safe access. Confirm local thinning and pest-management work before enclosure. This method requires the V-cutout bag with integral fastener shown in the source; another closure design needs its own instructions.

<a id="select"></a>
Use bags sized for the cultivar and fruit enlargement; the single-layer option uses water-repellent paper.[^nagano-bag]

<a id="clean"></a>
Remove adhering flower remains before enclosing fruit.[^nagano-bag]

<a id="order"></a>
Work from high to low and from the inner canopy outward; avoid touching already fitted bags.[^nagano-bag]

<a id="open"></a>
Expand the bag, centre the fruit inside, and place the branch in its V-shaped cutout.[^nagano-bag]

<a id="close"></a>
Bring the fastener side forward, overlap the other side, fold it forward around the fastener, then fold the fastener back.[^nagano-bag]

Editorial check: verify the bag encloses the fruit as intended, the closure holds, and no fruit was damaged while fitting it. If the fastener or cutout differs, compare with the manufacturer's fitting diagram before proceeding. Note bag type, date and branch so later damage can be distinguished from pre-existing injury.

The source gives a local June working window, not a universal date for other climates. This task does not establish a pesticide schedule or complete thinning load. Continue with the separate [Nagano bag-removal and leaf-cover task](unbag-kawanakajima-hakuto-peaches.md), which requires local maturity assessment. In particular, do not substitute Okayama's white-fruit production practice as a removal rule for this Nagano cultivar. [Regional comparisons](../guides/peach-japan-crop-care.md) and [source details](../sources/peach-japan-research.md).


[^nagano-bag]: [JA Green Nagano — 川中島白桃, 7 袋掛け](https://www.ja-grn.iijan.or.jp/hubfs/栽培マニュアル・剪定/202206改訂川中島白桃版_袋掛け.pdf).

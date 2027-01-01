---
type: Guide
title: Check Sakai Takanotsume stock and harvest scope
description: Maintainer provenance, a contrasting supplier description and the limits
  of reported picking guidance.
status: draft
sources:
- id: masumi-tsujita
  title: Masumi Dialogue vol. 17 — Hiroyuki Tsujita interview
  resource: https://www.masumi.co.jp/dialogue/masumi-dialogue-vol-17/
- id: sakata-takanotsume
  title: Sakata — トウガラシ 鷹の爪, product 921772
  resource: https://www.sakataseed.co.jp/product/item/?code=921772
- id: sakai-tsujita-2021
  title: Sakai City — Hiroyuki Tsujita interview (2021-10-22)
  resource: https://www.city.sakai.lg.jp/naka/miryoku/zukan/takanotsume_tsujitahiroyuki.html
- id: shirasawa-takanotsume
  title: Shirasawa et al. — Chromosome-scale genome assembly of a Japanese chili pepper
    landrace (2022 online; DNA Research 30, 2023)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9886071/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: descriptive
    statement: In the Masumi interview, Tsujita describes supplying seed to growers
      in Osaka, Nara, Wakayama, Kagoshima and Nagano and retaining seed from selected
      plants.
    applicability:
      conditions: Attributed maintainer account; no public seed offer or complete
        isolation method.
    evidence:
    - source_id: masumi-tsujita
      relation: supports
      locator: 日本の唐辛子のはじまり, answer about growing regions
  - id: different-product
    kind: descriptive
    statement: Sakata describes its Takanotsume product as bearing numerous small
      fruit in clusters.
    applicability:
      conditions: Product 921772; not evidence of equivalence to Sakai stock.
    evidence:
    - source_id: sakata-takanotsume
      relation: supports
      locator: 特長
  - id: picking
    kind: descriptive
    statement: Sakai City describes individual harvest and captions the picking method
      as starting from lower rows and pulling sideways.
    applicability:
      conditions: Reported local technique; no complete maturity or handling protocol.
    evidence:
    - source_id: sakai-tsujita-2021
      relation: supports
      locator: 鷹の爪の収穫 and preceding photograph caption
  - id: study-stock
    kind: descriptive
    statement: Shirasawa and colleagues used a Capsicum annuum Takanotsume line maintained
      by self-pollination at Kindai University, Nara.
    applicability:
      conditions: Study material; this passage does not establish equivalence to Sakai
        maintained stock.
    evidence:
    - source_id: shirasawa-takanotsume
      relation: supports
      locator: Section 2.1, Plant materials
---

# Check Sakai Takanotsume stock and harvest scope

Begin with the [Sakai Takanotsume crop profile](../crops/sakai-takanotsume.md). This guide helps choose the right evidence before adopting a growing recipe.

<a id="stock"></a>
## Obtain a documented stock identity

Tsujita’s Masumi interview describes seed supplied to growers in **Osaka, Nara, Wakayama, Kagoshima and Nagano**, with seed retained from selected plants.[^masumi-tsujita] This is a maintainer account, not confirmation that seed is currently available to home growers. Ask for provenance and complete local cultivation instructions before choosing planting material. Keep the supplier, lot, year and name together; no isolation distance is inferred here.

<a id="different-product"></a>
## Compare the actual product

Sakata describes its **Takanotsume** product as bearing many small fruit **in clusters**.[^sakata-takanotsume] That differs from the [regional description](../crops/sakai-takanotsume.md#identity). Neither source establishes that the two stocks are interchangeable. Sakata’s sowing, spacing, pruning and whole-plant harvest instructions therefore remain directions for its product, not Sakai-specific recommendations.

<a id="check"></a>
As an editorial identity check, compare the seed label, supplier description and observed fruit arrangement across several nodes. A clustered plant bearing a generic Takanotsume label is a reason to ask the provider about its lineage; it is not by itself proof of contamination or a reason to change fertilizer. Pause any claim of Sakai seed purity while resolving the mismatch. Record the provider’s answer and compare subsequent fruit arrangement. Visual matching alone cannot authenticate a seed lot.

<a id="picking"></a>
## What the harvest account supplies

The city describes individual picking; its photograph caption says to work from lower rows and pull sideways.[^sakai-tsujita-2021] This is a reported technique, not a full procedure: obtain a grower demonstration of maturity selection, detachment and handling before applying it. Neither a descriptive length nor the local month range is a readiness test. Do not replace the reported approach with a clustered supplier product’s whole-plant lifting method without evidence.

The [general hot-pepper dehydrator task](../procedures/dry-hot-pepper-pieces.md) supplies a separately sourced food-preservation route; it is not the maintainer’s documented commercial process. [Inspection and unresolved inputs](../sources/sakai-takanotsume-research.md).

[^masumi-tsujita]: [Masumi Dialogue vol. 17 — Hiroyuki Tsujita interview](https://www.masumi.co.jp/dialogue/masumi-dialogue-vol-17/).

[^sakata-takanotsume]: [Sakata — トウガラシ 鷹の爪, product 921772](https://www.sakataseed.co.jp/product/item/?code=921772).

[^sakai-tsujita-2021]: [Sakai City — Hiroyuki Tsujita interview (2021-10-22)](https://www.city.sakai.lg.jp/naka/miryoku/zukan/takanotsume_tsujitahiroyuki.html).

<a id="study-stock"></a>
## Research stock is not automatically the regional stock

Shirasawa and colleagues used a **Capsicum annuum Takanotsume** line maintained through self-pollination at **Kindai University, Nara**.[^shirasawa-takanotsume] The plant-material passage does not establish a Sakai seed-lot connection. Keep its species assignment scoped to the study material until a documented lineage joins the two. No genetic-ancestry or resistance conclusion is inferred for a gardener’s seed packet.

[^shirasawa-takanotsume]: [Shirasawa et al. — Chromosome-scale genome assembly of a Japanese chili pepper landrace (2022 online; DNA Research 30, 2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9886071/).

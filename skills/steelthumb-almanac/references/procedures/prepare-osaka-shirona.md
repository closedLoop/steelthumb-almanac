---
type: Procedure
title: Handle and prepare harvested Osaka shirona
description: Freshness selection, refrigerated holding arrangement and cooked-greens
  preparation.
status: draft
sources:
- id: ja-sakai-shirona
  title: JA Sakai City — シロナ
  resource: https://www.ja-sakai.or.jp/agri-post/shirona/
- id: maff-shirona-karashi
  title: MAFF / Yumiko Yamanaka — 大阪しろ菜の辛子和え 大阪府
  resource: https://www.maff.go.jp/j/keikaku/syokubunka/k_ryouri/search_menu/menu/39_27_osaka.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: freshness
    kind: descriptive
    statement: JA Sakai recommends firm, glossy white stalks and crisp pale-green
      leaves; browning cut bases and yellowing leaf margins indicate declining freshness.
    applicability:
      conditions: Identified harvested Osaka shirona for food; freshness and meal
        preparation, not a microbial safety test or preservation process.
    evidence:
    - source_id: ja-sakai-shirona
      relation: supports
      locator: 選び方
  - id: hold
    kind: recommendation
    statement: JA Sakai advises bagging Osaka shirona against drying and keeping it
      upright in the refrigerator vegetable compartment.
    applicability:
      conditions: Identified harvested Osaka shirona for food; freshness and meal
        preparation, not a microbial safety test or preservation process.
    evidence:
    - source_id: ja-sakai-shirona
      relation: supports
      locator: 保存方法
  - id: prepare
    kind: recommendation
    statement: MAFF describes Osaka shirona softening with cooking; its mustard-dressing
      preparation boils the greens in lightly salted water, cools them in cold water,
      cuts them into 2–3 cm lengths and squeezes gently.
    applicability:
      conditions: Identified harvested Osaka shirona for food; freshness and meal
        preparation, not a microbial safety test or preservation process.
    evidence:
    - source_id: maff-shirona-karashi
      relation: supports
      locator: 歴史・由来・関連行事 and 作り方 step 2
  relations:
  - predicate: applies_to
    target: /crops/osaka-shirona.md
---

# Handle and prepare harvested Osaka shirona

Begin with identified, food-purpose [Osaka shirona](../crops/osaka-shirona.md) already harvested or obtained from a known supplier. The [harvest-stage task](thin-harvest-osaka-shirona.md) does not yet establish the physical picking method. Keep that growing question separate from this kitchen task.

Have a clean food bag, a refrigerator if holding the greens, potable water, a saucepan, salt, a knife and a colander. Decide which meal will use the prepared greens before cooking. This task supplies basic handling; it does not reproduce a complete dressed-dish recipe.

<a id="freshness"></a>
## Check quality

JA Sakai favors firm, glossy white stalks and crisp pale-green foliage. Brown cut bases or yellowing leaf margins indicate declining freshness.[^ja-sakai-shirona] These are quality cues, not a way to prove food is free of pathogens or residues. Do not interpret a fresh appearance as resolving an unknown production history.

<a id="hold"></a>
## Hold before preparation

To limit drying, JA Sakai recommends a bag and upright placement in the refrigerator's vegetable compartment.[^ja-sakai-shirona] The source gives no temperature or number of storage days. Record when the crop was obtained and inspect its condition before use; this arrangement does not establish an expiry date. Resolve keeping conditions with applicable food-storage guidance rather than extending storage from appearance alone.

<a id="prepare"></a>
## Prepare cooked greens

Start with cleaned greens. MAFF's mustard-dressing method boils them in water with a little salt, transfers them to cold water, cuts **2–3 cm lengths**, then gently squeezes away water. Its description notes that cooking softens the crop.[^maff-shirona-karashi] Check that the greens have softened rather than applying an invented minute count. This texture check is an editorial application of that description, not a measured heat-treatment endpoint.

Use the prepared greens in the planned meal. For the complete mustard-and-tofu dish, consult the credited source; dressing ingredients and quantities are not part of this task. Other recipes may use different preparation sequences.

## Follow-up and remaining work

If the crop remains firm, continue cooking and reassess texture; if identity or condition is uncertain, resolve it before preparing food. Note the actual crop size and cooking result if useful for a later meal. A kitchen observation does not establish a validated storage or preservation method.

Freezing, fermentation, canning, drying and cooked-leftover storage remain separate evidence needs. The source notes explain why qualitative freezing advice was not converted into a timed blanching schedule. [Food research scope](../sources/osaka-shirona-research.md#food-handling).

[^ja-sakai-shirona]: [JA Sakai City — シロナ](https://www.ja-sakai.or.jp/agri-post/shirona/).

[^maff-shirona-karashi]: [MAFF / Yumiko Yamanaka — 大阪しろ菜の辛子和え 大阪府](https://www.maff.go.jp/j/keikaku/syokubunka/k_ryouri/search_menu/menu/39_27_osaka.html).

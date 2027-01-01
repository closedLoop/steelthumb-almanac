---
type: Source
title: Japanese spinach harvest and container evidence
description: Separate harvest cues, a supported whole-plant cut and unresolved product-specific container
  inputs.
status: draft
sources:
- id: sakata-sakura-spinach
  title: Akio Sakura — 第22回 ホウレンソウ, Sakata 園芸通信; 3 October 2017
  resource: https://sakata-tsushin.com/yomimono/howto_sakuraakio/detail_150/
- id: takii-spinach-manual
  title: Takii — ホウレンソウ栽培マニュアル; undated
  resource: https://www.takii.co.jp/tsk/manual/hourensou.html
- id: takii-spinach-bag
  title: Takii — ホウレンソウ, そのまんま野菜畑 bag cultivation; undated
  resource: https://www.takii.co.jp/tsk/fukuro/yasai/hourensou.html
- id: takii-bag-setup
  title: Takii — そのまんま野菜畑 product and setup; undated
  resource: https://www.takii.co.jp/tsk/fukuro/index.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: takii-height
    kind: descriptive
    statement: Takii’s general spinach manual uses plant height of 22–25 cm as its harvest guide.
    applicability:
      conditions: Undated Japanese garden manual; not a cultivar-specific maturity guarantee.
    evidence:
    - source_id: takii-spinach-manual
      relation: supports
      locator: 収穫
  - id: takii-bag-leaves
    kind: descriptive
    statement: Takii’s spinach bag page uses about 10–15 expanded leaves as its harvest cue and selects
      larger plants first where growth is uneven.
    applicability:
      conditions: Product-specific そのまんま野菜畑 bag guidance; not a universal planter threshold.
    evidence:
    - source_id: takii-spinach-bag
      relation: supports
      locator: 12月収穫
---

# Japanese spinach harvest and container evidence

Inspected 2027-01-01. Read the original Japanese HTML pages listed below. English paraphrases preserve plant height versus expanded-leaf count and distinguish ground cutting from leaf picking. No photographs, tables or source text reproduced. Original summaries are MIT; external material retains its rights.

- Sakura’s Sakata article: dated 3 October 2017; author 佐倉朗夫 (Akio Sakura). Read the warm-temperate cultivation scope and section 4, Harvest. Three claims support the [whole-plant task](../procedures/harvest-spinach-japan-whole.md). Numeric settings are prose; no calendar image adopted. Older disease-race discussion and broad cold-tolerance statements were not imported.[^sakata-sakura-spinach]
- Takii manual: undated; read sowing, thinning, water management and harvest prose. The harvest cue below is retained as its own recommendation, not averaged with Sakura’s range.[^takii-spinach-manual]
- Takii spinach bag page: undated; read sowing, thinning/feeding and harvest sections. Its month headings are not an Asahikawa calendar.[^takii-spinach-bag]
- Takii product/setup page: undated; read product description and setup/feeding context. It describes pre-fertilized medium, while the spinach page calls for additional fertilizer. The fertilizer composition and applicable product revision are not resolved here; no combined dose or generic-container feeding recipe adopted.[^takii-bag-setup]

<a id="takii-height"></a>
Takii’s general spinach manual uses plant height of 22–25 cm as its harvest guide.[^takii-spinach-manual]

<a id="takii-bag-leaves"></a>
Takii’s spinach bag page uses about 10–15 expanded leaves as its harvest cue and selects larger plants first where growth is uneven.[^takii-spinach-bag]

Height and leaf number are separate readiness observations; these pages do not establish an equivalence. Do not require both thresholds as though tested together. The bag page does not supply a precise cutting method; Sakura’s procedure owns that action with its own scope.

The [Asahikawa source](spinach-asahikawa-research.md) still lacks planter dimensions, medium, feeding and seasonal inputs. Product-specific instructions do not validate those missing settings. Obtain the actual container and medium label, fertilizer analysis, local seed packet and regional harvest observations before calling the combined route complete. No current product availability, field outcome, comparative performance or disease treatment is asserted.

[^sakata-sakura-spinach]: [Akio Sakura — 第22回 ホウレンソウ, Sakata 園芸通信; 3 October 2017](https://sakata-tsushin.com/yomimono/howto_sakuraakio/detail_150/).

[^takii-spinach-manual]: [Takii — ホウレンソウ栽培マニュアル; undated](https://www.takii.co.jp/tsk/manual/hourensou.html).

[^takii-spinach-bag]: [Takii — ホウレンソウ, そのまんま野菜畑 bag cultivation; undated](https://www.takii.co.jp/tsk/fukuro/yasai/hourensou.html).

[^takii-bag-setup]: [Takii — そのまんま野菜畑 product and setup; undated](https://www.takii.co.jp/tsk/fukuro/index.html).

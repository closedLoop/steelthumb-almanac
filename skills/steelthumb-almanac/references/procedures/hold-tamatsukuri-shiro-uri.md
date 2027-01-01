---
type: Procedure
title: Select and hold harvested Tamatsukuri shiro-uri
description: Local produce-source quality cues and refrigerated holding for whole
  fruit.
status: draft
sources:
- id: kanan-kuromon
  title: Michi-no-eki Kanan — 玉造黒門越瓜（しろうり）
  resource: https://www.osaka-michinoeki-kanan.jp/shohin/dento/92.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: select
    kind: descriptive
    statement: Kanan recommends fruit that feels weighty and has skin without injuries
      or discoloration.
    applicability:
      conditions: Known whole Tamatsukuri Kuromon food fruit; quality selection, not
        microbial safety certification.
    evidence:
    - source_id: kanan-kuromon
      relation: supports
      locator: 美味しい見分け方
  - id: hold
    kind: recommendation
    statement: Kanan advises placing Tamatsukuri fruit in a plastic bag in the refrigerator
      vegetable compartment and using it promptly.
    applicability:
      conditions: Whole fruit; no temperature, keeping duration or cut-fruit method
        supplied.
    evidence:
    - source_id: kanan-kuromon
      relation: supports
      locator: 保存方法
  relations:
  - predicate: applies_to
    target: /crops/shiro-uri.md
---

# Select and hold harvested Tamatsukuri shiro-uri

Begin with known, already harvested [Tamatsukuri Kuromon](../cultivars/tamatsukuri-kuromon-shiro-uri.md) food fruit, a clean food-use plastic bag and a refrigerator with a vegetable compartment. This task begins after picking or purchase; it does not establish harvest readiness. The [shiro-uri crop hub](../crops/shiro-uri.md) links the separate selection records.

<a id="select"></a>
## Select whole fruit

Kanan recommends fruit that feels **weighty**, with skin free from **injuries or discoloration**.[^kanan-kuromon] Compare those qualities when selecting fruit. No measured density, minimum mass or acceptance test is supplied. An attractive appearance does not resolve unknown identity or production history.

<a id="hold"></a>
## Refrigerate for prompt use

Place the fruit in a **plastic bag in the refrigerator vegetable compartment**, and plan to use it promptly, following Kanan's advice.[^kanan-kuromon] The source specifies neither bag sealing nor a temperature or storage-day allowance; do not infer them.

## Follow-up

As an editorial handling check, record when the fruit was obtained and inspect it again before the planned meal. If injuries or discoloration appear, it no longer meets the source's selection cue; seek applicable food-handling advice rather than assuming refrigeration restored its quality. This cue does not diagnose spoilage or prove microbial safety.

Cut-fruit holding, cooked-leftover storage, freezing and preservation remain outside this task. Obtain an appropriate complete recipe for preparation; no pickling process follows automatically from refrigerated holding. [Evidence limits](../sources/shiro-uri-research.md#container-and-holding).

[^kanan-kuromon]: [Michi-no-eki Kanan — 玉造黒門越瓜（しろうり）](https://www.osaka-michinoeki-kanan.jp/shohin/dento/92.html).

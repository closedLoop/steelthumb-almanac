---
type: Cultivar
title: 寒締め吾郎丸 spinach — Kanjime Goromaru
description: Named Japanese spinach with breeder-scoped planter, spacing, season and watering guidance.
status: draft
sources:
- id: sakata-goromaru-product
  title: Sakata — 日本ほうれんそうタイプ 寒締め吾郎丸(R), product 10800105; undated
  resource: https://sakata-netshop.com/shop/g/g10800105/
- id: sakata-goromaru-interview
  title: Sakata 園芸通信 — 寒締め吾郎丸 breeder interview with Hideto Tanaka; published 27 August 2024, interviewed
    January 2024
  resource: https://sakata-tsushin.com/yomimono/breeder_interview/detail_1300/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Sakata markets 寒締め吾郎丸 as Japanese-type spinach and explicitly distinguishes it from chijimi
      spinach.
    applicability:
      conditions: Named Sakata seed selection; the Japanese name is the label identifier.
    evidence:
    - source_id: sakata-goromaru-product
      relation: supports
      locator: Product title and 注意事項
  - id: container
    kind: descriptive
    statement: The breeder says a conventional planter about 20 cm high can be used.
    applicability:
      conditions: Breeder advice accompanying this cultivar; planter height, not specified filled-medium
        depth or volume.
    evidence:
    - source_id: sakata-goromaru-interview
      relation: supports
      locator: 家庭菜園で…育てるコツ — question about cultivation depth
  - id: spacing
    kind: descriptive
    statement: The breeder gives 15 cm between rows and about 5 cm between plants, including in planters.
    applicability:
      conditions: Named-cultivar interview; not the Asahikawa 10 cm retained-stand recommendation.
    evidence:
    - source_id: sakata-goromaru-interview
      relation: supports
      locator: Question about sowing intervals
  - id: season
    kind: descriptive
    statement: For warm parts of Kantō, the breeder suggests sowing after about 10 October, while warning
      that sowing too late can make germination difficult as temperatures fall.
    applicability:
      conditions: January 2024 interview; regional seasonal guidance, not a national date or yearly guarantee.
    evidence:
    - source_id: sakata-goromaru-interview
      relation: supports
      locator: Question about residual summer heat and sowing time
  - id: water
    kind: descriptive
    statement: For pots, the breeder advises watering when the surface becomes pale and dry, until water
      runs from the bottom.
    applicability:
      conditions: Container advice in the named-cultivar interview; separate from the rain-supported field
        example.
    evidence:
    - source_id: sakata-goromaru-interview
      relation: supports
      locator: Question about watering after sowing, final sentence
  relations:
  - predicate: cultivar_of
    target: /crops/spinach.md
---

# 寒締め吾郎丸 spinach — Kanjime Goromaru

A named option within [annual spinach](../crops/spinach.md). Use the Japanese seed label 寒締め吾郎丸 (Kanjime Goromaru) to identify the material; this page is not a guarantee that similarly named seed is equivalent.

<a id="identity"></a>
Sakata markets 寒締め吾郎丸 as Japanese-type spinach and explicitly distinguishes it from chijimi spinach.[^sakata-goromaru-product]

<a id="container"></a>
The breeder says a conventional planter about 20 cm high can be used.[^sakata-goromaru-interview]

<a id="spacing"></a>
The breeder gives 15 cm between rows and about 5 cm between plants, including in planters.[^sakata-goromaru-interview]

<a id="season"></a>
For warm parts of Kantō, the breeder suggests sowing after about 10 October, while warning that sowing too late can make germination difficult as temperatures fall.[^sakata-goromaru-interview]

<a id="water"></a>
For pots, the breeder advises watering when the surface becomes pale and dry, until water runs from the bottom.[^sakata-goromaru-interview]

## Use the evidence without inventing a complete recipe

Confirm the actual seed lot, local sowing window and intended whole-plant versus leaf-picking harvest. The container statement supplies a height option, not width, length, fill level, plants per pot, medium formulation or a fertilizer program. Resolve those inputs and drainage before sowing. The source does not establish a winter minimum temperature or a cultivar-specific maturity interval here.

Keep this layout separate from [Asahikawa establishment](../procedures/establish-spinach-asahikawa-planter.md). Combining that municipal sowing depth and stages with this cultivar’s spacing is an editorial adaptation requiring local confirmation, not a tested package. The interview’s field watering history is not permission to leave a container unwatered.

For uneven emergence, record seed lot, placement, temperature and medium moisture before attributing the result to cultivar identity. Check whether the local season matched the chosen packet. Persistent failure needs local advice or a documented germination assessment; no universal resowing date is provided.

The supplier’s 2023 feature now provides [named-stock sowing and thinning](../procedures/establish-spinach-goromaru.md) and [whole-plant harvest](../procedures/harvest-spinach-goromaru.md). Its layout is separate from the interview above. The [older-leaf picking route](../procedures/harvest-spinach.md#picking) remains a differently scoped option. Winter protection and recirculating systems remain open.

[Source inspection and lineage](../sources/spinach-goromaru-research.md).

[^sakata-goromaru-product]: [Sakata — 日本ほうれんそうタイプ 寒締め吾郎丸(R), product 10800105; undated](https://sakata-netshop.com/shop/g/g10800105/).

[^sakata-goromaru-interview]: [Sakata 園芸通信 — 寒締め吾郎丸 breeder interview with Hideto Tanaka; published 27 August 2024, interviewed January 2024](https://sakata-tsushin.com/yomimono/breeder_interview/detail_1300/).

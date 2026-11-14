---
type: Procedure
title: Hand-pollinate peaches with fresh donor pollen in Japan
description: Direct donor-flower transfer and two bloom-stage passes for pollen-deficient peaches.
status: draft
sources:
- id: nakano-pollination
  title: JA Nakano City — もも・ネクタリン特報 2, March 17, 2026
  resource: https://www.ja-nakanoshi.iijan.or.jp/hubfs/ももネクタリン特報No.2-2.pdf
- id: yamanashi-pollination
  title: Yamanashi Fruit Tree Experiment Station — 人工受粉（スモモ・モモ・オウトウ）
  resource: https://www.pref.yamanashi.jp/documents/37076/h230331jinkoujuhun.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: need
    kind: recommendation
    statement: Hand-pollinate peaches with little or no pollen, including Kawanakajima Hakuto.
    applicability:
      conditions: Japanese peach hand pollination using fresh pollen from open donor flowers; JA Nakano
        2026 route with separately identified Yamanashi weather guidance.
    evidence:
    - source_id: nakano-pollination
      relation: supports
      locator: Page 1, 結実が心配される品種（川中島白桃など）は、必ず人工授粉を実施する
  - id: donor
    kind: recommendation
    statement: Use open flowers on a pollen-producing donor tree; collect their pollen on a feather duster
      or cotton swab and transfer it to the recipient flowers.
    applicability:
      conditions: Japanese peach hand pollination using fresh pollen from open donor flowers; JA Nakano
        2026 route with separately identified Yamanashi weather guidance.
    evidence:
    - source_id: nakano-pollination
      relation: supports
      locator: Page 1, artificial-pollination paragraph
  - id: first
    kind: recommendation
    statement: Make the first pass at approximately 50–60% bloom.
    applicability:
      conditions: Japanese peach hand pollination using fresh pollen from open donor flowers; JA Nakano
        2026 route with separately identified Yamanashi weather guidance.
    evidence:
    - source_id: nakano-pollination
      relation: supports
      locator: Page 1, 授粉適期
    quantity:
      property: first_pass_bloom
      unit: '%'
      min: 50
      max: 60
      basis: Approximate proportion of flowers open; translation of 5–6分咲き, not calendar days.
  - id: repeat
    kind: recommendation
    statement: Make a second pass from full bloom to shortly after full bloom.
    applicability:
      conditions: Japanese peach hand pollination using fresh pollen from open donor flowers; JA Nakano
        2026 route with separately identified Yamanashi weather guidance.
    evidence:
    - source_id: nakano-pollination
      relation: supports
      locator: Page 1, 授粉適期
  - id: weather
    kind: recommendation
    statement: Yamanashi advises pollinating on windless days at air temperatures of at least 15°C.
    applicability:
      conditions: Japanese peach hand pollination using fresh pollen from open donor flowers; JA Nakano
        2026 route with separately identified Yamanashi weather guidance.
    evidence:
    - source_id: yamanashi-pollination
      relation: supports
      locator: Page 1, section 2 受粉時の天候
    quantity:
      property: minimum_pollination_air_temperature
      unit: °C
      value: 15
      basis: Advisory working condition, not a universal pollen viability threshold.
  - id: shade
    kind: recommendation
    statement: Keep pollen shaded from direct sun during work.
    applicability:
      conditions: Japanese peach hand pollination using fresh pollen from open donor flowers; JA Nakano
        2026 route with separately identified Yamanashi weather guidance.
    evidence:
    - source_id: yamanashi-pollination
      relation: supports
      locator: Page 1, section 4 受粉作業時の花粉
  relations:
  - predicate: applies_to
    target: /crops/peach.md
---

# Hand-pollinate peaches with fresh donor pollen in Japan

Use identified [peach](../crops/peach.md) trees, a suitable pollen-producing donor with open flowers, and a feather duster or cotton swab. For [Kawanakajima Hakuto](../cultivars/kawanakajima-hakuto-peach.md), obtain a local donor recommendation and confirm actual flowering overlap. Do not use the pollenless recipient itself as the assumed donor.

This route starts with fresh pollen in open donor flowers. Extracting, drying, diluting or storing pollen requires a separate protocol. If no suitable donor is flowering, this fresh-transfer route cannot be executed; obtain locally supplied viable pollen with handling instructions rather than assuming old pollen will work.

## Prepare and make the first pass

<a id="need"></a>
Hand-pollinate peaches with little or no pollen, including Kawanakajima Hakuto.[^nakano-pollination]

<a id="weather"></a>
Yamanashi advises pollinating on windless days at air temperatures of at least 15°C.[^yamanashi-pollination]

<a id="shade"></a>
Keep pollen shaded from direct sun during work.[^yamanashi-pollination]

<a id="first"></a>
Make the first pass at approximately 50–60% bloom.[^nakano-pollination]

<a id="donor"></a>
Use open flowers on a pollen-producing donor tree; collect their pollen on a feather duster or cotton swab and transfer it to the recipient flowers.[^nakano-pollination]

Editorial handling detail: touch the donor's pollen-bearing anthers with the applicator, then gently contact the recipient stigma. The source specifies donor-to-recipient transfer and tools; this anatomical wording explains that action. Avoid pressing or damaging the flower. Record donor identity, recipient, flowering stage, date and weather. The Yamanashi working conditions are an explicitly combined regional recommendation, not a tested JA Nakano/Yamanashi protocol.

## Repeat and observe

<a id="repeat"></a>
Make a second pass from full bloom to shortly after full bloom.[^nakano-pollination]

Reassess actual flowering stage across the canopy before the second pass. Editorial follow-up: distinguish flowers that never opened, opened flowers with no subsequent set, and young fruit that formed then dropped. For absent set, review pollen source, overlap, transfer and frost exposure before assigning a cause. Refer persistent unexplained failure for diagnosis; another transfer cannot establish whether earlier flowers were frost-damaged.

Record later fruit formation separately from the act of pollination. No fruit-set percentage or guaranteed result is asserted. Final crop thinning, fertilization and pest control remain separate tasks. [Evidence scope](../sources/peach-pollination-research.md).


[^nakano-pollination]: [JA Nakano City — もも・ネクタリン特報 2, March 17, 2026](https://www.ja-nakanoshi.iijan.or.jp/hubfs/ももネクタリン特報No.2-2.pdf).
[^yamanashi-pollination]: [Yamanashi Fruit Tree Experiment Station — 人工受粉（スモモ・モモ・オウトウ）](https://www.pref.yamanashi.jp/documents/37076/h230331jinkoujuhun.pdf).

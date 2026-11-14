---
type: Procedure
title: Care for and investigate komatsuna
description: Soil-bed moisture, netting and diagnosis with regional applicability retained.
status: draft
sources:
- id: osaka-leafy-2025
  title: 軟弱野菜における有機栽培マニュアル — Osaka Prefecture (March 2025)
  resource: https://www.pref.osaka.lg.jp/documents/7685/nannzyakuyasai.pdf
- id: sakata-wakami
  title: 寒くても伸びる小松菜「わかみ」— Sakata Seed, product 922707
  resource: https://www.sakataseed.co.jp/product/item/?code=922707
- id: takii-komatsuna
  title: タキイのコマツナ栽培マニュアル — Takii Seed
  resource: https://www.takii.co.jp/tsk/manual/komatsuna.html
- id: naro-komatsuna-net
  title: 防虫ネットの利用を主体とした露地コマツナ栽培の減農薬防除体系 — Tokushima Agricultural Research Institute / NARO
  resource: https://www.naro.go.jp/org/warc/research_results/h16/03_kankyo/p77/index.html
- id: earth-komatsuna
  title: コマツナ（種）— Earth Garden planter guide
  resource: https://www.earth.jp/earthgarden/howto/yasai/komatsuna.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: In Osaka’s soil-production guidance, water frequently from sowing through early growth,
      then water when the soil dries during middle growth; avoid flooding and soil splash.
    applicability:
      conditions: Japanese komatsuna leaf-and-petiole crop; source-specific soil production, not a worldwide
        calendar.
    evidence:
    - source_id: osaka-leafy-2025
      relation: supports
      locator: p. 8, 潅水
  - id: feed
    kind: recommendation
    statement: Sakata advises deciding Wakami’s additional fertilizer from its growth, while Osaka’s manual
      requires soil analysis and adjustment for existing fertility.
    applicability:
      conditions: Wakami supplier instruction combined editorially with the linked Osaka soil-preparation
        requirement.
    evidence:
    - source_id: sakata-wakami
      relation: supports
      locator: 栽培管理
    - source_id: osaka-leafy-2025
      relation: supports
      locator: p. 4, 土づくり（施肥・畝たて）
  - id: cover
    kind: recommendation
    statement: Install insect netting promptly after sowing, support it over the crop and secure its edges
      against gaps; lift it for thinning and restore it afterward.
    applicability:
      conditions: Japanese komatsuna leaf-and-petiole crop; source-specific soil production, not a worldwide
        calendar.
    evidence:
    - source_id: takii-komatsuna
      relation: supports
      locator: 防虫ネットの使い方 — トンネル支柱の設置; 防虫ネット設置; ネットの上から潅水できる
  - id: net-limits
    kind: descriptive
    statement: Tokushima field research reported flea beetles and aphids even under insect-net tunnels;
      netting alone did not reliably exclude these pests.
    applicability:
      conditions: Tokushima open-field work, research period 2001–2003; not a current pesticide recommendation.
    evidence:
    - source_id: naro-komatsuna-net
      relation: supports
      locator: 成果の内容・特徴, items 1–2
  - id: inspect
    kind: recommendation
    statement: Check leaf undersides and stems for insects; hand-remove observed pests and inspect the
      crop and soil before enclosing them beneath netting.
    applicability:
      conditions: Earth Garden komatsuna cultural pest-care advice, combined with bed netting as an editorial
        adaptation.
    evidence:
    - source_id: earth-komatsuna
      relation: supports
      locator: 害虫 — アブラムシ類・アオムシ・ヨトウムシ類; 対処法
  - id: white-rust-sign
    kind: descriptive
    statement: Takii describes early white-rust symptoms as irregular white spots underneath leaves with
      discolored yellowish patches on the upper surface.
    applicability:
      conditions: Japanese komatsuna leaf-and-petiole crop; source-specific soil production, not a worldwide
        calendar.
    evidence:
    - source_id: takii-komatsuna
      relation: supports
      locator: 病害と生育障害 — 白さび病
  - id: disease-hygiene
    kind: recommendation
    statement: Remove diseased leaves or plants promptly and wash hands or change gloves afterward; avoid
      crowding and improve greenhouse ventilation where applicable.
    applicability:
      conditions: Japanese komatsuna leaf-and-petiole crop; source-specific soil production, not a worldwide
        calendar.
    evidence:
    - source_id: osaka-leafy-2025
      relation: supports
      locator: p. 15, 病① 罹病株（葉）の除去; 病② 温湿度制御
  - id: splash
    kind: recommendation
    statement: Direct irrigation toward the plant base to reduce soil and pathogen splash; in protected
      cultivation, ventilate after watering to help leaves dry.
    applicability:
      conditions: Japanese komatsuna leaf-and-petiole crop; source-specific soil production, not a worldwide
        calendar.
    evidence:
    - source_id: osaka-leafy-2025
      relation: supports
      locator: p. 16, 病④ 潅水による病原菌の飛散防止
  relations:
  - predicate: applies_to
    target: /crops/komatsuna.md
---

# Care for and investigate komatsuna

Start with an established [sowing route](plant-komatsuna.md), seed identity, recent weather and a record of soil preparation. These instructions combine named supplier guidance with Osaka regional care. They are not a greenhouse climate-control design or a complete container schedule.

<a id="water"></a>
In Osaka’s soil-production guidance, water frequently from sowing through early growth, then water when the soil dries during middle growth; avoid flooding and soil splash.[^osaka-leafy-2025]

<a id="feed"></a>
Sakata advises deciding Wakami’s additional fertilizer from its growth, while Osaka’s manual requires soil analysis and adjustment for existing fertility.[^sakata-wakami][^osaka-leafy-2025]

<a id="cover"></a>
Install insect netting promptly after sowing, support it over the crop and secure its edges against gaps; lift it for thinning and restore it afterward.[^takii-komatsuna]

Keep nutrition tied to soil findings and the selected fertilizer’s label. No source-grade fertilizer amount is silently converted into grams of an unidentified product. Osaka also describes withholding irrigation shortly before its planned market harvest; Takii reduces late watering by leaf stage. Those instructions depend on soil, weather and crop timing. The supported branch here uses soil observation through growth and does not prescribe a universal late-season drought period. See the [comparison](../sources/komatsuna-japan-research.md).

## Investigate damaged leaves

<a id="net-limits"></a>
Tokushima field research reported flea beetles and aphids even under insect-net tunnels; netting alone did not reliably exclude these pests.[^naro-komatsuna-net]

<a id="inspect"></a>
Check leaf undersides and stems for insects; hand-remove observed pests and inspect the crop and soil before enclosing them beneath netting.[^earth-komatsuna]

<a id="white-rust-sign"></a>
Takii describes early white-rust symptoms as irregular white spots underneath leaves with discolored yellowish patches on the upper surface.[^takii-komatsuna]

Editorial check: distinguish chewed holes with actual larvae/beetles from pale upper patches with white underside lesions. Photograph both surfaces and identify the organism before treating a named disease. If insects are already inside a net, merely tightening it does not remove them; use the inspected pest-removal response and recheck young leaves for fresh feeding damage. Mesh size alone does not establish protection. Refer uncertain or persistent infestations to local crop advisers; old study pesticide schedules are not adopted.

<a id="disease-hygiene"></a>
Remove diseased leaves or plants promptly and wash hands or change gloves afterward; avoid crowding and improve greenhouse ventilation where applicable.[^osaka-leafy-2025]

<a id="splash"></a>
Direct irrigation toward the plant base to reduce soil and pathogen splash; in protected cultivation, ventilate after watering to help leaves dry.[^osaka-leafy-2025]

For suspected disease, record distribution, underside symptoms, recent rainfall/watering and ventilation. Remove affected material as supported and inspect new growth at subsequent checks; lack of new lesions is an observation, not proof of eradication. Supplier resistance claims for [Wakami](../cultivars/komatsuna-wakami.md) do not establish immunity. If plants are merely pale or elongated without insects/lesions, review crowding, light, moisture and nutrient history before selecting a pathogen response.

## Follow-up

Record emergence, thinning, irrigation, nutrition and observed damage separately from interpretations. [Harvest guidance](harvest-komatsuna.md) uses source-specific height cues. No field result or efficacy trial of this combined procedure is claimed. [Komatsuna crop hub](../crops/komatsuna.md).


[^osaka-leafy-2025]: [軟弱野菜における有機栽培マニュアル — Osaka Prefecture (March 2025)](https://www.pref.osaka.lg.jp/documents/7685/nannzyakuyasai.pdf).
[^sakata-wakami]: [寒くても伸びる小松菜「わかみ」— Sakata Seed, product 922707](https://www.sakataseed.co.jp/product/item/?code=922707).
[^takii-komatsuna]: [タキイのコマツナ栽培マニュアル — Takii Seed](https://www.takii.co.jp/tsk/manual/komatsuna.html).
[^naro-komatsuna-net]: [防虫ネットの利用を主体とした露地コマツナ栽培の減農薬防除体系 — Tokushima Agricultural Research Institute / NARO](https://www.naro.go.jp/org/warc/research_results/h16/03_kankyo/p77/index.html).
[^earth-komatsuna]: [コマツナ（種）— Earth Garden planter guide](https://www.earth.jp/earthgarden/howto/yasai/komatsuna.html).

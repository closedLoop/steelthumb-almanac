---
type: Source
title: Napa cabbage research sources
description: Regional route distinctions, harvest purpose and unresolved operational inputs.
status: draft
sources:
- id: umn-napa
  title: University of Minnesota Extension — Growing Chinese cabbage and bok choy in home gardens
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-chinese-cabbage-and-bok-choy
- id: rhs-napa
  title: RHS Advice Team — How to grow Chinese cabbage
  resource: https://www.rhs.org.uk/vegetables/chinese-cabbage/grow-your-own?type=v
- id: takii-hakusai-manual
  title: Takii — ハクサイ栽培マニュアル (Chinese cabbage cultivation manual), Japanese
  resource: https://www.takii.co.jp/tsk/manual/hakusai.html
- id: sakata-tiny
  title: Sakata — タイニーシュシュ (Tiny Shushu), product 922624
  resource: https://www.sakataseed.co.jp/product/item/?code=922624
- id: sakata-hakusai-lesson-2025
  title: Sakata 園芸通信 — ハクサイの育て方・栽培方法 (updated 13 May 2025)
  resource: https://sakata-tsushin.com/lesson-vegetable/detail_15/
- id: ja-kyoto-hakusai-2024
  title: JA Kyoto — 「ハクサイ」の栽培について, 西原尚子, Vol. 267 (August 2024)
  resource: https://jakyoto.com/garden/267-hakusai/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: minnesota
    kind: descriptive
    statement: UMN recommends July direct sowing for a Minnesota fall napa crop.
    applicability:
      conditions: Minnesota garden production; not a global July calendar.
    evidence:
    - source_id: umn-napa
      relation: supports
      locator: Direct seeding
  - id: cold-bolting
    kind: descriptive
    statement: Late spring frost or prolonged cold nights can trigger later bolting; hot heading weather
      can reduce head density.
    applicability:
      conditions: Minnesota climatic explanation; cultivar response varies.
    evidence:
    - source_id: umn-napa
      relation: supports
      locator: Bolting
  - id: pot
    kind: recommendation
    statement: RHS uses containers at least 30 cm wide and deep, with 25 cm spacing for small semi-mature
      heads.
    applicability:
      conditions: UK container small-head route, not full-sized field heads.
    evidence:
    - source_id: rhs-napa
      relation: supports
      locator: Sowing in containers
    quantity:
      property: minimum_container_width
      unit: cm
      value: 30
      basis: Minimum width and depth; small-head spacing separately 25 cm.
---

# Napa cabbage research sources

Inspected 2026-09-28: original UMN crop identity, fertility, direct seeding, bolting, watering and Chinese-cabbage harvest; original RHS preparation, outdoor sowing, containers, watering, protection, flowering and harvest. General round-cabbage guidance was not used to identify napa. Linked cultivar packets, trial reports, pest articles and videos were not inspected.

[Crop](../crops/napa-cabbage.md) · [UK establishment](../procedures/sow-napa-cabbage-uk.md) · [Harvest](../procedures/harvest-napa-cabbage.md).

<a id="minnesota"></a>
UMN recommends July direct sowing for a Minnesota fall napa crop.[^umn-napa]

<a id="cold-bolting"></a>
Late spring frost or prolonged cold nights can trigger later bolting; hot heading weather can reduce head density.[^umn-napa]

<a id="pot"></a>
RHS uses containers at least 30 cm wide and deep, with 25 cm spacing for small semi-mature heads.[^rhs-napa]

The UK and Minnesota calendars are scoped alternatives, not conflicting dates to average. The UK small-head container guidance additionally specifies peat-free multipurpose compost and semi-shade; nutrient content and applicable fertilizer need a product-specific plan. Geometry does not prove head weight, count per pot, fabric performance or root-temperature suitability.

UMN's exclusive-sounding endorsement of Blues occurs alongside a report of Rubicon success; no universal cultivar ranking or complete trial comparison is adopted. Named material remains the next research priority. Both sources' harvest actions are possible branches; this collection owns one physical cut and does not merge regrowth promises with prompt whole-head harvest.

No nutrient dose, disease resistance, frost survival threshold, food fermentation procedure or firsthand outcome invented. Original summaries only; no source photographs reproduced. Greenhouse and soilless napa performance remain separate research tasks.


[^umn-napa]: [University of Minnesota Extension — Growing Chinese cabbage and bok choy in home gardens](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-chinese-cabbage-and-bok-choy).
[^rhs-napa]: [RHS Advice Team — How to grow Chinese cabbage](https://www.rhs.org.uk/vegetables/chinese-cabbage/grow-your-own?type=v).


<a id="japan"></a>
## Japanese establishment evidence

Inspected 2026-09-28: original Takii manual, spring nursery, cell-tray nursery, transplant/fertilizer HTML table and whole-crop fertilizer paragraph. Read adjacent bolting, root growth, harvest and disorder prose to check context. Added [Japanese establishment distinctions](../guides/napa-japanese-establishment.md). English translations retain original Japanese locators and do not claim an official translated edition.

The page's image-based crop calendar was not inspected or adopted. No exact planting months, resistance, chemical controls, raw food safety or field-storage directions adopted. The clubroot section includes a rotation example involving daikon; this was not adopted as non-brassica rotation evidence. Broader biological/chemical assertions on the page were not validated by this inspection. The related Takii shopping article was opened but not used to support adopted claims.

New claims distinguish true leaves from elapsed nursery days, ridge width from plant spacing, and nitrogen nutrient mass from product mass. Full regional route remains incomplete. Original summaries only; no illustrations reproduced.

[^takii-hakusai-manual]: [Takii — ハクサイ栽培マニュアル (Chinese cabbage cultivation manual), Japanese](https://www.takii.co.jp/tsk/manual/hakusai.html).


<a id="tiny-shushu"></a>
## Tiny Shushu named stock

Inspected 2026-09-28: original Sakata product 922624, identity, sowing/transplant, crop management and harvest. Added [Tiny Shushu](../cultivars/napa-tiny-shushu.md), preserving cell versus nursery-pot stages and named layout. English summaries retain Japanese locators; no official translation claimed.

Also followed the original linked [Sakata general lesson](https://sakata-tsushin.com/lesson-vegetable/detail_15/), updated 13 May 2025, and read sowing, thinning, transplant handling, fertilizer and harvest prose. Its generic pot-transplant thinning sequence differs from the named product; it is not substituted for the cultivar stages. No fertilizer handfuls, preventive chemicals or complete nursery protocol adopted from that lesson.

Downloaded and text-extracted the short Tiny Shushu leaflet as a discovery lead; no adopted claim depends on its uninspected graphics. Named stock is now documented, but exact local seasonal/nursery and nutrient instructions remain open. No comparative performance, food-safety, guaranteed day count or field outcome asserted.

[^sakata-tiny]: [Sakata — タイニーシュシュ (Tiny Shushu), product 922624](https://www.sakataseed.co.jp/product/item/?code=922624).

<a id="sakata-pot-lesson"></a>
## Sakata pot lesson

Inspected 2026-12-31: Japanese original, updated 2025-05-13, supervised by 菅野紹雄. Nursery prose supports four claims. Calendar images, fertilizer doses and pesticide guidance were not adopted. General method, not a cultivar trial. Original English summaries only.[^sakata-hakusai-lesson-2025]

[^sakata-hakusai-lesson-2025]: [Sakata 園芸通信 — ハクサイの育て方・栽培方法 (updated 13 May 2025)](https://sakata-tsushin.com/lesson-vegetable/detail_15/).

## JA Kyoto nursery alternative

Inspected 2026-12-31: August 2024, Vol. 267, credited to 西原尚子, 野田川支店生産課. Original Japanese nursery and transplant prose supports four claims. Fertilizer doses, pesticides and images not adopted. Original summaries only; source rights retained.[^ja-kyoto-hakusai-2024]

[^ja-kyoto-hakusai-2024]: [JA Kyoto — 「ハクサイ」の栽培について, 西原尚子, Vol. 267 (August 2024)](https://jakyoto.com/garden/267-hakusai/).

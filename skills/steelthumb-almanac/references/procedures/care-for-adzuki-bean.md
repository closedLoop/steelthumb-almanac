---
type: Procedure
title: Care for adzuki bean
description: Water management and cultivar-aware flowering and feeding decisions.
status: draft
sources:
- id: mame-adzuki-home
  title: Japan Bean Association — あずきの栽培方法 ― 学校・家庭 (Adzuki for schools and homes)
  resource: https://www.mame.or.jp/saibai/azu_school.html
- id: mame-adzuki-general
  title: Japan Bean Association — あずきの栽培方法 ― 総論 (Adzuki cultivation overview)
  resource: https://www.mame.or.jp/saibai/azu_souron.html
- id: takii-tamba-adzuki
  title: Takii — 丹波大納言小豆 (Tamba Dainagon adzuki), supplier catalog
  resource: https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000414
- id: osu-adzuki-9332
  title: 'Shahram Torabian, Ruijun Qin, Don Wysocki and Xi Liang — Adzuki Bean: A Potential Rotational
    Crop for the Columbia Basin, OSU Extension EM 9332 (September 2021)'
  resource: https://extension.oregonstate.edu/sites/extd8/files/catalog/auto/EM9332.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Water pots enough to prevent excessive drying while avoiding overly wet conditions, including
      after emergence.
    applicability:
      conditions: Japan Bean Association Japanese home/school guidance; cultivar and local season must
        be selected.
    evidence:
    - source_id: mame-adzuki-home
      relation: supports
      locator: 植え方, pot watering
  - id: season-mismatch
    kind: descriptive
    statement: Autumn-type adzuki sown too early may grow large before flowering and then mature late
      with poor pod set.
    applicability:
      conditions: Japanese cultivar-type and seasonal relationship; not a diagnosis of every nonflowering
        plant.
    evidence:
    - source_id: mame-adzuki-general
      relation: supports
      locator: 品種タイプと作型, early-sown autumn-type paragraph
  - id: feeding-general
    kind: descriptive
    statement: The home guide normally supplies fertilizer before sowing and omits topdressing.
    applicability:
      conditions: Generic home-ground route; not a universal cultivar response.
    evidence:
    - source_id: mame-adzuki-home
      relation: supports
      locator: 植え方, ground fertilization
  - id: feeding-takii
    kind: recommendation
    statement: Takii recommends flowering-stage topdressing for its Tamba Dainagon selection.
    applicability:
      conditions: Supplier-specific recommendation; product, rate and independent comparative evidence
        not supplied.
    evidence:
    - source_id: takii-tamba-adzuki
      relation: supports
      locator: 栽培の要点, final bullet
  - id: oregon-weed-site
    kind: recommendation
    statement: Choose a field with relatively light weed pressure.
    applicability:
      conditions: OSU Extension 2021 Columbia Basin field guidance; retain regional scope and resolve
        cultivar/site inputs before transfer.
    evidence:
    - source_id: osu-adzuki-9332
      relation: supports
      locator: Page 4, Weed control
  - id: oregon-cultivation
    kind: recommendation
    statement: Wait until primary leaves are fully developed before the first row cultivation.
    applicability:
      conditions: OSU Extension 2021 Columbia Basin field guidance; retain regional scope and resolve
        cultivar/site inputs before transfer.
    evidence:
    - source_id: osu-adzuki-9332
      relation: supports
      locator: Page 4, Weed control, second paragraph
  relations:
  - predicate: applies_to
    target: /crops/adzuki-bean.md
---

# Care for adzuki bean

<a id="water"></a>
Water pots enough to prevent excessive drying while avoiding overly wet conditions, including after emergence.[^mame-adzuki-home]

<a id="season-mismatch"></a>
Autumn-type adzuki sown too early may grow large before flowering and then mature late with poor pod set.[^mame-adzuki-general]

<a id="feeding-general"></a>
The home guide normally supplies fertilizer before sowing and omits topdressing.[^mame-adzuki-home]

<a id="feeding-takii"></a>
Takii recommends flowering-stage topdressing for its Tamba Dainagon selection.[^takii-tamba-adzuki]

Retain the [sowing record](sow-adzuki-bean.md). For vigorous plants without flowers, check cultivar type and sowing date before assuming nutrient deficiency. For wilt or poor emergence, inspect moisture, drainage and visible root or insect damage separately. These are editorial investigation steps; they do not confirm a cause.

Keep the two feeding sources distinct. Obtain a suitable product and local nutrient recommendation before topdressing the named selection; the catalog's yield assertion is not adopted as an independent trial result. Neither source supplies a complete disease differential or threshold-based pest program here. Record subsequent flowers and pod set rather than inventing a fixed harvest date. [Harvest](harvest-adzuki-bean.md) · [Crop hub](../crops/adzuki-bean.md).


## Columbia Basin weed management

<a id="oregon-weed-site"></a>
Choose a field with relatively light weed pressure.[^osu-adzuki-9332]

<a id="oregon-cultivation"></a>
Wait until primary leaves are fully developed before the first row cultivation.[^osu-adzuki-9332]

These instructions concern field row cultivation, not a prescribed pot-weeding schedule. Identify crop leaves before intervening, record weed pressure and inspect the crop afterward; these recording steps are editorial. The source also discusses chemical control, but this collection does not adopt a pesticide program or claim that cultivation alone provides equivalent control.


[^mame-adzuki-home]: [Japan Bean Association — あずきの栽培方法 ― 学校・家庭 (Adzuki for schools and homes)](https://www.mame.or.jp/saibai/azu_school.html).
[^mame-adzuki-general]: [Japan Bean Association — あずきの栽培方法 ― 総論 (Adzuki cultivation overview)](https://www.mame.or.jp/saibai/azu_souron.html).
[^takii-tamba-adzuki]: [Takii — 丹波大納言小豆 (Tamba Dainagon adzuki), supplier catalog](https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000414).

[^osu-adzuki-9332]: [Shahram Torabian, Ruijun Qin, Don Wysocki and Xi Liang — Adzuki Bean: A Potential Rotational Crop for the Columbia Basin, OSU Extension EM 9332 (September 2021)](https://extension.oregonstate.edu/sites/extd8/files/catalog/auto/EM9332.pdf).

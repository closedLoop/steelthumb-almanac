---
type: Guide
title: 'Adzuki establishment: Kyoto, Ontario and the Columbia Basin'
description: Compare regional calendars, cultivar identities and stand targets before sowing.
status: draft
sources:
- id: mame-adzuki-kyoto
  title: Japan Bean Association — あずきの栽培方法 ― 京都 (Kyoto regional adzuki methods; revision unspecified)
  resource: https://www.mame.or.jp/saibai/azu_kyoto.html
- id: ontario-adzuki-seeding
  title: Ontario Ministry of Agriculture, Food and Rural Affairs — Seeding Rate, Dry Bean Agronomy (18
    January 2021)
  resource: https://drybeanagronomy.ca/seeding-rate/
- id: guelph-adzuki-2023
  title: C. L. Gillard, D. Depuydt and T. Vanhie — Edible Bean Agronomy and Pest Management Research Results
    2023, University of Guelph
  resource: https://drybeanagronomy.ca/wp-content/uploads/2021/05/Dry-Bean-Annual-Research-Report-2023.pdf
- id: osu-adzuki-9332
  title: 'Shahram Torabian, Ruijun Qin, Don Wysocki and Xi Liang — Adzuki Bean: A Potential Rotational
    Crop for the Columbia Basin, OSU Extension EM 9332 (September 2021)'
  resource: https://extension.oregonstate.edu/sites/extd8/files/catalog/auto/EM9332.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: kyoto-season
    kind: descriptive
    statement: The Kyoto regional account gives July 5–25 as its sowing window.
    applicability:
      conditions: Kyoto production account, revision unspecified and partly based on historical material;
        not an Osaka or global calendar.
    evidence:
    - source_id: mame-adzuki-kyoto
      relation: supports
      locator: 播種 (Sowing), opening sentence
  - id: kyoto-selection
    kind: descriptive
    statement: The account distinguishes Kyoto Dainagon from Shin Kyoto Dainagon, describing the latter
      as maturing about ten days later.
    applicability:
      conditions: Historical regional cultivar comparison; not proof of current availability or equivalence
        to Takii Tamba Dainagon.
    evidence:
    - source_id: mame-adzuki-kyoto
      relation: supports
      locator: 品種 (Cultivars)
    quantity:
      property: relative_maturity_delay
      unit: day
      value: 10
      basis: Approximate delay of Shin Kyoto Dainagon relative to Kyoto Dainagon in this account.
  - id: ontario-stand
    kind: descriptive
    statement: Ontario guidance gives an average desired adzuki stand of 210,000–222,500 plants per hectare.
    applicability:
      conditions: Ontario commercial dry-bean production; final plant stand, not seeds sown or a pot density.
    evidence:
    - source_id: ontario-adzuki-seeding
      relation: supports
      locator: Adzuki/otebo paragraph before Table 1
    quantity:
      property: desired_plant_stand
      unit: plant/ha
      min: 210000
      max: 222500
      basis: Established adzuki plants per hectare; supplier-specific rate still needed.
  - id: seed-rate
    kind: recommendation
    statement: Adjust seed rate for seed quality, expected germination, field conditions and field history;
      consult the seed supplier for class-specific guidance.
    applicability:
      conditions: Ontario dry-bean seed-rate planning; no universal seed mass or household pot count.
    evidence:
    - source_id: ontario-adzuki-seeding
      relation: supports
      locator: Opening paragraph and adzuki/otebo paragraph
  - id: ontario-trial-layout
    kind: descriptive
    statement: The Erimo trial used 76 cm row spacing in a randomized complete block design with four
      replications.
    applicability:
      conditions: Erimo adzuki, Huron Research Station, Exeter, Ontario, 2023 field experiment; descriptive
        trial evidence, not a recommended home-garden layout or calendar.
    evidence:
    - source_id: guelph-adzuki-2023
      relation: supports
      locator: Printed page 22, Trial Notes
    quantity:
      property: trial_row_spacing
      unit: cm
      value: 76
      basis: Between field rows in this experiment; not a spacing optimization result.
  - id: ontario-trial-date-conflict
    kind: descriptive
    statement: The late planting is labeled June 15 in the results but June 17 in the trial notes.
    applicability:
      conditions: Erimo adzuki, Huron Research Station, Exeter, Ontario, 2023 field experiment; descriptive
        trial evidence, not a recommended home-garden layout or calendar.
    evidence:
    - source_id: guelph-adzuki-2023
      relation: supports
      locator: Printed pages 21–22, planting-date rows versus Trial Notes
  - id: ontario-trial-cold
    kind: descriptive
    statement: The authors attribute poorer establishment in the May 15 planting to cold after sowing.
    applicability:
      conditions: Erimo adzuki, Huron Research Station, Exeter, Ontario, 2023 field experiment; descriptive
        trial evidence, not a recommended home-garden layout or calendar.
    evidence:
    - source_id: guelph-adzuki-2023
      relation: supports
      locator: Printed page 7, Adzuki Planting Date/Population; page 22, Conclusions
  - id: ontario-trial-yield
    kind: descriptive
    statement: The late planting yielded more in this experiment; the authors suggest rainfall during
      pod filling as an explanation.
    applicability:
      conditions: Erimo adzuki, Huron Research Station, Exeter, Ontario, 2023 field experiment; descriptive
        trial evidence, not a recommended home-garden layout or calendar.
    evidence:
    - source_id: guelph-adzuki-2023
      relation: supports
      locator: Printed page 7, Adzuki Planting Date/Population; pages 21–22, Seed Data and Conclusions
  - id: oregon-depth-conflict
    kind: descriptive
    statement: OSU gives 1–1.5 inches in its emergence discussion, then 3–5 cm as planting depth.
    applicability:
      conditions: OSU Extension 2021 Columbia Basin field guidance; retain regional scope and resolve
        cultivar/site inputs before transfer.
    evidence:
    - source_id: osu-adzuki-9332
      relation: supports
      locator: Pages 2–3, Agronomic practices
    quantity:
      property: reported_planting_depth
      unit: cm
      min: 3
      max: 5
      basis: Page 3 range only; page 2 separately gives 1–1.5 inches. No combined recommendation.
  - id: oregon-rate-conflict
    kind: descriptive
    statement: For reduced-emergence risk, OSU says to decrease seed rate while Ontario says to increase
      it.
    applicability:
      conditions: OSU Extension 2021 Columbia Basin field guidance; retain regional scope and resolve
        cultivar/site inputs before transfer.
    evidence:
    - source_id: osu-adzuki-9332
      relation: supports
      locator: Page 3, first paragraph
    - source_id: ontario-adzuki-seeding
      relation: supports
      locator: Opening paragraph, reduced-emergence adjustment
---

# Adzuki establishment: Kyoto, Ontario and the Columbia Basin

Use this guide before the [home sowing procedure](../procedures/sow-adzuki-bean.md). The regional accounts address different production contexts. Choose a locally appropriate cultivar and region before selecting numerical settings.

## Kyoto account

<a id="kyoto-season"></a>
The Kyoto regional account gives July 5–25 as its sowing window.[^mame-adzuki-kyoto]

<a id="kyoto-selection"></a>
The account distinguishes Kyoto Dainagon from Shin Kyoto Dainagon, describing the latter as maturing about ten days later.[^mame-adzuki-kyoto]

The account credits a 1988 report among its references, while also describing a later cultivar release. Its undated webpage cannot establish that all recommendations are current. Confirm the present local package and seed identity before adopting its dates. Kyoto evidence contributes to the Kansai research queue; proximity alone does not close the Osaka anchor. The [Takii profile](../cultivars/adzuki-tamba-dainagon.md) remains a separately scoped supplier selection.

## Ontario seed-rate planning

<a id="ontario-stand"></a>
Ontario guidance gives an average desired adzuki stand of 210,000–222,500 plants per hectare.[^ontario-adzuki-seeding]

<a id="seed-rate"></a>
Adjust seed rate for seed quality, expected germination, field conditions and field history; consult the seed supplier for class-specific guidance.[^ontario-adzuki-seeding]

Do not equate a desired stand with seeds sown: losses between sowing and establishment must be addressed using the actual seed lot and field. The nearby white/black and large-seeded bean tables are not adzuki-specific layouts. No Ontario sowing date, depth or row geometry is assigned from those tables.


## Ontario field experiment

<a id="ontario-trial-layout"></a>
The Erimo trial used 76 cm row spacing in a randomized complete block design with four replications.[^guelph-adzuki-2023]

<a id="ontario-trial-date-conflict"></a>
The late planting is labeled June 15 in the results but June 17 in the trial notes.[^guelph-adzuki-2023]

<a id="ontario-trial-cold"></a>
The authors attribute poorer establishment in the May 15 planting to cold after sowing.[^guelph-adzuki-2023]

<a id="ontario-trial-yield"></a>
The late planting yielded more in this experiment; the authors suggest rainfall during pod filling as an explanation.[^guelph-adzuki-2023]

The date discrepancy remains unresolved. One site-year cannot establish a generally best sowing date; rainfall attribution is an interpretation, not a separately randomized water treatment. Trial notes include treated seed, herbicides and desiccation; this is not evidence for an untreated home route. Sowing depth is absent from the inspected trial notes. Obtain current local guidance before adopting a date or layout.

## Before execution

Obtain the cultivar's current regional sowing window, depth, row layout, viable seed count and establishment expectation. Add site-specific nutrient, irrigation and pest inputs. Investigate poor stands by recording seed-lot germination, soil moisture, crusting and visible injury; this is an editorial checklist, not a confirmed cause or trial outcome. Follow [care](../procedures/care-for-adzuki-bean.md) and [hand harvest](../procedures/harvest-adzuki-bean.md) only within their stated scope.

These sources do not complete container, protected or soilless methods. [Source record](../sources/adzuki-bean-research.md) · [Crop hub](../crops/adzuki-bean.md).


## Columbia Basin settings requiring clarification

<a id="oregon-depth-conflict"></a>
OSU gives 1–1.5 inches in its emergence discussion, then 3–5 cm as planting depth.[^osu-adzuki-9332]

<a id="oregon-rate-conflict"></a>
For reduced-emergence risk, OSU says to decrease seed rate while Ontario says to increase it.[^osu-adzuki-9332][^ontario-adzuki-seeding]

The depth ranges overlap but are not equivalent conversions. No reconciled depth or rate adjustment is assigned here. Ask regional extension or the seed supplier to resolve these inputs. See the separate [seedbed](../procedures/sow-adzuki-bean.md#oregon-seedbed) and [weed-management](../procedures/care-for-adzuki-bean.md#oregon-weed-site) instructions. Oregon evidence does not settle Ontario or Oakland applicability.


[^mame-adzuki-kyoto]: [Japan Bean Association — あずきの栽培方法 ― 京都 (Kyoto regional adzuki methods; revision unspecified)](https://www.mame.or.jp/saibai/azu_kyoto.html).
[^ontario-adzuki-seeding]: [Ontario Ministry of Agriculture, Food and Rural Affairs — Seeding Rate, Dry Bean Agronomy (18 January 2021)](https://drybeanagronomy.ca/seeding-rate/).

[^guelph-adzuki-2023]: [C. L. Gillard, D. Depuydt and T. Vanhie — Edible Bean Agronomy and Pest Management Research Results 2023, University of Guelph](https://drybeanagronomy.ca/wp-content/uploads/2021/05/Dry-Bean-Annual-Research-Report-2023.pdf), printed pages 7 and 21–22.

[^osu-adzuki-9332]: [Shahram Torabian, Ruijun Qin, Don Wysocki and Xi Liang — Adzuki Bean: A Potential Rotational Crop for the Columbia Basin, OSU Extension EM 9332 (September 2021)](https://extension.oregonstate.edu/sites/extd8/files/catalog/auto/EM9332.pdf).

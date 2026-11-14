---
type: Procedure
title: Raise sweet marjoram transplants in Poland
description: A Polish protected-nursery route with a distinct supplier spacing alternative.
status: draft
sources:
- id: iwnirz-herbs2022
  title: Wojciech A. Kucharski, Romuald Mordalski, Marcin Praczyk — Rozwój gospodarstw w oparciu o rodzime
    surowce zielarskie; IWNiRZ–PIB, 2022
  resource: https://www.gov.pl/attachment/5ca66556-66c9-41b9-84a4-1d94631a787e
- id: legutko-marjoram
  title: W. Legutko — Majeranek, EAN 5903837443048; date unspecified
  resource: https://www.esklep.legutko.com.pl/nasiona/3142-majeranek-5903837443048.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Sow under cover by mid-March, lightly cover and firm the seed, and maintain moisture at
      approximately 20–25°C.
    applicability:
      conditions: Polish institute 2022 field-production guidance for Origanum majorana; nursery transplant
        branch, not container or hydroponic production.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF page 22, Majeranek ogrodowy, nursery paragraph
    quantity:
      property: nursery_germination_temperature
      unit: degC
      min: 20
      max: 25
      basis: Approximate nursery setting in the Polish report.
  - id: harden
    kind: recommendation
    statement: Harden seedlings when they have 3–4 pairs of leaves before outdoor planting.
    applicability:
      conditions: Polish institute 2022 field-production guidance for Origanum majorana; nursery transplant
        branch, not container or hydroponic production.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF page 22, nursery paragraph
    quantity:
      property: leaf_pairs_before_hardening
      unit: pair
      min: 3
      max: 4
      basis: Nursery readiness cue, not days from sowing.
  - id: plant
    kind: recommendation
    statement: After May 15 and once frost risk has passed, plant at 40 × 20 cm; use 2–3 plants per position
      if seedlings were not pricked out.
    applicability:
      conditions: Polish institute 2022 field-production guidance for Origanum majorana; nursery transplant
        branch, not container or hydroponic production.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF page 22, transplant paragraph
    quantity:
      property: transplant_layout_long_axis
      unit: cm
      value: 40
      basis: 40 × 20 cm grid; 2–3 plants per position only for unpricked seedlings.
  - id: supplier-layout
    kind: recommendation
    statement: 'Legutko specifies a different transplant layout: 25 × 20 cm, with 2–3 plants together,
      in mid-May.'
    applicability:
      conditions: Legutko EAN 5903837443048 sweet-marjoram instructions, Poland.
    evidence:
    - source_id: legutko-marjoram
      relation: supports
      locator: Product description, transplant sentence
    quantity:
      property: transplant_layout_long_axis
      unit: cm
      value: 25
      basis: Supplier 25 × 20 cm grid; not averaged with institute layout.
  relations:
  - predicate: applies_to
    target: /crops/marjoram.md
---

# Raise sweet marjoram transplants in Poland

Use labeled [sweet marjoram seed](../crops/marjoram.md), a prepared nursery seedbed or tray, and a protected growing space with temperature and moisture monitoring. Choose the institute route or your actual supplier's directions before sowing; do not merge different layouts by averaging their numbers. Translation of the Polish instructions is editorial.

## Nursery to field

<a id="sow"></a>
Sow under cover by mid-March, lightly cover and firm the seed, and maintain moisture at approximately 20–25°C.[^iwnirz-herbs2022]

<a id="harden"></a>
Harden seedlings when they have 3–4 pairs of leaves before outdoor planting.[^iwnirz-herbs2022]

<a id="plant"></a>
After May 15 and once frost risk has passed, plant at 40 × 20 cm; use 2–3 plants per position if seedlings were not pricked out.[^iwnirz-herbs2022]

Editorial implementation: record lot, sowing date, conditions and emergence separately. Inspect for drying, persistently wet medium or collapsing seedlings; obtain diagnosis for continuing losses. Calendar dates describe Poland, not a frost forecast. Use the readiness cue together with local conditions, and obtain a nursery-specific hardening sequence; the report does not give a day-by-day schedule.

Select a nursery medium using local seedling-production guidance; this report does not supply a complete tray formulation or numeric seed-cover depth for its nursery branch. Its [direct-field sowing method](direct-sow-marjoram-poland.md) is separate and its depth is not silently imported here. Physical transplant handling may follow the disclosed editorial steps in [plant sweet marjoram](plant-sweet-marjoram.md), without inheriting that UK route's calendar or minimum spacing.

## Supplier alternative and follow-up

<a id="supplier-layout"></a>
Legutko specifies a different transplant layout: 25 × 20 cm, with 2–3 plants together, in mid-May.[^legutko-marjoram]

The supplier page does not name a cultivar. Its geometry is not evidence that the institute layout is wrong, nor an optimum for every stock type. Retain the chosen method with any deviations. The institute's field-production nutrition and water recommendations differ from the [UK home-garden care context](tend-sweet-marjoram.md); a soil-informed local nutrient and irrigation plan is required before using this as a complete field-production programme. Nursery light, feed, soil preparation and exact hardening remain research gaps.

Continue to the [Polish cutting-harvest task](cut-marjoram-poland.md) when the crop reaches its stated stage, or use the distinct [fresh-picking task](harvest-sweet-marjoram.md). No commercial yield or establishment success is guaranteed. [Sources](../sources/marjoram-research.md).


[^iwnirz-herbs2022]: [Wojciech A. Kucharski, Romuald Mordalski, Marcin Praczyk — Rozwój gospodarstw w oparciu o rodzime surowce zielarskie; IWNiRZ–PIB, 2022](https://www.gov.pl/attachment/5ca66556-66c9-41b9-84a4-1d94631a787e).
[^legutko-marjoram]: [W. Legutko — Majeranek, EAN 5903837443048; date unspecified](https://www.esklep.legutko.com.pl/nasiona/3142-majeranek-5903837443048.html).

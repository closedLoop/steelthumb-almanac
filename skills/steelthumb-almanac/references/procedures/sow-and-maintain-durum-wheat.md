---
type: Procedure
title: Sow and maintain durum wheat
description: Northern NSW sowing settings and distinct North Dakota rotation guidance.
status: draft
sources:
- id: nsw-durum2008
  title: Durum wheat production — John Kneipp, NSW DPI, November 2008
  resource: https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0010/280855/Durum-wheat-production-report.pdf
- id: ndsu-durum2026
  title: Field Guide to Sustainable Production of High-quality Durum Wheat in North Dakota — NDSU A1825,
    revised March 2026
  resource: https://www.ndsu.edu/agriculture/extension/publications/field-guide-sustainable-production-high-quality-durum-wheat-north-dakota
- id: sask-irrig2025
  title: Irrigation Economics and Agronomics 2025 — Irrigation Saskatchewan
  resource: https://irrigationsask.com/wp-content/uploads/2025/02/Economics-And-Agronomics-Guide-2025-1.pdf
- id: cyprus-durum2022
  title: Investigating Stability Parameters for Agronomic and Quality Traits of Durum Wheat Grown under
    Mediterranean Conditions — Kyratzis, Pallides and Katsiotis, Agronomy 12, 1774, 2022
  resource: https://www.mdpi.com/2073-4395/12/8/1774
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water-site
    kind: recommendation
    statement: Choose a fertile field with stored moisture, reliable growing-season rainfall or supplementary
      irrigation.
    applicability:
      conditions: NSW DPI November 2008 field guidance; sowing mass/calendar specifically northern NSW.
        Confirm actual cultivar and local season.
    evidence:
    - source_id: nsw-durum2008
      relation: supports
      locator: Printed p. 14, Essential durum wheat agronomy considerations, first bullet
  - id: rotation
    kind: recommendation
    statement: NDSU recommends durum after a noncereal crop and advises against following maize.
    applicability:
      conditions: NDSU North Dakota durum field guidance, revised March 2026; not all climates or a home-grain
        processing validation.
    evidence:
    - source_id: ndsu-durum2026
      relation: supports
      locator: Field Selection and Crop Rotation
  - id: depth
    kind: recommendation
    statement: Place seed approximately 4–6 cm deep in a prepared seedbed.
    applicability:
      conditions: NSW DPI November 2008 field guidance; sowing mass/calendar specifically northern NSW.
        Confirm actual cultivar and local season.
    evidence:
    - source_id: nsw-durum2008
      relation: supports
      locator: Printed p. 15, first agronomy bullet
    quantity:
      property: sowing_depth
      unit: cm
      min: 4
      max: 6
      basis: NSW prepared seedbed; local cultivar and moisture context.
  - id: rate
    kind: descriptive
    statement: The NSW guide reports commonly used northern NSW rates of 45–50 kg seed per hectare.
    applicability:
      conditions: NSW DPI November 2008 field guidance; sowing mass/calendar specifically northern NSW.
        Confirm actual cultivar and local season.
    evidence:
    - source_id: nsw-durum2008
      relation: supports
      locator: Printed p. 15, second agronomy bullet
    quantity:
      property: seed_rate
      unit: kg/ha
      min: 45
      max: 50
      basis: Reported regional field rate, not a seed-count target or universal recommendation.
  - id: season
    kind: recommendation
    statement: Northern NSW planting commonly falls in May–June, adjusted to avoid frost at heading and
      flowering.
    applicability:
      conditions: NSW DPI November 2008 field guidance; sowing mass/calendar specifically northern NSW.
        Confirm actual cultivar and local season.
    evidence:
    - source_id: nsw-durum2008
      relation: supports
      locator: Printed p. 15, second agronomy bullet
  - id: nutrition
    kind: recommendation
    statement: Use cropping history and soil tests to construct the nitrogen budget.
    applicability:
      conditions: NSW DPI November 2008 field guidance; sowing mass/calendar specifically northern NSW.
        Confirm actual cultivar and local season.
    evidence:
    - source_id: nsw-durum2008
      relation: supports
      locator: Printed p. 15, crop nutrition bullet
  - id: whiteheads
    kind: descriptive
    statement: Crown rot under moisture stress can produce white heads with shrivelled grain.
    applicability:
      conditions: NSW DPI November 2008 field guidance; sowing mass/calendar specifically northern NSW.
        Confirm actual cultivar and local season.
    evidence:
    - source_id: nsw-durum2008
      relation: supports
      locator: Printed p. 14, crown-rot bullet
  - id: sask-water-stages
    kind: descriptive
    statement: Tillering and flowering are critical stages for moisture in irrigated durum.
    applicability:
      conditions: Irrigation Saskatchewan 2025, irrigated durum, Outlook-area context; commercial field
        operations, not small-plot validation.
    evidence:
    - source_id: sask-irrig2025
      relation: supports
      locator: Printed p. 4 (PDF p. 8), Durum — Crop Water Use and Irrigation
  - id: sask-canopy
    kind: recommendation
    statement: Allow the canopy to dry between irrigations.
    applicability:
      conditions: Irrigation Saskatchewan 2025, irrigated durum, Outlook-area context; commercial field
        operations, not small-plot validation.
    evidence:
    - source_id: sask-irrig2025
      relation: supports
      locator: Printed p. 4 (PDF p. 8), Durum — Crop Water Use and Irrigation
  - id: cyprus-row
    kind: descriptive
    statement: Experiment One used six-row plots with rows 17.5 cm apart.
    applicability:
      conditions: 'Cyprus original study, Experiment One: Achelia/Dromolaxia 2011/12–2012/13 and Athalassa
        2012/13–2013/14. Experimental methods, not a density or season recommendation.'
    evidence:
    - source_id: cyprus-durum2022
      relation: supports
      locator: Section 2.2, Experiment One design (PDF p. 4)
    quantity:
      property: row_spacing
      unit: cm
      value: 17.5
      basis: Original 0.175 m converted to cm; six rows per experimental plot, not a home-bed count.
  - id: cyprus-seed
    kind: descriptive
    statement: The trial sowing rate was 226 germinating seeds per square metre.
    applicability:
      conditions: 'Cyprus original study, Experiment One: Achelia/Dromolaxia 2011/12–2012/13 and Athalassa
        2012/13–2013/14. Experimental methods, not a density or season recommendation.'
    evidence:
    - source_id: cyprus-durum2022
      relation: supports
      locator: Section 2.2, Experiment One design (PDF p. 4)
    quantity:
      property: viable_seed_density
      unit: seed/m2
      value: 226
      basis: Germinating seeds, not observed plant stand or bulk seed mass.
  - id: cyprus-season
    kind: descriptive
    statement: Experiment One followed fallow, with late-November planting at Athalassa and December planting
      at Achelia and Dromolaxia.
    applicability:
      conditions: 'Cyprus original study, Experiment One: Achelia/Dromolaxia 2011/12–2012/13 and Athalassa
        2012/13–2013/14. Experimental methods, not a density or season recommendation.'
    evidence:
    - source_id: cyprus-durum2022
      relation: supports
      locator: Section 2.2, Experiment One design (PDF p. 4)
  - id: cyprus-irrigation
    kind: descriptive
    statement: Supplementary irrigation was applied at Athalassa in both seasons and at Achelia in its
      second season.
    applicability:
      conditions: 'Cyprus original study, Experiment One: Achelia/Dromolaxia 2011/12–2012/13 and Athalassa
        2012/13–2013/14. Experimental methods, not a density or season recommendation.'
    evidence:
    - source_id: cyprus-durum2022
      relation: supports
      locator: Section 2.2, end of Experiment One methods (PDF p. 4)
  relations:
  - predicate: applies_to
    target: /crops/durum-wheat.md
---

# Sow and maintain durum wheat

## Prepare the regional route

Choose identified [durum](../crops/durum-wheat.md) seed with a current germination result and local cultivar instructions. Resolve row layout, seedbed preparation, weed management and nutrient/water supply before sowing. This page provides selected settings, not a complete machinery or irrigation plan.

<a id="water-site"></a>
Choose a fertile field with stored moisture, reliable growing-season rainfall or supplementary irrigation.[^nsw-durum2008]

<a id="rotation"></a>
NDSU recommends durum after a noncereal crop and advises against following maize.[^ndsu-durum2026]

The North Dakota rotation direction is separately scoped. Confirm preceding-crop suitability locally; do not combine a rotation list from one climate with water expectations from another.

## Northern NSW field sowing

<a id="depth"></a>
Place seed approximately 4–6 cm deep in a prepared seedbed.[^nsw-durum2008]

<a id="rate"></a>
The NSW guide reports commonly used northern NSW rates of 45–50 kg seed per hectare.[^nsw-durum2008]

<a id="season"></a>
Northern NSW planting commonly falls in May–June, adjusted to avoid frost at heading and flowering.[^nsw-durum2008]

<a id="nutrition"></a>
Use cropping history and soil tests to construct the nitrogen budget.[^nsw-durum2008]

Retain the rate and season together with their regional basis. Calibrate equipment against actual seed delivery and measure sowing depth. A mass rate does not determine plants per row without seed size, viability and geometry. Confirm the final setting with the actual seed lot and a local adviser. Current seed treatment, weed control and cultivar disease response are unresolved; historical pesticide instructions are not adopted.

## Saskatchewan irrigation considerations

<a id="sask-water-stages"></a>
Tillering and flowering are critical stages for moisture in irrigated durum.[^sask-irrig2025]

<a id="sask-canopy"></a>
Allow the canopy to dry between irrigations.[^sask-irrig2025]

These observations do not size an irrigation system or prescribe a volume. Obtain a local soil-moisture method, rooting-depth assessment and delivery plan. The budget’s seasonal water use is not a universal amount to apply. The [Saskatchewan harvest branch](harvest-durum-wheat.md) gives region-specific harvest decisions; do not attach it to the NSW calendar without reviewing applicability.

## Cyprus experimental establishment

<a id="cyprus-row"></a>
Experiment One used six-row plots with rows 17.5 cm apart.[^cyprus-durum2022]

<a id="cyprus-seed"></a>
The trial sowing rate was 226 germinating seeds per square metre.[^cyprus-durum2022]

<a id="cyprus-season"></a>
Experiment One followed fallow, with late-November planting at Athalassa and December planting at Achelia and Dromolaxia.[^cyprus-durum2022]

<a id="cyprus-irrigation"></a>
Supplementary irrigation was applied at Athalassa in both seasons and at Achelia in its second season.[^cyprus-durum2022]

These settings describe an experiment, not a complete local growing route or an optimum-density comparison. Keep the trial's site/season and supplemental-water distinction when assessing transfer. The study's broader Mediterranean framing does not make every plot rainfed. Fertilization and chemical weed/pest control were also part of the methods; their doses/products are not adopted here.

Before a garden or field attempt, resolve cultivar, sowing depth, current local season, soil condition and complete care with local evidence. Do not insert NSW depth into this trial layout. The study's experimental sites are not interchangeable: see the [crop context](../crops/durum-wheat.md#cyprus-stress-site). No cultivar ranking or yield superiority is inferred from reading the methods.

## Investigate pale or empty heads

<a id="whiteheads"></a>
Crown rot under moisture stress can produce white heads with shrivelled grain.[^nsw-durum2008]

Editorial check: map affected patches, compare grain filling in affected and unaffected heads, record recent moisture stress and preceding crop, and obtain a local plant-disease assessment. White heads alone do not identify crown rot. Retain an untreated comparison or other observations only where locally appropriate; do not infer a fungicide or extra nitrogen remedy from color. Record the assessment and follow subsequent head/grain development. Use the resulting field-history evidence when selecting the next crop and site.

Continue observing moisture, weeds and crop condition. The [Saskatchewan harvest procedure](harvest-durum-wheat.md) adds durum-specific cues and operation choices; local equipment and measurement inputs remain required. The [bread-wheat hand example](harvest-bread-wheat.md) is an unvalidated adaptation candidate, not evidence that its timing or efficiency applies to durum. [Postharvest cleaning](clean-and-assess-durum-grain.md) starts with already collected grain.


[^nsw-durum2008]: [Durum wheat production — John Kneipp, NSW DPI, November 2008](https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0010/280855/Durum-wheat-production-report.pdf).
[^ndsu-durum2026]: [Field Guide to Sustainable Production of High-quality Durum Wheat in North Dakota — NDSU A1825, revised March 2026](https://www.ndsu.edu/agriculture/extension/publications/field-guide-sustainable-production-high-quality-durum-wheat-north-dakota).

[^sask-irrig2025]: [Irrigation Economics and Agronomics 2025 — Irrigation Saskatchewan](https://irrigationsask.com/wp-content/uploads/2025/02/Economics-And-Agronomics-Guide-2025-1.pdf).

[^cyprus-durum2022]: [Investigating Stability Parameters for Agronomic and Quality Traits of Durum Wheat Grown under Mediterranean Conditions — Kyratzis, Pallides and Katsiotis, Agronomy 12, 1774, 2022](https://www.mdpi.com/2073-4395/12/8/1774).

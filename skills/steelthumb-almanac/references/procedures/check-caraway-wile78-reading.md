---
type: Procedure
title: Check a caraway moisture reading with Wile 78
description: Manufacturer-based sample and instrument checks, distinguishing prepared-sample readings
  from bulk storage acceptance.
status: draft
sources:
- id: wile78-product
  title: Wile — Wile 78, manufacturer product and Finland species table; revision unspecified
  resource: https://www.wile.fi/en/fc_product/wile-78/
- id: transfarm-harvest
  title: Trans Farm Oy — Kuminan sadonkorjuu, cultivation guide; revision unspecified
  resource: https://www.transfarm.fi/kuminan-viljelyopas/kuminan-sadonkorjuu/
- id: wile-reference
  title: Wile — Guidelines for reliable measurement results; revision unspecified
  resource: https://www.wile.fi/en/guidelines-for-reliable-measurement-results/
- id: wile78-manual
  title: Wile — Wile 78 English operating manual, file 99207810_Wile_78_manual_105x210mm_052025_EN
  resource: https://www.wile.fi/wp-content/uploads/99207810_Wile_78_manual_105x210mm_052025_EN.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: support
    kind: descriptive
    statement: Wile lists caraway among the Wile 78 grains measured in Finland.
    applicability:
      conditions: Wile 78 with an installed, supported caraway scale and matched reference sample; manufacturer
        operating guidance, not all meters or a food-storage validation.
    evidence:
    - source_id: wile78-product
      relation: supports
      locator: Measured grain species in Finland — Caraway
  - id: crop-scale
    kind: recommendation
    statement: Use a caraway moisture scale rather than substituting a rapeseed scale.
    applicability:
      conditions: Wile 78 with an installed, supported caraway scale and matched reference sample; manufacturer
        operating guidance, not all meters or a food-storage validation.
    evidence:
    - source_id: transfarm-harvest
      relation: supports
      locator: Kuminan varastointi ja kuivaus — moisture meters
  - id: reference
    kind: recommendation
    statement: Compare readings from the same sample with its reference analysis, not another rapid meter.
    applicability:
      conditions: Wile 78 with an installed, supported caraway scale and matched reference sample; manufacturer
        operating guidance, not all meters or a food-storage validation.
    evidence:
    - source_id: wile-reference
      relation: supports
      locator: THIS IS WHAT YOU DO, steps 1–3
  - id: sample-locations
    kind: recommendation
    statement: For dryer samples, sample several locations and let temperature stabilise before measurement.
    applicability:
      conditions: Wile 78 with an installed, supported caraway scale and matched reference sample; manufacturer
        operating guidance, not all meters or a food-storage validation.
    evidence:
    - source_id: wile78-manual
      relation: supports
      locator: Printed p.4 — Sample taken directly from the dryer
  - id: preparation
    kind: recommendation
    statement: Remove impurities and green or abnormal seeds from the test sample.
    applicability:
      conditions: Wile 78 with an installed, supported caraway scale and matched reference sample; manufacturer
        operating guidance, not all meters or a food-storage validation.
    evidence:
    - source_id: wile78-manual
      relation: supports
      locator: Printed p.4 — Sampling
  - id: operation
    kind: recommendation
    statement: Select the crop, use the displayed sample amount, grind to the cap stop and press OK to
      measure.
    applicability:
      conditions: Wile 78 with an installed, supported caraway scale and matched reference sample; manufacturer
        operating guidance, not all meters or a food-storage validation.
    evidence:
    - source_id: wile78-manual
      relation: supports
      locator: Printed p.3 — Measurement, steps 2–5
  - id: repeat
    kind: recommendation
    statement: Brush the grinder clean between measurements; average several samples and clear the stored
      average when needed.
    applicability:
      conditions: Wile 78 with an installed, supported caraway scale and matched reference sample; manufacturer
        operating guidance, not all meters or a food-storage validation.
    evidence:
    - source_id: wile78-manual
      relation: supports
      locator: Printed p.3 step 6; p.4 Sampling; p.5 Calculating the average value
  relations:
  - predicate: applies_to
    target: /crops/caraway.md
---

# Check a caraway moisture reading with Wile 78

Have the actual Wile 78, its matching operating manual, clean supplied sampling/cleaning equipment, labeled cultivated [caraway](../crops/caraway.md) samples and a suitable reference-analysis result. Retain lot identity and whether material comes from a drying batch. This task checks a measurement; it does not define when harvested seed is safe to store or eat.

## Confirm instrument and reference

<a id="support"></a>
Wile lists caraway among the Wile 78 grains measured in Finland.[^wile78-product]

<a id="crop-scale"></a>
Use a caraway moisture scale rather than substituting a rapeseed scale.[^transfarm-harvest]

Check the installed software/scale and correct crop selection on the actual device. Manufacturer market/version differences are possible; if caraway is absent, stop and obtain supported instrument guidance rather than selecting the nearest-looking oilseed.

<a id="reference"></a>
Compare readings from the same sample with its reference analysis, not another rapid meter.[^wile-reference]

Keep the reference method, sample identity, date and instrument offset in the record. If disagreement persists, follow the manufacturer's correction/service instructions using a valid reference. Do not adjust an offset merely to reach a desired buyer or storage number. This task does not create an oven-reference method or certify calibration.

## Prepare and measure the stated sample

<a id="sample-locations"></a>
For dryer samples, sample several locations and let temperature stabilise before measurement.[^wile78-manual]

Do not enter or reach into operating drying machinery to collect a sample; use the equipment's safe sampling arrangements. Record locations and any substantial differences before pooling results. Temperature stabilisation has no exact time specified here; a hot sample should not be treated as ready because an arbitrary timer expired.

<a id="preparation"></a>
Remove impurities and green or abnormal seeds from the test sample.[^wile78-manual]

This changes what the measurement represents. Label it as the prepared sample and record excluded material separately. A batch containing substantial green seed or debris cannot be declared uniformly dry from its cleaned subset. Obtain a representative whole-lot assessment and suitable processing advice for that decision.

<a id="operation"></a>
Select the crop, use the displayed sample amount, grind to the cap stop and press OK to measure.[^wile78-manual]

Follow the amount shown for the selected crop; the manual's illustrated wheat display is not a caraway sample-volume instruction. Do not force the cap beyond its stop. Record crop selection, reading and observed sample/meter condition. Resolve instrument alerts through the matching manual before accepting the result.

<a id="repeat"></a>
Brush the grinder clean between measurements; average several samples and clear the stored average when needed.[^wile78-manual]

Start a separate average for a different lot or sampling purpose, as an editorial record-control step. Retain individual readings and their spread as well as the mean; an average can hide wet or anomalous portions. Keep crushed measurement material separate from food stock. The manual's optional grain-assisted cleaning tip is not included in this caraway food-handling task.

If results differ unexpectedly, review location, sample preparation, temperature, selected scale and reference agreement before deciding that the whole crop needs more drying. Record the check and subsequent result. Return to the [harvest and drying decision guide](../guides/caraway-finnish-harvest-decisions.md) for the still-unresolved storage handoff. No shelf life or acceptance threshold is established here.


[^wile78-product]: [Wile — Wile 78, manufacturer product and Finland species table; revision unspecified](https://www.wile.fi/en/fc_product/wile-78/).
[^transfarm-harvest]: [Trans Farm Oy — Kuminan sadonkorjuu, cultivation guide; revision unspecified](https://www.transfarm.fi/kuminan-viljelyopas/kuminan-sadonkorjuu/).
[^wile-reference]: [Wile — Guidelines for reliable measurement results; revision unspecified](https://www.wile.fi/en/guidelines-for-reliable-measurement-results/).
[^wile78-manual]: [Wile — Wile 78 English operating manual, file 99207810_Wile_78_manual_105x210mm_052025_EN](https://www.wile.fi/wp-content/uploads/99207810_Wile_78_manual_105x210mm_052025_EN.pdf).

---
type: Procedure
title: Screen solution nitrate with QUANTOFIX 91313
description: A named visual strip task with interference checks and explicit reporting basis.
status: draft
sources:
- id: mn-91313-2016
  title: MACHEREY-NAGEL — QUANTOFIX Nitrate/Nitrite 91313 instructions, Rev 2016-12; Carl Roth-hosted
    copy
  resource: https://www.carlroth.com/medias/BA-ART-347199-EN.pdf?context=bWFzdGVyfGluc3RydWN0aW9uc3wyMTcxMTZ8YXBwbGljYXRpb24vcGRmfGFXNXpkSEoxWTNScGIyNXpMMmhrTnk5b01qZ3ZPVEF5TURZek5EQTNNVEEzTUM1d1pHWXwyYTIxNTZiNjc0NTExZTFmNmViODZjY2RhMjBmMTRiYTc3MDhkYTA0MWIwYmRmNjM2OTk3NzMzOTMxOTg3YWM5
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: dry-handling
    kind: recommendation
    statement: Close the tube after taking a strip and avoid touching its test fields.
    applicability:
      conditions: QUANTOFIX Nitrate/Nitrite REF 91313, visual method in Rev 2016-12. Actual supplied instructions
        must match; not QUANTOFIX Nitrate 100 or a validated crop-specific assay.
    evidence:
    - source_id: mn-91313-2016
      relation: supports
      locator: English page 2, General indications
  - id: dip-time
    kind: recommendation
    statement: Immerse both fields for one second.
    applicability:
      conditions: QUANTOFIX Nitrate/Nitrite REF 91313, visual method in Rev 2016-12. Actual supplied instructions
        must match; not QUANTOFIX Nitrate 100 or a validated crop-specific assay.
    evidence:
    - source_id: mn-91313-2016
      relation: supports
      locator: English page 2, Instructions for use, step 1
    quantity:
      property: immersion_duration
      value: 1
      unit: s
      basis: Both test fields in the sample.
  - id: read-time
    kind: recommendation
    statement: Shake off excess liquid, wait 60 seconds, then compare with the color scale.
    applicability:
      conditions: QUANTOFIX Nitrate/Nitrite REF 91313, visual method in Rev 2016-12. Actual supplied instructions
        must match; not QUANTOFIX Nitrate 100 or a validated crop-specific assay.
    evidence:
    - source_id: mn-91313-2016
      relation: supports
      locator: English page 2, Instructions for use, steps 2–4
    quantity:
      property: color_development_wait
      value: 60
      unit: s
      basis: After removing the strip and shaking off excess liquid.
  - id: field-identity
    kind: descriptive
    statement: The end field reports nitrate; the upper field reports nitrite.
    applicability:
      conditions: QUANTOFIX Nitrate/Nitrite REF 91313, visual method in Rev 2016-12. Actual supplied instructions
        must match; not QUANTOFIX Nitrate 100 or a validated crop-specific assay.
    evidence:
    - source_id: mn-91313-2016
      relation: supports
      locator: English page 2, Instructions for use, step 4
  - id: nitrite-interference
    kind: descriptive
    statement: Red-violet color on the nitrite field interferes with nitrate determination.
    applicability:
      conditions: QUANTOFIX Nitrate/Nitrite REF 91313, visual method in Rev 2016-12. Actual supplied instructions
        must match; not QUANTOFIX Nitrate 100 or a validated crop-specific assay.
    evidence:
    - source_id: mn-91313-2016
      relation: supports
      locator: English page 2, Interferences (Nitrate)
  - id: visual-range
    kind: descriptive
    statement: The stated visual nitrate range is 10–500 mg/L NO3-.
    applicability:
      conditions: QUANTOFIX Nitrate/Nitrite REF 91313, visual method in Rev 2016-12. Actual supplied instructions
        must match; not QUANTOFIX Nitrate 100 or a validated crop-specific assay.
    evidence:
    - source_id: mn-91313-2016
      relation: supports
      locator: English page 2, Measuring range and Color gradation
    quantity:
      property: visual_nitrate_range
      min: 10
      max: 500
      unit: mg/L
      basis: Mass of nitrate ion in test sample, not nitrogen mass; semiquantitative visual range.
---

# Screen solution nitrate with QUANTOFIX 91313

For an aqueous sample and **REF 91313 Nitrate/Nitrite**, with supplied instructions matching the inspected edition. Confirm applicability with the manufacturer before using it on a hydroponic nutrient matrix. This task produces a semiquantitative screen, not a nutrient prescription or food/fish-safety assessment. See [evidence and limits](../sources/hydroponic-nitrate-screen-research.md).

## Before testing

Have the original tube and its scale, an in-date properly stored strip, timer, clean sample vessel and a measured sample pH. Check the actual instructions for pH and ion interference. The leaflet's general dipping range and its separate alkaline-sample nitrite-conditioning instructions must both be considered; this task does not supply chemical pretreatment. Refer samples requiring conditioning, uncertain matrix compatibility, or dilution to a suitable laboratory or matched manufacturer method.

Editorial sampling: identify the tank and sampling point, date, recent additions and whether the sample represents working solution or a concentrate. Use a separate sample; do not test stock concentrate as though it were working nutrient solution. Do not return used test liquid to the growing system.

## Make the reading

<a id="dry-handling"></a>
1. Remove a strip without touching its pads and reclose the tube.[^mn-91313-2016]
<a id="dip-time"></a>
2. Immerse **both pads for 1 second**.[^mn-91313-2016]
<a id="read-time"></a>
3. Shake away excess liquid, wait **60 seconds**, and compare against the original scale.[^mn-91313-2016]
<a id="field-identity"></a>
4. Read nitrate from the **end pad**, nitrite from the **upper pad**.[^mn-91313-2016]
<a id="nitrite-interference"></a>
5. If the nitrite pad is red-violet, flag the nitrate result as interfered.[^mn-91313-2016] Do not use it for a fertilizer correction. Obtain a matched interference-removal method or laboratory analysis; do not subtract one pad's reading from the other.

<a id="visual-range"></a>
The visual nitrate range is **10–500 mg/L NO3-**.[^mn-91313-2016] Editorial reporting: record the closest supported scale category or uncertainty between categories, not invented decimal precision. A zero-color match is not proof that nitrate is absent; a top-scale match cannot rule out concentrations above the scale. Obtain a suitable range/dilution method when needed.

## Interpret and follow up

Record product/lot, sample identity, pH, timing, both fields and any interference. Missed timing or contaminated pads require a fresh test; unresolved matrix or color ambiguity requires a different validated method. Recheck a fresh aliquot when a reading conflicts with earlier records, and use laboratory confirmation before a consequential nutrient change.

Use the [nitrate versus nitrogen guide](../guides/hydroponic-nitrate-reporting-basis.md) before comparing with a recipe. This method is a separate monitoring option alongside the [water-spinach still-solution study](../guides/water-spinach-still-solution-nsw.md), not evidence that that study used this product. It supplies no crop target, refill rule or safe harvest endpoint.

[^mn-91313-2016]: [MACHEREY-NAGEL, QUANTOFIX 91313, English instructions, Rev 2016-12](https://www.carlroth.com/medias/BA-ART-347199-EN.pdf?context=bWFzdGVyfGluc3RydWN0aW9uc3wyMTcxMTZ8YXBwbGljYXRpb24vcGRmfGFXNXpkSEoxWTNScGIyNXpMMmhrTnk5b01qZ3ZPVEF5TURZek5EQTNNVEEzTUM1d1pHWXwyYTIxNTZiNjc0NTExZTFmNmViODZjY2RhMjBmMTRiYTc3MDhkYTA0MWIwYmRmNjM2OTk3NzMzOTMxOTg3YWM5).

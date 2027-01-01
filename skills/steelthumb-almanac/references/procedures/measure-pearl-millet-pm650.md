---
type: Procedure
title: Measure a pearl millet portion with a PM-650
description: Manufacturer-specific moisture measurement with separate lot-sampling and storage boundaries.
status: draft
sources:
- id: kett-pm650-list
  title: Kett — PM650 moisture calibration list (undated)
  resource: https://www.kett.com/pm650cal/
- id: kett-pm650-manual
  title: Kett — PM-650 Operating Manual, file revision 060154-06 (undated)
  resource: https://www.kett.co.jp/wp-content/uploads/2018/09/pm-650_manual_e_060154-06_web.pdf
- id: fao-loss-measurement
  title: FAO — Prevention of post-harvest food losses, section 2 Measurement
  resource: https://www.fao.org/4/x5039e/x5039E01.htm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: channel
    kind: descriptive
    statement: Kett lists B1 Pearl Millet at 4–20% moisture; installed calibration lists can differ.
    applicability:
      conditions: Identified pearl millet grain; PM-650 with manufacturer-confirmed applicable pearl-millet
        calibration and matching manual. Measures a supplied portion, not a representative bulk lot or
        food-safety endpoint.
    evidence:
    - source_id: kett-pm650-list
      relation: supports
      locator: Opening qualification and B1 row
  - id: setup
    kind: recommendation
    statement: Equilibrate the meter at ambient temperature for at least two hours; use a level, still
      surface and operate within 0–40°C.
    applicability:
      conditions: Identified pearl millet grain; PM-650 with manufacturer-confirmed applicable pearl-millet
        calibration and matching manual. Measures a supplied portion, not a representative bulk lot or
        food-safety endpoint.
    evidence:
    - source_id: kett-pm650-manual
      relation: supports
      locator: Pages 5, 8 and 23–24
  - id: portion
    kind: recommendation
    statement: Fit the funnel to the hopper, fill to one-third of funnel depth, then remove the funnel
      to level the portion. Do not scoop directly with the hopper.
    applicability:
      conditions: Identified pearl millet grain; PM-650 with manufacturer-confirmed applicable pearl-millet
        calibration and matching manual. Measures a supplied portion, not a representative bulk lot or
        food-safety endpoint.
    evidence:
    - source_id: kett-pm650-manual
      relation: supports
      locator: Page 11, Sample extraction
  - id: measure
    kind: recommendation
    statement: With the chamber empty, press MEA and keep the meter still during tare. At the sample-in
      signal, pour centrally and evenly over 5–6 seconds, leaving the grain level.
    applicability:
      conditions: Identified pearl millet grain; PM-650 with manufacturer-confirmed applicable pearl-millet
        calibration and matching manual. Measures a supplied portion, not a representative bulk lot or
        food-safety endpoint.
    evidence:
    - source_id: kett-pm650-manual
      relation: supports
      locator: Page 12, Measurement
  - id: discharge
    kind: recommendation
    statement: Record the displayed moisture percentage; discharge only after the sample-out signal.
    applicability:
      conditions: Identified pearl millet grain; PM-650 with manufacturer-confirmed applicable pearl-millet
        calibration and matching manual. Measures a supplied portion, not a representative bulk lot or
        food-safety endpoint.
    evidence:
    - source_id: kett-pm650-manual
      relation: supports
      locator: Pages 13 and 15
  - id: range
    kind: descriptive
    statement: Lo and Hi indicate moisture outside the measurement range.
    applicability:
      conditions: Identified pearl millet grain; PM-650 with manufacturer-confirmed applicable pearl-millet
        calibration and matching manual. Measures a supplied portion, not a representative bulk lot or
        food-safety endpoint.
    evidence:
    - source_id: kett-pm650-manual
      relation: supports
      locator: Page 14, Note 2
  - id: temperature
    kind: descriptive
    statement: A sample–instrument temperature difference of at least 10°C can trigger a blinking warning.
    applicability:
      conditions: Identified pearl millet grain; PM-650 with manufacturer-confirmed applicable pearl-millet
        calibration and matching manual. Measures a supplied portion, not a representative bulk lot or
        food-safety endpoint.
    evidence:
    - source_id: kett-pm650-manual
      relation: supports
      locator: Pages 8 and 24
  - id: reference
    kind: recommendation
    statement: FAO recommends checking indirect moisture meters against oven-dried samples at least annually.
    applicability:
      conditions: Identified pearl millet grain; PM-650 with manufacturer-confirmed applicable pearl-millet
        calibration and matching manual. Measures a supplied portion, not a representative bulk lot or
        food-safety endpoint.
    evidence:
    - source_id: fao-loss-measurement
      relation: supports
      locator: Section 2.4, Indirect methods
  relations:
  - predicate: applies_to
    target: /crops/pearl-millet.md
---

# Measure a pearl millet portion with a PM-650

This task measures a supplied portion of [pearl millet](../crops/pearl-millet.md) using one manufacturer's instrument. It does not certify a stored food lot. Obtain access to a PM-650, its matching manual and product list, supplied funnel/hopper, batteries and a record sheet. Confirm with the instrument provider that the installed calibration covers the actual grain form; flour, cooked grain and an unidentified millet mixture are outside this task.

## Confirm the instrument

<a id="channel"></a>
Kett lists B1 Pearl Millet at 4–20% moisture; installed calibration lists can differ.[^kett-pm650-list]

Check the instrument's own list rather than substituting generic millet, proso millet or another channel. If pearl millet is absent or the grain form is uncertain, stop and ask the supplier for the correct calibration. After POWER, use SELECT and the matching manual's product-entry instructions; its page 10 shows letter selection with AVG followed by the numeric digit. Confirm the resulting product identity before measuring.[^kett-pm650-manual]

<a id="setup"></a>
Equilibrate the meter at ambient temperature for at least two hours; use a level, still surface and operate within 0–40°C.[^kett-pm650-manual]

## Measure the supplied portion

<a id="portion"></a>
Fit the funnel to the hopper, fill to one-third of funnel depth, then remove the funnel to level the portion. Do not scoop directly with the hopper.[^kett-pm650-manual]

<a id="measure"></a>
With the chamber empty, press MEA and keep the meter still during tare. At the sample-in signal, pour centrally and evenly over 5–6 seconds, leaving the grain level.[^kett-pm650-manual]

<a id="discharge"></a>
Record the displayed moisture percentage; discharge only after the sample-out signal.[^kett-pm650-manual]

Editorial record: retain sample identifier, origin within the lot, grain form, instrument identity, calibration/channel, date, temperature conditions, raw percentage and any warning. Do not record a density display in g/L as moisture. To repeat, prepare another portion and repeat the tare/load sequence; keep individual readings rather than replacing unexplained variation with an average.[^kett-pm650-manual]

## Stop, investigate and follow up

<a id="range"></a>
Lo and Hi indicate moisture outside the measurement range.[^kett-pm650-manual]

<a id="temperature"></a>
A sample–instrument temperature difference of at least 10°C can trigger a blinking warning.[^kett-pm650-manual]

For Lo/Hi, retain the message instead of inventing a numeric value. For a temperature warning, let sample and instrument equilibrate and repeat under the matching manual's conditions. Persistent warnings, unstable readings or equipment faults require the provider's diagnostic procedure; no passing value should be inferred from the display. Record the repeat and whether the fault persisted.

<a id="reference"></a>
FAO recommends checking indirect moisture meters against oven-dried samples at least annually.[^fao-loss-measurement]

Ask the laboratory/provider to document the reference method, sample preparation, moisture basis and calibration check for this grain. The reviewed sources do not establish a pearl-millet-specific oven recipe here. A mass-check weight does not by itself validate the moisture calibration.

## Boundary of this task

Return the measured portion's result to the [harvest/storage decision](harvest-pearl-millet.md#storage-boundary). Before using it for a lot, obtain a representative sampling plan and a compatible moisture basis/reference method. Also resolve drying equipment and loading, container, intended storage duration and food-lot acceptance. These are open inputs, not implied by an in-range reading. A household sun-drying schedule, universal storage threshold and contamination test are not supplied. [Source scope](../sources/pearl-millet-moisture-research.md).


[^kett-pm650-list]: [Kett — PM650 moisture calibration list (undated)](https://www.kett.com/pm650cal/).

[^kett-pm650-manual]: [Kett — PM-650 Operating Manual, file revision 060154-06 (undated)](https://www.kett.co.jp/wp-content/uploads/2018/09/pm-650_manual_e_060154-06_web.pdf).

[^fao-loss-measurement]: [FAO — Prevention of post-harvest food losses, section 2 Measurement](https://www.fao.org/4/x5039e/x5039E01.htm).

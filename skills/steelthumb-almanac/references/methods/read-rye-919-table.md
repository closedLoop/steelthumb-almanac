---
type: MeasurementMethod
title: Read the rye 919 moisture conversion table
description: Temperature-and-dial lookup with a synthetic arithmetic example and explicit conversion
  limits.
status: draft
sources:
- id: cgc-rye-table6
  title: Canadian Grain Commission — Rye conversion table for model 919/3.5, table 6, July 2022,
    two pages
  resource: https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/pdf/rye.pdf
- id: cgc-919-method
  title: Canadian Grain Commission — Guidelines for model 919/3.5 inch or equivalent; inspected 31
    December 2026
  resource: https://www.grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-determination-guidelines.html?wbdisable=true
- id: cgc-919-tables
  title: Canadian Grain Commission — Conversion tables for model 919/3.5 inch or equivalent; inspected
    31 December 2026
  resource: https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-meter-conversion-tables.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: table-axes
    kind: descriptive
    statement: The rye table uses meter readings as rows and grain temperature in °C as columns;
      the intersecting cells report moisture percent.
    applicability:
      conditions: Rye, 250 g clean sample, model 919/3.5-inch meter; CGC table 6 dated July 2022.
        Table lookup only, not a field measurement, arbitrary-meter calibration or storage guarantee.
    evidence:
    - source_id: cgc-rye-table6
      relation: supports
      locator: Both pages, column headings, side headings and MOISTURE % label
  - id: dial-range
    kind: descriptive
    statement: Table 6 lists dial readings from 12.5 to 74.5.
    applicability:
      conditions: Rye, 250 g clean sample, model 919/3.5-inch meter; CGC table 6 dated July 2022.
        Table lookup only, not a field measurement, arbitrary-meter calibration or storage guarantee.
    evidence:
    - source_id: cgc-rye-table6
      relation: supports
      locator: PDF p. 1 first row and p. 2 last row
    quantity:
      property: listed_dial_reading
      unit: dial division
      min: 12.5
      max: 74.5
      basis: Printed table endpoints, not percent moisture or a universal instrument range.
  - id: example-cell
    kind: descriptive
    statement: At dial reading 40.0 and grain temperature 20°C, the rye table gives 13.4% moisture.
    applicability:
      conditions: Rye, 250 g clean sample, model 919/3.5-inch meter; CGC table 6 dated July 2022.
        Table lookup only, not a field measurement, arbitrary-meter calibration or storage guarantee.
    evidence:
    - source_id: cgc-rye-table6
      relation: supports
      locator: PDF p. 1, row 40.0, column 20°C
    quantity:
      property: illustrative_converted_moisture
      unit: '%'
      value: 13.4
      basis: Single published table cell for a 250 g rye sample; illustrative lookup, not an observed
        sample or storage threshold.
---

# Read the rye 919 moisture conversion table

This method converts a prepared rye meter result to the table’s moisture percentage. It begins after [sample preparation, calibration, temperature measurement and three readings](../procedures/harvest-and-assess-rye-grain.md#meter-mass). Use the actual instrument manual too. A dial reading is not itself moisture percent.

Have the clean, correctly weighed sample, its recorded temperature, the three dial readings and the mean, plus the current [CGC table catalog](https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-meter-conversion-tables.html). Confirm that the catalog still points to the same rye revision before reuse. The inspected catalog and PDF agree on the rye sample and table identity.[^cgc-919-tables][^cgc-rye-table6]

## Select and read

Open the original [rye table 6, July 2022](https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/pdf/rye.pdf). Confirm crop, model, sample mass and revision against the setup. Do not choose a wheat table merely because it is nearby in the catalog.

<a id="table-axes"></a>
The rye table uses meter readings as rows and grain temperature in °C as columns; the intersecting cells report moisture percent.[^cgc-rye-table6]

<a id="dial-range"></a>
Table 6 lists dial readings from 12.5 to 74.5.[^cgc-rye-table6]

Find the row for the mean dial reading and the column for the measured grain temperature, then read their intersection. Record both inputs with the result. Page 2 continues the rows; check its temperature header again rather than assuming a shifted column. CGC directs conversion of the average dial reading and sample temperature.[^cgc-919-method]

## Synthetic worked lookup

This is an arithmetic teaching example, not a recorded grain test. Suppose the three dial readings are 39.5, 40.0 and 40.5, all obtained under the prepared measurement conditions, with grain at 20°C. Their mean is (39.5 + 40.0 + 40.5) / 3 = 40.0.

<a id="example-cell"></a>
At dial reading 40.0 and grain temperature 20°C, the rye table gives 13.4% moisture.[^cgc-rye-table6]

Report that as the table lookup for those hypothetical inputs. It does not establish that an actual stored lot is at this moisture, that the instrument is accurate or that food is acceptable. Do not treat the proximity to a storage reference as evidence of a safe margin.

## Resolve uncertain results

If the mean or temperature falls between printed entries, use the Commission’s linked calculator or ask its moisture technician for the appropriate conversion; this method supplies no unverified interpolation or rounding rule. The calculator’s result was not exercised during this review. For inputs beyond the table or an instrument warning, use the Commission’s relevant procedure or a grain-testing service rather than extrapolating. A lightweight-sample correction for wheat, oats or barley is not a rye correction.[^cgc-919-method]

Editorial checks for an unexpected result: verify table revision, row/column alignment, sample mass, thermometer position, calibration and completeness of the returned sample. Repeat measurement after correcting a documented setup problem and retain both results. Refer unresolved disagreement for instrument/reference testing; do not average away suspected setup errors.

Keep crop/lot identity, sample locations, date, instrument/model, calibration check, temperature, individual readings, mean, table revision and converted result. Repeated readings of one sample do not establish representative sampling of the whole lot. Consult [general grain sampling distinctions](measure-grain-moisture.md) and the actual local sampling plan.

## Limits

The PDF’s oven-calibration footer identifies its reference context; it is not a household drying recipe. Neither that footer nor the lookup establishes a complete oven reference method, a storage life, an ergot test or food clearance. [Rye harvest and assessment](../procedures/harvest-and-assess-rye-grain.md) retains those separate decisions. [Source inspection and limitations](../sources/rye-moisture-table.md).


[^cgc-rye-table6]: [Canadian Grain Commission — Rye conversion table for model 919/3.5, table 6, July 2022, two pages](https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/pdf/rye.pdf).

[^cgc-919-method]: [Canadian Grain Commission — Guidelines for model 919/3.5 inch or equivalent; inspected 31 December 2026](https://www.grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-determination-guidelines.html?wbdisable=true).

[^cgc-919-tables]: [Canadian Grain Commission — Conversion tables for model 919/3.5 inch or equivalent; inspected 31 December 2026](https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-meter-conversion-tables.html).

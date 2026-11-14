---
type: MeasurementMethod
title: Measure grain moisture with a grain meter
description: Sampling, repeated readings and reference comparison, with instrument-specific limits.
status: draft
sources:
- id: purdue-meter1993
  title: Dirk E. Maier — Proper Use of Moisture Meters, Purdue Grain Quality Fact Sheet 14, 17 September
    1993
  resource: https://www.extension.purdue.edu/extmedia/gq/gq-14.pdf
- id: philrice-faq-drying
  title: PhilRice — FAQ database, drying and grain-moisture answers; date unspecified
  resource: https://dbmp.philrice.gov.ph/FAQs/src/search.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: field-sample
    kind: recommendation
    statement: For a field moisture estimate, sample several plants along a path through the field rather
      than only the outer rows, then shell and mix the grain.
    applicability:
      conditions: Purdue 1993 grain-meter guidance. Sampling and comparison principles; current instrument
        manual determines supported crop calibration, sample preparation, moisture/temperature range and
        corrections. Historical meter limits are not universal modern specifications.
    evidence:
    - source_id: purdue-meter1993
      relation: supports
      locator: PDF page 1, Grain Sampling — Field Sample
  - id: separate-locations
    kind: recommendation
    statement: Keep samples from different bin locations and depths separate when investigating drying
      progress or wet spots.
    applicability:
      conditions: Purdue 1993 grain-meter guidance. Sampling and comparison principles; current instrument
        manual determines supported crop calibration, sample preparation, moisture/temperature range and
        corrections. Historical meter limits are not universal modern specifications.
    evidence:
    - source_id: purdue-meter1993
      relation: supports
      locator: PDF page 1, Grain Sampling — Bin Sample
  - id: replicates
    kind: recommendation
    statement: Purdue recommends averaging three successive moisture readings of a sample.
    applicability:
      conditions: Purdue 1993 grain-meter guidance. Sampling and comparison principles; current instrument
        manual determines supported crop calibration, sample preparation, moisture/temperature range and
        corrections. Historical meter limits are not universal modern specifications.
    evidence:
    - source_id: purdue-meter1993
      relation: supports
      locator: PDF page 1, Tester Use
    quantity:
      property: replicate_readings
      unit: reading
      value: 3
      basis: Repeated measurements of one sample; not three plants or three pooled bin locations.
  - id: cold-sample
    kind: recommendation
    statement: Let cold grain equilibrate in a sealed container before testing in a warmer room to avoid
      condensation-related high readings.
    applicability:
      conditions: Purdue 1993 grain-meter guidance. Sampling and comparison principles; current instrument
        manual determines supported crop calibration, sample preparation, moisture/temperature range and
        corrections. Historical meter limits are not universal modern specifications.
    evidence:
    - source_id: purdue-meter1993
      relation: supports
      locator: PDF page 2, Cold Grain
  - id: comparison
    kind: recommendation
    statement: Compare the farm meter with a calibrated reference instrument using samples spanning different
      moisture levels.
    applicability:
      conditions: Purdue 1993 grain-meter guidance. Sampling and comparison principles; current instrument
        manual determines supported crop calibration, sample preparation, moisture/temperature range and
        corrections. Historical meter limits are not universal modern specifications.
    evidence:
    - source_id: purdue-meter1993
      relation: supports
      locator: PDF page 2, Calibrating for Accuracy
  - id: rice-meter-check
    kind: recommendation
    statement: For rice, adjust the moisture meter correctly and check its accuracy regularly.
    applicability:
      conditions: PhilRice guidance for Philippine rice paddy, hull retained. Drying-weather, instrument
        and storage conditions require local qualification; not a validated home food-safety process.
    evidence:
    - source_id: philrice-faq-drying
      relation: supports
      locator: How can MC be determined?
---

# Measure grain moisture with a grain meter

## Property and prerequisites

Measure grain moisture and record the meter’s reported unit and basis. For the linked maize drying reference, the target is percent moisture on a wet basis; confirm that the instrument reports that basis before comparing values. Do not substitute air relative humidity for grain moisture.

Choose a grain meter with a current calibration for the crop being sampled and obtain its manual. Resolve required sample mass, filling method, temperature compensation, permitted measurement range and calibration check before use. This reference supplies sampling principles, not the missing instructions for an unidentified instrument.

## Choose the sampling question

<a id="field-sample"></a>
For a field moisture estimate, sample several plants along a path through the field rather than only the outer rows, then shell and mix the grain.[^purdue-meter1993]

<a id="separate-locations"></a>
Keep samples from different bin locations and depths separate when investigating drying progress or wet spots.[^purdue-meter1993]

A field-average question and a search for wetter locations require different sample handling. Do not pool location samples when the question is where drying remains incomplete. Bin access and representative sampling require an appropriate trained operator and site procedure; this page does not instruct a reader to enter stored grain.

## Measure and check the instrument

<a id="replicates"></a>
Purdue recommends averaging three successive moisture readings of a sample.[^purdue-meter1993]

<a id="cold-sample"></a>
Let cold grain equilibrate in a sealed container before testing in a warmer room to avoid condensation-related high readings.[^purdue-meter1993]

<a id="comparison"></a>
Compare the farm meter with a calibrated reference instrument using samples spanning different moisture levels.[^purdue-meter1993]

## Rice-specific source supplement

<a id="rice-meter-check"></a>
For rice, adjust the moisture meter correctly and check its accuracy regularly.[^philrice-faq-drying]

Select the actual paddy or milled-rice calibration appropriate to the material and follow its manufacturer’s filling, temperature and calibration instructions. This is an editorial equipment prerequisite, not a model-specific operating procedure. The FAQ does not specify an accuracy-check interval or tolerance. The Purdue sampling principles above retain their own source scope; using them with rice requires the correct instrument calibration. [Philippine paddy drying](../procedures/dry-rice-paddy-philippines.md) retains the unresolved basis of its separate manual target.

A [PM-450 Version 4501 long-paddy example](measure-long-paddy-kett-pm450.md) now supplies model-specific loading steps. Its calibration is not established for every rice type.

## Record and interpret

Editorial record: crop/lot, date, sampling pattern and locations, whether mixed, grain and meter temperatures, instrument/model/calibration, raw replicate readings, mean, unit/basis, and reference comparison. Retain disagreement and out-of-range readings; resolve them through the manual or instrument service before treating the mean as reliable.

A moisture reading alone does not establish food acceptance, toxin absence, or a storage life. No generic historical correction is applied to every modern meter. [Maize drying scope](../guides/grain-maize-drying.md) · [Maize crop](../crops/maize-grain.md) · [Sources](../sources/maize-grain-research.md).


[^purdue-meter1993]: [Dirk E. Maier — Proper Use of Moisture Meters, Purdue Grain Quality Fact Sheet 14, 17 September 1993](https://www.extension.purdue.edu/extmedia/gq/gq-14.pdf).

[^philrice-faq-drying]: [PhilRice — FAQ database, drying and grain-moisture answers; date unspecified](https://dbmp.philrice.gov.ph/FAQs/src/search.php).

---
type: Guide
title: 'Hydroponic nitrate readings: check the reporting basis'
description: Distinguish nitrate ion, nitrate-N, total nitrogen and EC before comparing measurements.
status: draft
sources:
- id: parks-murray2011
  title: Sophie Parks and Carly Murray — Leafy Asian vegetables and their nutrition in hydroponics; Industry
    & Investment NSW, April 2011
  resource: https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0007/385576/Leafy-Asian-veg-final-Low-Res.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nitrate-mass-basis
    kind: descriptive
    statement: The NSW guide distinguishes nitrate-ion mass from nitrogen carried as nitrate.
    applicability:
      conditions: General hydroponic measurement interpretation; nitrate-N is not total nitrogen.
    evidence:
    - source_id: parks-murray2011
      relation: supports
      locator: Printed page 12, Analysis of nutrient solution
  - id: conversion-factor
    kind: descriptive
    statement: The guide multiplies nitrate-N concentration by 4.43 to express nitrate-ion concentration.
    applicability:
      conditions: Concentrations on the same sample-volume basis; approximate mass conversion, not assay
        calibration.
    evidence:
    - source_id: parks-murray2011
      relation: supports
      locator: Printed page 12, test-strip conversion paragraph
    quantity:
      property: nitrate_to_nitrate_n_mass_factor
      value: 4.43
      unit: ratio
      basis: mg NO3- per mg N present as nitrate.
---

# Hydroponic nitrate readings: check the reporting basis

A [test-strip result](../procedures/screen-nitrate-quantofix-91313.md) cannot be compared directly with every nitrogen figure in a nutrient formulation. First identify the analyte and unit on both records.

<a id="nitrate-mass-basis"></a>
The NSW guide distinguishes **NO3-** (the whole nitrate ion) from **N supplied as nitrate**.[^parks-murray2011] A nitrate result does not measure ammonium, urea or total nitrogen.

<a id="conversion-factor"></a>
For the same sample-volume basis, multiply **nitrate-N by 4.43** to obtain nitrate-ion mass concentration; divide nitrate-ion concentration by that factor for nitrate-N.[^parks-murray2011] The division is the editorial algebraic inverse, not another assay.

Illustrative arithmetic only: **100 mg/L NO3- ÷ 4.43 ≈ 22.6 mg/L nitrate-N**. This is not an observed sample or crop target. Preserve the original reading and its coarse scale; the extra decimal in the calculation does not improve measurement precision.

Before calculating, check whether the sample was diluted and whether its recorded result already incorporates that dilution. Never apply a factor twice. If the report merely says “nitrogen” or “ppm,” ask the laboratory or instrument supplier for the chemical and unit basis. Do not reconstruct individual nutrients from EC or a meter's TDS display.

A unit-correct comparison still needs a crop- and system-specific target and a suitable assay. For [water spinach](../crops/water-spinach.md), the [NSW case-study conditions](water-spinach-still-solution-nsw.md) are not universal operating limits. Resolve matrix interference and missing nutrient components before choosing a correction. [Source inspection](../sources/hydroponic-nitrate-screen-research.md).

[^parks-murray2011]: [Parks and Murray, Leafy Asian vegetables and their nutrition in hydroponics, April 2011, printed p. 12](https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0007/385576/Leafy-Asian-veg-final-Low-Res.pdf).

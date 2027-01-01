---
type: Guide
title: Interpret the Adet teff grain trial
description: Quncho yield units, treatment comparisons and measurement limits for
  local planning.
status: draft
sources:
- id: adet-teff
  title: Sowing methods and seeding rates effects on yield and yield components of
    Tef at Adet — Mengie, Assefa and Jenber, Heliyon 7, e06519, 2021
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8020411/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: units
    kind: descriptive
    statement: The abstract labels its maximum grain yield in kg/ha, whereas the results
      text uses t/ha.
    applicability:
      conditions: Quncho, Adet Agricultural Research Center, Ethiopia, 2018 main season;
        one-site field experiment, not a home-garden yield promise.
    evidence:
    - source_id: adet-teff
      relation: supports
      locator: Abstract; section 3.4.1
  - id: row-mean
    kind: descriptive
    statement: Table 4 reports 2.30 t/ha for row-sown Quncho at a seed rate of 5 kg/ha.
    applicability:
      conditions: Quncho, Adet Agricultural Research Center, Ethiopia, 2018 main season;
        one-site field experiment, not a home-garden yield promise.
    evidence:
    - source_id: adet-teff
      relation: supports
      locator: Table 4, Row / 5 treatment and grain-yield column; section 3.4.1 supplies
        area basis
    quantity:
      property: reported_grain_yield
      value: 2.3
      unit: t/ha
      basis: Observed Table 4 mean, Row / 5 kg/ha treatment; area basis from section
        3.4.1; reference moisture correction unspecified.
  - id: overlap
    kind: descriptive
    statement: The lowest-rate row treatment shares grain-yield significance letters
      with several other treatments in Table 4.
    applicability:
      conditions: Quncho, Adet Agricultural Research Center, Ethiopia, 2018 main season;
        one-site field experiment, not a home-garden yield promise.
    evidence:
    - source_id: adet-teff
      relation: supports
      locator: Table 4, grain-yield column and footnote; section 2.5
  - id: moisture-basis
    kind: descriptive
    statement: The yield-measurement methods do not state a reference grain-moisture
      correction.
    applicability:
      conditions: Quncho, Adet Agricultural Research Center, Ethiopia, 2018 main season;
        one-site field experiment, not a home-garden yield promise.
    evidence:
    - source_id: adet-teff
      relation: supports
      locator: Section 2.4, grain-yield measurement
---

# Interpret the Adet teff grain trial

Use this with the [teff crop](../crops/teff.md) and [existing Quncho trial methods](../procedures/sow-teff-grain.md#adet-layout). It explains one experiment, not a replacement for local grain-production advice or the supplier's A. L. White route.

## Check units before using a yield

<a id="units"></a>The abstract labels its maximum grain yield in kg/ha, whereas the results text uses t/ha.[^adet-teff]

<a id="row-mean"></a>Table 4 reports 2.30 t/ha for row-sown Quncho at a seed rate of 5 kg/ha.[^adet-teff]

The value here follows the table's displayed precision and the results section's area basis. Preserve the abstract discrepancy in any reuse; do not silently treat its unit as equivalent or turn the observation into a household production forecast. A seed rate is a mass sown per area, not a retained plant spacing.

## Compare treatments, not just the highest number

<a id="overlap"></a>The lowest-rate row treatment shares grain-yield significance letters with several other treatments in Table 4.[^adet-teff]

The paper's mean-separation footnote says shared letters indicate no significant difference under its reported test. The largest displayed mean therefore does not demonstrate a uniquely superior seed rate. This is interpretation of the published comparison, not a reanalysis of raw data or proof that the treatments are equivalent. Replicated local evidence is needed before selecting a production rate for another site, season or stock.

## Keep measurement and use separate

<a id="moisture-basis"></a>The yield-measurement methods do not state a reference grain-moisture correction.[^adet-teff]

A grain-yield observation is not an edible cleaned-grain yield, a safe storage endpoint or a nutrient budget. Do not combine it with results reported on another moisture basis without establishing comparability. The [harvest and cleaning procedure](../procedures/harvest-and-clean-teff-grain.md) retains its own operational gaps.

Editorial planning check: record the actual cultivar, area basis, sowing method, season and input plan before comparing results. If a local stand performs poorly, distinguish establishment failure, lodging and harvest/cleaning loss instead of changing seed rate from this ranking alone. Keep observations and the next advised action separate, and inspect the subsequent result. [Source boundaries](../sources/teff-research.md#adet-results-follow-up) record what was inspected and what remains unresolved.

[^adet-teff]: [Sowing methods and seeding rates effects on yield and yield components of Tef at Adet — Mengie, Assefa and Jenber, Heliyon 7, e06519, 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8020411/).

---
type: Guide
title: 'New Zealand spinach: boiling evidence'
description: A primary study distinguishes reduced soluble concentration from complete removal or a validated
  household recipe.
status: draft
sources:
- id: savage-2000-nz
  title: Savage, Vanhanen, Mason and Ross (2000) — Effect of Cooking on the Soluble and Insoluble Oxalate
    Content of Some New Zealand Foods
  resource: https://doi.org/10.1006/jfca.2000.0879
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: method
    kind: descriptive
    statement: Savage and colleagues cooked 100 g wet food with 100 mL initially cold tap water; NZ spinach
      boiled for 2 minutes from boiling onset, then the water was discarded.
    applicability:
      conditions: NZ spinach supermarket samples, Christchurch; study-specific preparation and analysis,
        not a cultivar-wide food-composition constant.
    evidence:
    - source_id: savage-2000-nz
      relation: supports
      locator: Printed page 202, Materials and Methods — Sample Preparation
    quantity:
      property: boiling_duration
      unit: min
      value: 2
      basis: Time after water began boiling; not total heating time.
  - id: raw-soluble
    kind: descriptive
    statement: Table 2 reports raw NZ spinach soluble oxalate at 364.6 ± 15.3 mg/100 g wet matter (mean
      ± standard error).
    applicability:
      conditions: NZ spinach supermarket samples, Christchurch; study-specific preparation and analysis,
        not a cultivar-wide food-composition constant.
    evidence:
    - source_id: savage-2000-nz
      relation: supports
      locator: Printed page 205, Table 2, NZ spinach row, soluble/raw column
    quantity:
      property: raw_soluble_oxalate
      unit: mg/100 g
      value: 364.6
      basis: Raw wet matter; standard error 15.3 mg/100 g.
  - id: cooked-soluble
    kind: descriptive
    statement: Table 2 reports cooked NZ spinach soluble oxalate at 129.3 ± 1.0 mg/100 g wet matter (mean
      ± standard error).
    applicability:
      conditions: NZ spinach supermarket samples, Christchurch; study-specific preparation and analysis,
        not a cultivar-wide food-composition constant.
    evidence:
    - source_id: savage-2000-nz
      relation: supports
      locator: Printed page 205, Table 2, NZ spinach row, soluble/cooked column
    quantity:
      property: cooked_soluble_oxalate
      unit: mg/100 g
      value: 129.3
      basis: Cooked wet matter after the study method; standard error 1.0 mg/100 g.
---

# New Zealand spinach: boiling evidence

This guide explains a measured preparation result for [New Zealand spinach](../crops/new-zealand-spinach.md). The maintained [harvest and preparation procedure](../procedures/harvest-new-zealand-spinach.md) owns the published household direction; this research comparison does not replace it.

## Study and measurements

<a id="method"></a>
Savage and colleagues cooked 100 g wet food with 100 mL initially cold tap water; NZ spinach boiled for 2 minutes from boiling onset, then the water was discarded.[^savage-2000-nz]

<a id="raw-soluble"></a>
Table 2 reports raw NZ spinach soluble oxalate at 364.6 ± 15.3 mg/100 g wet matter (mean ± standard error).[^savage-2000-nz]

<a id="cooked-soluble"></a>
Table 2 reports cooked NZ spinach soluble oxalate at 129.3 ± 1.0 mg/100 g wet matter (mean ± standard error).[^savage-2000-nz]

The paper describes three determinations and three extractions per food sample; these are not evidence of three independent home cooking trials. It labels the crop Tetragonia expansia and provides no cultivar-level provenance. Insoluble oxalate is calculated as total minus soluble.[^savage-2000-nz]

## Interpret the comparison

The cooked result is lower and is not zero. Both concentrations use a wet-matter denominator, so their percentage difference is not automatically the fraction of oxalate removed from an original serving: cooking changes food mass and water content. Without matched retained-mass accounting, do not relabel a concentration comparison as an intake reduction or leaching recovery.

The experiment does not compare its method with the ANPSA household instruction, a cold soak, steaming, or raw consumption. A shorter experimental cooking time is not evidence that the maintained instruction should be shortened. Nor does this study establish an individual dietary threshold, a safe serving size, or preservation efficacy. Those questions require different evidence.

## Next decisions

Before a quantitative preparation recommendation, seek independent crop-specific studies with material identity, initial and final food masses, water ratio, heating start event, draining method and total/soluble measurements. Assess whether results transfer to the actual household method and plant material. Retain the existing source disagreement until that comparison is supported. [Source access and inspection record](../sources/new-zealand-spinach-research.md).


[^savage-2000-nz]: [Savage, Vanhanen, Mason and Ross (2000) — Effect of Cooking on the Soluble and Insoluble Oxalate Content of Some New Zealand Foods](https://doi.org/10.1006/jfca.2000.0879).

---
type: Guide
title: Interpret Kenyan teff trial methods
description: Plot geometry, flowering and moisture-sampling conventions with unresolved maturity and measurement
  inputs.
status: draft
sources:
- id: kephis-teff-npt
  title: KEPHIS — National Performance Trials Technical Operations Manual; footer version 16-10-2024,
    file labeled January 2025 edition; sections 1 and 45
  resource: https://www.kephis.go.ke/sites/default/files/2025-05/NPT%20MANUAL%20-%20ALL%20CROPS%20with%20photos-January%202025%20Edition.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rows
    kind: descriptive
    statement: The teff trial protocol uses drilled rows spaced 40 cm apart.
    applicability:
      conditions: KEPHIS national performance-trial protocol for teff, footer version 16-10-2024; method
        specification, not a cultivar result, validated home optimum or proof of the 2023 releases’ original
        trial methods.
    evidence:
    - source_id: kephis-teff-npt
      relation: supports
      locator: 45.1(l), p. 97
    quantity:
      property: trial_row_spacing
      unit: cm
      basis: Protocol-defined trial layout, observation or sampling stage; retain the full plot and method
        context.
      value: 40
  - id: row-count
    kind: descriptive
    statement: Each plot contains six rows.
    applicability:
      conditions: KEPHIS national performance-trial protocol for teff, footer version 16-10-2024; method
        specification, not a cultivar result, validated home optimum or proof of the 2023 releases’ original
        trial methods.
    evidence:
    - source_id: kephis-teff-npt
      relation: supports
      locator: 45.1(m), p. 97
    quantity:
      property: trial_rows_per_plot
      unit: row
      basis: Protocol-defined trial layout, observation or sampling stage; retain the full plot and method
        context.
      value: 6
  - id: length
    kind: descriptive
    statement: Rows are four metres long.
    applicability:
      conditions: KEPHIS national performance-trial protocol for teff, footer version 16-10-2024; method
        specification, not a cultivar result, validated home optimum or proof of the 2023 releases’ original
        trial methods.
    evidence:
    - source_id: kephis-teff-npt
      relation: supports
      locator: 45.1(n), p. 97
    quantity:
      property: trial_row_length
      unit: m
      basis: Protocol-defined trial layout, observation or sampling stage; retain the full plot and method
        context.
      value: 4
  - id: inner
    kind: descriptive
    statement: Data are collected from the four inner rows.
    applicability:
      conditions: KEPHIS national performance-trial protocol for teff, footer version 16-10-2024; method
        specification, not a cultivar result, validated home optimum or proof of the 2023 releases’ original
        trial methods.
    evidence:
    - source_id: kephis-teff-npt
      relation: supports
      locator: 45.1(m), p. 97
    quantity:
      property: trial_data_rows
      unit: row
      basis: Protocol-defined trial layout, observation or sampling stage; retain the full plot and method
        context.
      value: 4
  - id: seed
    kind: descriptive
    statement: The protocol specifies evenly drilling 20 grams of seed per plot.
    applicability:
      conditions: KEPHIS national performance-trial protocol for teff, footer version 16-10-2024; method
        specification, not a cultivar result, validated home optimum or proof of the 2023 releases’ original
        trial methods.
    evidence:
    - source_id: kephis-teff-npt
      relation: supports
      locator: 45.1(p), p. 97
    quantity:
      property: trial_seed_per_plot
      unit: g
      basis: Protocol-defined trial layout, observation or sampling stage; retain the full plot and method
        context.
      value: 20
  - id: weed
    kind: descriptive
    statement: Manual weeding is scheduled two to three weeks after germination.
    applicability:
      conditions: KEPHIS national performance-trial protocol for teff, footer version 16-10-2024; method
        specification, not a cultivar result, validated home optimum or proof of the 2023 releases’ original
        trial methods.
    evidence:
    - source_id: kephis-teff-npt
      relation: supports
      locator: 45.1(s), p. 97
    quantity:
      property: trial_weeding_after_germination
      unit: week
      basis: Protocol-defined trial layout, observation or sampling stage; retain the full plot and method
        context.
      min: 2
      max: 3
  - id: flower
    kind: descriptive
    statement: Flowering is recorded when anthers are visible on half of the plants.
    applicability:
      conditions: KEPHIS national performance-trial protocol for teff, footer version 16-10-2024; method
        specification, not a cultivar result, validated home optimum or proof of the 2023 releases’ original
        trial methods.
    evidence:
    - source_id: kephis-teff-npt
      relation: supports
      locator: 45.2(p), p. 97
    quantity:
      property: flowering_observation_fraction
      unit: '%'
      basis: Protocol-defined trial layout, observation or sampling stage; retain the full plot and method
        context.
      value: 50
  - id: moisture
    kind: descriptive
    statement: For moisture content, take two random seed samples per plot after threshing.
    applicability:
      conditions: KEPHIS national performance-trial protocol for teff, footer version 16-10-2024; method
        specification, not a cultivar result, validated home optimum or proof of the 2023 releases’ original
        trial methods.
    evidence:
    - source_id: kephis-teff-npt
      relation: supports
      locator: 45.2(w), p. 98
    quantity:
      property: moisture_samples_per_plot
      unit: sample
      basis: Protocol-defined trial layout, observation or sampling stage; retain the full plot and method
        context.
      value: 2
---

# Interpret Kenyan teff trial methods

Use this guide to read a Kenyan [teff](../crops/teff.md) trial report or ask for missing evaluation details. A method specification is not an observed yield result. The manual’s footer version postdates the three releases’ listed release year; it does not prove which protocol was used to evaluate those releases.

## Keep plot inputs and measurement area separate

<a id="rows"></a>The teff trial protocol uses drilled rows spaced 40 cm apart.[^kephis-teff-npt]

<a id="row-count"></a>Each plot contains six rows.[^kephis-teff-npt]

<a id="length"></a>Rows are four metres long.[^kephis-teff-npt]

<a id="inner"></a>Data are collected from the four inner rows.[^kephis-teff-npt]

<a id="seed"></a>The protocol specifies evenly drilling 20 grams of seed per plot.[^kephis-teff-npt]

<a id="weed"></a>Manual weeding is scheduled two to three weeks after germination.[^kephis-teff-npt]

Keep the sowing-plot basis separate from the data rows when comparing seed rates and harvested yield. Do not divide the full plot’s seed by an inner-row harvest area. The source also describes guard rows and replicate separation; these are experimental boundaries, not home-garden spacing recommendations. No automatic grams-per-square-metre or food-per-bed conversion is made here. Recover the recorded harvested area and plot-edge convention from the actual trial report.

The [Adet Quncho experiment](../guides/teff-adet-results.md) used a different method. Its treatment comparison is not contradicted merely because another authority specifies a different trial layout. For home growing, retain the source-specific [sowing route](../procedures/sow-teff-grain.md) and seek a local management plan for the selected Kenyan cultivar.

## Distinguish flowering, harvest and grain moisture

<a id="flower"></a>Flowering is recorded when anthers are visible on half of the plants.[^kephis-teff-npt]

<a id="moisture"></a>For moisture content, take two random seed samples per plot after threshing.[^kephis-teff-npt]

Record planting and observation dates alongside the criterion actually used. Flowering is not grain maturity. The inspected teff section does not supply an operational maturity definition, so it cannot resolve the variety list’s maturity interval. The Ethiopian [light-yellow stand criterion](../procedures/harvest-and-clean-teff-grain.md#adet-maturity) remains a separate trial convention.

The moisture instruction specifies sample count and stage, but not sample mass, instrument calibration, reference method, wet/dry basis or storage threshold. Obtain those inputs before interpreting a moisture reading, comparing yield masses or approving storage. The manual’s general sampling section calls for representative, unbiased sampling; the count alone does not establish representativeness.

If two reported yields or maturity intervals disagree, first compare cultivar, site/season, clock origin, harvested area, harvest losses and moisture basis. Request missing records rather than averaging incompatible values or treating a protocol as a field result. This guide supplies no new experiment contract, household fertilizer/pesticide prescription or measured storage process. See [source inspection](../sources/teff-kenya-npt-research.md).

[^kephis-teff-npt]: [KEPHIS — National Performance Trials Technical Operations Manual; footer version 16-10-2024, file labeled January 2025 edition; sections 1 and 45](https://www.kephis.go.ke/sites/default/files/2025-05/NPT%20MANUAL%20-%20ALL%20CROPS%20with%20photos-January%202025%20Edition.pdf).

---
type: Guide
title: 'Rice bean: interpret the Tehri establishment experiment'
description: Measured seed placement and layout from a grain trial, separated from an optimized home sowing
  recommendation.
status: draft
sources:
- id: singh-rice2020
  title: Mandeep Singh, Amol Vasishith, Sumit Chaudhary, Bhim Jyoti and Arvind Bijalwan — Effect of seed
    priming on growth, seed yield and quality of rice bean in Tehri region of Garhwal Himalaya; Pantnagar
    Journal of Research 18(2):130–133, 2020
  resource: https://www.gbpuat.res.in/uploads/archive/18.2.4.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depth
    kind: descriptive
    statement: The Tehri experiment sowed rice bean about 5 cm deep.
    applicability:
      conditions: PRR-1 and PRR-2, rainfed clay-loam field at Ranichauri, Tehri Garhwal; kharif 2017–18
        seed-priming experiment.
    evidence:
    - source_id: singh-rice2020
      relation: supports
      locator: Printed p. 131, opening methods paragraph
    quantity:
      property: reported_sowing_depth
      value: 5
      unit: cm
      basis: Approximate manual depth in one seed-priming experiment, not a depth comparison.
  - id: rows
    kind: descriptive
    statement: Its furrows were 25 cm apart.
    applicability:
      conditions: PRR-1 and PRR-2, rainfed clay-loam field at Ranichauri, Tehri Garhwal; kharif 2017–18
        seed-priming experiment.
    evidence:
    - source_id: singh-rice2020
      relation: supports
      locator: Printed p. 131, opening methods paragraph
    quantity:
      property: reported_row_spacing
      value: 25
      unit: cm
      basis: Experimental furrow spacing, not an optimized household layout.
  - id: plants
    kind: descriptive
    statement: The researchers retained 15 cm between plants.
    applicability:
      conditions: PRR-1 and PRR-2, rainfed clay-loam field at Ranichauri, Tehri Garhwal; kharif 2017–18
        seed-priming experiment.
    evidence:
    - source_id: singh-rice2020
      relation: supports
      locator: Printed p. 131, opening methods paragraph
    quantity:
      property: reported_within_row_spacing
      value: 15
      unit: cm
      basis: Spacing maintained by thinning in the experimental plots.
  - id: thin
    kind: descriptive
    statement: They thinned surplus plants 25 days after sowing.
    applicability:
      conditions: PRR-1 and PRR-2, rainfed clay-loam field at Ranichauri, Tehri Garhwal; kharif 2017–18
        seed-priming experiment.
    evidence:
    - source_id: singh-rice2020
      relation: supports
      locator: Printed p. 131, opening methods paragraph
    quantity:
      property: reported_thinning_time_after_sowing
      value: 25
      unit: day
      basis: Experimental timing, not a universal seedling-stage recommendation.
  - id: emergence
    kind: descriptive
    statement: The authors report no statistically significant field-emergence difference among priming
      methods or varieties.
    applicability:
      conditions: This experiment only; lack of statistical significance is not proof that all treatments
        are equivalent.
    evidence:
    - source_id: singh-rice2020
      relation: supports
      locator: Printed p. 131, results paragraph and Table 1, field emergence column/CD rows
---

# Rice bean: interpret the Tehri establishment experiment

Use this with the [planting plan](../procedures/plan-rice-bean-planting.md) when evaluating a grain-purpose method for identified PRR-1 or PRR-2 stock. Singh and colleagues studied seed priming in a rainfed clay-loam field at Ranichauri, Tehri Garhwal, during kharif 2017–18. These settings document what they did; depth and spacing were not the experimental comparisons.[^singh-rice2020]

## Placement retained with its context

<a id="depth"></a>The Tehri experiment sowed rice bean about 5 cm deep.[^singh-rice2020]

<a id="rows"></a>Its furrows were 25 cm apart.[^singh-rice2020]

<a id="plants"></a>The researchers retained 15 cm between plants.[^singh-rice2020]

<a id="thin"></a>They thinned surplus plants 25 days after sowing.[^singh-rice2020]

Before adapting this arrangement, confirm that the actual stock, soil, season, water supply and grain objective are comparable. Ask local extension to resolve seed rate, treatment choice and soil-test nutrition as one establishment plan. Do not combine these plot dimensions with an Assam sowing date or a Nepal landrace without reviewing that change. No complete sowing Procedure is asserted here.

## Germination is not field establishment

<a id="emergence"></a>The authors report no statistically significant field-emergence difference among priming methods or varieties.[^singh-rice2020]

Record emergence separately from laboratory germination. The paper's laboratory and field columns answer different questions; a higher laboratory result does not establish a reliable garden improvement. No hormone, salt or hot-water treatment is recommended from this study. The authors explicitly call for another season of confirmation.

If emergence is poor, retain the seed lot, treatment record, placement and observed moisture/drainage conditions. Compare emerged plants with the number actually sown; inspect missing stations before attributing the problem to depth or seed quality. Seek diagnosis before changing several factors together, then record new emergence and losses after the agreed change.

Continue to the [Nepal harvest cue](../procedures/harvest-rice-bean.md#brown-pods) only within that separate regional scope. Trial seed yield is not a home yield forecast. Neither this study nor the [source record](../sources/rice-bean-research.md#placement-and-harvest-follow-up) establishes container or controlled-system performance.

[^singh-rice2020]: [Mandeep Singh, Amol Vasishith, Sumit Chaudhary, Bhim Jyoti and Arvind Bijalwan — Effect of seed priming on growth, seed yield and quality of rice bean in Tehri region of Garhwal Himalaya; Pantnagar Journal of Research 18(2):130–133, 2020](https://www.gbpuat.res.in/uploads/archive/18.2.4.pdf).

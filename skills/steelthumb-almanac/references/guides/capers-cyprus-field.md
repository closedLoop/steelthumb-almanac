---
type: Guide
title: Cyprus caper planting and harvest decisions
description: Regional field layout and product-specific harvest cues, with nursery and processing
  gaps.
status: draft
sources:
- id: cyprus-caper-guide
  title: Cyprus Department of Agriculture — Αρωματικά και φαρμακευτικά φυτά και η καλλιέργειά τους,
    printed page 14, Κάππαρη
  resource: https://publications.gov.cy/assets/user/publications/2021/2021_239/HTML/14/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: descriptive
    statement: The Cyprus guide favors medium-textured, well-drained, calcareous, gravelly soil and
      mild-winter areas.
    applicability:
      conditions: Cyprus Department of Agriculture caper section; unnamed caper material, broader
        than a verified Capparis spinosa cultivar trial. Regional guidance, not universal suitability.
    evidence:
    - source_id: cyprus-caper-guide
      relation: supports
      locator: Printed page 14, Κάππαρη — Εδαφοκλιματικές συνθήκες
  - id: season
    kind: descriptive
    statement: Its sowing and field-transplanting window is February–May.
    applicability:
      conditions: Cyprus Department of Agriculture caper section; unnamed caper material, broader
        than a verified Capparis spinosa cultivar trial. Regional guidance, not universal suitability.
    evidence:
    - source_id: cyprus-caper-guide
      relation: supports
      locator: Printed page 14, Κάππαρη — Εποχή και τρόπος φύτευσης
  - id: plants
    kind: descriptive
    statement: Its approximate within-row planting distance is 80 cm.
    applicability:
      conditions: Cyprus Department of Agriculture caper section; unnamed caper material, broader
        than a verified Capparis spinosa cultivar trial. Regional guidance, not universal suitability.
    evidence:
    - source_id: cyprus-caper-guide
      relation: supports
      locator: Printed page 14, Κάππαρη — Εποχή και τρόπος φύτευσης
    quantity:
      property: within_row_spacing
      unit: cm
      value: 80
      basis: Approximate Cyprus field layout; unnamed caper planting material.
  - id: rows
    kind: descriptive
    statement: Rows are 1–2 m apart, with access width chosen for mechanical weeding equipment.
    applicability:
      conditions: Cyprus Department of Agriculture caper section; unnamed caper material, broader
        than a verified Capparis spinosa cultivar trial. Regional guidance, not universal suitability.
    evidence:
    - source_id: cyprus-caper-guide
      relation: supports
      locator: Printed page 14, Κάππαρη — Εποχή και τρόπος φύτευσης
    quantity:
      property: row_spacing
      unit: m
      min: 1
      max: 2
      basis: Equipment-dependent row width, not a container dimension.
  - id: shoot-wait
    kind: descriptive
    statement: The guide excludes shoot harvesting during the first two years.
    applicability:
      conditions: Cyprus Department of Agriculture caper section; unnamed caper material, broader
        than a verified Capparis spinosa cultivar trial. Regional guidance, not universal suitability.
    evidence:
    - source_id: cyprus-caper-guide
      relation: supports
      locator: Printed page 14, Κάππαρη — Συγκομιδή
    quantity:
      property: shoot_harvest_exclusion
      unit: year
      min: 1
      max: 2
      basis: First and second crop years; applies to shoots, not a stated bud or fruit waiting rule.
  - id: buds
    kind: descriptive
    statement: Its bud-harvest season is May–July, with a marketable bud size of 8–15 mm.
    applicability:
      conditions: Cyprus Department of Agriculture caper section; unnamed caper material, broader
        than a verified Capparis spinosa cultivar trial. Regional guidance, not universal suitability.
    evidence:
    - source_id: cyprus-caper-guide
      relation: supports
      locator: Printed page 14, Κάππαρη — Συγκομιδή
    quantity:
      property: marketable_bud_size
      unit: mm
      min: 8
      max: 15
      basis: Source says size, without specifying a measurement axis; regional market criterion,
        not a universal grade.
  - id: fruit
    kind: descriptive
    statement: Its fruit-harvest season is July–September, at a stated fruit size of 4–6 cm.
    applicability:
      conditions: Cyprus Department of Agriculture caper section; unnamed caper material, broader
        than a verified Capparis spinosa cultivar trial. Regional guidance, not universal suitability.
    evidence:
    - source_id: cyprus-caper-guide
      relation: supports
      locator: Printed page 14, Κάππαρη — Συγκομιδή
    quantity:
      property: fruit_harvest_size
      unit: cm
      min: 4
      max: 6
      basis: Source says size, without specifying measurement axis; not a preservation endpoint.
---

# Cyprus caper planting and harvest decisions

Use this regional planning branch with identified culinary nursery material and local advice. The publication's caper section names more than one taxon and does not tie its settings to a named selection. It is not a complete nursery-to-food procedure for every plant sold as [common caper](../crops/capers.md).

## Match the field and planting material

<a id="site"></a>
The Cyprus guide favors medium-textured, well-drained, calcareous, gravelly soil and mild-winter areas.[^cyprus-caper-guide]

<a id="season"></a>
Its sowing and field-transplanting window is February–May.[^cyprus-caper-guide]

<a id="plants"></a>
Its approximate within-row planting distance is 80 cm.[^cyprus-caper-guide]

<a id="rows"></a>
Rows are 1–2 m apart, with access width chosen for mechanical weeding equipment.[^cyprus-caper-guide]

The calendar does not specify seed depth, germination conditions, transplant stage, planting depth or acclimation. Obtain those for the actual nursery stock, together with a local irrigation and fertility plan. The [California field task](../procedures/establish-capers-in-the-field.md) is a separate branch; its larger spacing and seasonal cue are not silently combined with this layout. A home bed adaptation requires an explicit access plan, not a claim that machinery widths are biological minima.

## Choose the intended harvest product

<a id="shoot-wait"></a>
The guide excludes shoot harvesting during the first two years.[^cyprus-caper-guide]

<a id="buds"></a>
Its bud-harvest season is May–July, with a marketable bud size of 8–15 mm.[^cyprus-caper-guide]

<a id="fruit"></a>
Its fruit-harvest season is July–September, at a stated fruit size of 4–6 cm.[^cyprus-caper-guide]

Do not read the shoot restriction as a supported first-bud or first-fruit maturity date. The [bud-picking task](../procedures/harvest-caper-buds.md) supplies separately attributed physical handling of unopened buds. Local size criteria are not substitutes for recognizing the intended product. The source does not define the axis for its size measurements; confirm local grading practice before using a gauge or grading a crop for sale.

Editorial follow-up: record planting identity, age, flowering and the actual product picked. If buds open before collection, revisit the inspection schedule using the bud task; do not reclassify flowers as buds. If observed timing differs from the Cyprus calendar, retain the discrepancy and obtain site/stock-specific advice rather than force a harvest by date. Shoot removal fraction, cutting position, recovery checks and physical caperberry picking remain unresolved.

Brine/vinegar use mentioned in the source is not a validated curing or shelf-life recipe. Arrange a separately reviewed process before collecting food quantities. No yield guarantee, cold-climate transfer, container volume or hydroponic/aquaponic/aeroponic protocol is established. [Source interpretation and next evidence](../sources/capers-cyprus-research.md).

[^cyprus-caper-guide]: [Cyprus Department of Agriculture — Αρωματικά και φαρμακευτικά φυτά και η καλλιέργειά τους, printed page 14, Κάππαρη](https://publications.gov.cy/assets/user/publications/2021/2021_239/HTML/14/).

---
type: Procedure
title: Sow root parsley
description: Direct seed with source-specific final root spacing.
status: draft
sources:
- id: johnny-root-parsley
  title: Johnny’s Selected Seeds — Root Parsley Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/herbs/parsley/root-parsley-key-growing-information.html
- id: rhs-hamburg
  title: RHS — Petroselinum crispum var. tuberosum Hamburg
  resource: https://www.rhs.org.uk/plants/250591/petroselinum-crispum-var-tuberosum-hamburg/details
- id: poland-parsley-2025
  title: Skubij-led author team, IO-PIB / PIORiN — Metodyka integrowanej produkcji pietruszki korzeniowej
    i naciowej (September 2025)
  resource: https://www.gov.pl/attachment/a418d107-96f6-45a0-a043-c9457d06eab3
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: direct
    kind: recommendation
    statement: 'Johnny’s recommends deep, moist, fertile soil and direct sowing after frost danger in
      early to mid-spring: ¼–½ inch deep, 1–2 seeds per inch, in rows 12–18 inches apart.'
    applicability:
      conditions: Supplier single-row ground route; band alternative not used.
    evidence:
    - source_id: johnny-root-parsley
      relation: supports
      locator: CULTURE
    quantity:
      property: sowing_depth
      unit: in
      min: 0.25
      max: 0.5
      basis: Seed depth; row and linear seed spacing retained in statement.
  - id: thin
    kind: recommendation
    statement: Keep the surface moist during germination and thin to 1–3 inches between plants according
      to desired root size.
    applicability:
      conditions: Supplier root-parsley route; no universal optimum root diameter.
    evidence:
    - source_id: johnny-root-parsley
      relation: supports
      locator: CULTURE
    quantity:
      property: final_plant_spacing
      unit: in
      min: 1
      max: 3
      basis: Retained plants after thinning, chosen for desired root size.
  - id: hamburg
    kind: recommendation
    statement: RHS thins its Hamburg root-parsley crop to about 20 cm apart.
    applicability:
      conditions: RHS UK Hamburg account; separate from Johnny’s denser layout.
    evidence:
    - source_id: rhs-hamburg
      relation: supports
      locator: How to Grow — Cultivation
    quantity:
      property: plant_spacing
      unit: cm
      value: 20
      basis: Approximate final spacing in this source-specific route.
  - id: poland-direct
    kind: recommendation
    statement: The Polish guide uses direct sowing for root parsley because it is sensitive to transplanting.
    applicability:
      conditions: Polish field root-production route; distinct from leaf parsley.
    evidence:
    - source_id: poland-parsley-2025
      relation: supports
      locator: Printed page 12, section 2.7, Terminy, normy i sposoby siewu
  - id: poland-season
    kind: recommendation
    statement: For Polish autumn/winter use, the guide sows in late April; storage crops are sown from
      late April into early or mid-May, with water availability considered.
    applicability:
      conditions: Polish seasonal field guidance; no calendar transfer to other climates.
    evidence:
    - source_id: poland-parsley-2025
      relation: supports
      locator: Printed page 13, Siew pietruszki korzeniowej
  - id: poland-depth
    kind: recommendation
    statement: The guide specifies 1–2 cm sowing depth on heavier soils, 3 cm on lighter soils and 4 cm
      on peat soils.
    applicability:
      conditions: Polish field soil categories; peat soil does not mean bagged peat-free potting compost.
    evidence:
    - source_id: poland-parsley-2025
      relation: supports
      locator: Printed page 13, section 2.7, depth paragraph
    quantity:
      property: heavy_soil_sowing_depth
      unit: cm
      min: 1
      max: 2
      basis: Heavy field soil branch; other soil depths retained in statement.
  - id: poland-spacing
    kind: recommendation
    statement: For autumn root harvest, the guide uses rows 30–45 cm apart; crowded non-precision sowings
      are thinned to 4–6 cm within rows.
    applicability:
      conditions: Polish flat-bed autumn-harvest branch, excluding ridge and bunching layouts.
    evidence:
    - source_id: poland-parsley-2025
      relation: supports
      locator: Printed pages 13–14, section 2.7, flat cultivation and thinning paragraphs
    quantity:
      property: autumn_row_spacing
      unit: cm
      min: 30
      max: 45
      basis: Flat cultivation for autumn root harvest; thinning interval is within-row.
  relations:
  - predicate: applies_to
    target: /crops/root-parsley.md
---

# Sow root parsley

## Prepare and select

Have labeled root-parsley seed, a prepared bed and water. Assess [soil fertility and drainage](care-for-root-parsley.md) before sowing. Choose a source-specific layout and record the seed lot and planting date. This task does not transfer nursery-plant instructions from leaf parsley.

<a id="direct"></a>
Johnny’s recommends deep, moist, fertile soil and direct sowing after frost danger in early to mid-spring: ¼–½ inch deep, 1–2 seeds per inch, in rows 12–18 inches apart.[^johnny-root-parsley]

<a id="thin"></a>
Keep the surface moist during germination and thin to 1–3 inches between plants according to desired root size.[^johnny-root-parsley]

<a id="hamburg"></a>
RHS thins its Hamburg root-parsley crop to about 20 cm apart.[^rhs-hamburg]

## Follow up

Record emergence, seedbed moisture and thinning. If establishment is patchy, compare dry or crusted parts of the bed with more evenly moist areas and check seed condition and packet directions before resowing. No guaranteed emergence date is adopted. Keep density consistent with the selected route; do not average the two final spacings or promise an equivalent root size.

The RHS alternative provides final spacing, not a complete independent sowing sequence here. Using its wider spacing with the supplier’s sowing depth would be an editorial adaptation. Numeric rooting-zone depth and container geometry need crop-specific evidence; the word “deep” is not a measurable pot specification. Continue with [care](care-for-root-parsley.md), then [lifting](harvest-root-parsley.md). [Crop hub](../crops/root-parsley.md).


[^johnny-root-parsley]: [Johnny’s Selected Seeds — Root Parsley Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/parsley/root-parsley-key-growing-information.html).
[^rhs-hamburg]: [RHS — Petroselinum crispum var. tuberosum Hamburg](https://www.rhs.org.uk/plants/250591/petroselinum-crispum-var-tuberosum-hamburg/details).

## Polish autumn-root branch

This source-specific branch is for local field soils and an autumn root crop. Choose it instead of the supplier/RHS densities above, after checking local soil condition, cultivar season and irrigation access.

<a id="poland-direct"></a>
The Polish guide uses direct sowing for root parsley because it is sensitive to transplanting.[^poland-parsley-2025]

<a id="poland-season"></a>
For Polish autumn/winter use, the guide sows in late April; storage crops are sown from late April into early or mid-May, with water availability considered.[^poland-parsley-2025]

<a id="poland-depth"></a>
The guide specifies 1–2 cm sowing depth on heavier soils, 3 cm on lighter soils and 4 cm on peat soils.[^poland-parsley-2025]

<a id="poland-spacing"></a>
For autumn root harvest, the guide uses rows 30–45 cm apart; crowded non-precision sowings are thinned to 4–6 cm within rows.[^poland-parsley-2025]

In practice, record the selected soil category and depth, sow directly, maintain establishment moisture, then inspect density before thinning. The calendar is a regional planning window, not permission to sow unsuitable wet soil. Bunching crops, ridges and precision seeders have other source settings; they are not folded into this branch. Continue with the [regional irrigation limits](care-for-root-parsley.md#polish-irrigation-evidence).

[^poland-parsley-2025]: [Skubij-led author team, IO-PIB / PIORiN — Metodyka integrowanej produkcji pietruszki korzeniowej i naciowej (September 2025)](https://www.gov.pl/attachment/a418d107-96f6-45a0-a043-c9457d06eab3).

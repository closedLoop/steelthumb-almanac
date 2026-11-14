---
type: Procedure
title: Establish claytonia for leaves or rosettes
description: Separate direct rosette sowing from a partial module route and local winter timing.
status: draft
sources:
- id: rhs-claytonia
  title: RHS — Claytonia perfoliata
  resource: https://www.rhs.org.uk/plants/3903/claytonia-perfoliata/details
- id: vital-claytonia
  title: Vital Seeds — Growing Claytonia, one-page guide
  resource: https://vitalseeds.co.uk/wp-content/uploads/2024/11/How-To-Grow-Claytonia.pdf
- id: johnny-claytonia
  title: Johnny’s Selected Seeds — Claytonia Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/claytonia-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: RHS recommends moist but well-drained soil in full sun.
    applicability:
      conditions: Claytonia perfoliata in UK garden guidance; local conditions and seed stock still matter.
    evidence:
    - source_id: rhs-claytonia
      relation: supports
      locator: Cultivation
  - id: uk-season
    kind: recommendation
    statement: Vital Seeds recommends August–September sowing for winter and early-spring harvests, keeping
      the seedbed moist.
    applicability:
      conditions: Claytonia perfoliata in UK garden guidance; local conditions and seed stock still matter.
    evidence:
    - source_id: vital-claytonia
      relation: supports
      locator: Page 1 — Seed Sowing
  - id: rosette-sow
    kind: recommendation
    statement: For rosettes, Johnny’s specifies seeds ½ inch apart, covered ¼ inch deep, in rows 4–6 inches
      apart; thin plants to 4–6 inches apart.
    applicability:
      conditions: Claytonia perfoliata in Johnny’s supplier directions; soil-grown crop, not microgreens.
    evidence:
    - source_id: johnny-claytonia
      relation: supports
      locator: CULTURE — DIRECT SEEDING
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Rosette branch; initial seed spacing, final plant spacing and row spacing differ.
  - id: modules
    kind: recommendation
    statement: Johnny’s sows 4–5 seeds per 1–2 inch cell, thins to two plants, and transplants gently
      about 8 inches apart when roots fill the cell, usually after 4–5 weeks.
    applicability:
      conditions: Claytonia perfoliata in Johnny’s supplier directions; soil-grown crop, not microgreens.
    evidence:
    - source_id: johnny-claytonia
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: transplant_spacing
      unit: in
      value: 8
      basis: Approximate spacing between transplanted cells; source retains two plants per cell.
  relations:
  - predicate: applies_to
    target: /crops/claytonia.md
---

# Establish claytonia for leaves or rosettes

Have labeled seed, a prepared draining soil bed, water and row markers. Choose whether to establish spaced plants for outer-leaf picking or whole-rosette harvest. Check the actual seed packet for local germination timing and temperature before starting.

<a id="site"></a>
RHS recommends moist but well-drained soil in full sun.[^rhs-claytonia]

<a id="uk-season"></a>
Vital Seeds recommends August–September sowing for winter and early-spring harvests, keeping the seedbed moist.[^vital-claytonia]

<a id="rosette-sow"></a>
For rosettes, Johnny’s specifies seeds ½ inch apart, covered ¼ inch deep, in rows 4–6 inches apart; thin plants to 4–6 inches apart.[^johnny-claytonia]

<a id="modules"></a>
Johnny’s sows 4–5 seeds per 1–2 inch cell, thins to two plants, and transplants gently about 8 inches apart when roots fill the cell, usually after 4–5 weeks.[^johnny-claytonia]

The numerical direct-sowing layout is Johnny’s rosette branch. Applying it within the UK autumn window is an editorial combination of supplier sources, not a tested UK layout. Sow at the stated cover depth, water gently and keep moist; thin after seedlings are established enough to distinguish and handle. Record sowing and emergence separately. No fertilizer amount is supported here: resolve soil preparation and any required amendment through local soil/stock guidance.

The module branch needs an actual cell product, seed medium and sowing-depth guidance; the source does not identify which cell dimension its inch value measures. Do not infer cell volume. Avoid tearing apart the retained pair when transferring: root protection is central to the supplier's instructions. Planting at the existing root-ball level is editorial implementation, not a source-specified depth. This module route remains partial until those nursery inputs are resolved.

Vital Seeds gives a different final spacing of 10 cm and a different module calendar; retain its route as an alternative in the source review, not an average. Johnny’s dense baby-leaf branch lacks an explicit cover depth in its own sentence; it is not the established route here. Mature container depth/diameter, pot count and bag winter management remain unresolved.

For poor emergence, compare the actual packet, soil temperature, seed-zone moisture and depth; examine whether seedlings emerged and were eaten before repeating the sowing. Continue [care](care-for-claytonia.md). [Crop](../crops/claytonia.md) · [Sources](../sources/claytonia-research.md).


[^rhs-claytonia]: [RHS — Claytonia perfoliata](https://www.rhs.org.uk/plants/3903/claytonia-perfoliata/details).
[^vital-claytonia]: [Vital Seeds — Growing Claytonia, one-page guide](https://vitalseeds.co.uk/wp-content/uploads/2024/11/How-To-Grow-Claytonia.pdf).
[^johnny-claytonia]: [Johnny’s Selected Seeds — Claytonia Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/greens/claytonia-key-growing-information.html).

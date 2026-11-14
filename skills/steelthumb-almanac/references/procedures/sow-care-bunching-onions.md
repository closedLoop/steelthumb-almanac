---
type: Procedure
title: Sow and care for bunching onions
description: Direct-sown bands with explicit layout and regional limits.
status: draft
sources:
- id: rhs-bunching
  title: RHS — Allium fistulosum plant profile
  resource: https://www.rhs.org.uk/plants/26473/allium-fistulosum-welsh-onion-ciboul-japanese-bunching-onion-japanese-leek-onion-leek-stone-leek-welsh-leek/details
- id: johnny-bunching
  title: Johnny’s Selected Seeds — Evergreen Hardy White, item 502
  resource: https://www.johnnyseeds.com/vegetables/onions/bunching-onions/evergreen-hardy-white-onion-seed-502.html
- id: rhs-shop-bunching
  title: RHS Plants shop — Welsh onion, Allium fistulosum
  resource: https://rhs.crocdn.co.uk/plants/_/welsh-onion/classid.2000025275/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Grow Allium fistulosum in full sun and fertile, moist but well-drained soil.
    applicability:
      conditions: Species-level UK guidance; qualitative site basis.
    evidence:
    - source_id: rhs-bunching
      relation: supports
      locator: Position; Growing conditions; Cultivation
  - id: season
    kind: recommendation
    statement: Johnny’s describes early-spring sowing for summer harvest and July–August sowing for fall
      or spring use.
    applicability:
      conditions: Supplier northern-season route; local suitability and winter survival require confirmation.
    evidence:
    - source_id: johnny-bunching
      relation: supports
      locator: Growing Information — CULTURE
  - id: sow
    kind: recommendation
    statement: Direct-sow seeds ¼ inch apart in bands 2–3 inches wide, at ¼–½ inch depth.
    applicability:
      conditions: Supplier band-sowing route, not single-row spacing.
    evidence:
    - source_id: johnny-bunching
      relation: supports
      locator: DIRECT SEEDING
    quantity:
      property: sowing_depth
      unit: in
      min: 0.25
      max: 0.5
      basis: Seeds ¼ inch apart within 2–3 inch wide bands.
  - id: bands
    kind: descriptive
    statement: The supplier’s direct-seeding-rate example uses 2-inch bands 18 inches apart.
    applicability:
      conditions: Example layout only; total seed-rate conversion not adopted.
    evidence:
    - source_id: johnny-bunching
      relation: supports
      locator: AVG. DIRECT SEEDING RATE
    quantity:
      property: band_spacing
      unit: in
      value: 18
      basis: Between bands in the stated 2-inch-band example; source does not explicitly define centers
        versus edges.
  - id: thin
    kind: recommendation
    statement: Thin to about 1 inch only when larger-diameter onions are wanted, and control competing
      weeds.
    applicability:
      conditions: Conditional thinning within the direct-sown bands.
    evidence:
    - source_id: johnny-bunching
      relation: supports
      locator: DIRECT SEEDING
    quantity:
      property: optional_thinned_spacing
      unit: in
      value: 1
      basis: Approximate spacing for larger diameter; not compulsory for every harvest size.
  - id: water
    kind: recommendation
    statement: Keep the soil evenly moist during growth.
    applicability:
      conditions: RHS shop A. fistulosum care, combined editorially with the supplier sowing route.
    evidence:
    - source_id: rhs-shop-bunching
      relation: supports
      locator: How to care for Welsh onion
  relations:
  - predicate: applies_to
    target: /crops/bunching-onion.md
---

# Sow and care for bunching onions

Gather labeled [bunching onion](../crops/bunching-onion.md) seed, water, measuring tools and a prepared bed. Choose whole green-onion harvest or later retention of selected clumps before sowing. Resolve the seed supplier's local sowing window and soil-based nutrient recommendation; this page supplies no fertilizer dose.

<a id="site"></a>
Grow Allium fistulosum in full sun and fertile, moist but well-drained soil.[^rhs-bunching]

<a id="season"></a>
Johnny’s describes early-spring sowing for summer harvest and July–August sowing for fall or spring use.[^johnny-bunching]

<a id="sow"></a>
Direct-sow seeds ¼ inch apart in bands 2–3 inches wide, at ¼–½ inch depth.[^johnny-bunching]

<a id="bands"></a>
The supplier’s direct-seeding-rate example uses 2-inch bands 18 inches apart.[^johnny-bunching]

<a id="thin"></a>
Thin to about 1 inch only when larger-diameter onions are wanted, and control competing weeds.[^johnny-bunching]

<a id="water"></a>
Keep the soil evenly moist during growth.[^rhs-shop-bunching]

Editorial layout: use the narrower band width in the supplier example; for a home bed, measuring the stated band interval between centers is a disclosed layout interpretation, not a verified definition from that page. Mark bands, distribute seeds, cover to the supported depth and label the sowing. Monitor emergence and moisture, weed and thin only for the chosen purpose. Do not convert the supplier's field seed-rate estimate into an exact pot count.

## Investigate and follow up

If thick shanks are not developing, compare crowding with the conditional thinning instruction and inspect moisture and competition before adding fertilizer. A flower stalk after winter is a different observation from thin vegetative growth; check the [cultivar warning](../cultivars/evergreen-hardy-white-bunching-onion.md#bolt). Record whether later sowings remain vegetative. These are editorial checks, not a complete diagnosis of root disease or leaf damage.

Use the appropriate [harvest branch](harvest-bunching-onions.md). Retained perennial-clump spacing, division and renewal need more evidence. No seedling temperature, container volume, winter minimum or hydroponic nutrient concentration is inferred. [Sources](../sources/bunching-onion-research.md).


[^rhs-bunching]: [RHS — Allium fistulosum plant profile](https://www.rhs.org.uk/plants/26473/allium-fistulosum-welsh-onion-ciboul-japanese-bunching-onion-japanese-leek-onion-leek-stone-leek-welsh-leek/details).
[^johnny-bunching]: [Johnny’s Selected Seeds — Evergreen Hardy White, item 502](https://www.johnnyseeds.com/vegetables/onions/bunching-onions/evergreen-hardy-white-onion-seed-502.html).
[^rhs-shop-bunching]: [RHS Plants shop — Welsh onion, Allium fistulosum](https://rhs.crocdn.co.uk/plants/_/welsh-onion/classid.2000025275/).

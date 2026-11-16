---
type: Procedure
title: 'Establish and Thin Sugar Beet on Stone-Free Limed Beds'
description: 'Bed preparation without compaction, lime correction toward neutral pH, shallow seeding depth, low-salt starter limits, and boron deficiency prevention.'
status: draft
sources:
  - id: uw_sugarbeet
    title: 'UW/NDSU/UMN Extension: Sugarbeet (Alternative Field Crops Manual)'
    resource: 'https://corn.agronomy.wisc.edu/Crops/Sugarbeet.aspx'
  - id: umn_boron
    title: 'UMN Extension: Boron in Minnesota Soils'
    resource: 'https://extension.umn.edu/micro-and-secondary-macronutrients/boron-minnesota-soils'
  - id: umn_nitrogen
    title: 'UMN Extension: Sugarbeet Fertilizer Guidelines'
    resource: 'https://extension.umn.edu/crop-specific-needs/sugarbeet-fertilizer-guidelines'
  - id: ndsu_a1698
    title: 'NDSU Extension Pub. A1698: Sugarbeet Production Guide'
    resource: 'https://www.ndsu.edu/agriculture/sites/default/files/2022-01/a1698.pdf'
  - id: smbsc_2024
    title: 'Southern Minnesota Beet Sugar Cooperative: 2024 Sugar Beet Production Guide'
    resource: 'https://www.smbsc.com/agronomy/Quicksheets/2024%20SMBSC%20Sugar%20Beet%20Production%20Guide.pdf'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/sugar-beet.md
  claims:
    - id: establish-sugar-beet-bed-and-ph
      kind: recommendation
      statement: 'Prepare a stone-free, deeply drained loam bed tilled shallowly (2.5-5 cm / 1-2 in in spring) to keep seedbed firmness, liming any soil below pH 6.0-6.5 toward pH 7.0 to prevent seedling failure and Aphanomyces root rot.'
      quantity:
        property: target_soil_ph
        unit: pH
        value: 7.0
        basis: 'Neutral pH goal especially on soils under pH 6.5 with Aphanomyces pressure'
      applicability:
        conditions: 'Prioritize autumn deep loosening when needed so spring seedbed finishing remains shallow.'
      evidence:
        - source_id: uw_sugarbeet
          relation: supports
          locator: 'Stone-free firm seedbed, 1-2 in spring tillage, and liming <6.0 to >=7.0'
        - source_id: smbsc_2024
          relation: supports
          locator: 'Neutral pH 7.0 target and spent lime / PCC threshold on pH <6.5'
    - id: establish-sugar-beet-fertility-and-boron
      kind: recommendation
      statement: 'Calibrate preplant nitrogen to exhaust before autumn ripening—avoiding heavy manure or recent alfalfa stands—limit in-furrow N + K2O to <=5.6 kg/ha (5 lb/ac), and broadcast 2.2-4.5 kg B/ha (2-4 lb/ac) preplant only if soil B tests <1.0 ppm.'
      quantity:
        property: in_furrow_salt_limit
        unit: lb/ac
        value: 5
        basis: 'Maximum combined N + K2O placed directly in seed furrow'
      applicability:
        conditions: 'Never band boron directly with seed or exceed recommended rate (>3 lb B/ac can burn emerged stands).'
      evidence:
        - source_id: umn_nitrogen
          relation: supports
          locator: 'Modest N targeting sucrose purity and avoiding alfalfa/manure excess'
        - source_id: ndsu_a1698
          relation: supports
          locator: 'Max 5 lb/ac N+K2O in-furrow and Olsen P test above pH 7.0'
        - source_id: umn_boron
          relation: supports
          locator: '<1.0 ppm soil test threshold and preplant broadcast vs toxicity margin'
    - id: establish-sugar-beet-sow-and-thin
      kind: recommendation
      statement: 'Sow precision seed 2.5-3.2 cm (1-1.25 in, 0.75-1.5 in overall range) deep into moist firm topsoil in 45-60 cm (22 in typical) rows and thin early to ~11-13 cm (4.5-5 in) spacing (~175-200 plants per 100 ft row) without burying seedling crowns during weeding.'
      quantity:
        property: in_row_plant_spacing
        unit: cm
        min: 11.4
        max: 12.7
        basis: '4.5-5 in target plant-to-plant distance after thinning in 22 in rows'
      applicability:
        conditions: 'Early spring seeding once frost-heave risk subsides; do not hill soil onto crowns.'
      evidence:
        - source_id: ndsu_a1698
          relation: supports
          locator: '1-1.25 in depth, 4.5-5 in plant spacing, 175-200 plants/100 ft'
        - source_id: uw_sugarbeet
          relation: supports
          locator: '0.75-1.5 in depth and 18-24 in row widths'
        - source_id: smbsc_2024
          relation: supports
          locator: '1-1.5 in seed depth and shallow cultivation keeping crowns clean'
---

# Establish and Thin Sugar Beet on Stone-Free Limed Beds

Applies to: [Sugar Beet](../crops/sugar-beet.md).

## Soil Selection, Lime Correction, and Deep Drainage

1. Choose a full-sun plot with deep, friable, stone-free loam or silt loam capable of supporting a 1.5-2.4 m (5-8 ft) taproot without forking; avoid waterlogged pockets and recent high-nitrogen legume (alfalfa) sod or heavy fresh manure applications[^uw_sugarbeet][^umn_nitrogen].
2. <a id="establish-sugar-beet-bed-and-ph"></a>Test topsoil pH and phosphorus well before planting (use the **Olsen P** test if pH > 7.0)[^ndsu_a1698]. Never plant into acid ground below pH 6.0 without prior liming toward **pH 7.0**; where soils test below pH 6.5 and *Aphanomyces* seedling/root rot threatens, apply heavy lime (such as precipitated calcium carbonate >3 ton/ac commercially) ahead of seeding[^uw_sugarbeet][^smbsc_2024].
3. Complete any deep soil loosening in autumn so spring preparation is limited to a shallow 2.5-5 cm (1-2 in) pass, leaving a firm subsurface layer that wicks moisture right up to small beet seeds[^uw_sugarbeet].

## Balanced Preplant Fertility and Boron Check

1. <a id="establish-sugar-beet-fertility-and-boron"></a>Base nitrogen rate on residual deep soil nitrate so available N runs down by late summer; late or excess N builds leafy tops at the expense of sucrose percentage and juice purity[^umn_nitrogen].
2. Check soil boron status alongside soil pH: only if soil test B falls below **1.0 ppm**, broadcast **2.2-4.5 kg B/ha (2-4 lb B/ac)** evenly preplant and incorporate cleanly before seeding—never band boron in the seed furrow and guard against over-application above ~3 lb/ac because excess boron causes severe seedling burn[^umn_boron].
3. If applying starter fertilizer in-furrow with seed, keep total N + K2O strictly at or below **5.6 kg/ha (5 lb/ac)** to prevent osmotic germination injury[^ndsu_a1698].

## Direct Seeding, Thinning, and Crown-Safe Cultivation

1. <a id="establish-sugar-beet-sow-and-thin"></a>Plant early in spring as soon as soil works cleanly without smearing. Place monogerm seed **2.0-3.8 cm** (0.75-1.5 in; **2.5-3.2 cm / 1-1.25 in** typical target) into firm moist soil along rows spaced **45-60 cm** (18-24 in; **22 in** commercial standard)[^uw_sugarbeet][^ndsu_a1698][^smbsc_2024].
2. If multi-germ seed or double drops emerge, hand-thin seedlings at the 2-4 true-leaf stage so surviving plants stand **~11-13 cm (4.5-5 in)** apart (roughly **175-200 healthy plants per 100 ft of row** in 22 in rows)[^ndsu_a1698].
3. Control early weeds thoroughly while small, scraping shallowly between rows without throwing loose soil over beet crowns or leaves, which traps inoculum of *Rhizoctonia solani* crown rot[^smbsc_2024]. Monitor young crown leaves 50-80 days after planting for curled yellowing, brittle cracked petioles, or blackened buds (heart rot) so foliar boron deficiency is caught before permanent crown decay sets in[^umn_boron].

## References

[^uw_sugarbeet]: [UW/NDSU/UMN Extension: Sugarbeet (Alternative Field Crops Manual)](https://corn.agronomy.wisc.edu/Crops/Sugarbeet.aspx)
[^umn_boron]: [University of Minnesota Extension: Boron in Minnesota Soils](https://extension.umn.edu/micro-and-secondary-macronutrients/boron-minnesota-soils)
[^umn_nitrogen]: [University of Minnesota Extension: Sugarbeet Fertilizer Guidelines](https://extension.umn.edu/crop-specific-needs/sugarbeet-fertilizer-guidelines)
[^ndsu_a1698]: [NDSU Extension Pub. A1698: Sugarbeet Production Guide](https://www.ndsu.edu/agriculture/sites/default/files/2022-01/a1698.pdf)
[^smbsc_2024]: [Southern Minnesota Beet Sugar Cooperative: 2024 Sugar Beet Production Guide](https://www.smbsc.com/agronomy/Quicksheets/2024%20SMBSC%20Sugar%20Beet%20Production%20Guide.pdf)

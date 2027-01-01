---
type: Procedure
title: Lay out a watercress floating cover
description: Nominal-panel net-pot coordinates, floating clearance and actual-pot fit checks.
status: draft
sources:
- id: ctahr-watercress-vc7
  title: B. A. Kratky — Growing Direct-Seeded Watercress by Two Non-Circulating Hydroponic Methods,
    CTAHR VC-7, June 2015
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-7.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: clearance
    kind: recommendation
    statement: For a floating cover, make its dimensions about ½–1 inch smaller than the tank’s inside
      dimensions.
    applicability:
      conditions: CTAHR VC-7 watercress cover layout, Hawaii, 2015; nominal 24 × 48-inch panel with
        separately checked floating-cover fit. Net-pot positions, not individual-seedling spacing
        or a universal optimum.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Printed/PDF p. 5, Floating-Cover Method, cover dimensions
    quantity:
      property: cover_dimension_reduction
      unit: in
      min: 0.5
      max: 1
      basis: Difference between cover and internal tank dimension, not clearance at each individual
        edge.
  - id: pot-count
    kind: recommendation
    statement: The suggested layout places twelve net pots on a nominal 2 × 4 ft cover sheet.
    applicability:
      conditions: CTAHR VC-7 watercress cover layout, Hawaii, 2015; nominal 24 × 48-inch panel with
        separately checked floating-cover fit. Net-pot positions, not individual-seedling spacing
        or a universal optimum.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Printed/PDF p. 9, Planting Density continuation
    quantity:
      property: net_pots_per_nominal_sheet
      unit: net pot
      value: 12
      basis: Per nominal 24 × 48-inch panel; not twelve individual seedlings.
  - id: rows
    kind: recommendation
    statement: Mark three rows at 4, 12 and 20 inches across the panel’s 24-inch dimension.
    applicability:
      conditions: CTAHR VC-7 watercress cover layout, Hawaii, 2015; nominal 24 × 48-inch panel with
        separately checked floating-cover fit. Net-pot positions, not individual-seedling spacing
        or a universal optimum.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Printed/PDF p. 9, Planting Density continuation
  - id: outer-rows
    kind: recommendation
    statement: In the first and third rows, mark hole centers at 4, 16, 28 and 40 inches along the
      48-inch dimension.
    applicability:
      conditions: CTAHR VC-7 watercress cover layout, Hawaii, 2015; nominal 24 × 48-inch panel with
        separately checked floating-cover fit. Net-pot positions, not individual-seedling spacing
        or a universal optimum.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Printed/PDF p. 9, Planting Density continuation
  - id: middle-row
    kind: recommendation
    statement: In the middle row, mark hole centers at 8, 20, 32 and 44 inches along the 48-inch
      dimension.
    applicability:
      conditions: CTAHR VC-7 watercress cover layout, Hawaii, 2015; nominal 24 × 48-inch panel with
        separately checked floating-cover fit. Net-pot positions, not individual-seedling spacing
        or a universal optimum.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Printed/PDF p. 9, Planting Density continuation
  - id: hole-saw
    kind: recommendation
    statement: Use a 2-inch hole saw for the marked openings.
    applicability:
      conditions: CTAHR VC-7 watercress cover layout, Hawaii, 2015; nominal 24 × 48-inch panel with
        separately checked floating-cover fit. Net-pot positions, not individual-seedling spacing
        or a universal optimum.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Printed/PDF p. 8, Planting Density, final paragraph
    quantity:
      property: hole_saw_diameter
      unit: in
      value: 2
      basis: Source tool diameter for the named net-pot layout; test the actual pot rim and hole
        fit.
  - id: cut-two-sides
    kind: recommendation
    statement: Cut about three-quarters through from one face, then finish from the opposite face
      after the pilot bit emerges.
    applicability:
      conditions: CTAHR VC-7 watercress cover layout, Hawaii, 2015; nominal 24 × 48-inch panel with
        separately checked floating-cover fit. Net-pot positions, not individual-seedling spacing
        or a universal optimum.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Printed/PDF pp. 8–9, hole-cutting paragraph
  relations:
  - predicate: applies_to
    target: /crops/watercress.md
---

# Lay out a watercress floating cover

Use this layout task with the [floating-cover growing route](grow-watercress-floating-cover.md) for [watercress](../crops/watercress.md). It supplies net-pot coordinates that were previously missing. It does not commission the nutrient, water-quality or food-hygiene system.

Have the actual tank’s inside measurements, selected cover material, actual net pots, a tape/rule, marker and suitable cutting tools. Verify material suitability and the growing route’s [cover thickness and immersion](grow-watercress-floating-cover.md#float) before cutting. A nominal panel size is not automatically a floating fit for a nominally equal tank.

## Fit before marking

<a id="clearance"></a>
For a floating cover, make its dimensions about ½–1 inch smaller than the tank’s inside dimensions.[^ctahr-watercress-vc7]

This is a reduction of each overall cover dimension. It is not an instruction to remove that amount from every edge. Check that the cover moves freely throughout the expected water-level range. If it catches the frame or neighboring covers, resolve that fit before sowing; a jammed panel cannot track the solution surface.

<a id="pot-count"></a>
The suggested layout places twelve net pots on a nominal 2 × 4 ft cover sheet.[^ctahr-watercress-vc7]

The coordinate template below is for the nominal panel. If trimming or a different tank changes its actual dimensions, check every hole and pot rim against the real edges and record the resulting panel area. Do not assume a smaller panel retains the same areal density, or silently scale this into a validated small-container method. The source advises local small-scale comparisons of density, quality, harvest weight, plant size and tangling.[^ctahr-watercress-vc7]

## Mark the source template

Use one corner as the common origin. Define **x** along the 48-inch dimension and **y** along the 24-inch dimension; this axis notation is editorial, implementing the source’s prose.

<a id="rows"></a>
Mark three rows at 4, 12 and 20 inches across the panel’s 24-inch dimension.[^ctahr-watercress-vc7]

<a id="outer-rows"></a>
In the first and third rows, mark hole centers at 4, 16, 28 and 40 inches along the 48-inch dimension.[^ctahr-watercress-vc7]

<a id="middle-row"></a>
In the middle row, mark hole centers at 8, 20, 32 and 44 inches along the 48-inch dimension.[^ctahr-watercress-vc7]

| Row | y from the chosen short-side origin (in) | x hole-center positions from the same end (in) |
| --- | --- | --- |
| First | 4 | 4, 16, 28, 40 |
| Middle | 12 | 8, 20, 32, 44 |
| Third | 20 | 4, 16, 28, 40 |

The table restates the claims above. Calculated check: the nominal panel is 8 ft², so twelve net pots correspond to 1.5 net pots/ft². Each pot’s [seed count](grow-watercress-floating-cover.md#sow) is a separate quantity. The publication’s occasional “plants” wording does not make one seeded pot a single plant.

For adjacent panels in a 4-ft-wide tank, the source describes alternating panels end-for-end to stagger the pattern.[^ctahr-watercress-vc7] This is a layout orientation, not turning the panel over or swapping its long and short dimensions. Confirm the actual joints and outer-edge fit; the publication does not give every seam allowance.

## Cut and check

<a id="hole-saw"></a>
Use a 2-inch hole saw for the marked openings.[^ctahr-watercress-vc7]

<a id="cut-two-sides"></a>
Cut about three-quarters through from one face, then finish from the opposite face after the pilot bit emerges.[^ctahr-watercress-vc7]

Use the tool manufacturer’s handling instructions and a supported work surface. Editorial fit check: test one opening with the actual pot before making the remaining holes. The rim must support the pot without its falling through. Collect cutting debris and clean the cover with a method suitable for the actual material and growing use; no solvent or sanitizer recipe is supplied.

Test the assembled cover and filled pots in the prepared tank before sowing. Confirm free float movement, pot support, the linked immersion range and wetting to the seed surface. If a pot sits too high or falls through, compare the hole/rim dimensions and cover thickness; replace or redesign a mismatched panel rather than forcing the pot. Recheck after the correction and record actual dimensions and observations.

## Continue the growing route

Return to [surface sowing, nutrition, harvest and reset](grow-watercress-floating-cover.md#sow). Nutrient-product instructions, conductivity units, local temperature management, structural support and food hygiene remain prerequisites. This layout does not validate aquaponic or aeroponic transfer. [Inspected source and boundaries](../sources/watercress-cover-layout.md).


[^ctahr-watercress-vc7]: [B. A. Kratky — Growing Direct-Seeded Watercress by Two Non-Circulating Hydroponic Methods, CTAHR VC-7, June 2015](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-7.pdf).

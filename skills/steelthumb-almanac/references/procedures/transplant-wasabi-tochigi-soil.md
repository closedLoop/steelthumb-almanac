---
type: Procedure
title: Transplant seed-raised wasabi into prepared shaded soil
description: A historical Tochigi field planting task with explicit stock and site prerequisites.
status: draft
sources:
- id: ffpri-wasabi2011
  title: 栃木県林業センター — 畑ワサビ; in 森林総合研究所, 関東・中部地域で林地生産を目指す特用林産物の安定生産技術マニュアル, January 2011, pp. 63–66
  resource: https://www.ffpri.go.jp/pubs/various/documents/tokuyou-manual.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed-raised-stock
    kind: recommendation
    statement: The Tochigi branch specifies seed-raised plants rather than divisions to reduce disease
      risk.
    applicability:
      conditions: Historical Tochigi Forestry Center field-wasabi branch in the FFPRI Kanto/Chubu forest-production
        manual (2011); prepared shaded soil, not a pot, flowing-water bed or soilless system.
    evidence:
    - source_id: ffpri-wasabi2011
      relation: supports
      locator: Printed p. 63, section 2-3
  - id: shaded-drained-site
    kind: recommendation
    statement: It selects shaded forest-floor sites with well-drained gravelly or sandy loam.
    applicability:
      conditions: Historical Tochigi Forestry Center field-wasabi branch in the FFPRI Kanto/Chubu forest-production
        manual (2011); prepared shaded soil, not a pot, flowing-water bed or soilless system.
    evidence:
    - source_id: ffpri-wasabi2011
      relation: supports
      locator: Printed p. 64, section 2-4
  - id: straight-roots
    kind: recommendation
    statement: Dig sufficiently deep planting holes to avoid bending the thick roots.
    applicability:
      conditions: Historical Tochigi Forestry Center field-wasabi branch in the FFPRI Kanto/Chubu forest-production
        manual (2011); prepared shaded soil, not a pot, flowing-water bed or soilless system.
    evidence:
    - source_id: ffpri-wasabi2011
      relation: supports
      locator: Printed p. 64, section 2-6
  - id: exposed-growing-point
    kind: recommendation
    statement: Keep the growing point at the leaf-stalk bases uncovered.
    applicability:
      conditions: Historical Tochigi Forestry Center field-wasabi branch in the FFPRI Kanto/Chubu forest-production
        manual (2011); prepared shaded soil, not a pot, flowing-water bed or soilless system.
    evidence:
    - source_id: ffpri-wasabi2011
      relation: supports
      locator: Printed pp. 64–65, section 2-6; figure 5
  - id: plant-spacing
    kind: recommendation
    statement: Use at least 30 cm between plants.
    applicability:
      conditions: Historical Tochigi Forestry Center field-wasabi branch in the FFPRI Kanto/Chubu forest-production
        manual (2011); prepared shaded soil, not a pot, flowing-water bed or soilless system.
    evidence:
    - source_id: ffpri-wasabi2011
      relation: supports
      locator: Printed pp. 64–65, section 2-6; figure 5
    quantity:
      property: minimum_plant_spacing
      value: 30
      unit: cm
      basis: Minimum between plants in this field branch; no inferred row geometry or plant density.
  relations:
  - predicate: applies_to
    target: /crops/wasabi.md
---

# Transplant seed-raised wasabi into prepared shaded soil

For identified [wasabi](../crops/wasabi.md) following the **2011 Tochigi field branch**. This task starts after local site, soil preparation, amendment, seasonal timing and watering plans have been resolved. It does not establish a water bed or nursery from seed. See [source boundaries](../sources/wasabi-tochigi-research.md).

## Confirm the starting conditions

<a id="seed-raised-stock"></a>
Use **seed-raised plants**, not divisions, in this branch.[^ffpri-wasabi2011] Ask the nursery to confirm origin and plant health. The manual's disease-risk rationale is not a guarantee of clean stock. The existing UK side-shoot renewal task is a separate route.

<a id="shaded-drained-site"></a>
Use a shaded forest-floor setting with well-drained gravelly or sandy loam.[^ffpri-wasabi2011] Have local permission to cultivate the site and an assessed heat/cold and moisture plan. The source's historical amendment amounts are not automatic prescriptions for an untested soil. Prepare shade and insect management using the [cover-decision guide](../guides/wasabi-tochigi-cover-decisions.md).

## Place the plants

Have a measuring tape and suitable digging tools. Inspect actual roots before marking the planting positions.

<a id="plant-spacing"></a>
1. Allow **at least 30 cm between plants**.[^ffpri-wasabi2011] Row arrangement is not specified here; do not turn this minimum into a sourced plants-per-area claim.
<a id="straight-roots"></a>
2. Dig each hole deep enough to place the thick roots without bending them.[^ffpri-wasabi2011] The needed depth follows the actual root length, not an invented fixed planting depth.
<a id="exposed-growing-point"></a>
3. Position the plant with the growing point at the leaf-stalk bases **uncovered**.[^ffpri-wasabi2011] Editorial implementation: return soil around the roots while keeping soil off that point, and apply the pre-agreed local watering plan.

## Check establishment

Editorial checks: after settling, inspect whether the growing point became buried and whether the plant remains upright. Correct misplaced surface soil without injuring roots. Compare persistent wilt with actual root-zone moisture and drainage before adding water; obtain local diagnosis if collapse continues. Reinspect new growth after any correction. These observations are not a species-level disease diagnosis or a tested rescue treatment.

Continue the local water/nutrient plan and [cover assessment](../guides/wasabi-tochigi-cover-decisions.md). Seedling readiness, exact seasonal suitability outside the reported region, ongoing water amounts and harvest scheduling remain separate decisions. Neither transplanting nor a shade net guarantees a commercial enlarged stem.

[^ffpri-wasabi2011]: [Tochigi Forestry Center, 畑ワサビ, in FFPRI regional manual, January 2011, printed pp. 63–65](https://www.ffpri.go.jp/pubs/various/documents/tokuyou-manual.pdf).

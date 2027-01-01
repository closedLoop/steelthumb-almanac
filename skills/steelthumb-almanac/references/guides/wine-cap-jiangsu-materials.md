---
type: Guide
title: Plan Jiangsu wine-cap materials and casing
description: Referenced handling requirements and initial casing choices with sequencing ambiguity retained.
status: draft
sources:
- id: jiangsu-winecap-2024
  title: Jiangsu Administration for Market Regulation — DB32/T 4950–2024, 大球盖菇栽培技术规程
  resource: https://dbba.sacinfo.org.cn/portal/download/618d77e4b8b118c73e5d814c1e28d401b291bd00deb00afaec14313a4387aaf1
- id: nyt1935-2010
  title: Ministry of Agriculture, China — NY/T 1935–2010, 食用菌栽培基质质量安全要求
  resource: https://hbba.sacinfo.org.cn/portal/download/30710dd5e9cdf392fa0ee0efb818f135b5a6949c7f92535038f85c8a36e38fbf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: raw-condition
    kind: recommendation
    statement: Keep raw materials fresh, clean, dry, insect-free, mold-free and without abnormal odor.
    applicability:
      conditions: NY/T 1935–2010 raw-material/substrate handling, referenced by the Jiangsu wine-cap route;
        not instructions for drying living spawn or a fruiting bed.
    evidence:
    - source_id: nyt1935-2010
      relation: supports
      locator: 4.1.1, printed p. 1
  - id: processing
    kind: recommendation
    statement: Prevent machine-oil contamination during grinding and keep preparation equipment clean.
    applicability:
      conditions: NY/T 1935–2010 raw-material/substrate handling, referenced by the Jiangsu wine-cap route;
        not instructions for drying living spawn or a fruiting bed.
    evidence:
    - source_id: nyt1935-2010
      relation: supports
      locator: 4.1.1 and 4.5.3, printed pp. 1–2
  - id: packaging
    kind: recommendation
    statement: Use clean, dry, odor-free, nontoxic and undamaged substrate packaging.
    applicability:
      conditions: NY/T 1935–2010 raw-material/substrate handling, referenced by the Jiangsu wine-cap route;
        not instructions for drying living spawn or a fruiting bed.
    evidence:
    - source_id: nyt1935-2010
      relation: supports
      locator: 5.1, printed p. 2
  - id: casing-ph
    kind: recommendation
    statement: The Jiangsu casing pH range is 6.0–7.0.
    applicability:
      conditions: DB32/T 4950–2024 Jiangsu seasonal wine-cap beds; initial casing, not annual renewal,
        an indoor container recipe or a complete sanitation protocol.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 5.3.3, printed p. 2
    quantity:
      property: casing_ph
      min: 6.0
      max: 7.0
      unit: pH
      basis: Casing material, not nutrient solution; measurement method not established here.
  - id: casing-depth
    kind: recommendation
    statement: Initial casing is approximately 2–4 cm thick.
    applicability:
      conditions: DB32/T 4950–2024 Jiangsu seasonal wine-cap beds; initial casing, not annual renewal,
        an indoor container recipe or a complete sanitation protocol.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 5.5.3(a), printed p. 3
    quantity:
      property: initial_casing_depth
      min: 2
      max: 4
      unit: cm
      basis: Initial casing thickness in this clause, not an annual addition or between-flush replacement
        depth.
  - id: outdoor-time
    kind: recommendation
    statement: Open-field beds are cased after inoculation finishes.
    applicability:
      conditions: DB32/T 4950–2024 Jiangsu seasonal wine-cap beds; initial casing, not annual renewal,
        an indoor container recipe or a complete sanitation protocol.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 5.5.3(b), printed p. 3
  - id: protected-time
    kind: recommendation
    statement: Protected beds are cased 20 days after inoculation, once mycelium reaches at least two-thirds
      of the substrate layer.
    applicability:
      conditions: DB32/T 4950–2024 Jiangsu seasonal wine-cap beds; initial casing, not annual renewal,
        an indoor container recipe or a complete sanitation protocol.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 5.5.3(b), printed p. 3
    quantity:
      property: protected_bed_casing_time
      value: 20
      unit: day
      basis: After inoculation, with the stated colonization condition also met; not a clock-only readiness
        test.
---

# Plan Jiangsu wine-cap materials and casing

Use this guide before assembling a [wine-cap](../crops/wine-cap.md) bed under the Jiangsu branch. Preserve the actual spawn lot, material identities and storage history. A list of acceptable inputs is not a complete substrate recipe, and a visual check does not certify contaminant limits.

## Check raw material and handling

<a id="raw-condition"></a>
Keep raw materials fresh, clean, dry, insect-free, mold-free and without abnormal odor.[^nyt1935-2010]

<a id="processing"></a>
Prevent machine-oil contamination during grinding and keep preparation equipment clean.[^nyt1935-2010]

<a id="packaging"></a>
Use clean, dry, odor-free, nontoxic and undamaged substrate packaging.[^nyt1935-2010]


These requirements concern raw inputs and handling. Do not apply the dry-material wording to living spawn, inoculated substrate or a fruiting bed. If material smells abnormal or shows mold/insects, keep it out of the proposed batch while its condition is assessed; do not assume an unspecified heat treatment restores suitability. This is an editorial screening response, not a contaminant test or a validated salvage method.

Ask the supplier to document material identity, treatment history and suitability for the intended recipe. Clean-looking wood, soil or packaging does not establish absence of residues. Resolve equipment preparation and the actual substrate process before inoculation; no disinfectant dose or sterilizer cycle is supplied here.

## Casing specification and timing

<a id="casing-ph"></a>
The Jiangsu casing pH range is 6.0–7.0.[^jiangsu-winecap-2024]

<a id="casing-depth"></a>
Initial casing is approximately 2–4 cm thick.[^jiangsu-winecap-2024]

<a id="outdoor-time"></a>
Open-field beds are cased after inoculation finishes.[^jiangsu-winecap-2024]

<a id="protected-time"></a>
Protected beds are cased 20 days after inoculation, once mycelium reaches at least two-thirds of the substrate layer.[^jiangsu-winecap-2024]


Keep both the calendar and colonization condition when interpreting protected-bed readiness. Obtain a practical assessment method from the grower rather than disturbing the bed to estimate an invented percentage. The pH range supplies neither a test method nor an amendment dose.

There is an unresolved sequence distinction: section 5.5.2(b) puts soil over inoculated sawdust/spent-substrate material during layering, while section 5.5.3(b) delays protected-bed casing. Obtain clarification for the actual substrate and facility before deciding whether an early soil layer and later casing are separate operations. Do not automatically apply both, omit one, or double the stated casing depth.[^jiangsu-winecap-2024]

Casing treatment, material moisture measurement and the basis of substrate-formula percentages still need resolution. No arbitrary garden soil, borrowed lime dose or general peat recommendation is authorized by these selected clauses. The [source notes](../sources/wine-cap-jiangsu-research.md) and [substrate-standard inspection](../sources/mushroom-substrate-china-research.md) identify the remaining dependencies.

## Route handoff

After matching material, treatment, layout and inoculation details are resolved, use the separate [fruiting controls](wine-cap-jiangsu-fruiting.md), [harvest task](../procedures/harvest-wine-cap-jiangsu.md) and [between-flush sequence](../procedures/reset-wine-cap-jiangsu.md). The initial thickness is not a recurring top-up amount. Record actual casing and later observations separately; this planning guide reports no crop outcome or full standards conformance.

[^jiangsu-winecap-2024]: [Jiangsu Administration for Market Regulation — DB32/T 4950–2024, 大球盖菇栽培技术规程](https://dbba.sacinfo.org.cn/portal/download/618d77e4b8b118c73e5d814c1e28d401b291bd00deb00afaec14313a4387aaf1).
[^nyt1935-2010]: [Ministry of Agriculture, China — NY/T 1935–2010, 食用菌栽培基质质量安全要求](https://hbba.sacinfo.org.cn/portal/download/30710dd5e9cdf392fa0ee0efb818f135b5a6949c7f92535038f85c8a36e38fbf).

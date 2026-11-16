---
type: Procedure
title: Establish and Maintain Breadfruit
description: Propagating sterile seedless Pacific Artocarpus altilis cultivars from conditioned root suckers, subsurface root cuttings, air-layers, grafts, or tissue culture, protecting shallow surface feeder roots under thick mulch without systemic herbicides, capping tree height at 4.5–5.5 m, and managing Phellinus noxius root rot.
status: draft
sources:
- id: ntbg-guide-2014
  title: "Breadfruit Production Guide (2nd ed.) — Elevitch, Ragone, & Cole (2014)"
  resource: https://ntbg.org/wp-content/uploads/2020/02/breadfruit_production_guide.pdf
- id: ragone-2006
  title: "Artocarpus altilis (breadfruit) — Ragone (2006)"
  resource: https://agroforestry.org/images/pdfs/A.altilis-breadfruit.pdf
- id: ntbg-agroforestry
  title: Breadfruit Agroforestry — NTBG Breadfruit Institute
  resource: https://ntbg.org/work/breadfruit-agroforestry/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/breadfruit.md
  claims:
  - id: site-soil-windbreak
    kind: recommendation
    statement: "Site breadfruit in frost-free lowlands below 650 m elevation with wind protection, full sun, and well-drained light or medium soils (pH 6.1–7.4), clearing rotting forest stumps beforehand to suppress Phellinus noxius brown root rot."
    quantity:
      property: soil_ph_target
      unit: pH
      min: 6.1
      max: 7.4
      basis: neutral-to-slightly-alkaline orchard soil target band
    evidence:
    - source_id: ragone-2006
      relation: supports
      locator: Elevation <650 m, pH 6.1–7.4, drainage, and Phellinus noxius stump hazard (pp. 4–5, 11)
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Site, drainage, and wind shelter (pp. 3–5)
  - id: root-sucker-and-cutting-propagation
    kind: recommendation
    statement: "Propagate sterile seedless cultivars cleanly: condition lifted 20–100 cm woody root suckers (trimming 1/2–2/3 leaf area and angling tips at 45° 15–30 cm tall) for 3–6 months in 30% shade, set 3–4 cm × 12–30 cm subsurface root cuttings (never air-dried surface roots or saline sand) under mist and 60% shade (75–85% rooting), or deploy tissue-cultured Maʻafala, grafted stock, or splinted air-layers."
    quantity:
      property: root_cutting_optimal_diameter
      unit: cm
      min: 3
      max: 4
      basis: peak-survival subsurface root segment diameter range within broader 1.5–6 cm usable range
    evidence:
    - source_id: ragone-2006
      relation: supports
      locator: Root sucker nursery preparation (~25% direct vs conditioned), 1.5–6 cm (3–4 cm best) root cuttings, air-layer splints, and grafting (pp. 7–9)
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Clonal propagation methods and tissue culture (pp. 5–7)
  - id: outplanting-spacing-and-cap
    kind: recommendation
    statement: "Space orchard breadfruit trees 8–14 m apart (typically 10–12 m), transplant container root systems gently without disturbing fragile roots, avoid planting over sidewalks or driveways, and apply selective thinning/heading pruning from Year 3 onward to cap mature canopy height at 4.5–5.5 m (15–18 ft)."
    quantity:
      property: field_tree_spacing
      unit: m
      min: 8
      max: 14
      basis: commercial breadfruit spacing span across cultivars and agroforestry tiers
    evidence:
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Transplanting care, 4.5–5.5 m pruning cap, and brittle-wood collar cuts (pp. 7–8, 12–15, 20)
    - source_id: ragone-2006
      relation: supports
      locator: Spacing 8–14 m and sidewalk falling-fruit placement warning (pp. 9, 11)
  - id: surface-root-mulch-and-herbicide-ban
    kind: recommendation
    statement: "Maintain 16–20 cm of coarse organic mulch over the shallow surface feeder-root spread (leaving the trunk collar bare), keep mowers and tillage off exposed roots, guide fertility by soil/foliar lab tests, and never spray systemic herbicides onto attached root suckers lest translocation kill the parent tree."
    quantity:
      property: mulch_depth_target
      unit: cm
      min: 16
      max: 20
      basis: recommended coarse organic mulch blanket over breadfruit shallow root zones
    evidence:
    - source_id: ntbg-guide-2014
      relation: supports
      locator: 16–20 cm mulch, mower/cultivation injury warning, systemic herbicide ban, and soil/tissue testing (pp. 9–11)
    - source_id: ragone-2006
      relation: supports
      locator: Surface root sensitivity and organic mulching (pp. 9–10)
    - source_id: ntbg-agroforestry
      relation: supports
      locator: Organic mulch and biomass cycling in agroforestry beds
  - id: phellinus-phytophthora-sanitation
    kind: recommendation
    statement: "Scout declining yellow crowns for crusty brown basal fungal stockings (Phellinus noxius brown root rot) and inspect canopies regularly to prune dead limbs cleanly and clear fallen rotting fruit (suppressing Fusarium, Phytophthora, Colletotrichum, Rhizopus fruit rots and tephritid fruit flies)."
    evidence:
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Orchard sanitation against soil pathogens and fallen fruit rots (p. 10)
    - source_id: ragone-2006
      relation: supports
      locator: Phellinus noxius diagnostics and fallen fruit hygiene (pp. 10–11)
---

# Establish and Maintain Breadfruit

Vegetative cloning for seedless varieties, shallow feeder-root protection, canopy height control, and root-disease sanitation for [breadfruit](../crops/breadfruit.md).

## Site selection and soils

<a id="site-soil-windbreak"></a>
Plant in warm frost-free lowlands below `650 m` where windbreaks shelter broad fragile branches from snapping and soils drain freely (`pH 6.1–7.4`, accommodating sandy/coralline coastal loams in tolerant Pacific selections).[^ragone-2006][^ntbg-guide-2014] Clear and remove decaying forest stumps thoroughly prior to planting so *Phellinus noxius* brown root rot does not colonize new trees via root contact.[^ragone-2006]

## Propagating sterile seedless cultivars

<a id="root-sucker-and-cutting-propagation"></a>
Because triploid Pacific varieties set zero viable seed, deploy one of five clean vegetative routes:
- **Root suckers (preferred field stock):** Wait until shoots sprouting off shallow roots reach `20–100 cm` tall and develop woody bark and lobed leaves. Sever cleanly with a small parent-root heel, trim `1/2–2/3` of leaf area, make a sloped `45°` stem cut at `15–30 cm`, and root in clean bags under `30%` shade for **`3–6 months`** (directly field-planted suckers average only `~25%` survival).[^ragone-2006][^ntbg-guide-2014]
- **Subsurface root cuttings:** Dig healthy lateral roots beneath the surface (**never dry surface runners**), selecting **`3–4 cm` diameter (`1.5–6 cm` range) × `12–30 cm`** washed sections laid horizontally or angled in clean non-saline media/perlite under mist and `60%` shade (`3–4 weeks` budbreak, `75–85%` rooting).[^ragone-2006]
- **Air-layering, grafting & tissue culture:** Splint air-layered branches with bamboo so heavy brittle foliage does not snap the `3–5 cm` bark-ringed union (noting up to `50%` may only callus); graft selected scions onto seeded *A. altilis*/*A. camansi*/*A. mariannensis* seedling stocks; or buy clean micropropagated tissue-culture plants (`'Maʻafala'`, `'ʻUlu'`).[^ragone-2006][^ntbg-guide-2014]

## Spacing, transplanting, and canopy height cap

<a id="outplanting-spacing-and-cap"></a>
Space orchard rows **`8–14 m`** apart (`10–12 m` typical) well away from sidewalks and parked vehicles where `1–5.5 kg` fruit fall cleanly.[^ragone-2006][^ntbg-guide-2014] Set rooted pots intact at grade without teasing delicate brittle root balls. Beginning around Year `3`, apply selective branch-collar thinning and heading cuts after fruiting flushes (avoiding flush cuts or decaying stubs) to **cap canopy height at `4.5–5.5 m` (`15–18 ft`)**, enabling safe ground or short-pole harvest.[^ntbg-guide-2014]

## Protecting shallow feeder roots and banning herbicides

<a id="surface-root-mulch-and-herbicide-ban"></a>
Breadfruit concentrates dense feeder roots right at the soil surface.[^ntbg-guide-2014][^ragone-2006] Cover the root spread (`10–15 cm` clear of trunk bark) with **`16–20 cm` of coarse organic mulch**, base mineral dressings (frequently Ca, Fe, P, N, K on tropical soils) on periodic soil and dried-leaf tissue analysis, keep mowers, weed whips, and tillage tools away from shallow roots, and **never spray systemic herbicides on attached root suckers**—herbicide translocates straight back into the parent tree and causes severe dieback or death.[^ntbg-guide-2014][^ntbg-agroforestry]

## Disease sanitation

<a id="phellinus-phytophthora-sanitation"></a>
Investigate sudden crown yellowing alongside a dark crusty fungal sleeve on basal roots and trunk collars as ***Phellinus noxius* brown root rot**, isolating infected spots promptly.[^ragone-2006] Clear fallen, rotting fruit and dead broken branches regularly so damp soils do not amplify *Phytophthora*, *Fusarium*, *Colletotrichum*, *Rhizopus* fruit rots, or fruit flies.[^ntbg-guide-2014][^ragone-2006]

[^ntbg-guide-2014]: [Elevitch, Ragone, & Cole (2014) — Breadfruit Production Guide, 2nd ed., NTBG & Hawaiʻi Homegrown Food Network](https://ntbg.org/wp-content/uploads/2020/02/breadfruit_production_guide.pdf)
[^ragone-2006]: [Ragone (2006) — Artocarpus altilis (breadfruit), Species Profiles for Pacific Island Agroforestry](https://agroforestry.org/images/pdfs/A.altilis-breadfruit.pdf)
[^ntbg-agroforestry]: [NTBG Breadfruit Institute — Breadfruit Agroforestry](https://ntbg.org/work/breadfruit-agroforestry/)

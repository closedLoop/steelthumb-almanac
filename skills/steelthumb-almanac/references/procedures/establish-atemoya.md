---
type: Procedure
title: 'Establish and Prune Atemoya (Annona x atemoya)'
description: 'Subtropical siting, freeze and flood tolerances, rootstock and dwarfing interstock selection, spacing, calcareous NPK/chelated-Fe fertilization, and Florida vs Queensland canopy pruning.'
status: draft
sources:
  - id: ifas-hs64
    title: 'UF/IFAS EDIS HS64: Atemoya Growing in the Florida Home Landscape'
    resource: https://journals.flvc.org/edis/en/article/download/116069/114252
  - id: ifas-hs1372
    title: 'UF/IFAS EDIS HS1372: Hand Pruning Tropical and Subtropical Fruit Trees'
    resource: https://journals.flvc.org/edis/en/article/download/121890/124437
  - id: ifas-hs1499
    title: 'UF/IFAS EDIS HS1499 (2026): Tropical Fruit Environmental Stress Matrix'
    resource: https://journals.flvc.org/edis/en/article/download/139202/146093
  - id: qld-african-pride
    title: 'George & Nissen (2002) Queensland DPI / CSIRO: Tree Size and Vigour Control in Custard Apple cv. African Pride'
    resource: https://era.dpi.qld.gov.au/id/eprint/10148/1/Control%20of%20tree%20size%20and%20vigour%20in%20custard%20apple%20%28Annona%20spp.%20hybrid%29%20cv.%20African%20Pride%20in%20subtropical%20Australia.pdf
  - id: morton-atemoya
    title: 'Morton (1987) Fruits of Warm Climates: Atemoya'
    resource: https://hort.purdue.edu/newcrop/morton/atemoya.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/atemoya.md
  claims:
    - id: atemoya-rootstock-interstock-choice
      kind: recommendation
      statement: 'Select grafted rootstocks for site stress: sugar apple (A. squamosa) rootstocks restrain canopy size relative to vigorous atemoya seedlings in Florida yet tolerate neither flooding nor Pseudomonas bacterial wilt; avoid direct grafting onto pond apple (A. glabra) without an interstock, and consider A. squamosa as a dwarfing interstock on cherimoya roots where Queensland data show 72 to 90% canopy reduction and 5x higher yield efficiency.'
      applicability:
        conditions: 'Nursery propagation and orchard establishment across humid sandy, calcareous, or wilt-prone subtropical blocks.'
      quantity:
        property: dwarfing_interstock_canopy_reduction
        unit: percent
        min: 72
        max: 90
      evidence:
        - source_id: ifas-hs64
          relation: supports
          locator: 'Rootstock flood sensitivity, sugar-apple size control, and pond apple incompatibility'
        - source_id: qld-african-pride
          relation: supports
          locator: 'A. squamosa interstock on cherimoya roots (-72-90% canopy volume, -75% woodiness, -50% brown pulp, 5x efficiency)'
    - id: atemoya-spacing-and-mounding
      kind: recommendation
      statement: 'Space standard Florida trees 7.6 to 9.1 m (25 to 30 ft; note HS64 prints a 6.7-7.6 m conversion slip) on raised 0.6 to 0.9 m mounds wherever water tables rise seasonally, while Queensland commercial African Pride orchards stay under 400 trees/ha (e.g., 6 x 8 m = 208 trees/ha) unless using dwarfing interstocks.'
      applicability:
        conditions: 'Full-sun orchard layout protected from severe winds and temperatures below -2 to -4.4 C.'
      quantity:
        property: florida_standard_spacing
        unit: m
        min: 7.6
        max: 9.1
      evidence:
        - source_id: ifas-hs64
          relation: supports
          locator: '25-30 ft spacing, 2-3 ft mounding, 24-29 F freeze injury thresholds'
        - source_id: qld-african-pride
          relation: qualifies
          locator: '<400 trees/ha commercial spacing (6 x 8 m) and 3 x 4 m interstock trials'
    - id: atemoya-calcareous-fertilization
      kind: recommendation
      statement: 'Apply granular NPK scaling from roughly 113 to 227 g (0.25-0.5 lb) per tree five to six times annually in Year 1 up to 2.0 to 2.3 kg (4.5-5.0 lb) two to four times annually by Year 8, supplemented by two to three foliar Zn/Mn/B sprays and June-to-September chelated iron (Fe-EDDHA) soil drenches on high-pH calcareous soils.'
      applicability:
        conditions: 'Warm sandy and oolitic limestone soils during active March-September growth.'
      quantity:
        property: year8_granular_npk_application
        unit: kg
        min: 2.0
        max: 2.3
      evidence:
        - source_id: ifas-hs64
          relation: supports
          locator: 'Table 2 NPK schedule, foliar Zn/Mn/B, and June-Sept chelated iron drenches'
    - id: atemoya-regional-pruning-divergence
      kind: recommendation
      statement: 'Hold mature trees at 2.4 to 3.7 m (8 to 12 ft) with March early-budbreak collar-safe cuts; follow Florida HS64 1/3-1/2 shoot tipping cautiously on Gefner, whereas on vigorous African Pride avoid summer pruning and severe heading cuts that Queensland trials prove depress floral buds and exacerbate woodiness and brown pulp.'
      applicability:
        conditions: 'Annual maintenance pruning conditioned by cultivar vigor and climate.'
      evidence:
        - source_id: ifas-hs64
          relation: supports
          locator: 'March early-spring 1/3-1/2 shoot pruning and 8-12 ft height'
        - source_id: ifas-hs1372
          relation: supports
          locator: 'Table 1 height ceiling (8-12 ft) and collar-safe cuts'
        - source_id: qld-african-pride
          relation: contradicts
          locator: 'Evidence that summer pruning & severe heading worsen woodiness/brown pulp on vigorous African Pride'
---
# Establish and Prune Atemoya

Follow these siting, rootstock, fertility, and cultivar-aware pruning practices for [Atemoya](../crops/atemoya.md).

<a id="atemoya-rootstock-interstock-choice"></a>
## 1. Rootstock & Interstock Strategy

Rootstock choice controls disease survival, flooding failure, and internal fruit disorders:
- **Sugar apple (*A. squamosa*) seedling rootstock:** Produces smaller canopies than vigorous atemoya seedlings in Florida, **but** fails quickly under brief standing water and is highly susceptible to *Pseudomonas* bacterial wilt (`qld-african-pride`).[^ifas-hs64][^qld-african-pride]
- **Pond apple (*A. glabra*) caution:** Never graft atemoya **directly** onto flood-tolerant pond apple — it shows graft incompatibility unless bridged with a compatible intermediate interstock.[^ifas-hs64][^morton-atemoya]
- **Queensland dwarfing interstock solution:** Where vigorous `'African Pride'` suffers excessive shoot growth, inserting a short **sugar apple (*A. squamosa*) interstock** onto *A. cherimola* rootstock cuts canopy volume **72–90%**, slashes `'woodiness'` by **75%** and `'brown pulp'` by **50%**, lifts yield efficiency **5×**, and shields susceptible sugar-apple roots below ground.[^qld-african-pride]

<a id="atemoya-spacing-and-mounding"></a>
## 2. Siting, Freeze Limits, and Spacing

1. Site in full sun sheltered from high winds (`ifas-hs1499` flags wind intolerance and heat stress `>100 °F / 38 °C`); protect young trees below **28–29 °F (-2 °C)** and mature trunks against freezes dropping to **<=24 °F (-4.4 °C)** (brief `24–26 °F` defoliates twigs without killing established wood).[^ifas-hs64][^ifas-hs1499]
2. On seasonally high water tables, build raised beds **0.6–0.9 m (2–3 ft)** tall because *Annona* roots rot rapidly during summer flooding.[^ifas-hs64]
3. Space standard grafted Florida trees **7.6–9.1 m (25–30 ft)** apart (`ifas-hs64` text prints `6.7–7.6 m` as a metric typo for 25–30 ft), or keep Queensland commercial blocks below **400 trees/ha** (for example `6 × 8 m` = `208 trees/ha`), reserving dense `3 × 4 m` spacing strictly for dwarfed interstock plantings.[^ifas-hs64][^qld-african-pride]

<a id="atemoya-calcareous-fertilization"></a>
## 3. Nutrition and Water Management

1. Follow UF/IFAS Table 2 granular NPK escalation (e.g., 6-6-6 or 8-3-9 + Mg): start at **0.25–0.5 lb (113–227 g)** per tree **5–6 times/year** in Year 1, ramping progressively to **4.5–5.0 lb (2.0–2.3 kg)** per application **2–4 times/year** from Year 8 onward, always scaling back late autumn so cold-sensitive winter flushes harden off.[^ifas-hs64]
2. On alkaline/calcareous soils (`>pH 7.5`), spray foliar **zinc, manganese, and boron (2–3×/yr)** during warm leaf expansion and drench **chelated iron (Fe-EDDHA)** into root zones **June through September** (`ifas-hs64`).[^ifas-hs64]
3. Pause or reduce winter watering during cool dormancy to cue spring defoliation, then irrigate evenly through flowering and fruit swell — erratic drought followed by heavy rain cracks maturing fruit.[^ifas-hs64][^morton-atemoya]

<a id="atemoya-regional-pruning-divergence"></a>
## 4. Pruning Protocols by Vigour Regime

Keep mature canopies within **2.4–3.7 m (8–12 ft)** using clean branch-collar cuts (`ifas-hs1372`), waiting until **early-spring budbreak (March in Florida; winter dormancy July in Queensland)** so emerging foliage shields bark from sunscald and sub-petiolar flower buds stay intact:[^ifas-hs64][^ifas-hs1372]
- **Florida moderate-vigor maintenance (`'Gefner'`):** Shorten overly long whippy shoots by **1/3 to 1/2** at March budbreak while removing dead or crossing interior limbs to admit sunlight for lower flowers.[^ifas-hs64]
- **Queensland vigorous-cultivar caution (`'African Pride'`):** **Avoid summer pruning and severe heavy heading** on vigorous own-rooted/seedling trees — Queensland trials demonstrate severe cuts provoke rank vegetative shoots that drop floral count and significantly raise internal **'woodiness'** and **'brown pulp'**, favoring gentle **20–30% dormant winter thinning** or pairing moderate heading to `30 cm` with dwarfing interstocks.[^qld-african-pride]

## References

[^ifas-hs64]: Crane et al. (2005), UF/IFAS EDIS HS64 — Atemoya Growing in the Florida Home Landscape (https://journals.flvc.org/edis/en/article/download/116069/114252)
[^ifas-hs1372]: UF/IFAS EDIS HS1372 — Hand Pruning Tropical and Subtropical Fruit Trees (https://journals.flvc.org/edis/en/article/download/121890/124437)
[^ifas-hs1499]: UF/IFAS EDIS HS1499 (2026) — Tropical Fruit Environmental Stress Matrix (https://journals.flvc.org/edis/en/article/download/139202/146093)
[^qld-african-pride]: George & Nissen (2002), Queensland DPI / CSIRO — Tree Size and Vigour Control in Custard Apple cv. *African Pride* (https://era.dpi.qld.gov.au/id/eprint/10148/1/Control%20of%20tree%20size%20and%20vigour%20in%20custard%20apple%20%28Annona%20spp.%20hybrid%29%20cv.%20African%20Pride%20in%20subtropical%20Australia.pdf)
[^morton-atemoya]: Morton (1987), *Fruits of Warm Climates* — Atemoya (https://hort.purdue.edu/newcrop/morton/atemoya.html)

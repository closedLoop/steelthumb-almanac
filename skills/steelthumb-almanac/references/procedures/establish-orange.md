---
type: Procedure
title: 'Establish, space, and protect orange trees'
description: 'Source certified high-budded nursery trees, match rootstocks to drainage and salinity, plant 1 inch proud without potting-soil interface barriers, irrigate off the trunk, and protect young wood from freezes and rootstock suckers.'
status: draft
sources:
- id: uf-hs1308
  title: 'UF/IFAS Extension (HS1308) — 2026–2029 Florida Citrus Production Guide: Rootstock and Scion Selection'
  resource: https://ask.ifas.ufl.edu/publication/HS1308/pdf
- id: uf-hs132
  title: 'UF/IFAS Extension (HS132 / HS-867) — Citrus Culture in the Home Landscape'
  resource: https://ask.ifas.ufl.edu/publication/HS132/pdf
- id: uf-cg009
  title: 'UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot'
  resource: https://ask.ifas.ufl.edu/publication/CG009/pdf
- id: uc-ipm-culture
  title: 'UC IPM — Cultural Tips for Growing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/
- id: uc-santa-clara
  title: 'UC Master Gardeners of Santa Clara County — Growing Great Citrus'
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus
- id: uga-b804
  title: 'UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia'
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: tamu-citrus
  title: 'Texas A&M AgriLife Extension — Citrus'
  resource: https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/
- id: ccpp-budwood
  title: 'California Citrus Nursery Board / UC Riverside — Citrus Clonal Protection Program (CCPP)'
  resource: https://www.ccnb.info/page.php?s=2&c=3
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: certified-budded-stock
    kind: recommendation
    statement: 'Purchase only certified nursery trees propagated in insect-screened greenhouses from pathogen-tested budwood (tristeza-, viroid-, canker-, and HLB-free), ideally 1/2 to 3/4 in trunk caliper (1-year) or 3/4 to 1.25 in (2-year) with the bud union at least 6 in above root collar level.'
    quantity:
      property: minimum_bud_union_height
      value: 6
      unit: in
    applicability:
      conditions: High budding prevents soil-splashed Phytophthora inoculum from infecting susceptible sweet orange scion bark above the tolerant rootstock.
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: 'Purchasing Trees / Tree Selection'
    - source_id: ccpp-budwood
      relation: supports
      locator: 'Disease Diagnosis / Registration'
    - source_id: uf-cg009
      relation: supports
      locator: 'Cultural Practices to Manage P. nicotianae'
    - source_id: tamu-citrus
      relation: supports
      locator: Pest Control
  - id: spacing-and-rootstock-fit
    kind: recommendation
    statement: 'Space standard sweet orange trees at least 12 to 15 ft apart in home gardens (8 to 12 ft commercial in-row for standard vigor, 8 ft semi-dwarf, and 5 to 7 ft in-row for Flying Dragon dwarfing stock), and match the rootstock to local salinity, calcareous pH, drainage, and CTV status.'
    quantity:
      property: home_tree_spacing
      min: 12
      max: 15
      unit: ft
    applicability:
      conditions: Avoid Carrizo, C-35, and Swingle in high-pH/saline or heavy clay soils; avoid Cleopatra mandarin where Phytophthora and fluctuating water tables occur; avoid sour orange where tristeza virus (CTV) is endemic.
    evidence:
    - source_id: uc-santa-clara
      relation: supports
      locator: Plant selection
    - source_id: uf-hs132
      relation: supports
      locator: Site Selection
    - source_id: uf-hs1308
      relation: supports
      locator: 'Soil Characteristics / Tree Spacing and Size / Rootstock-Scion Combination'
    - source_id: uf-cg009
      relation: supports
      locator: Cultural Practices to Manage P. nicotianae
    - source_id: tamu-citrus
      relation: supports
      locator: 'Citrus Rootstocks / Site Selection'
  - id: plant-proud-clean-trunk
    kind: recommendation
    statement: 'Dig a planting hole twice the root-ball width with a firm, unloosened base so the root collar sits 1 in proud of surrounding soil grade, wash 1 in of container peat off the root-ball perimeter, backfill with unamended native soil, water through an outer 30 to 36 in basin away from the trunk, and keep lawn grass and organic mulch at least 12 in clear of the bark.'
    quantity:
      property: trunk_grass_free_radius
      value: 12
      unit: in
    applicability:
      conditions: Paint exposed young trunks with a 1:1 white interior latex paint and water mixture to prevent sunburn; in freeze zones, bank soil 15 in high from November to March (copper-treating bark first) rather than trapping ants and moisture under snug plastic wraps.
    evidence:
    - source_id: uc-ipm-culture
      relation: supports
      locator: 'Planting / Sanitation Tips'
    - source_id: uc-santa-clara
      relation: supports
      locator: 'Planting citrus / Irrigation'
    - source_id: tamu-citrus
      relation: supports
      locator: 'Selection and Planting / Cold Protection'
    - source_id: uga-b804
      relation: supports
      locator: 'Tree Selection and Planting Procedures / Cold Protection'
    - source_id: uf-hs132
      relation: supports
      locator: 'Planting / Weed Management'
    - source_id: uf-cg009
      relation: supports
      locator: Cultural Practices to Manage P. nicotianae
  - id: irrigate-and-feed-schedules
    kind: recommendation
    statement: 'Keep young root balls evenly moist (5 to 10 gal per watering twice weekly for month 1, then weekly) until roots spread, then soak established oranges deeply (4 to 6 in/month in hot summer or as the top 3 to 6 in dries) while keeping emitters off the trunk; supply up to 1 lb actual N/tree/year by year 5 split from late winter pre-bloom through June and withhold N and watering flushes after summer.'
    quantity:
      property: mature_nitrogen_rate
      value: 1
      unit: lb N/tree/yr
    applicability:
      conditions: Wait until buds swell (4 to 6 weeks post-plant) before first fertilizer; late summer/fall N reduces winter hardiness, promotes citrus leafminer/bacterial blast, and roughens peel.
    evidence:
    - source_id: uf-hs132
      relation: supports
      locator: 'Watering / Nutrition'
    - source_id: uc-ipm-culture
      relation: supports
      locator: 'Watering / Fertilizing'
    - source_id: uc-santa-clara
      relation: supports
      locator: 'Irrigation / Fertilizing'
    - source_id: uga-b804
      relation: supports
      locator: 'Fertilization / Table 1'
  - id: suckers-and-minimal-pruning
    kind: recommendation
    statement: 'Remove rootstock suckers emerging below the bud union and vigorous upright water sprouts promptly, eliminate ground-touching lower skirts (<1 ft) to block snails, ants, and brown rot splash, and limit canopy cuts on healthy trees to cross-limbs or deadwood because excessive pruning lowers fruit yield.'
    applicability:
      conditions: Delay pruning any freeze-damaged wood until after the first full spring growth flush clarifies live vs dead cambium.
    evidence:
    - source_id: uc-ipm-culture
      relation: supports
      locator: 'Pruning / Training'
    - source_id: uc-santa-clara
      relation: supports
      locator: Pruning
    - source_id: uf-hs132
      relation: supports
      locator: Pruning
    - source_id: tamu-citrus
      relation: supports
      locator: Freeze Rehabilitation
  relations:
  - predicate: applies_to
    target: /crops/orange.md
---

# Establish, space, and protect orange trees

Source certified grafted stock, site and plant for dry aerobic crowns, and manage early water, nutrition, freeze protection, and pruning for [sweet orange](../crops/orange.md).

## Buying clean stock and matching spacing

<a id="certified-budded-stock"></a>
Always begin with **certified clonal trees** grown in screened USDA/CCPP-compliant nurseries (`1/2–3/4 in` caliper for 1-year budded trees, `3/4–1.25 in` for 2-year stock), never propagating from uncertified yard budwood that transmits tristeza, exocortis, stubborn disease, or HLB.[^uga-b804][^ccpp-budwood] Verify a healthy healing **bud union at least `6 in` above the root flare** so soil splash cannot carry *Phytophthora* onto susceptible sweet orange scion bark.[^uf-cg009][^tamu-citrus]

<a id="spacing-and-rootstock-fit"></a>
Allow **`12–15 ft` minimum home spacing** between standard orange trees (or `15–20 ft` clear of structures in large vigorous landscapes; commercial grooves plant `8–12 ft` in-row on intermediate stocks, `6–8 ft` on `C-22`/`US-897`/`UFR-6`, and `5–7 ft` on `'Flying Dragon'`, keeping semi-dwarf home trees near `8×8 ft`).[^uc-santa-clara][^uf-hs132][^uf-hs1308] Match rootstock to site limiting factors: choose `'Carrizo'`, `'US-812'`, or `'US-942'` on deep drained sands and loams; avoid `'Carrizo'`, `'C-35'`, and `'Swingle'` on calcareous high-pH or saline soils; avoid `'Cleopatra'` mandarin on wet heavy soils prone to *Phytophthora*; and exclude `'sour orange'` wherever tristeza virus is endemic.[^uf-hs1308][^uf-cg009][^tamu-citrus]

## Planting proud and trunk protection

<a id="plant-proud-clean-trunk"></a>
Dig a hole **twice as wide** as the container root ball with a firm bottom so the root crown settles **1 in proud** of finished soil grade after settling — planting deep traps water against the bud union and causes collar foot rot.[^uc-ipm-culture][^uc-santa-clara][^tamu-citrus] Wash away roughly **1 in of exterior peat/soilless container media** to expose peripheral roots directly to unamended native backfill (no fertilizer or compost in the hole), build a temporary **`30–36 in` watering ring** holding `5–10 gal` outside the trunk zone, and strip grass and organic mulch within **`12 in`** of the trunk.[^tamu-citrus][^uga-b804][^uf-hs132] Coat bare young trunks with a **1:1 white interior latex paint and water** mix for sunburn defense; in freeze-risk zones mound a **`15 in` clean soil bank** from November to March (applying copper fungicide to bark beforehand) rather than leaving tight plastic wraps that harbor fire ants feeding into wet bark.[^uc-santa-clara][^tamu-citrus][^uga-b804][^uf-cg009]

## Irrigation, fertility, and pruning

<a id="irrigate-and-feed-schedules"></a>
Water newly planted oranges `2–3` times weekly at `5–10 gal` per fill during week 1–4 before stretching intervals as roots expand; once established, soak deeply across the canopy drip zone (`4–6 in/month` in peak summer or whenever the top `3–6 in` dries) with early-to-midday cycles so the trunk dries before nightfall.[^uc-ipm-culture][^uc-santa-clara][^uf-hs132][^uf-cg009] Start feeding only after new buds swell (`4–6 weeks` post-planting), scaling balanced citrus fertilizer (with `Fe`, `Zn`, `Mn`) from light young-tree split doses (`1 Tbsp` N `3×` yr 1 to `0.25–0.75 lb` actual N yr 2–4) up to **`~1 lb` actual N/tree/yr** from year 5 onward between late winter and June — stopping summer/fall nitrogen after July–August so late tender flushes do not freeze or sour ripening fruit.[^uc-ipm-culture][^uc-santa-clara][^uga-b804]

<a id="suckers-and-minimal-pruning"></a>
Rub off shoots below the bud union and vigorous upright water sprouts promptly, trim ground-dragging lower branches (`< 1 ft`) to deny bridges to snails, ants, and *Phytophthora* brown-rot splash, and avoid routine heavy heading on healthy trees since citrus crops drop after unnecessary canopy reduction.[^uc-ipm-culture][^uc-santa-clara][^uf-hs132] Wait until late spring flush confirms live bark ridge boundaries before cutting out freeze-injured branches.[^tamu-citrus][^uga-b804]

[^uf-hs1308]: [UF/IFAS Extension (HS1308) — 2026–2029 Florida Citrus Production Guide: Rootstock and Scion Selection](https://ask.ifas.ufl.edu/publication/HS1308/pdf).
[^uf-hs132]: [UF/IFAS Extension (HS132 / HS-867) — Citrus Culture in the Home Landscape](https://ask.ifas.ufl.edu/publication/HS132/pdf).
[^uf-cg009]: [UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot](https://ask.ifas.ufl.edu/publication/CG009/pdf).
[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Citrus](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/).
[^uc-santa-clara]: [UC Master Gardeners of Santa Clara County — Growing Great Citrus](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus).
[^uga-b804]: [UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/).
[^tamu-citrus]: [Texas A&M AgriLife Extension — Citrus](https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/).
[^ccpp-budwood]: [California Citrus Nursery Board / UC Riverside — Citrus Clonal Protection Program (CCPP)](https://www.ccnb.info/page.php?s=2&c=3).

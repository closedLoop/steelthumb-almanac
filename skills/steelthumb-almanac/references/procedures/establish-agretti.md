---
type: Procedure
title: Establish fresh-seeded agretti beds for tender direct-sown stems
description: Source fresh current-season Soda inermis seed, direct-sow into cool unfertilized draining soil in late autumn or early spring, water consistently around full evapotranspiration, and distinguish soil desalting from failed hydroponic lettuce intercropping.
status: draft
sources:
- id: magrini-2021
  title: 'Magrini et al. (2021) — Seed germination protocols in the genus Salsola (Flora Mediterranea 31)'
  resource: https://herbmedit.org/storage/1530/FL31_299-304.pdf
- id: frontiers-2022
  title: 'Bañuelos et al. (2022) — Salsola soda as selenium biofortification crop under high saline and boron growing conditions'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2022.996502/full
- id: rhs-agretti
  title: RHS Plant Finder — Salsola soda (barilla plant / agretti)
  resource: https://www.rhs.org.uk/plants/161061/salsola-soda/details
- id: farmacie-agretti
  title: Farmacie Isolde — Agretti (Salsola soda) Seed Viability & Sowing Guide
  resource: https://www.farmacieisolde.com/new-seeds/agretti
- id: pmc9921767
  title: 'Accogli et al. (2023) — Edible Halophytes and Halo-Tolerant Species in Apulia Region'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9921767/
- id: pmc13415321
  title: 'Vitasović-Kosić et al. (2026) — On the Use of Neglected Edible Plants Soda inermis Fourr. and Bunias erucago L. on the Adriatic Coast'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13415321/
- id: pmc9658283
  title: 'Atzori et al. (2022) — Intercropping Lactuca sativa and Salsola soda in a Saline Hydroponic Medium'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9658283/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fresh-seed-rule
    kind: recommendation
    statement: Obtain freshly harvested current-season Soda inermis seed and sow thickly rather than saving year-old ambient seed—viable unaged seed containing a preformed spiral embryo germinates within 1 to 3 days at 10 to 30 °C (slower ~5–11 days at 5 °C), whereas viability deteriorates severely after ~3 months at room temperature and drops within 1 year, often dragging commercial packet emergence out to 1 to 4 weeks.
    quantity:
      property: germination_temp_optimum
      min: 10
      max: 30
      unit: degC
    applicability:
      conditions: Direct spring or autumn sowing and seed-lot sourcing; note RHS optionally soaks seed overnight while Magrini et al. germinated fresh unsoaked seed at 98–100%.
    evidence:
    - source_id: frontiers-2022
      relation: supports
      locator: Field experiment (3-month storage loss & multi-year crop skips)
    - source_id: magrini-2021
      relation: supports
      locator: Introduction & Observations (spiral embryo, T1–T50 at 5–40 °C)
    - source_id: farmacie-agretti
      relation: supports
      locator: Seed longevity (<1 yr), sow generously, 1–3 wk emergence
    - source_id: rhs-agretti
      relation: supports
      locator: Overnight soak & Mar–Apr cool sow
  - id: direct-sow-for-tenderness
    kind: recommendation
    statement: Direct-sow seeds roughly 1 cm apart in cool, porous, unfertilized garden rows in early spring (March to April in temperate Europe or late February to spring in warm valleys) or late autumn on mild coastal shores rather than transplanting 3- to 8-week nursery plugs, because direct-seeded plots produce tender, leafy shoots without the tough woody lower stems triggered by transplanting.
    quantity:
      property: in_row_seed_spacing
      value: 1
      unit: cm
    applicability:
      conditions: Culinary beds prioritizing crisp, non-fibrous stems over wide bushy plants.
    evidence:
    - source_id: frontiers-2022
      relation: supports
      locator: Materials and Methods (1 cm direct seeding vs 20 cm transplants) & Discussion
    - source_id: rhs-agretti
      relation: supports
      locator: Poor unfed soil, Mar–Apr sow, 6–8 wk plant-out alternative
    - source_id: pmc9921767
      relation: supports
      locator: Section 3.3.3 (Apulian March unfertilized spring sow)
    - source_id: pmc13415321
      relation: supports
      locator: Section 2.2 (Adriatic late-autumn coastal sowing)
  - id: moisture-and-companion-bounds
    kind: recommendation
    statement: Supply steady soil moisture around 100% evapotranspiration (100% ETo) in sun-drenched, freely draining beds—using either freshwater irrigation in ordinary gardens or brackish water up to moderate salinity—and avoid pairing agretti with glycophyte lettuce in closed hydroponic seawater tanks, which worsens EC escalation (to 16.3 dS/m) and fails to alleviate salt stress in lettuce.
    quantity:
      property: field_irrigation_target
      value: 100
      unit: percent_ETo
    applicability:
      conditions: Fresh-shoot vegetable cultivation in gardens versus failed closed-solution companion claims.
    evidence:
    - source_id: frontiers-2022
      relation: supports
      locator: Abstract & Results Plant growth (100% ETo fresh yield maximum)
    - source_id: farmacie-agretti
      relation: supports
      locator: Freshwater garden adaptability & frequent watering
    - source_id: pmc9658283
      relation: supports
      locator: Abstract & Tables 1–2 (12 -> 16.3 dS/m; failed lettuce protection)
  relations:
  - predicate: applies_to
    target: /crops/agretti.md
---

# Establish fresh-seeded agretti beds for tender direct-sown stems

Establish culinary [agretti](../crops/agretti.md) (*Soda inermis*, syn. *Salsola soda*) with ultra-fresh seed direct-sown into unfertilized, sun-baked yet evenly moist beds so stands emerge reliably and stay succulent.

## Buying fresh seed and managing fast-fading viability

<a id="fresh-seed-rule"></a>
Obtain freshly harvested current-season *Soda inermis* seed and sow thickly rather than saving year-old ambient seed—viable unaged seed containing a preformed spiral embryo germinates within 1 to 3 days at 10 to 30 °C (slowing to ~5–11 days at 5 °C),[^magrini-2021] whereas viability deteriorates severely after ~3 months at room temperature[^frontiers-2022] and drops within 1 year, often stretching commercial packet or cool-soil field emergence out to 1 to 4 weeks.[^farmacie-agretti][^pmc9921767] An overnight freshwater soak is optional for slightly dried commercial seed lots.[^rhs-agretti]

## Direct-seeding vs. transplanting stem quality

<a id="direct-sow-for-tenderness"></a>
Direct-sow seeds roughly 1 cm apart in cool, porous, unfertilized garden rows in early spring (March to April in temperate Europe or late February in mild valleys)[^rhs-agretti][^pmc9921767][^frontiers-2022] or late autumn on mild coastal shores[^pmc13415321] rather than transplanting 3- to 8-week nursery plugs, because direct-seeded plots produce tender, leafy shoots without the tough woody lower stems triggered by transplanting.[^frontiers-2022] Where short-season modules are unavoidable, transplant young plugs at `20 × 50 cm` while still small.[^frontiers-2022][^rhs-agretti]

## Watering, salinity, and companion boundaries

<a id="moisture-and-companion-bounds"></a>
Supply steady soil moisture around 100% evapotranspiration (`100% ETo`) in sun-drenched, freely draining beds—using either freshwater irrigation in ordinary gardens[^farmacie-agretti] or brackish water up to moderate salinity[^frontiers-2022]—and avoid pairing agretti with glycophyte lettuce in closed hydroponic seawater tanks, which worsens EC escalation (to 16.3 dS/m) and fails to alleviate salt stress in lettuce.[^pmc9658283]

[^magrini-2021]: [Magrini et al. (2021) — Seed germination protocols in the genus Salsola (Flora Mediterranea 31)](https://herbmedit.org/storage/1530/FL31_299-304.pdf).
[^frontiers-2022]: [Bañuelos et al. (2022) — Salsola soda as selenium biofortification crop under high saline and boron growing conditions](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2022.996502/full).
[^rhs-agretti]: [RHS Plant Finder — Salsola soda (barilla plant / agretti)](https://www.rhs.org.uk/plants/161061/salsola-soda/details).
[^farmacie-agretti]: [Farmacie Isolde — Agretti (Salsola soda) Seed Viability & Sowing Guide](https://www.farmacieisolde.com/new-seeds/agretti).
[^pmc9921767]: [Accogli et al. (2023) — Edible Halophytes and Halo-Tolerant Species in Apulia Region](https://pmc.ncbi.nlm.nih.gov/articles/PMC9921767/).
[^pmc13415321]: [Vitasović-Kosić et al. (2026) — On the Use of Neglected Edible Plants Soda inermis Fourr. and Bunias erucago L. on the Adriatic Coast](https://pmc.ncbi.nlm.nih.gov/articles/PMC13415321/).
[^pmc9658283]: [Atzori et al. (2022) — Intercropping Lactuca sativa and Salsola soda in a Saline Hydroponic Medium](https://pmc.ncbi.nlm.nih.gov/articles/PMC9658283/).

---
type: Procedure
title: Establish Cape Gooseberry in Lean Well-Drained Soil
status: draft
sources:
  - id: morton_1987_cape_gooseberry
    title: 'Morton, J. 1987. Cape Gooseberry (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/cape_gooseberry.html
  - id: uaex_cape_gooseberry
    title: 'University of Arkansas Division of Agriculture: Physalis peruviana (Cape Gooseberry / Golden Berry)'
    resource: https://www.uaex.uada.edu/yard-garden/resource-library/plant-week/Physalis-peruviana-Cape-Gooseberry-Golden-Berry-Inca-Berry-01-12-2018.aspx
  - id: psu_ground_cherries
    title: 'Penn State Extension: Growing Ground Cherries'
    resource: https://extension.psu.edu/growing-ground-cherries
  - id: rhs_cape_gooseberry
    title: 'Royal Horticultural Society (RHS): Physalis peruviana'
    resource: https://www.rhs.org.uk/plants/87740/physalis-peruviana-f/details
  - id: nparks_cape_gooseberry
    title: 'NParks Singapore Flora & Fauna Web: Physalis peruviana L.'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/6/7/6742
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/cape-gooseberry.md
  claims:
    - id: cape-gooseberry-seed-vs-cutting
      kind: descriptive
      statement: 'Cape gooseberry propagates readily from cleaned seed (5,000 to 8,000 seeds per ounce, 150 to 300 seeds per fruit), whereas 1-year stem cuttings are used mainly to clone superior selections such as Golden Berry and achieved 37.7% rooting with hormone treatment in Morton-cited trials.'
      quantity:
        property: stem_cutting_rooting_rate
        value: 37.7
        unit: percent
        basis: hormone-treated 1-year stem cuttings vs untreated baseline
      evidence:
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Propagation'
        - source_id: uaex_cape_gooseberry
          relation: supports
          locator: 'Clones and seed count'
        - source_id: nparks_cape_gooseberry
          relation: supports
          locator: 'Propagation Method'
    - id: cape-gooseberry-frost-climate-zone
      kind: descriptive
      statement: 'Treat Physalis peruviana as a tender perennial in frost-free sites and USDA Zone 8+ where winter freezes stay mild (foliage/plants killed at -0.75 C / 30.5 F in South African orchard reports), or start early indoors and grow as an annual in cooler temperate zones.'
      quantity:
        property: lethal_frost_temperature
        value: -0.75
        unit: C
        basis: South African field kill threshold (30.5 F; minor frost survival varied in UK)
      evidence:
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Climate'
        - source_id: psu_ground_cherries
          relation: supports
          locator: 'Perennial vs annual climate note'
        - source_id: uaex_cape_gooseberry
          relation: supports
          locator: 'Hardiness / Season'
    - id: cape-gooseberry-regional-spacing
      kind: recommendation
      statement: 'Space plants generously compared with low ground cherries, following regional density benchmarks of 0.45 x 0.9 m in Indian beds or 0.6 to 0.9 m in wide 1.2 to 2.4 m South African orchard rows.'
      quantity:
        property: between_row_spacing
        min: 0.9
        max: 2.4
        unit: m
        basis: regional bed-to-orchard row spacing span (India 0.9 m vs South Africa 1.2-2.4 m)
      evidence:
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Culture'
        - source_id: rhs_cape_gooseberry
          relation: supports
          locator: 'Ultimate spread (1-1.5 m)'
---

Propagation, site selection, and field spacing for [Cape Gooseberry](../crops/cape-gooseberry.md).

## Site Selection and Soil Restraint

1. **Choose full sun with clean drainage—skip rich composted beds:** Site plantings in full sun on light, well-drained sandy or gravelly loam of moderate-to-low fertility[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry][^nparks_cape_gooseberry]. Do not amend with heavy manure or high-nitrogen fertilizer; rich alluvial soil grows rank `1.5–1.8 m` leafy bushes that flower poorly and fail to ripen orange fruit before autumn[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry].
2. **Avoid Solanaceae pest/disease carryover:** Do not plant right behind tomatoes, peppers, eggplants, annual [Ground cherry](../crops/ground-cherry.md), or potatoes (potatoes harbor shared viruses, flea beetles, and potato tuber moth)[^morton_1987_cape_gooseberry].
3. **Check frost risk:** <a id="cape-gooseberry-frost-climate-zone"></a>While sometimes perennial in mild USDA Zone `8+` sheltered microclimates and cool highlands, South African experience records plant death down to `-0.75 C` (`30.5 F`) (even though light UK freezes are occasionally survived)[^morton_1987_cape_gooseberry][^psu_ground_cherries][^uaex_cape_gooseberry]. Wait until night frost ends before setting out tender transplants.

## Propagation and Planting Steps

1. **Start seed early or root clonal cuttings:** <a id="cape-gooseberry-seed-vs-cutting"></a>
   - **By seed (`5,000–8,000` seeds/oz; `150–300` seeds/berry):** Start indoors `6–8` weeks before last spring frost in cooler temperate summers because *P. peruviana* takes longer to mature fruit than fast-ripening annual *P. pruinosa*[^psu_ground_cherries][^morton_1987_cape_gooseberry][^uaex_cape_gooseberry].
   - **By clonal cutting (for named selections like `'Golden Berry'`):** Take healthy `1`-year wood cuttings and treat bases with rooting hormone (Morton reports `37.7%` successful rooting with hormone treatment)[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry][^nparks_cape_gooseberry]. Never cut from mottled viral plants.
2. **Transplant at regional orchard clearance:** <a id="cape-gooseberry-regional-spacing"></a>Because bushes reach `0.9–1.8 m` (`3–6 ft`) tall and `1.0–1.5 m` wide[^uaex_cape_gooseberry][^rhs_cape_gooseberry], allocate significantly wider lanes than low sprawling [Ground cherry](../crops/ground-cherry.md). Keep regional density recommendations separate rather than averaging: set close managed Indian blocks at `0.45 m` in-row by `0.9 m` between rows (`1.5 x 3 ft`), or wide commercial orchard rows (South Africa) at `0.6–0.9 m` in-row by `1.2–2.4 m` (`4–8 ft`) between rows for air movement and easy dry picking[^morton_1987_cape_gooseberry].
3. **Water in without over-feeding:** Irrigate thoroughly at transplant to settle soil, then transition to moderate intermittent watering so roots forage deep rather than pushing lush water-shoots[^nparks_cape_gooseberry][^uaex_cape_gooseberry].

## Verification

- Transplants establish sturdy velvety shoots in lean drained beds without damp stem-collar rot or excess soft growth.
- Alley clearance (`0.9–2.4 m`) stays passable when spreading lateral limbs load with lantern husks.

[^morton_1987_cape_gooseberry]: https://hort.purdue.edu/newcrop/morton/cape_gooseberry.html
[^uaex_cape_gooseberry]: https://www.uaex.uada.edu/yard-garden/resource-library/plant-week/Physalis-peruviana-Cape-Gooseberry-Golden-Berry-Inca-Berry-01-12-2018.aspx
[^psu_ground_cherries]: https://extension.psu.edu/growing-ground-cherries
[^rhs_cape_gooseberry]: https://www.rhs.org.uk/plants/87740/physalis-peruviana-f/details
[^nparks_cape_gooseberry]: https://www.nparks.gov.sg/florafaunaweb/flora/6/7/6742

---
type: Procedure
title: 'Establish and Propagate Mulberry (Standard, Dwarf, and Container)'
status: draft
sources:
  - id: rhs_mulberry_grow
    title: 'RHS Grow Your Own: Mulberries'
    resource: https://www.rhs.org.uk/fruit/mulberries/grow-your-own
  - id: mofga_mulberry
    title: 'MOFGA: Grow Your Own Mulberries'
    resource: https://www.mofga.org/resources/mulberries/mulberries/
  - id: uconn_morus_alba
    title: 'University of Connecticut Plant Database: Morus alba'
    resource: https://plantdatabase.uconn.edu/detail.php?pid=291
  - id: ncsu_morus_alba
    title: 'NC State Extension Gardener Plant Toolbox: Morus alba'
    resource: https://plants.ces.ncsu.edu/plants/morus-alba/
  - id: purdue_morus_rubra
    title: 'Purdue Arboretum Explorer: Morus rubra'
    resource: https://www.arboretum.purdue.edu/explorer/plants/453/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: establish-mulberry-site-clearance
      kind: recommendation
      statement: Site fruiting mulberries in full sun and well-drained fertile soil at least 25 to 30 ft (7.5 to 9 m) apart and clear of sidewalks, patios, driveways, and parked vehicles so dropped dark berries do not stain hardscape.
      quantity:
        property: standard tree spacing
        unit: ft
        min: 25
        max: 30
      evidence:
        - source_id: mofga_mulberry
          relation: supports
          locator: Planting and Tending
        - source_id: uconn_morus_alba
          relation: supports
          locator: Liabilities and Fruit staining
    - id: establish-mulberry-year1-watering
      kind: recommendation
      statement: Build a soil watering basin and mulch at least 2 ft outward around the trunk to suppress turf competition, watering once weekly throughout the first year unless rainfall delivers at least 1 inch per week.
      quantity:
        property: minimum mulch radius
        unit: ft
        value: 2
      evidence:
        - source_id: mofga_mulberry
          relation: supports
          locator: Planting and Tending watering and mulching
    - id: establish-mulberry-container-charlotte-russe
      kind: recommendation
      statement: Plant compact cultivar 'Charlotte Russe' in pots at least 50 cm wide using soil-based compost (John Innes No. 3), feeding with high-potassium liquid fertilizer every two weeks from spring through late summer and top-dressing yearly.
      quantity:
        property: minimum container diameter
        unit: cm
        value: 50
      evidence:
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: Growing in containers and Feeding
    - id: establish-mulberry-species-check-native
      kind: recommendation
      statement: Avoid planting fertile Morus alba seedlings near remnant woodland stands of native Morus rubra because white mulberry naturalizes invasively and hybridizes with red mulberry; choose sterile clones, Morus nigra, Morus rubra, or compact cultivars instead.
      evidence:
        - source_id: ncsu_morus_alba
          relation: supports
          locator: Invasive and hybridization warning
        - source_id: uconn_morus_alba
          relation: supports
          locator: Habitat invasive note
        - source_id: purdue_morus_rubra
          relation: supports
          locator: Native red mulberry ecology context
    - id: establish-mulberry-vegetative-propagation
      kind: recommendation
      statement: Propagate named fruiting mulberries vegetatively via hardwood or softwood cuttings or grafting rather than seed so cultivar fruit traits and sex remain true.
      evidence:
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: Propagation hardwood cuttings
        - source_id: mofga_mulberry
          relation: supports
          locator: Selecting a Cultivar propagation
        - source_id: uconn_morus_alba
          relation: supports
          locator: Propagation cuttings
  relations:
    - predicate: applies_to
      target: /crops/mulberry.md
---

# Establish and Propagate Mulberry (Standard, Dwarf, and Container)

This procedure applies to [Mulberry](../crops/mulberry.md) across standard in-ground orchard trees, native *Morus rubra* conservation plantings, and compact dwarf container specimens.

## 1. Cultivar selection and ecological siting

- <a id="establish-mulberry-species-check-native"></a>Confirm site context before selecting *Morus alba*: white mulberry naturalizes via bird-dispersed seed, is flagged invasive in multiple North American jurisdictions, and hybridizes with native red mulberry (*Morus rubra*)[^ncsu_morus_alba][^uconn_morus_alba][^purdue_morus_rubra]. Use native *M. rubra*, tested hybrids (*'Illinois Everbearing'*), black mulberry (*M. nigra*), sterile fruitless landscape selections where fruit is unwanted, or compact container forms.
- <a id="establish-mulberry-site-clearance"></a>Choose a sheltered, sunny position with well-drained, fertile soil and zero standing water; space full-sized trees 25 to 30 ft (7.5 to 9 m) apart and well away from sidewalks, driveways, decks, and vehicles so ripe fallen berries and bird droppings do not permanently stain masonry or finishes[^mofga_mulberry][^uconn_morus_alba]. Note that mulberries leaf out late in spring, naturally helping developing flower buds evade late frosts[^mofga_mulberry].

## 2. Planting, watering, and container culture

1. **In-ground planting:** Excavate a wide, shallow hole, spread roots naturally, backfill topsoil around lower roots mixed lightly with 4–8 quarts of finished compost if soil is lean, settle with water to remove air pockets, and shape a shallow watering rim[^mofga_mulberry].
2. **Mulch and first-year moisture:** <a id="establish-mulberry-year1-watering"></a>Apply mulch at least 2 ft outward around the trunk (kept off the bark itself) and water weekly during year one whenever rainfall provides less than 1 inch per week[^mofga_mulberry]. Outdoors in fertile loam, established trees generally need little added fertilizer and overly lush growth risks brittle limbs[^mofga_mulberry].
3. **Compact patio culture:** <a id="establish-mulberry-container-charlotte-russe"></a>For patios or restricted yards, grow compact `'Charlotte Russe'` (maturing around 1.5 m) in containers at least 50 cm wide using soil-based compost (John Innes No. 3), where trees remain productive for 10 years or longer with spring top-dressing and biweekly high-potassium liquid feeds during the growing season[^rhs_mulberry_grow].

## 3. Propagation

<a id="establish-mulberry-vegetative-propagation"></a>Because mulberries vary in sex expression and seedling fruit quality, multiply named fruiting cultivars vegetatively by dormant hardwood cuttings or leafy softwood cuttings, or by grafting—not by open-pollinated seed[^rhs_mulberry_grow][^mofga_mulberry][^uconn_morus_alba].

## References

[^rhs_mulberry_grow]: RHS Grow Your Own: Mulberries, https://www.rhs.org.uk/fruit/mulberries/grow-your-own
[^mofga_mulberry]: MOFGA: Grow Your Own Mulberries, https://www.mofga.org/resources/mulberries/mulberries/
[^uconn_morus_alba]: University of Connecticut Plant Database: *Morus alba*, https://plantdatabase.uconn.edu/detail.php?pid=291
[^ncsu_morus_alba]: NC State Extension Gardener Plant Toolbox: *Morus alba*, https://plants.ces.ncsu.edu/plants/morus-alba/
[^purdue_morus_rubra]: Purdue Arboretum Explorer: *Morus rubra*, https://www.arboretum.purdue.edu/explorer/plants/453/

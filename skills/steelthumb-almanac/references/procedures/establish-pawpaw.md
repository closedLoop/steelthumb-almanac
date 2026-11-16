---
type: Procedure
title: 'Establish Pawpaw with Year 1-2 Shade Transition and Spring Planting'
status: draft
sources:
  - id: kysu_garden
    title: 'Kentucky State University / PawPaw Foundation: Pawpaws in the Garden'
    resource: https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/Pawpaws-in-the-Garden.pdf
  - id: kysu_organic
    title: 'Kentucky State University Extension: Organic Pawpaw Production'
    resource: https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/pawpaw_organicproduction_2019.pdf
  - id: purdue_pawpaw
    title: 'Purdue University Extension HO-220: Growing Pawpaws'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-220-w.html
  - id: cornell_pawpaw
    title: 'Cornell Small Farms / NCAT: Pawpaw - A Tropical Fruit for Temperate Climates'
    resource: https://smallfarms.cornell.edu/2018/01/pawpaw-a-tropical-fruit/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: establish-pawpaw-soil-ph-drainage
      kind: recommendation
      statement: Select a wind-sheltered, frost-pocket-free site with deep, fertile, well-drained soil at pH 5.5 to 7.0; pawpaws tolerate heavy loam only when free of standing waterlogging.
      quantity:
        property: target soil pH
        unit: pH
        min: 5.5
        max: 7.0
      evidence:
        - source_id: purdue_pawpaw
          relation: supports
          locator: Site, Soils, and Plant Habit
        - source_id: cornell_pawpaw
          relation: supports
          locator: Culture soil pH 5.5-7.0
        - source_id: kysu_garden
          relation: supports
          locator: Soil pH and drainage
    - id: establish-pawpaw-spring-container-planting
      kind: recommendation
      statement: "Plant container-grown grafted cultivars from deep taproot pots at spring budbreak (usually fruiting in 3 to 4 years, versus 5 to 7 years for seedlings) spaced 8 ft in-row and 12 to 18 ft between rows; avoid transplanting wild root suckers, which lack secondary roots and usually die."
      quantity:
        property: grafted tree time to bearing
        unit: yr
        min: 3
        max: 4
      evidence:
        - source_id: cornell_pawpaw
          relation: supports
          locator: Seedlings vs Grafted Trees 3-4 yr vs 5-7 yr
        - source_id: kysu_organic
          relation: supports
          locator: Spacing 8 x 12-18 ft and ~4 yr bearing
        - source_id: purdue_pawpaw
          relation: supports
          locator: Transplanting five rules
    - id: establish-pawpaw-shade-first-two-years
      kind: recommendation
      statement: Protect young seedlings and transplants from leaf scorch and sunscald for the first 1 to 2 years with ventilated shade cloth/frames or translucent tree shelters (for saplings up to 45 cm tall, opening or removing shelters if temperatures exceed 35°C), then remove shading for mature full-sun fruiting.
      quantity:
        property: young tree shade duration
        unit: yr
        min: 1
        max: 2
      evidence:
        - source_id: kysu_organic
          relation: supports
          locator: Tree-tubes <=45 cm and >35°C removal
        - source_id: purdue_pawpaw
          relation: supports
          locator: Transplanting and Site shade year 1-2
        - source_id: cornell_pawpaw
          relation: supports
          locator: Culture shade 1-2 seasons
        - source_id: kysu_garden
          relation: supports
          locator: Extreme seedling sun sensitivity
    - id: establish-pawpaw-mulch-shallow-roots
      kind: recommendation
      statement: Apply 6 to 8 inches of straw or wood-chip mulch (kept slightly off the trunk flare) to conserve moisture, keep the tree well watered year one, and never cultivate deeper than 4 inches around brittle shallow roots.
      quantity:
        property: surface mulch depth
        unit: in
        min: 6
        max: 8
      evidence:
        - source_id: kysu_organic
          relation: supports
          locator: 6-8 in mulch and <4 in cultivation
        - source_id: cornell_pawpaw
          relation: supports
          locator: Weed control mulch & vole resistance
    - id: establish-pawpaw-seed-stratification
      kind: recommendation
      statement: "If raising rootstocks from seed, clean fresh seeds immediately without ever drying or freezing them (either kills the embryo) and cold-stratify in slightly damp sphagnum or peat at 32 to 40°F (0 to 5°C) for 90 to 120 days before spring sowing at 75 to 85°F."
      quantity:
        property: seed cold stratification duration
        unit: d
        min: 90
        max: 120
      evidence:
        - source_id: purdue_pawpaw
          relation: supports
          locator: Propagation by Seed
        - source_id: kysu_garden
          relation: supports
          locator: Never-dry seed stratification
        - source_id: cornell_pawpaw
          relation: supports
          locator: Propagation seed and June chip-bud/grafting
  relations:
    - predicate: applies_to
      target: /crops/pawpaw.md
---

# Establish Pawpaw with Year 1-2 Shade Transition and Spring Planting

This procedure applies to [Pawpaw](../crops/pawpaw.md). Establishing pawpaws hinges on protecting fragile, brittle taproots at spring budbreak and bridging their native understory shade tolerance into full-sun fruiting maturity.

## 1. Site preparation and cultivar pairing

- <a id="establish-pawpaw-soil-ph-drainage"></a>Choose an elevated or well-drained site (avoid frost pockets) with deep, fertile loam at **pH 5.5 to 7.0** and wind protection for large, thin leaves[^purdue_pawpaw][^cornell_pawpaw][^kysu_garden].
- Pair **at least two genetically unrelated grafted clones** (for example `'KSU-Atwood'`, `'Sunflower'`, `'Overleese'`, `'Susquehanna'`, `'Potomac'`, or `'Shenandoah'`)[^kysu_organic]; seedlings remain unpredictable and wait 5–7 years to fruit, whereas grafted trees typically begin cropping in **3 to 4 years**[^cornell_pawpaw].

## 2. Spring budbreak planting and root handling

<a id="establish-pawpaw-spring-container-planting"></a>
1. **Plant in spring at budbreak:** Avoid fall or winter bare-root planting; transplant container-grown trees grown in deep taproot pots just as leaf buds swell in spring[^purdue_pawpaw][^cornell_pawpaw]. Do not try digging wild root suckers—shoots running off parent roots lack secondary feeder roots and fail after severing[^purdue_pawpaw][^kysu_garden].
2. **Space properly:** Set orchard rows at **8 ft in-row and 12 to 18 ft between rows** (or 8–15 ft apart in home plantings)[^kysu_organic][^cornell_pawpaw]. Keep any damaged root tips cool and moist; balance severe root loss by light top pruning[^purdue_pawpaw].
3. **Mulch deeply, cultivate shallowly:** <a id="establish-pawpaw-mulch-shallow-roots"></a>Irrigate consistently through year one and spread **6 to 8 inches of woodchip or straw mulch** around trees—voles attracted to mulch typically leave pawpaw bark alone due to natural acetogenins—while never tilling or cultivating deeper than 4 inches[^kysu_organic][^cornell_pawpaw].

## 3. First 1–2 year shade-to-sun transition

<a id="establish-pawpaw-shade-first-two-years"></a>Young pawpaw foliage bleaches and scorches under unfiltered midday sun[^kysu_garden][^purdue_pawpaw]:
- **Install temporary shade (Years 1–2):** Provide partial shade via ventilated cages draped with shade cloth/burlap or KSU-tested translucent polyethylene tree-tubes for young saplings <=45 cm tall[^kysu_organic][^purdue_pawpaw].
- **Watch heat buildup:** Ventilate or remove enclosed plastic tree-tubes whenever summer temperatures exceed **35°C (95°F)** so shoots do not cook inside stagnation[^kysu_organic].
- **Uncover to full sun:** Once root systems establish and stems toughen in year 2 or 3 (approaching 3–6 ft tall), remove shading completely because mature canopies need full sun to initiate flower buds reliably[^purdue_pawpaw][^cornell_pawpaw].

## 4. Seed stratification & rootstock grafting

<a id="establish-pawpaw-seed-stratification"></a>To raise rootstocks for grafting, wash seed from ripe fruit and **never let seed dry out or freeze**[^purdue_pawpaw][^cornell_pawpaw]. Store in faintly damp sphagnum or peat at **32–40°F (0–5°C) for 90 to 120 days**, then sow 1 inch deep into deep pots at 75–85°F; hypogeal shoots appear ~50–60 days after root emergence[^purdue_pawpaw]. Once stocks are growing actively in warm early June weather, propagate known cultivars via whip-and-tongue, cleft, bark inlay, or chip budding—skip T-budding and stem cuttings, which fail consistently[^purdue_pawpaw][^cornell_pawpaw].

## References

[^kysu_garden]: Kentucky State University / PawPaw Foundation: *Pawpaws in the Garden*, https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/Pawpaws-in-the-Garden.pdf
[^kysu_organic]: Kentucky State University Extension: *Organic Pawpaw Production* (2019), https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/pawpaw_organicproduction_2019.pdf
[^purdue_pawpaw]: Purdue University Extension HO-220: *Growing Pawpaws*, https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-220-w.html
[^cornell_pawpaw]: Cornell Small Farms / NCAT: *Pawpaw – A "Tropical" Fruit for Temperate Climates*, https://smallfarms.cornell.edu/2018/01/pawpaw-a-tropical-fruit/

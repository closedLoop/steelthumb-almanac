---
type: Procedure
title: Prune Jostaberry
description: 'Annual dormant renewal pruning for Ribes x nidigrolaria: preserving short fruiting spurs on 2- and 3-year wood (unlike blackcurrant), balancing 9 to 12 upright canes across 1/2/3-year cohorts, removing >=4-year canes, and avoiding blind heading cuts.'
status: draft
sources:
- id: ui_bul855
  title: 'University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West'
  resource: https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf
- id: csu_7005
  title: 'Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries'
  resource: https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/
- id: omafra_22_033
  title: 'OMAFRA (Publication 22-033) — Growing Currants and Gooseberries for Home Gardens'
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
- id: umass_diseases
  title: 'UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries: Diseases'
  resource: https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries/pest-management/diseases
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/jostaberry.md
  claims:
  - id: prn-jst-wood-age-split
    kind: descriptive
    statement: 'Jostaberry fruits predominantly on persistent short spurs along 2- and 3-year-old wood plus basal 1-year wood—grouping cleanly with gooseberry and red currant rather than blackcurrant''s 1-year-shoot cropping cycle.'
    evidence:
    - source_id: ui_bul855
      relation: supports
      locator: 'Explicit spur-age grouping of red currants, gooseberries, and jostaberries vs black currants'
    - source_id: csu_7005
      relation: supports
      locator: '2- and 3-year wood spur fruiting with minor basal 1-year production'
    - source_id: omafra_22_033
      relation: supports
      locator: 'Shared 3-year renewal structure across red currants and gooseberries vs blackcurrants'
  - id: prn-jst-nine-twelve-canes
    kind: recommendation
    statement: 'Prune dormant jostaberries in late winter to early spring (or post-leaf-drop fall) to leave 9 to 12 vigorous upright canes evenly distributed—3 to 4 each of 1-, 2-, and 3-year-old wood—cutting all canes 4 years or older flush at soil level.'
    quantity:
      property: retained-canes-per-mature-bush
      unit: count
      min: 9
      max: 12
    applicability:
      conditions: 'Mature dormant jostaberry bushes starting Year 4'
    evidence:
    - source_id: ui_bul855
      relation: supports
      locator: '9-12 canes total (3-4 each of 1-, 2-, and 3-yr wood), removing >=4-yr canes cleanly at ground'
    - source_id: csu_7005
      relation: supports
      locator: 'March renewal pruning retaining 3 canes each of 1-, 2-, and 3-year wood'
  - id: prn-jst-no-routine-heading
    kind: recommendation
    statement: 'Do not routinely shorten or shear healthy jostaberry cane tips (cut to a clean outward bud or side branch only when removing damaged or blighted ends) and strip low horizontal canes touching the soil.'
    evidence:
    - source_id: ui_bul855
      relation: supports
      locator: 'Avoid indiscriminate heading back; flush cuts for ground-dragging or crowded shoots'
    - source_id: umass_diseases
      relation: supports
      locator: 'Removing weak, shaded, and low growth boosts canopy drying against fungal spores'
---

# Prune Jostaberry

Thornless 1-to-3-year cane renewal pruning linked to the [jostaberry crop profile](../crops/jostaberry.md). Compare carefully with [prune gooseberry](./prune-gooseberry.md) (`same spur wood schedule, but skip cordons`) and avoid applying [blackcurrant](../crops/blackcurrant.md)'s severe >2-year removal rules.

## 1. Know Why Jostaberry Differs from Blackcurrant

<a id="prn-jst-wood-age-split"></a>Even though jostaberry carries strong vigor and dark berries inherited from its blackcurrant parent, its **fruiting wood follows the gooseberry/redcurrant pattern**: most flowers and clusters develop along **short fruiting spurs on 2- and 3-year-old wood plus the base of 1-year shoots** (`rather than mostly along 1-year stems like blackcurrant`)[^ui_bul855][^csu_7005][^omafra_22_033]. Treating jostaberry like blackcurrant by hacking out 3-year canes slices away prime fruiting spurs and depresses yields[^ui_bul855].

## 2. Dormant Seasonal Timing & 9–12 Cane Formula

Prune once bushes go completely dormant—**March / late winter–early spring** right before early budbreak (`CSU 7.005`, `UI BUL 855`), or **in late fall after complete leaf drop** where improved winter airflow helps suppress wet-season foliar diseases (`UI BUL 855`)[^ui_bul855][^csu_7005]. Remember jostaberry stems are **100% thornless**, letting you trace basal bark colors cleanly by hand without gauntlets!

<a id="prn-jst-nine-twelve-canes"></a>Follow this steady four-year cohort build:

1. **Year 1 (`after fall/spring planting`):** strip broken shoots and thin overcrowded spindly wisps, keeping **`3–4` sturdy upright basal shoots** to establish root vigor[^ui_bul855][^csu_7005].
2. **Years 2 & 3:** add **`3–4` healthy vigorous new Year-1 canes** each dormant season while keeping clean open spacing (`eliminating weak ground-sprawling twigs`)[^ui_bul855].
3. **Year 4+ (`mature perpetual renewal`):** count outward from oldest bark to newest shoots and stabilize the bush at **`9–12` strong upright canes total (`3–4` each of 1-year pale tan canes, 2-year light brown branched canes, and 3-year darker spurred canes)**[^ui_bul855][^csu_7005]. Saw **all `≥4-year-old` thick dark peeling canes right down to ground level (`no tall stubs!`)** so sunlight floods replacement shoots[^ui_bul855].

## 3. Keep Centers Open & Avoid Routine Tipping

<a id="prn-jst-no-routine-heading"></a>- **Do NOT shear or routinely head back healthy vertical canes:** shortening vigorous shoots induces dense broom-like non-fruiting side sprouts and trims fruitful spur-forming wood (`only tip-cut frost-killed, borer-tunneled, or broken tips straight back to an outward bud or healthy side branch`)[^ui_bul855].
- **Clear floor-touching arches and crowded interior stems:** remove any low sweeping branches lying close to mulch (`stops slug/soil splash and foliar fungal humidity`) plus thin tangled center shoots so wind dries morning dew swiftly across broad leaves[^ui_bul855][^umass_diseases]. Remove and destroy blighted dead twigs outside the bed if blister rust or anthracnose appeared that season[^umass_diseases].

[^ui_bul855]: [University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West](https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf).
[^csu_7005]: [Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries](https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/).
[^omafra_22_033]: [OMAFRA (Publication 22-033) — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).
[^umass_diseases]: [UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries: Diseases](https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries/pest-management/diseases).

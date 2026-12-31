---
type: Guide
title: Interpret Polish aronia nitrogen rate units
description: Distinguish nutrient mass, fertilized area and age before selecting a local nitrogen plan.
status: draft
sources:
- id: poland-ip-2023
  title: IO-PIB, edited by Paweł Wójcik — Metodyka Integrowanej Produkcji Aronii, third revised edition,
    January 2023
  resource: https://iprcert.pl/img/content/gFcCiTVX7XnHw5M/metodyka-integrowanej-produkcji-aronia.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: area-basis
    kind: descriptive
    statement: Table 4 expresses first-two-year rates in g N/m² and later rates in kg N/ha, both per fertilized
      area.
    applicability:
      conditions: January 2023 Polish ground-plantation guidance; Table 4 assumes herbicide- or mechanically-maintained
        bare soil in row strips or across the planting.
    evidence:
    - source_id: poland-ip-2023
      relation: supports
      locator: Table 4, printed page 17, age rows and footnotes ** and ***
  - id: zero-category
    kind: descriptive
    statement: Table 4 gives zero N in both age groups at 2.6–3.5% soil organic matter.
    applicability:
      conditions: January 2023 Polish ground-plantation guidance; Table 4 assumes herbicide- or mechanically-maintained
        bare soil in row strips or across the planting.
    evidence:
    - source_id: poland-ip-2023
      relation: supports
      locator: Table 4, printed page 17, rightmost column
  - id: indicative
    kind: descriptive
    statement: The nitrogen rates are indicative and require checking against plant vigour.
    applicability:
      conditions: January 2023 Polish ground-plantation guidance; Table 4 assumes herbicide- or mechanically-maintained
        bare soil in row strips or across the planting.
    evidence:
    - source_id: poland-ip-2023
      relation: supports
      locator: II.1.3, printed page 11
---

# Interpret Polish aronia nitrogen rate units

Use this interpretation aid when discussing a soil-grown aronia nutrient plan with a local laboratory or adviser. It does not select a fertilizer product or an application rate for your planting.

<a id="area-basis"></a>
Table 4 expresses first-two-year rates in g N/m² and later rates in kg N/ha, both per fertilized area.[^poland-ip-2023]

<a id="zero-category"></a>
Table 4 gives zero N in both age groups at 2.6–3.5% soil organic matter.[^poland-ip-2023]

<a id="indicative"></a>
The nitrogen rates are indicative and require checking against plant vigour.[^poland-ip-2023]

The table assumes bare soil maintained mechanically or with herbicide, either along rows or throughout the planting.[^poland-ip-2023] This describes the source context; it is not a pesticide recommendation.

## Check the denominator before calculating

Editorial dimensional check: 1 kg/ha = 0.1 g/m². Draw the actual fertilized strips and calculate their combined area. Do not substitute the whole plot area where only strips receive the material. Nutrient mass and fertilizer-product mass are different quantities.

Synthetic arithmetic example, **not an aronia rate recommendation**: if an adviser selected 10 kg N/ha for 20 m² of fertilized area, the nutrient amount would be 20 g N. A hypothetical product containing 10% N by mass would supply that amount in 200 g of product. This verifies units only; it establishes neither product suitability nor nutrient need.

## Resolve missing inputs before applying

Record planting age, managed ground cover, soil report and method, organic-matter reporting basis, actual treated area, prior nutrient inputs and plant condition. The zero category above is a conditional table entry, not a universal instruction to withhold N. Do not extrapolate beyond the published organic-matter classes or assign measurements falling between printed class boundaries without laboratory interpretation. Organic matter and organic carbon are not interchangeable report fields.

A complete application plan still needs a locally interpreted nutrient requirement, compatible product and label, timing, placement and monitoring. This guide does not supply those decisions or extend the table to pots, hydroponics, aquaponics or aeroponics. Other regional trial rates in the collection are separate evidence, not interchangeable defaults.

For a new ground planting, start with [preplant sampling](../procedures/sample-preplant-aronia-soil-poland.md). Existing plantings require their own sampling plan. See [establishment](../procedures/establish-aronia.md), [crop navigation](../crops/aronia.md) and [source inspection](../sources/aronia-polish-establishment-research.md).

[^poland-ip-2023]: [IO-PIB, edited by Paweł Wójcik — Metodyka Integrowanej Produkcji Aronii, third revised edition, January 2023](https://iprcert.pl/img/content/gFcCiTVX7XnHw5M/metodyka-integrowanej-produkcji-aronia.pdf).

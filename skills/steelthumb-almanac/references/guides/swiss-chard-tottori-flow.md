---
type: Guide
title: Swiss chard circulation evidence from Tottori
description: A scoped greenhouse methods reference with unresolved recipe and operational details.
status: draft
sources:
- id: baiyin-chard-flow-2021
  title: Baiyin et al. (2021) — Effect of the Flow Rate on Plant Growth and Flow Visualization of Nutrient
    Solution in Hydroponics
  resource: https://www.mdpi.com/2311-7524/7/8/225
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: descriptive
    statement: The Tottori greenhouse experiment used Seiyou Shirokuki Swiss chard in November 2020.
    applicability:
      conditions: Seiyou Shirokuki in the 2020 Tottori greenhouse experiment; methods documentation, not
        a general hydroponic prescription.
    evidence:
    - source_id: baiyin-chard-flow-2021
      relation: supports
      locator: Section 2.1
  - id: nursery
    kind: descriptive
    statement: Seeds germinated in moist vermiculite; after one week, seedlings spent seven days in 30
      L of quarter-strength OTA fertilizer A, pH 6.5 and EC 0.62 mS/cm, without flow.
    applicability:
      conditions: Seiyou Shirokuki in the 2020 Tottori greenhouse experiment; methods documentation, not
        a general hydroponic prescription.
    evidence:
    - source_id: baiyin-chard-flow-2021
      relation: supports
      locator: Section 2.1, nursery paragraph
  - id: geometry
    kind: descriptive
    statement: Treatment containers measured 620 × 375 × 195 mm (length × width × height), with 18 mm
      inlet and outlet diameters.
    applicability:
      conditions: Seiyou Shirokuki in the 2020 Tottori greenhouse experiment; methods documentation, not
        a general hydroponic prescription.
    evidence:
    - source_id: baiyin-chard-flow-2021
      relation: supports
      locator: Figure 2 caption
  - id: flow
    kind: descriptive
    statement: The tested circulation rates were 0, 2, 4, 6 and 8 L/min, monitored with a flowmeter for
      each container.
    applicability:
      conditions: Seiyou Shirokuki in the 2020 Tottori greenhouse experiment; methods documentation, not
        a general hydroponic prescription.
    evidence:
    - source_id: baiyin-chard-flow-2021
      relation: supports
      locator: Section 2.1, pump and flowmeter description
  - id: solution
    kind: descriptive
    statement: Each treatment container held four plants and 40 L of half-strength OTA fertilizer A, pH
      6.5 and EC 1.32 mS/cm.
    applicability:
      conditions: Seiyou Shirokuki in the 2020 Tottori greenhouse experiment; methods documentation, not
        a general hydroponic prescription.
    evidence:
    - source_id: baiyin-chard-flow-2021
      relation: supports
      locator: Section 2.1, treatment establishment paragraph
  - id: renewal
    kind: descriptive
    statement: The researchers replaced nutrient solution every ten days and harvested after a reported
      twenty days under the flow treatments.
    applicability:
      conditions: Seiyou Shirokuki in the 2020 Tottori greenhouse experiment; methods documentation, not
        a general hydroponic prescription.
    evidence:
    - source_id: baiyin-chard-flow-2021
      relation: supports
      locator: Section 2.1, treatment maintenance and harvest paragraph
---

# Swiss chard circulation evidence from Tottori

This guide helps evaluate a published circulating-container design for [Swiss chard](../crops/swiss-chard.md). It does not supply a complete home operating procedure or a transferable optimum.

## Documented methods

<a id="material"></a>
The Tottori greenhouse experiment used Seiyou Shirokuki Swiss chard in November 2020.[^baiyin-chard-flow-2021]

<a id="nursery"></a>
Seeds germinated in moist vermiculite; after one week, seedlings spent seven days in 30 L of quarter-strength OTA fertilizer A, pH 6.5 and EC 0.62 mS/cm, without flow.[^baiyin-chard-flow-2021]

<a id="geometry"></a>
Treatment containers measured 620 × 375 × 195 mm (length × width × height), with 18 mm inlet and outlet diameters.[^baiyin-chard-flow-2021]

<a id="flow"></a>
The tested circulation rates were 0, 2, 4, 6 and 8 L/min, monitored with a flowmeter for each container.[^baiyin-chard-flow-2021]

<a id="solution"></a>
Each treatment container held four plants and 40 L of half-strength OTA fertilizer A, pH 6.5 and EC 1.32 mS/cm.[^baiyin-chard-flow-2021]

<a id="renewal"></a>
The researchers replaced nutrient solution every ten days and harvested after a reported twenty days under the flow treatments.[^baiyin-chard-flow-2021]

## Applying the evidence

Keep nursery and treatment concentrations separate. EC does not identify a nutrient formula; the named standard and product versions must be resolved before mixing. Container height is not measured solution depth, and four plants per container does not specify all support dimensions. A pump’s rated capacity is not the measured flow through the installed circuit.

Do not transplant these settings to Fordhook Giant, a long channel, vertical tower, fish-connected system or mist chamber without documenting that change. Establish local water quality, root support, circulation, oxygen and temperature monitoring, nutrient composition and a recovery plan before using this as design input.

| Decision still needed | Evidence to obtain |
| --- | --- |
| Nutrient preparation | Inspect the original composition table and cited formulation; match product revision, water analysis and mixing basis. |
| Seedling establishment | Seed-lot depth, emergence conditions and transfer readiness; the reported calendar is not a readiness test. |
| Hydraulics | Confirm operating depth, fittings, circuit volume, plant support and measured flow under root growth. |
| Environment and maintenance | Inspect original climate data; define monitoring, top-up and interventions between replacements. |
| Harvest and reset | Define edible-leaf readiness, handling, repeat-cut suitability and cleaning; experimental destructive harvest is not a repeat-harvest protocol. |
| Performance | Inspect result figures and supplementary numerical data before claiming benefit or selecting a preferred rate. |

[Source scope and experiment separation](../sources/swiss-chard-tottori-flow-research.md).

[^baiyin-chard-flow-2021]: [Baiyin et al. (2021) — Effect of the Flow Rate on Plant Growth and Flow Visualization of Nutrient Solution in Hydroponics](https://www.mdpi.com/2311-7524/7/8/225).

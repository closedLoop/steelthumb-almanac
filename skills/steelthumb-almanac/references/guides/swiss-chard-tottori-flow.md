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
- id: baiyin-flow-supplement
  title: Baiyin et al. (2021) — supplementary archive, Supplymentary.pdf, Table S1
  resource: https://mdpi-res.com/horticulturae/horticulturae-07-00225/article_deploy/horticulturae-07-00225-s001.zip
- id: oat-house-manufacturer
  title: OAT Agrio — OAT House fertilizer series, manufacturer product tables; inspected 1 January 2027
  resource: https://www.oat-agrio.co.jp/product/oatハウス肥料シリーズ/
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
  - id: standard-composition
    kind: descriptive
    statement: 'Table 1 reports standard OTA fertilizer A in ppm: T-N 260, P₂O₅ 120, K₂O 405, CaO 230,
      MgO 60, MnO 1.5, B₂O₃ 1.5, Fe 2.7, Cu 0.03, Zn 0.09 and Mo 0.03.'
    applicability:
      conditions: Original Tottori Seiyou Shirokuki apparatus; standard composition precedes the reported
        nursery and treatment dilutions.
    evidence:
    - source_id: baiyin-chard-flow-2021
      relation: supports
      locator: Table 1, standard solution; rendered PDF page 3
  - id: support-layout
    kind: descriptive
    statement: Figure 2 shows four 25 mm planting holes arranged with 130 mm between centers in both directions.
    applicability:
      conditions: Original Tottori Seiyou Shirokuki apparatus; standard composition precedes the reported
        nursery and treatment dilutions.
    evidence:
    - source_id: baiyin-chard-flow-2021
      relation: supports
      locator: Figure 2a, rendered PDF page 3
  - id: whole-plant-comparison
    kind: descriptive
    statement: Recalculation of Table S1 gives mean whole-plant fresh weights of 10.977 g/plant at 0 L/min
      and 12.276 g/plant at 6 L/min, approximately 11.8% higher at 6 L/min.
    applicability:
      conditions: Arithmetic means of three reported container-replicate values per treatment in the Tottori
        experiment; whole-plant endpoint includes roots.
    evidence:
    - source_id: baiyin-flow-supplement
      relation: supports
      locator: Supplymentary.pdf page 1, Table S1, Whole Plant fresh-weight column, rows 0-1 through 0-3
        and 6-1 through 6-3
    - source_id: baiyin-chard-flow-2021
      relation: supports
      locator: Sections 2.3 and 3.1; published 11.8% comparison
  - id: manufacturer-base
    kind: descriptive
    statement: OAT Agrio’s standard A formulation lists 1,500 g OAT House No. 1 and 1,000 g OAT House
      No. 2 per 1,000 L.
    applicability:
      conditions: Manufacturer product instructions inspected in 2027, not a dated record of the 2020
        chard experiment or a general-purpose fertilizer recipe.
    evidence:
    - source_id: oat-house-manufacturer
      relation: supports
      locator: 標準培養液の調製方法と特長, g/1000 L table, A column
  - id: manufacturer-low-ec
    kind: descriptive
    statement: For nutrient solutions used at EC 1.3 dS/m or below, the manufacturer’s table note specifies
      approximately 20–30 g OAT House No. 5 per 1,000 L.
    applicability:
      conditions: Manufacturer product instructions inspected in 2027, not a dated record of the 2020
        chard experiment or a general-purpose fertilizer recipe.
    evidence:
    - source_id: oat-house-manufacturer
      relation: supports
      locator: 備考 below standard formulation table
  - id: manufacturer-ec-basis
    kind: descriptive
    statement: The manufacturer reports standard A-formula EC as 2.6 dS/m, measured using tap water of
      EC 0.11 dS/m at 25°C.
    applicability:
      conditions: Manufacturer product instructions inspected in 2027, not a dated record of the 2020
        chard experiment or a general-purpose fertilizer recipe.
    evidence:
    - source_id: oat-house-manufacturer
      relation: supports
      locator: 標準培養液の濃度, A column and EC measurement note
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



## Inspected composition and support details

<a id="standard-composition"></a>
Table 1 reports standard OTA fertilizer A in ppm: T-N 260, P₂O₅ 120, K₂O 405, CaO 230, MgO 60, MnO 1.5, B₂O₃ 1.5, Fe 2.7, Cu 0.03, Zn 0.09 and Mo 0.03.[^baiyin-chard-flow-2021]

<a id="support-layout"></a>
Figure 2 shows four 25 mm planting holes arranged with 130 mm between centers in both directions.[^baiyin-chard-flow-2021]

Keep the table’s labels intact: oxide-labelled values are not elemental P, K, Ca, Mg, Mn or B concentrations. This standard table is not the half-strength treatment solution or a mass-of-product mixing recipe. Obtain the cited formulation and product analysis before making conversions or preparing stock solutions. Hole diameter does not establish support material or secure root placement.

## Limited outcome comparison

<a id="whole-plant-comparison"></a>
Recalculation of Table S1 gives mean whole-plant fresh weights of 10.977 g/plant at 0 L/min and 12.276 g/plant at 6 L/min, approximately 11.8% higher at 6 L/min.[^baiyin-flow-supplement][^baiyin-chard-flow-2021]

This arithmetic check is not a new statistical test. It does not establish a preferred rate for another system, repeated harvest, marketable shoot yield, or an economic return. The plant count within a container is not the independent replicate count.

## Manufacturer formulation follow-up

<a id="manufacturer-base"></a>
OAT Agrio’s standard A formulation lists 1,500 g OAT House No. 1 and 1,000 g OAT House No. 2 per 1,000 L.[^oat-house-manufacturer]

<a id="manufacturer-low-ec"></a>
For nutrient solutions used at EC 1.3 dS/m or below, the manufacturer’s table note specifies approximately 20–30 g OAT House No. 5 per 1,000 L.[^oat-house-manufacturer]

<a id="manufacturer-ec-basis"></a>
The manufacturer reports standard A-formula EC as 2.6 dS/m, measured using tap water of EC 0.11 dS/m at 25°C.[^oat-house-manufacturer]

These are product-specific reference quantities, not evidence of the exact masses used in the study. The experiment reports quarter- and half-strength A solution but does not report adding No. 5. Resolve that difference before claiming replication; adding it would change the documented formulation. Do not substitute Amino House, S1 or another product merely because its name resembles No. 1.

The manufacturer lists concentrated stocks separately from working solutions. This guide does not provide a concentrate preparation procedure. Match the actual product label, dilution basis, water analysis and calibrated measurements before preparing a working solution. The quoted EC is conditional on source water and temperature, not a universal mass-to-EC conversion.

## Applying the evidence

Keep nursery and treatment concentrations separate. EC does not identify a nutrient formula; the named standard and product versions must be resolved before mixing. Container height is not measured solution depth, and four plants per container does not specify all support dimensions. A pump’s rated capacity is not the measured flow through the installed circuit.

Do not transplant these settings to Fordhook Giant, a long channel, vertical tower, fish-connected system or mist chamber without documenting that change. Establish local water quality, root support, circulation, oxygen and temperature monitoring, nutrient composition and a recovery plan before using this as design input.

| Decision still needed | Evidence to obtain |
| --- | --- |
| Nutrient preparation | Manufacturer A-formula quantities are inspected; resolve historical product equivalence, No. 5 addition, water analysis and actual preparation/dilution steps. |
| Seedling establishment | Seed-lot depth, emergence conditions and transfer readiness; the reported calendar is not a readiness test. |
| Hydraulics | Confirm operating depth, fittings, circuit volume, plant support and measured flow under root growth. |
| Environment and maintenance | Figure 1 is inspected as observations; obtain numerical climate records and define monitoring, top-up and interventions between replacements. |
| Harvest and reset | Define edible-leaf readiness, handling, repeat-cut suitability and cleaning; experimental destructive harvest is not a repeat-harvest protocol. |
| Performance | One whole-plant contrast is checked; inspect remaining outcomes and statistics before selecting a rate or claiming shoot-yield benefit. |

[Source scope and experiment separation](../sources/swiss-chard-tottori-flow-research.md).

[^baiyin-chard-flow-2021]: [Baiyin et al. (2021) — Effect of the Flow Rate on Plant Growth and Flow Visualization of Nutrient Solution in Hydroponics](https://www.mdpi.com/2311-7524/7/8/225).

[^baiyin-flow-supplement]: [Baiyin et al. (2021) — supplementary archive, Supplymentary.pdf, Table S1](https://mdpi-res.com/horticulturae/horticulturae-07-00225/article_deploy/horticulturae-07-00225-s001.zip).

[^oat-house-manufacturer]: [OAT Agrio — OAT House fertilizer series, manufacturer product tables; inspected 1 January 2027](https://www.oat-agrio.co.jp/product/oatハウス肥料シリーズ/).

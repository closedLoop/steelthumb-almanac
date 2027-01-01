---
type: Guide
title: 'Malabar spinach: indoor NFT evidence and operating gaps'
description: Reported nutrient-concentration methods, mixed-crop reservoir scope and an unresolved light
  calculation.
status: draft
sources:
- id: subedi-nft-ec2026
  title: Subedi et al. — Growth, Nutrient Accumulation, and Harvest Quality of Four Leafy Crops Supplied
    with Two Nutrient Solution Concentrations in Recirculating Indoor Hydroponics (2026)
  resource: https://doi.org/10.1007/s42729-026-03750-3
- id: subedi-nft-ec2026-supp
  title: Subedi et al. (2026) — Supplementary Material 1
  resource: https://static-content.springer.com/esm/art%3A10.1007%2Fs42729-026-03750-3/MediaObjects/42729_2026_3750_MOESM1_ESM.docx
- id: subedi-thesis2025
  title: Puja Subedi — Optimization of nutrient solution management for leafy greens production in recirculating
    hydroponic systems under controlled environments (MS thesis, Kansas State University, 2025)
  resource: https://hdl.handle.net/2097/45220
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: scope
    kind: descriptive
    statement: The Olathe indoor experiment included Basella alba ‘Rubra’ in two 2024 trials.
    applicability:
      conditions: Olathe indoor mixed-species recirculating NFT experiment, August–October 2024, published
        December 2026. Reported methods, not a home protocol or optimum.
    evidence:
    - source_id: subedi-nft-ec2026
      relation: supports
      locator: Section 2.1
  - id: nursery
    kind: descriptive
    statement: Seedlings in Horticubes were transplanted 14–15 days after sowing; nursery lighting was
      16 hours daily at DLI 10 mol/m²/day.
    applicability:
      conditions: Olathe indoor mixed-species recirculating NFT experiment, August–October 2024, published
        December 2026. Reported methods, not a home protocol or optimum.
    evidence:
    - source_id: subedi-nft-ec2026
      relation: supports
      locator: Section 2.1, nursery paragraph
  - id: layout
    kind: descriptive
    statement: 'Each recirculating NFT unit held 32 plants: eight per species across four channel levels,
      sharing a 20 L reservoir.'
    applicability:
      conditions: Olathe indoor mixed-species recirculating NFT experiment, August–October 2024, published
        December 2026. Reported methods, not a home protocol or optimum.
    evidence:
    - source_id: subedi-nft-ec2026-supp
      relation: supports
      locator: Figure S1 and caption
  - id: ec
    kind: descriptive
    statement: Target EC treatments were 1.8 and 3.6 mS/cm, with ±0.05 mS/cm tolerance.
    applicability:
      conditions: Olathe indoor mixed-species recirculating NFT experiment, August–October 2024, published
        December 2026. Reported methods, not a home protocol or optimum.
    evidence:
    - source_id: subedi-nft-ec2026
      relation: supports
      locator: Section 2.2
  - id: stock
    kind: descriptive
    statement: Stock A contained 97.5 g/L Hydro-Grow Leafy Green fertilizer; Stock B contained 75 g/L
      calcium nitrate. Equal volumes were dosed into the reservoir.
    applicability:
      conditions: Olathe indoor mixed-species recirculating NFT experiment, August–October 2024, published
        December 2026. Reported methods, not a home protocol or optimum.
    evidence:
    - source_id: subedi-nft-ec2026
      relation: supports
      locator: Section 2.2 and Table 1
  - id: light
    kind: descriptive
    statement: Reported production lighting was 230 µmol/m²/s PPFD for 16 hours daily, alongside DLI 14.4
      mol/m²/day.
    applicability:
      conditions: Olathe indoor mixed-species recirculating NFT experiment, August–October 2024, published
        December 2026. Reported methods, not a home protocol or optimum.
    evidence:
    - source_id: subedi-nft-ec2026
      relation: supports
      locator: Section 2.1, environmental setpoints
  - id: harvest
    kind: descriptive
    statement: Experimental harvest occurred 27 days after transplanting.
    applicability:
      conditions: Olathe indoor mixed-species recirculating NFT experiment, August–October 2024, published
        December 2026. Reported methods, not a home protocol or optimum.
    evidence:
    - source_id: subedi-nft-ec2026
      relation: supports
      locator: Section 2.3
  - id: thesis-pump
    kind: descriptive
    statement: The thesis indoor method specifies a pump rated at 0.88 gpm with a 30 L tank holding 20
      L of solution.
    applicability:
      conditions: Subedi 2025 thesis Chapter 3 indoor experiment; pump rating is not measured delivered
        flow.
    evidence:
    - source_id: subedi-thesis2025
      relation: supports
      locator: Section 3.2.1, printed p. 104 / PDF p. 121
  - id: thesis-ph
    kind: descriptive
    statement: The thesis indoor method reports working-solution pH of 5.8–5.9.
    applicability:
      conditions: Subedi 2025 thesis Chapter 3 indoor experiment; separate from source-water pH and from
        Chapter 2 greenhouse protocol.
    evidence:
    - source_id: subedi-thesis2025
      relation: supports
      locator: Section 3.2.2, printed p. 105 / PDF p. 122
---

# Malabar spinach: indoor NFT evidence and operating gaps

Use this guide to assess the evidence for indoor [Malabar spinach](../crops/malabar-spinach.md), and identify the inputs still needed before designing a system. It records a concentration-comparison experiment; it does not establish an optimum or an executable home NFT recipe. Keep it separate from the [Taiwan soil cutting task](../procedures/plant-malabar-spinach-cuttings-taiwan.md) and [Singapore planter task](../procedures/plant-malabar-spinach-cuttings-singapore.md).

## Study boundaries

<a id="scope"></a>
The Olathe indoor experiment included Basella alba ‘Rubra’ in two 2024 trials.[^subedi-nft-ec2026]

<a id="nursery"></a>
Seedlings in Horticubes were transplanted 14–15 days after sowing; nursery lighting was 16 hours daily at DLI 10 mol/m²/day.[^subedi-nft-ec2026]

<a id="layout"></a>
Each recirculating NFT unit held 32 plants: eight per species across four channel levels, sharing a 20 L reservoir.[^subedi-nft-ec2026-supp]

The reservoir belongs to the whole mixed crop. Do not treat its volume as a per-Malabar-plant dose, substitute a single-species planting without declaring an adaptation, or count plants sharing it as independent treatment replicates. The paper's layout and supplementary schematic are the place to inspect arrangement before attempting replication.

## Nutrient treatments

<a id="ec"></a>
Target EC treatments were 1.8 and 3.6 mS/cm, with ±0.05 mS/cm tolerance.[^subedi-nft-ec2026]

<a id="stock"></a>
Stock A contained 97.5 g/L Hydro-Grow Leafy Green fertilizer; Stock B contained 75 g/L calcium nitrate. Equal volumes were dosed into the reservoir.[^subedi-nft-ec2026]

These are stock concentrations, not grams per litre of root solution. Matching EC alone is not a complete ingredient specification. Before mixing, obtain the exact fertilizer analyses, water analysis, initial dilution and replenishment instructions from the source authors and applicable product documentation. Table 1 describes the reported products; do not silently replace them with a similarly named current blend. Table 2 reports whole-cycle additions, not a single initial dose.[^subedi-nft-ec2026]

## Light consistency check

<a id="light"></a>
Reported production lighting was 230 µmol/m²/s PPFD for 16 hours daily, alongside DLI 14.4 mol/m²/day.[^subedi-nft-ec2026]

Editorial dimensional check: constant PPFD × light-period seconds ÷ 1,000,000 gives daily moles. Here `230 × 16 × 3600 / 1,000,000 = 13.248 mol/m²/day`, which differs from the printed DLI. This arithmetic identifies a clarification needed; it does not establish which reported value is wrong or what the plants actually received. Ask for logged light measurements, location and integration method before selecting a setpoint. Do not silently change either figure.

## Thesis follow-up: additional indoor inputs

<a id="thesis-pump"></a>
The thesis indoor method specifies a pump rated at 0.88 gpm with a 30 L tank holding 20 L of solution.[^subedi-thesis2025]

<a id="thesis-ph"></a>
The thesis indoor method reports working-solution pH of 5.8–5.9.[^subedi-thesis2025]

These facts come from Chapter 3 of the original thesis, not an inference from the greenhouse study. The [source comparison](../sources/malabar-spinach-thesis-research.md) preserves version and unit differences. The pump rating does not supply measured channel flow or duty cycle; the pH range does not supply a home correction dose. The thesis repeats the unresolved light figures above. It describes monitoring three times weekly and pH adjustment daily; retain both statements pending clarification of the actual measurement schedule.[^subedi-thesis2025]

## Harvest and unresolved operating inputs

<a id="harvest"></a>
Experimental harvest occurred 27 days after transplanting.[^subedi-nft-ec2026]

That is an experimental sampling endpoint, not a universal maturity promise or a repeated shoot-cut interval. Keep [household picking](../procedures/harvest-malabar-spinach.md) and [food preparation](../procedures/stir-fry-malabar-spinach.md) in their declared contexts.

| Decision before a home trial | Evidence still needed / next action |
| --- | --- |
| Nursery | Obtain sowing depth, early nutrient supply, root placement and readiness criteria appropriate to the actual seed lot. |
| Hydraulic setup | Obtain channel internal geometry and slope, pump duty, delivered flow, operating water level and failure response from the authors or equipment documentation. A schematic flow arrow is insufficient. |
| Solution control | The thesis now supplies a working-pH range; resolve its monitoring/adjustment schedule and obtain the correction procedure, oxygen management, root-zone temperature and water-replacement policy. Do not substitute source-water pH for a crop setpoint. |
| Light and canopy | Resolve the calculation above and obtain measurements at crop level throughout the stacked arrangement. |
| Crop management | Obtain vine support/pruning, physical harvest action, repeat-harvest recovery and cleaning/reset instructions. |
| Interpretation | Inspect the actual outcome tables and analysis before making a yield or quality recommendation; this guide adopts method facts only. |

Record any future home setup as its own attempted procedure, with deviations and actual outcomes. None are supplied here. Indoor conditions do not certify outdoor Kansas performance, nor do NFT methods establish aquaponic fish compatibility or aeroponic nozzle operation. [Source inspection and reuse](../sources/malabar-spinach-nft-research.md).


[^subedi-nft-ec2026]: [Subedi et al. — Growth, Nutrient Accumulation, and Harvest Quality of Four Leafy Crops Supplied with Two Nutrient Solution Concentrations in Recirculating Indoor Hydroponics (2026)](https://doi.org/10.1007/s42729-026-03750-3).

[^subedi-nft-ec2026-supp]: [Subedi et al. (2026) — Supplementary Material 1](https://static-content.springer.com/esm/art%3A10.1007%2Fs42729-026-03750-3/MediaObjects/42729_2026_3750_MOESM1_ESM.docx).


[^subedi-thesis2025]: [Puja Subedi — Optimization of nutrient solution management for leafy greens production in recirculating hydroponic systems under controlled environments (MS thesis, Kansas State University, 2025)](https://hdl.handle.net/2097/45220).

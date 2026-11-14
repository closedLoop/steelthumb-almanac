---
type: GrowingSystem
title: Aquaponic media beds
description: Linked fish, biofilter and plant production; established-system crop route, not a construction
  plan.
status: draft
sources:
- id: fao-aquaponics-2014
  title: 'Small-scale aquaponic food production: Integrated fish and plant farming — Somerville, Cohen,
    Pantanella, Stankus and Lovatelli, FAO Technical Paper 589 (2014)'
  resource: https://gofarmhawaii.org/wp-content/uploads/2020/11/FAO-Small-Scale-Aquaponics.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: components
    kind: descriptive
    statement: Aquaponics requires fish-holding space, mechanical filtration, biological filtration, plant-growing
      space, circulation and aeration.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §4.2, p. 42
  - id: media-function
    kind: descriptive
    statement: In a media-bed unit, the growing medium supports plants and microbial biofiltration; inadequate
      solids processing can cause sludge accumulation and require improved mechanical filtration.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §4.3.1, pp. 54–55; §4.3.4–4.3.5, p. 59
  - id: root-aeration
    kind: descriptive
    statement: Flood-and-drain media beds alternately wet and drain the root zone, helping supply oxygen
      to roots and the biofilter.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §4.3.1, p. 54
  - id: organism-fit
    kind: recommendation
    statement: Choose fish and plant species whose environmental requirements overlap under the conditions
      the system can maintain.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §3.1, pp. 21–22
  - id: ph-compromise
    kind: recommendation
    statement: FAO uses pH 6–7 as an aquaponic compromise among plants, fish and nitrifying bacteria.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §3.1, p. 22, Table 3.2; §5.1.2, p. 76
    quantity:
      property: system_ph
      unit: pH
      min: 6
      max: 7
      basis: General aquaponic compromise; fish-species and life-stage requirements still apply.
  - id: crop-load
    kind: recommendation
    statement: Match planted area to the nutrient supply from the actual fish-feeding regime; small newly
      stocked fish may supply too little for the full intended growing area.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §8.4.1, p. 133
  - id: regional-cover
    kind: descriptive
    statement: FAO distinguishes heat-retaining greenhouses for cooler regions from better-ventilated
      net-house arrangements in hot climates; structures must also manage rain and overheating.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §4.1.6, pp. 41–42
---

# Aquaponic media beds

<a id="components"></a>
Aquaponics requires fish-holding space, mechanical filtration, biological filtration, plant-growing space, circulation and aeration.[^fao-aquaponics-2014]

<a id="media-function"></a>
In a media-bed unit, the growing medium supports plants and microbial biofiltration; inadequate solids processing can cause sludge accumulation and require improved mechanical filtration.[^fao-aquaponics-2014]

<a id="root-aeration"></a>
Flood-and-drain media beds alternately wet and drain the root zone, helping supply oxygen to roots and the biofilter.[^fao-aquaponics-2014]

<a id="organism-fit"></a>
Choose fish and plant species whose environmental requirements overlap under the conditions the system can maintain.[^fao-aquaponics-2014]

<a id="ph-compromise"></a>
FAO uses pH 6–7 as an aquaponic compromise among plants, fish and nitrifying bacteria.[^fao-aquaponics-2014]

<a id="crop-load"></a>
Match planted area to the nutrient supply from the actual fish-feeding regime; small newly stocked fish may supply too little for the full intended growing area.[^fao-aquaponics-2014]

<a id="regional-cover"></a>
FAO distinguishes heat-retaining greenhouses for cooler regions from better-ventilated net-house arrangements in hot climates; structures must also manage rain and overheating.[^fao-aquaponics-2014]

## Supported entry point

Use [the readiness assessment](../procedures/assess-aquaponic-media-bed-readiness.md) before the [leaf-lettuce procedure](../procedures/grow-lettuce-aquaponic-media-bed.md). This first route starts with an operating, biologically established system and an identified fish population under an appropriate husbandry plan. It does not turn an uncycled aquarium or a pot of hydroponic solution into a ready aquaponic unit.

The assessed arrangement is a media bed connected to a fish tank, with solids management, established biofiltration, circulation, aeration and a functioning water-level/drain arrangement. New systems require a construction and commissioning design for tank capacity, media properties, filtration area, hydraulic flow, overflow/flood level, fish loading and backup aeration. These inputs are not supplied by a lettuce planting recipe.

Record the actual maximum bed water level and verify roots can access moisture while stems and leaves remain above the water. Use actual system documentation and observation; FAO gives different dry-zone and transplant-depth examples, which should not be turned into one universal depth for every bed.

A hydroponic lettuce fertilizer or acidic pH target does not automatically suit the fish and biofilter. Never increase feeding just to chase a plant-area target without checking the fish ration, oxygen demand and treatment capacity. This is a coupled living system, not a nutrient container that can be emptied and sanitized while fish and biofilter remain inside.

## Unfinished system routes

Aquaponic rafts/NFT, new-system cycling, fish species/stocking/acclimation, fish harvest and food handling, calibrated supplementation and full climate-control designs remain separate research tasks. Source discussion of greenhouses is not a demonstrated winter energy budget for Ontario or Sweden, nor proof that a closed greenhouse works in Sudan. [Source inspection and limitations](../sources/aquaponic-lettuce-research.md).


[^fao-aquaponics-2014]: [Small-scale aquaponic food production: Integrated fish and plant farming — Somerville, Cohen, Pantanella, Stankus and Lovatelli, FAO Technical Paper 589 (2014)](https://gofarmhawaii.org/wp-content/uploads/2020/11/FAO-Small-Scale-Aquaponics.pdf).

[Water-spinach experiment in Bangladesh](../guides/water-spinach-aquaponic-bangladesh.md) documents a shared-tank media comparison; its methods do not establish a complete crop operating route.

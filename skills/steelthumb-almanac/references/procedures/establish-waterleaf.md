---
type: Procedure
title: Establish waterleaf in soil or a container
description: Singapore seed/container guidance and partial African cutting preparation, with missing planting
  inputs retained.
status: draft
sources:
- id: sg-waterleaf
  title: NParks GardeningSG — Waterleaf, August 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/waterleaf/
- id: prota-waterleaf
  title: Fontem and Schippers — Talinum triangulare, PROTA (2004), Pl@ntUse revision 327574
  resource: https://plantuse.plantnet.org/en/index.php?title=Talinum_triangulare_(PROTA)&oldid=327574
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: medium
    kind: recommendation
    statement: For pots, use loamy soil at least 10 cm deep with good drainage; waterleaf is also grown
      directly in the ground.
    applicability:
      conditions: Waterleaf, Talinum fruticosum (syn. T. triangulare), Singapore garden guidance.
    evidence:
    - source_id: sg-waterleaf
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: minimum_soil_depth
      unit: cm
      value: 10
      basis: Soil depth, not external pot height or optimal mature volume.
  - id: light
    kind: recommendation
    statement: GardeningSG gives 4–8 hours of direct sun, or at least 6 hours of indirect sun, for waterleaf.
    applicability:
      conditions: Waterleaf, Talinum fruticosum (syn. T. triangulare), Singapore garden guidance.
    evidence:
    - source_id: sg-waterleaf
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: direct_sun_duration
      unit: h/day
      min: 4
      max: 8
      basis: Singapore branch; alternative indirect-light duration is not a PPFD equivalence.
  - id: sow
    kind: recommendation
    statement: Sow waterleaf directly in ground or pots around 15 cm apart, lightly watering the soil
      to dampness daily during the sowing stage.
    applicability:
      conditions: Waterleaf, Talinum fruticosum (syn. T. triangulare), Singapore garden guidance.
    evidence:
    - source_id: sg-waterleaf
      relation: supports
      locator: Seed sowing
    quantity:
      property: sowing_spacing
      unit: cm
      value: 15
      basis: Approximate spacing; seed cover depth and seeds per station unspecified.
  - id: cutting-preparation
    kind: recommendation
    statement: PROTA describes commercial propagation with 10–15 cm cuttings, removing the lowest pair
      of leaves before planting.
    applicability:
      conditions: Talinum triangulare waterleaf in the 2004 PROTA West/Central African production account;
        not a controlled-system or container trial.
    evidence:
    - source_id: prota-waterleaf
      relation: supports
      locator: Propagation and planting, first paragraph
    quantity:
      property: cutting_length
      unit: cm
      min: 10
      max: 15
      basis: Length of cutting, not insertion depth.
  - id: african-layout
    kind: recommendation
    statement: PROTA gives about 15 × 15 cm for sole-crop planting, or 25 × 25 cm in fertile or adequately
      fertilized soil.
    applicability:
      conditions: Talinum triangulare waterleaf in the 2004 PROTA West/Central African production account;
        not a controlled-system or container trial.
    evidence:
    - source_id: prota-waterleaf
      relation: supports
      locator: Propagation and planting, third paragraph
    quantity:
      property: sole_crop_spacing
      unit: cm
      value: 15
      basis: Both plant and row spacing; alternative fertility-dependent layout is 25 cm in both directions.
  relations:
  - predicate: applies_to
    target: /crops/waterleaf.md
---

# Establish waterleaf in soil or a container

Have labeled culinary Talinum fruticosum / T. triangulare seed, a prepared soil site or draining container, and water. Keep the packet and sowing date. The source provides spacing but no seed-cover depth or numeric germination temperature; resolve those from the actual supplier before sowing. This seed branch remains partial until that input is supplied.

<a id="medium"></a>
For pots, use loamy soil at least 10 cm deep with good drainage; waterleaf is also grown directly in the ground.[^sg-waterleaf]

<a id="light"></a>
GardeningSG gives 4–8 hours of direct sun, or at least 6 hours of indirect sun, for waterleaf.[^sg-waterleaf]

<a id="sow"></a>
Sow waterleaf directly in ground or pots around 15 cm apart, lightly watering the soil to dampness daily during the sowing stage.[^sg-waterleaf]

Choose a container wide enough for the selected layout. A single plant per pot is an editorial option, not an evidence-backed optimal count. Allow room above the stated soil depth for watering; no fixed diameter or fabric-bag equivalence is established. Monitor actual moisture rather than adding water to already saturated soil simply because a day has elapsed.

A labeled rooted nursery plant can bypass germination uncertainty. Place its intact root ball at its existing growing level, firm gently and water in as explicit editorial implementation; use the source spacing as an untested transplant-layout adaptation. Inspect new growth and drainage afterward. Exact nursery hardening, mature pot allocation and prepared-soil fertility remain local inputs.

## African cutting branch — partial

Use labeled culinary stock from an established grower and a prepared soil bed. The following historical regional account adds preparation and layout evidence; it does not establish a complete rooting protocol for every climate.

<a id="cutting-preparation"></a>
PROTA describes commercial propagation with 10–15 cm cuttings, removing the lowest pair of leaves before planting.[^prota-waterleaf]

<a id="african-layout"></a>
PROTA gives about 15 × 15 cm for sole-crop planting, or 25 × 25 cm in fertile or adequately fertilized soil.[^prota-waterleaf]

Before planting, obtain the local grower's insertion depth, suitable stem maturity and rooting-moisture instructions. Those inputs are absent from the inspected passage; do not mistake total cutting length for burial depth or convert the bed layout into a pot count. Record material and planting date. As editorial follow-up, inspect rooting/new growth and drainage before treating the cutting as established; refer persistent collapse to the stock provider. The Singapore sunlight and pot-depth settings above are a separate branch, not a tested combination with this cutting method.

Once established, use the [cutting-grown harvest branch](care-and-harvest-waterleaf.md#cutting-harvest). Continue [care and harvest](care-and-harvest-waterleaf.md). [Crop](../crops/waterleaf.md) · [Sources](../sources/waterleaf-research.md).


[^sg-waterleaf]: [NParks GardeningSG — Waterleaf, August 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/waterleaf/).

[^prota-waterleaf]: [Fontem and Schippers — Talinum triangulare, PROTA (2004), Pl@ntUse revision 327574](https://plantuse.plantnet.org/en/index.php?title=Talinum_triangulare_(PROTA)&oldid=327574).

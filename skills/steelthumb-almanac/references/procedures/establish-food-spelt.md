---
type: Procedure
title: Establish food spelt
description: Initial field sowing and crop-risk decisions from NSW organic guidance.
status: draft
sources:
- id: nsw-spelt2011
  title: Robyn Neeson — Organic spelt production, Primefact 1091, March 2011
  resource: https://archive.dpi.nsw.gov.au/__data/assets/pdf_file/0003/380784/organic-spelt-production.pdf
- id: sjv-west-grains2018
  title: Sofia Kämpe and Katarina Holstmark — Så odlar du ekologisk spannmål i västra Sverige, Jordbruksverket,
    June 2018
  resource: https://www2.jordbruksverket.se/download/18.22694a23164caa518b84f5e/1532416218064/ovr300_3v3.pdf
- id: uvm-spelt2023
  title: Heather Darby, John Bruce and Anna R. Brown — 2023 Spelt Variety Trial, UVM Extension, January
    2024
  resource: https://www.uvm.edu/d10-files/documents/2024-08/2023_Spelt_Variety_Trial_Final.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: weeds
    kind: recommendation
    statement: Prepare a weed-free seedbed for spelt establishment.
    applicability:
      conditions: NSW organic field-spelt guidance, Primefact 1091 first edition, March 2011. Cultivar,
        soil and machinery applicability require local assessment; not a protected-system or container
        protocol.
    evidence:
    - source_id: nsw-spelt2011
      relation: supports
      locator: Printed pages 3–4 — Weed management; Sowing
  - id: depth
    kind: recommendation
    statement: The NSW guide gives about 4 cm sowing depth, or 6 cm in sandier soils.
    applicability:
      conditions: NSW organic field-spelt guidance, Primefact 1091 first edition, March 2011. Cultivar,
        soil and machinery applicability require local assessment; not a protected-system or container
        protocol.
    evidence:
    - source_id: nsw-spelt2011
      relation: supports
      locator: Printed page 4 — Sowing and sowing depth
    quantity:
      property: sowing_depth
      unit: cm
      value: 4
      basis: General depth; separate sandier-soil branch is 6 cm, not a continuous range.
  - id: blockages
    kind: recommendation
    statement: With hulled seed, slow sowing and inspect drop tubes regularly for blockages.
    applicability:
      conditions: NSW organic field-spelt guidance, Primefact 1091 first edition, March 2011. Cultivar,
        soil and machinery applicability require local assessment; not a protected-system or container
        protocol.
    evidence:
    - source_id: nsw-spelt2011
      relation: supports
      locator: Printed page 5 — Sowing and sowing depth continuation
  - id: rotation
    kind: recommendation
    statement: Avoid continuous cereals; consider break crops such as peas or lupins.
    applicability:
      conditions: NSW organic field-spelt guidance, Primefact 1091 first edition, March 2011. Cultivar,
        soil and machinery applicability require local assessment; not a protected-system or container
        protocol.
    evidence:
    - source_id: nsw-spelt2011
      relation: supports
      locator: Printed page 6 — Pest and disease management continuation
  - id: sweden-season
    kind: descriptive
    statement: The western-Sweden guide gives September 10–20 as its spelt sowing window.
    applicability:
      conditions: Western Sweden organic autumn-sown spelt guidance, Jordbruksverket June 2018; cultivar
        and seed hull condition unspecified. Regional reference, not a universal garden prescription.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: PDF page 3 — Speltvete behöver lite kväve
  - id: sweden-mass
    kind: descriptive
    statement: The guide gives a western-Sweden spelt seed rate of 190–210 kg/ha.
    applicability:
      conditions: Western Sweden organic autumn-sown spelt guidance, Jordbruksverket June 2018; cultivar
        and seed hull condition unspecified. Regional reference, not a universal garden prescription.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: PDF page 3 — Speltvete behöver lite kväve
    quantity:
      property: seeding_mass_rate
      unit: kg/ha
      min: 190
      max: 210
      basis: Source does not state hull condition, germination or kernel mass; do not convert to a plant
        target without clarification.
  - id: sweden-nitrogen
    kind: descriptive
    statement: The guide advises against nitrogen-rich preceding crops because high nitrogen availability
      can cause spelt to lodge.
    applicability:
      conditions: Western Sweden organic autumn-sown spelt guidance, Jordbruksverket June 2018; cultivar
        and seed hull condition unspecified. Regional reference, not a universal garden prescription.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: PDF page 3 — Speltvete behöver lite kväve
  - id: vermont-rate
    kind: descriptive
    statement: UVM sowed its winter-spelt trial at 350 live seeds/m² using a Great Plains NT60 Cone seeder.
    applicability:
      conditions: UVM winter-spelt variety trial at Borderview Research Farm, Alburgh, Vermont, planted
        September 17, 2022; eleven varieties in four replicated blocks. Fixed methods, not seeding-rate
        optimization.
    evidence:
    - source_id: uvm-spelt2023
      relation: supports
      locator: PDF page 2 — Materials and Methods, planting paragraph
    quantity:
      property: live_seed_rate
      unit: seed/m²
      value: 350
      basis: Live seeds, not raw seed mass or final emerged plants; fixed trial rate.
  - id: vermont-scout
    kind: descriptive
    statement: On June 6, 2023, researchers examined the top two leaves of five plants per plot for disease
      and arthropod damage, recording affected leaf-surface percentages.
    applicability:
      conditions: UVM winter-spelt variety trial at Borderview Research Farm, Alburgh, Vermont, planted
        September 17, 2022; eleven varieties in four replicated blocks. Fixed methods, not seeding-rate
        optimization.
    evidence:
    - source_id: uvm-spelt2023
      relation: supports
      locator: PDF pages 2–3 — Materials and Methods, scouting paragraph
    quantity:
      property: scouting_sample_count
      unit: plant/plot
      value: 5
      basis: Trial sampling example, not a universal monitoring frequency or treatment threshold.
  relations:
  - predicate: applies_to
    target: /crops/spelt.md
---

# Establish food spelt

## Purpose and prerequisites

Establish a locally suitable spelt food-grain crop. Obtain named seed, hull status, germination information, a soil assessment and local seasonal instructions. Arrange seed-rate calibration and a harvest/dehulling route before committing a large area. The source does not establish a universal cultivar or season for an unspecified garden.

## Supported operations

<a id="weeds"></a>
Prepare a weed-free seedbed for spelt establishment.[^nsw-spelt2011]

<a id="depth"></a>
The NSW guide gives about 4 cm sowing depth, or 6 cm in sandier soils.[^nsw-spelt2011]

<a id="blockages"></a>
With hulled seed, slow sowing and inspect drop tubes regularly for blockages.[^nsw-spelt2011]

<a id="rotation"></a>
Avoid continuous cereals; consider break crops such as peas or lupins.[^nsw-spelt2011]

## Western Sweden organic branch

<a id="sweden-season"></a>
The western-Sweden guide gives September 10–20 as its spelt sowing window.[^sjv-west-grains2018]

<a id="sweden-mass"></a>
The guide gives a western-Sweden spelt seed rate of 190–210 kg/ha.[^sjv-west-grains2018]

<a id="sweden-nitrogen"></a>
The guide advises against nitrogen-rich preceding crops because high nitrogen availability can cause spelt to lodge.[^sjv-west-grains2018]

Keep this autumn calendar separate from Southern Hemisphere seasons and spring-spelt routes. The mass rate is a documented reference, not a complete drill calibration: confirm whether the seed supplier’s product has comparable hull condition and obtain germination and lot mass before use. The nearby spring-cereal row-spacing and harrowing instructions do not define the spelt layout.

Reconcile rotation and nitrogen together. The NSW break-crop examples above address rotation; they do not establish that every legume predecessor gives a suitable nitrogen supply. Use field history and a locally interpreted soil assessment before selecting the preceding crop or adding nutrients. A fertility-related lodging risk does not diagnose every flattened stand.

## Vermont winter-spelt trial branch

<a id="vermont-rate"></a>
UVM sowed its winter-spelt trial at 350 live seeds/m² using a Great Plains NT60 Cone seeder.[^uvm-spelt2023]

<a id="vermont-scout"></a>
On June 6, 2023, researchers examined the top two leaves of five plants per plot for disease and arthropod damage, recording affected leaf-surface percentages.[^uvm-spelt2023]

This is a recorded experiment, not evidence that its rate maximizes garden yield. Retain the live-seed basis when comparing it with the Swedish mass rate; lot-specific germination, hull condition and kernel mass are still needed to translate between them. The single scouting date describes study sampling, not an adequate whole-season schedule. Record symptoms separately from diagnosis and seek local identification before choosing treatment.

## Inspection and follow-up

Editorial troubleshooting: if rows have gaps, inspect sowing-tube delivery records and seed placement before assuming a plant disease. Compare blocked sections with normally supplied sections; record subsequent emergence. Stop and recalibrate delivery if seed is not flowing. Persistent seedling decline needs local diagnosis; this procedure does not supply a disease differential or treatment.

A complete seeding rate, row layout, watering schedule and nutrient plan remain required local inputs. Do not substitute a bread-wheat plant target for a spelt seed count or infer seed mass from final plant density. No old pesticide or fertilizer dose is imported.

[Spelt card](../crops/spelt.md) · [Harvest planning](harvest-and-process-spelt.md) · [Source boundaries](../sources/spelt-research.md).


[^nsw-spelt2011]: [Robyn Neeson — Organic spelt production, Primefact 1091, March 2011](https://archive.dpi.nsw.gov.au/__data/assets/pdf_file/0003/380784/organic-spelt-production.pdf).

[^sjv-west-grains2018]: [Sofia Kämpe and Katarina Holstmark — Så odlar du ekologisk spannmål i västra Sverige, Jordbruksverket, June 2018](https://www2.jordbruksverket.se/download/18.22694a23164caa518b84f5e/1532416218064/ovr300_3v3.pdf).

[^uvm-spelt2023]: [Heather Darby, John Bruce and Anna R. Brown — 2023 Spelt Variety Trial, UVM Extension, January 2024](https://www.uvm.edu/d10-files/documents/2024-08/2023_Spelt_Variety_Trial_Final.pdf).

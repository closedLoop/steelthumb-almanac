---
type: Procedure
title: Propagate katuk from stem cuttings
description: Growing-medium propagation with source-specific setup and disclosed general-care adaptations.
status: draft
sources:
- id: wong-cuttings2022
  title: Wilson Wong — Starting edibles from stem cuttings, Gardenwise 58, February 2022, pp. 31–33
  resource: https://www.nparks.gov.sg/sbg/research/publications/-/media/sbg/gardenwise/gw_pdf_2020-2029/gw_2022_vol_58_%28feb%29.pdf
- id: nparks-cuttings2023
  title: NParks GardeningSG — Propagating by Cuttings, 17 July 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/propagating-by-cuttings/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: route
    kind: descriptive
    statement: Wong places cekur manis among edibles with better rooting success in growing medium.
    applicability:
      conditions: Katuk in Wilson Wong’s growing-medium group; his general cutting directions plus an
        explicitly disclosed GardeningSG medium-care adaptation, Singapore context.
    evidence:
    - source_id: wong-cuttings2022
      relation: supports
      locator: Printed page 33 — growing-medium species group
  - id: container
    kind: recommendation
    statement: Use a draining container and soilless rooting mix; an optional clear cover needs ventilation
      holes.
    applicability:
      conditions: Katuk in Wilson Wong’s growing-medium group; his general cutting directions plus an
        explicitly disclosed GardeningSG medium-care adaptation, Singapore context.
    evidence:
    - source_id: wong-cuttings2022
      relation: supports
      locator: Printed page 31 — cup setup and rooting mix
  - id: cut
    kind: recommendation
    statement: Select a semi-hardwood stem with three or four nodes, cutting just below a node.
    applicability:
      conditions: Katuk in Wilson Wong’s growing-medium group; his general cutting directions plus an
        explicitly disclosed GardeningSG medium-care adaptation, Singapore context.
    evidence:
    - source_id: wong-cuttings2022
      relation: supports
      locator: Printed page 33 — general stem preparation
    quantity:
      property: cutting_node_count
      unit: node
      min: 3
      max: 4
      basis: General edible-cutting guidance applied to the listed katuk medium branch.
  - id: leaves
    kind: recommendation
    statement: Remove leaves from the section inserted into medium; remove or halve very large remaining
      leaves.
    applicability:
      conditions: Katuk in Wilson Wong’s growing-medium group; his general cutting directions plus an
        explicitly disclosed GardeningSG medium-care adaptation, Singapore context.
    evidence:
    - source_id: wong-cuttings2022
      relation: supports
      locator: Printed page 33 — leaf removal
  - id: light
    kind: recommendation
    statement: Keep cuttings in bright, filtered or reflected light, sheltered from drying wind.
    applicability:
      conditions: Katuk in Wilson Wong’s growing-medium group; his general cutting directions plus an
        explicitly disclosed GardeningSG medium-care adaptation, Singapore context.
    evidence:
    - source_id: wong-cuttings2022
      relation: supports
      locator: Printed page 33 — rooting location
  - id: moisture
    kind: recommendation
    statement: Keep rooting medium from drying completely and allow drainage; GardeningSG advises daily
      watering in its Singapore medium-rooting route.
    applicability:
      conditions: Katuk in Wilson Wong’s growing-medium group; his general cutting directions plus an
        explicitly disclosed GardeningSG medium-care adaptation, Singapore context.
    evidence:
    - source_id: nparks-cuttings2023
      relation: supports
      locator: Rooting in soil or soil amendments
  - id: pot-on
    kind: recommendation
    statement: GardeningSG uses roots at least 5 cm long as a potting-on cue for cuttings in pure soil
      amendments.
    applicability:
      conditions: Katuk in Wilson Wong’s growing-medium group; his general cutting directions plus an
        explicitly disclosed GardeningSG medium-care adaptation, Singapore context.
    evidence:
    - source_id: nparks-cuttings2023
      relation: supports
      locator: Rooting in soil or soil amendments — transplant threshold
    quantity:
      property: root_length_potting_on_cue
      unit: cm
      value: 5
      basis: General GardeningSG threshold, not a katuk-specific trial result.
  - id: harden
    kind: recommendation
    statement: After sufficient rooting, pot into suitable growing medium and harden gradually before
      moving to the final site.
    applicability:
      conditions: Katuk in Wilson Wong’s growing-medium group; his general cutting directions plus an
        explicitly disclosed GardeningSG medium-care adaptation, Singapore context.
    evidence:
    - source_id: wong-cuttings2022
      relation: supports
      locator: Printed page 33 — rooted-cutting transfer
  relations:
  - predicate: applies_to
    target: /crops/katuk.md
---

# Propagate katuk from stem cuttings

## Purpose and prerequisites

Multiply an identified [katuk plant](../crops/katuk.md). Have a labeled healthy stock plant, clean secateurs, a draining rooting container, soilless medium and a sheltered bright location. Record stock origin and the chosen medium. This is a horticultural adaptation of general directions in a publication that explicitly includes katuk, supplemented by GardeningSG’s medium-rooting care; it is not a tested cultivar-specific protocol.

## Prepare and root

<a id="route"></a>
Wong places cekur manis among edibles with better rooting success in growing medium.[^wong-cuttings2022]

<a id="container"></a>
Use a draining container and soilless rooting mix; an optional clear cover needs ventilation holes.[^wong-cuttings2022]

<a id="cut"></a>
Select a semi-hardwood stem with three or four nodes, cutting just below a node.[^wong-cuttings2022]

<a id="leaves"></a>
Remove leaves from the section inserted into medium; remove or halve very large remaining leaves.[^wong-cuttings2022]

<a id="light"></a>
Keep cuttings in bright, filtered or reflected light, sheltered from drying wind.[^wong-cuttings2022]

<a id="moisture"></a>
Keep rooting medium from drying completely and allow drainage; GardeningSG advises daily watering in its Singapore medium-rooting route.[^nparks-cuttings2023]

Insert only the leaf-free basal portion and keep the cutting upright; that is an editorial physical setup step, not a sourced optimal insertion depth. Exact buried-node count, container dimensions, rooting-medium composition and temperature are not specified for katuk in the inspected article. Use a medium intended for cuttings and record the product. Vermiculite performance reported for Mediterranean herbs is not claimed as katuk-specific evidence.

Check moisture before watering, particularly under a cover; daily watering in the source’s Singapore conditions is not an automatic dose for every climate or covered container. Inspect drainage and ventilation if persistent saturation or heat develops. No rooting hormone or fertilizer rate is prescribed.

## Root assessment and transfer

<a id="pot-on"></a>
GardeningSG uses roots at least 5 cm long as a potting-on cue for cuttings in pure soil amendments.[^nparks-cuttings2023]

<a id="harden"></a>
After sufficient rooting, pot into suitable growing medium and harden gradually before moving to the final site.[^wong-cuttings2022]

The numerical root cue is a disclosed general adaptation. Do not disturb every cutting repeatedly to measure roots; the source’s clear-container arrangement can permit observation. New leaves alone do not demonstrate a developed root system. If the actual stock or medium needs different handling, obtain nursery guidance rather than treating this general threshold as proven for katuk.

For the destination, use [katuk care](../guides/katuk-growing-and-harvest.md); pot geometry, ground spacing and a complete feeding schedule remain unresolved. Do not harvest unestablished cuttings or infer a harvest date from new growth.

## Investigate and record

Editorial checks: distinguish wilted but intact stems from basal softening/rot, and unrooted cuttings from rooted plants declining after transfer. Review medium moisture, buried leaves, ventilation, light and wind. Refer unexplained disease-like damage to local plant-health advice. Record rooting observations, losses, transfer and hardening dates, and subsequent survival; do not report success from bud break alone.

The [cooked-use boundary](../crops/katuk.md#cook) applies to eventual harvest. This propagation task does not establish a food-preparation method. [Source inspection](../sources/katuk-research.md).


[^wong-cuttings2022]: [Wilson Wong — Starting edibles from stem cuttings, Gardenwise 58, February 2022, pp. 31–33](https://www.nparks.gov.sg/sbg/research/publications/-/media/sbg/gardenwise/gw_pdf_2020-2029/gw_2022_vol_58_%28feb%29.pdf).
[^nparks-cuttings2023]: [NParks GardeningSG — Propagating by Cuttings, 17 July 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/propagating-by-cuttings/).

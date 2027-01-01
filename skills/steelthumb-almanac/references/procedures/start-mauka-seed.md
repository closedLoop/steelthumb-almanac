---
type: Procedure
title: Start mauka from seed
description: Grower-scoped surface sowing and nursery follow-up, with a seedling-size handoff.
status: draft
sources:
- id: cultivariable-mauka
  title: Cultivariable — Mauka (Mirabilis expansa), growing instructions; undated living page
  resource: https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-mauka/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: timing
    kind: recommendation
    statement: Cultivariable suggests sowing about six weeks before the last frost.
    applicability:
      conditions: Cultivariable nursery directions for identified Mirabilis expansa seed; grower experience
        principally in the Pacific Northwest, not a tested global nursery protocol.
    evidence:
    - source_id: cultivariable-mauka
      relation: supports
      locator: Planting > Starting from Seed
    quantity:
      property: sowing_lead_before_last_frost
      value: 6
      unit: week
      basis: Approximate grower planning interval; local frost date required.
  - id: surface
    kind: recommendation
    statement: Sow mauka seed on the medium surface.
    applicability:
      conditions: Cultivariable nursery directions for identified Mirabilis expansa seed; grower experience
        principally in the Pacific Northwest, not a tested global nursery protocol.
    evidence:
    - source_id: cultivariable-mauka
      relation: supports
      locator: Planting > Starting from Seed
  - id: moisture
    kind: recommendation
    statement: Keep the sowing medium moist.
    applicability:
      conditions: Cultivariable nursery directions for identified Mirabilis expansa seed; grower experience
        principally in the Pacific Northwest, not a tested global nursery protocol.
    evidence:
    - source_id: cultivariable-mauka
      relation: supports
      locator: Planting > Starting from Seed
  - id: heat
    kind: recommendation
    statement: Cultivariable suggests optional bottom heat at about 70–80°F.
    applicability:
      conditions: Cultivariable nursery directions for identified Mirabilis expansa seed; grower experience
        principally in the Pacific Northwest, not a tested global nursery protocol.
    evidence:
    - source_id: cultivariable-mauka
      relation: supports
      locator: Planting > Starting from Seed
    quantity:
      property: bottom_heat_temperature
      min: 70
      max: 80
      unit: degF
      basis: Grower suggestion, not an optimum established by comparative trials.
  - id: size
    kind: recommendation
    statement: Cultivariable permits planting out seedlings at 3–4 inches tall.
    applicability:
      conditions: Cultivariable nursery directions for identified Mirabilis expansa seed; grower experience
        principally in the Pacific Northwest, not a tested global nursery protocol.
    evidence:
    - source_id: cultivariable-mauka
      relation: supports
      locator: Planting > Starting from Seed
    quantity:
      property: seedling_height_at_planting_out
      min: 3
      max: 4
      unit: inch
      basis: Seedling height; not sowing depth, spacing or root maturity.
  relations:
  - predicate: applies_to
    target: /crops/mauka.md
---

# Start mauka from seed

Use identified [mauka](../crops/mauka.md) botanical seed. This nursery task ends at a planting-out decision; [caudex planting](plant-mauka-caudices.md) is a different propagation method.

## Prepare and sow

Obtain labeled seed, a nursery container and medium, a lighted growing position, and a way to check moisture. Confirm container drainage and suitable medium with the seed supplier; this source does not specify tray geometry or a medium recipe. Arrange a local outdoor planting window and frost plan before sowing.

<a id="timing"></a>Cultivariable suggests sowing about six weeks before the last frost.[^cultivariable-mauka]

<a id="surface"></a>Sow mauka seed on the medium surface.[^cultivariable-mauka]

<a id="moisture"></a>Keep the sowing medium moist.[^cultivariable-mauka]

<a id="heat"></a>Cultivariable suggests optional bottom heat at about 70–80°F.[^cultivariable-mauka]

Editorial sequence: label the seed lot and sowing date, prepare the chosen medium, place the seed without a covering layer, and record whether heat is used. If using bottom heat, check the actual medium temperature rather than relying solely on a heater dial. The source gives no calibrated sensor position, lighting intensity or watering volume. Obtain these locally if environmental control is needed; the temperature range alone is not a greenhouse or hydroponic recipe.

## Follow emergence and decide on transfer

Inspect the surface and drainage, record emerging seedlings and track their height. If emergence is absent, check seed history, moisture, temperature and covering before changing the method. This task establishes no seed-discard deadline. Distinguish a dry surface from standing water or visible decay; lack of a shoot alone does not identify the cause. Ask the supplier to assess deteriorating material and record any changes separately from the original sowing conditions.

<a id="size"></a>Cultivariable permits planting out seedlings at 3–4 inches tall.[^cultivariable-mauka]

Height is a source-specific handoff cue. Confirm the local frost window, acclimation, bed preparation, transplant handling and spacing before moving seedlings. The caudex procedure's bud placement does not specify transplant depth for a seedling. These transplant details still need local evidence; this task does not invent them. Keep seed-grown plants identified separately from caudex-grown plants when following root development.

For later root decisions use the [regional guide](../guides/mauka-regional-decisions.md). Root readiness, winter care, cooking and storage are unresolved. The [source record](../sources/mauka-research.md) documents the evidence scope; no actual garden outcome is reported here.

[^cultivariable-mauka]: [Cultivariable — Mauka (Mirabilis expansa), growing instructions; undated living page](https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-mauka/).

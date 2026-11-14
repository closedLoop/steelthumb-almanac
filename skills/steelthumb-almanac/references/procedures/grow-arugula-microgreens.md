---
type: Procedure
title: Grow arugula microgreens in substrate trays
description: Protected sowing through cutting, using disclosed general supplier instructions.
status: draft
sources:
- id: johnny-arugula-micro
  title: Johnny’s Selected Seeds — Arugula Microgreen Seed, 385M
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/arugula-microgreen-seed-385M.32.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: setup
    kind: recommendation
    statement: Use potting mix or soilless medium in shallow trays in a protected growing area.
    applicability:
      conditions: General protected microgreen directions displayed on Johnny’s arugula product; not an
        arugula-specific trial or hydroponic protocol.
    evidence:
    - source_id: johnny-arugula-micro
      relation: supports
      locator: Growing Information — CULTURE
  - id: sow
    kind: recommendation
    statement: Surface-sow seeds ⅛–¼ inch apart, press into the medium and cover lightly.
    applicability:
      conditions: General protected microgreen directions displayed on Johnny’s arugula product; not an
        arugula-specific trial or hydroponic protocol.
    evidence:
    - source_id: johnny-arugula-micro
      relation: supports
      locator: Growing Information — CULTURE
    quantity:
      property: seed_spacing
      unit: in
      min: 0.125
      max: 0.25
      basis: Spacing between seeds; not seed mass per tray.
  - id: temperature
    kind: recommendation
    statement: Keep the medium at 75°F until germination, then reduce it to 60°F.
    applicability:
      conditions: General protected microgreen directions displayed on Johnny’s arugula product; not an
        arugula-specific trial or hydroponic protocol.
    evidence:
    - source_id: johnny-arugula-micro
      relation: supports
      locator: Growing Information — TEMPERATURE
    quantity:
      property: germination_medium_temperature
      unit: degF
      value: 75
      basis: Before germination; post-germination value is 60°F, not an air setting.
  - id: water
    kind: recommendation
    statement: Bottom-water or mist; keep the medium evenly moist without letting it dry.
    applicability:
      conditions: General protected microgreen directions displayed on Johnny’s arugula product; not an
        arugula-specific trial or hydroponic protocol.
    evidence:
    - source_id: johnny-arugula-micro
      relation: supports
      locator: Growing Information — WATERING
  - id: light
    kind: recommendation
    statement: Supplement light where natural light is insufficient.
    applicability:
      conditions: General protected microgreen directions displayed on Johnny’s arugula product; not an
        arugula-specific trial or hydroponic protocol.
    evidence:
    - source_id: johnny-arugula-micro
      relation: supports
      locator: Growing Information — LIGHTING
  - id: feed
    kind: recommendation
    statement: Usually use plain water with fertile potting mix; nutrient-free media need a dilute fertilizer
      solution.
    applicability:
      conditions: General protected microgreen directions displayed on Johnny’s arugula product; not an
        arugula-specific trial or hydroponic protocol.
    evidence:
    - source_id: johnny-arugula-micro
      relation: supports
      locator: Growing Information — FERTILIZER
  - id: disease
    kind: recommendation
    statement: For damping-off risk, review saturated medium, crowding and poor airflow; use clean medium
      and water and improve air movement.
    applicability:
      conditions: General protected microgreen directions displayed on Johnny’s arugula product; not an
        arugula-specific trial or hydroponic protocol.
    evidence:
    - source_id: johnny-arugula-micro
      relation: supports
      locator: Growing Information — DISEASES
  - id: cut
    kind: recommendation
    statement: At fully developed cotyledons or emerging first true leaves, cut with scissors or a sharp
      knife and minimize handling.
    applicability:
      conditions: General protected microgreen directions displayed on Johnny’s arugula product; not an
        arugula-specific trial or hydroponic protocol.
    evidence:
    - source_id: johnny-arugula-micro
      relation: supports
      locator: Growing Information — HARVEST
  relations:
  - predicate: applies_to
    target: /crops/arugula-microgreens.md
  - predicate: applies_to
    target: /systems/indoor-microgreen-trays.md
---

# Grow arugula microgreens in substrate trays

## Purpose and prerequisites

Grow [arugula microgreens](../crops/arugula-microgreens.md) in the [indoor tray system](../systems/indoor-microgreen-trays.md). Obtain labeled microgreen seed, a draining tray, growing medium with known fertility, water, a medium thermometer, and cutting tools. Follow the maintained [water and handling guide](../guides/microgreen-water-and-handling.md) for hygiene and uncertain mold. This is a substrate route; a soilless medium does not by itself specify a recirculating nutrient system.

These are the supplier’s general microgreen instructions applied to its arugula seed. Exact tray fill depth and light controls were not established. Obtain suitable tray/medium instructions before setup; do not treat missing depth as zero. Prefer the fertile-potting-mix branch for this first route; a nutrient-free medium requires a microgreen-appropriate product and dilution instructions before sowing.

## Establish, maintain and cut

<a id="setup"></a>
Use potting mix or soilless medium in shallow trays in a protected growing area.[^johnny-arugula-micro]

<a id="sow"></a>
Surface-sow seeds ⅛–¼ inch apart, press into the medium and cover lightly.[^johnny-arugula-micro]

<a id="temperature"></a>
Keep the medium at 75°F until germination, then reduce it to 60°F.[^johnny-arugula-micro]

<a id="water"></a>
Bottom-water or mist; keep the medium evenly moist without letting it dry.[^johnny-arugula-micro]

<a id="light"></a>
Supplement light where natural light is insufficient.[^johnny-arugula-micro]

<a id="feed"></a>
Usually use plain water with fertile potting mix; nutrient-free media need a dilute fertilizer solution.[^johnny-arugula-micro]

<a id="disease"></a>
For damping-off risk, review saturated medium, crowding and poor airflow; use clean medium and water and improve air movement.[^johnny-arugula-micro]

<a id="cut"></a>
At fully developed cotyledons or emerging first true leaves, cut with scissors or a sharp knife and minimize handling.[^johnny-arugula-micro]

The temperature claim distinguishes medium from air. The principal quantity records the germination setting; the second setting remains explicit in the statement. Do not equate supplemental-light advice with a researched photoperiod or lamp distance. Nutrient-free medium feeding remains conditional on a suitable label; no fertilizer dose is supplied here.

## Investigate and follow up

Editorial observation sequence: distinguish failure to emerge from seedlings that emerged and then collapsed. Record medium temperature, moisture, drainage, sowing density and airflow before changing the setup. Collapse alone does not establish damping off; seek diagnosis for an unexplained loss. The risk-reduction claim above is not a rescue treatment or a declaration that affected shoots are edible. Use the shared guide’s uncertain-mold/discard route where applicable.

Record sowing, emergence, selected leaf stage, cutting date and observed losses. Compare the next sowing after a documented change. No regrowth, storage interval, mass yield or successful outcome is promised. The cited material does not provide a controlled arugula light or fertility response experiment.


[^johnny-arugula-micro]: [Johnny’s Selected Seeds — Arugula Microgreen Seed, 385M](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/arugula-microgreen-seed-385M.32.html).

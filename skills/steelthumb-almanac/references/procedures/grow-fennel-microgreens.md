---
type: Procedure
title: Grow fennel microgreens in substrate trays
description: Protected Bronze fennel tray growing with explicit generic guidance and handling dependencies.
status: draft
sources:
- id: mumm-fennel-micro
  title: 'Mumm’s Sprouting Seeds — Fennel, Growing Directions: Soil Method'
  resource: https://sprouting.com/products/fennel
- id: johnny-bronze-fennel-micro
  title: Johnny’s Selected Seeds — Bronze Fennel Organic Microgreen Seed, 784MG
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/fennel-bronze-organic-microgreen-seed-784MG.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: medium-depth
    kind: recommendation
    statement: Fill a draining tray with ¾–1½ inches of starting mix.
    applicability:
      conditions: Mumm’s general soil-method instructions on its fennel page; explicit tray-depth transfer
        to Bronze seed.
    evidence:
    - source_id: mumm-fennel-micro
      relation: supports
      locator: Growing Directions — Soil Method, step 3
    quantity:
      property: medium_depth
      unit: in
      min: 0.75
      max: 1.5
      basis: Choose a tray deep enough for the selected fill.
  - id: spacing
    kind: recommendation
    statement: Space surface-sown seeds ⅛–¼ inch apart, press into the medium and cover lightly.
    applicability:
      conditions: Johnny’s generic microgreen directions on its Bronze fennel product; initial protected
        substrate-tray route, not Aganarpo floating hydroponics.
    evidence:
    - source_id: johnny-bronze-fennel-micro
      relation: supports
      locator: CULTURE
    quantity:
      property: seed_spacing
      unit: in
      min: 0.125
      max: 0.25
      basis: Generic supplier microgreen spacing, not an optimized fennel seed mass.
  - id: temperature
    kind: recommendation
    statement: The generic guide uses 75°F medium temperature for germination, then 60°F.
    applicability:
      conditions: Johnny’s generic microgreen directions on its Bronze fennel product; initial protected
        substrate-tray route, not Aganarpo floating hydroponics.
    evidence:
    - source_id: johnny-bronze-fennel-micro
      relation: supports
      locator: TEMPERATURE
    quantity:
      property: germination_medium_temperature
      unit: degF
      value: 75
      basis: After germination reduce medium temperature to 60°F; generic guidance.
  - id: air
    kind: recommendation
    statement: Its general ambient range is 65–75°F; actual requirements are variety-specific.
    applicability:
      conditions: Johnny’s generic microgreen directions on its Bronze fennel product; initial protected
        substrate-tray route, not Aganarpo floating hydroponics.
    evidence:
    - source_id: johnny-bronze-fennel-micro
      relation: supports
      locator: TEMPERATURE
    quantity:
      property: ambient_temperature
      unit: degF
      min: 65
      max: 75
      basis: Generic favorable range, not a tested Bronze optimum.
  - id: water
    kind: recommendation
    statement: Bottom-water or mist, keeping moisture even without letting the medium dry.
    applicability:
      conditions: Johnny’s generic microgreen directions on its Bronze fennel product; initial protected
        substrate-tray route, not Aganarpo floating hydroponics.
    evidence:
    - source_id: johnny-bronze-fennel-micro
      relation: supports
      locator: WATERING
  - id: feed
    kind: recommendation
    statement: Charged potting mix usually needs plain water; depleted or inert medium may need dilute
      fertilizer.
    applicability:
      conditions: Johnny’s generic microgreen directions on its Bronze fennel product; initial protected
        substrate-tray route, not Aganarpo floating hydroponics.
    evidence:
    - source_id: johnny-bronze-fennel-micro
      relation: supports
      locator: FERTILIZER
  - id: light
    kind: recommendation
    statement: Supplement light where natural light is insufficient.
    applicability:
      conditions: Johnny’s generic microgreen directions on its Bronze fennel product; initial protected
        substrate-tray route, not Aganarpo floating hydroponics.
    evidence:
    - source_id: johnny-bronze-fennel-micro
      relation: supports
      locator: LIGHTING
  - id: disease
    kind: recommendation
    statement: Saturated medium and poor air movement can contribute to damping-off.
    applicability:
      conditions: Johnny’s generic microgreen directions on its Bronze fennel product; initial protected
        substrate-tray route, not Aganarpo floating hydroponics.
    evidence:
    - source_id: johnny-bronze-fennel-micro
      relation: supports
      locator: DISEASES
  - id: cut
    kind: recommendation
    statement: Harvest at developed cotyledons or emerging first true leaves, cutting with scissors or
      a sharp knife.
    applicability:
      conditions: Johnny’s generic microgreen directions on its Bronze fennel product; initial protected
        substrate-tray route, not Aganarpo floating hydroponics.
    evidence:
    - source_id: johnny-bronze-fennel-micro
      relation: supports
      locator: HARVEST
  relations:
  - predicate: applies_to
    target: /crops/fennel-microgreens.md
  - predicate: applies_to
    target: /systems/indoor-microgreen-trays.md
---

# Grow fennel microgreens in substrate trays

Use labeled [fennel microgreen seed](../crops/fennel-microgreens.md), a [draining tray and catch tray](../systems/indoor-microgreen-trays.md), clean starting mix, water, thermometer, adequate light, scissors and a clean harvest container. This route selects Johnny’s generic instructions on its Bronze product, with Mumm’s tray-depth guidance. That source combination is editorial and has not been tested here.

## Prepare and sow

Confirm seed treatment/lot suitability and use the [water-source checks](../guides/microgreen-water-and-handling.md#water-quality). Apply the existing [clean-before-sanitize](../guides/corn-shoots-production.md#clean-before-sanitize), [sanitizer-label](../guides/corn-shoots-production.md#sanitizer-label) and [medium-selection](../guides/corn-shoots-production.md#media-selection) guidance as general microgreen transfers; these controls are not corn-specific seed settings.

<a id="medium-depth"></a>
Fill a draining tray with ¾–1½ inches of starting mix.[^mumm-fennel-micro]

<a id="spacing"></a>
Space surface-sown seeds ⅛–¼ inch apart, press into the medium and cover lightly.[^johnny-bronze-fennel-micro]

Select the supplier’s light covering of sowing mix or vermiculite for this route; no weighted stacking or fixed blackout interval is inferred. Record usable tray area and actual seed amount. The mass rate from the Aganarpo experiment is not substituted for this surface spacing.

## Grow and inspect

<a id="temperature"></a>
The generic guide uses 75°F medium temperature for germination, then 60°F.[^johnny-bronze-fennel-micro]

<a id="air"></a>
Its general ambient range is 65–75°F; actual requirements are variety-specific.[^johnny-bronze-fennel-micro]

<a id="water"></a>
Bottom-water or mist, keeping moisture even without letting the medium dry.[^johnny-bronze-fennel-micro]

<a id="feed"></a>
Charged potting mix usually needs plain water; depleted or inert medium may need dilute fertilizer.[^johnny-bronze-fennel-micro]

<a id="light"></a>
Supplement light where natural light is insufficient.[^johnny-bronze-fennel-micro]

<a id="disease"></a>
Saturated medium and poor air movement can contribute to damping-off.[^johnny-bronze-fennel-micro]

Use the medium’s label and the selected nutrient product’s instructions to resolve the feeding branch before adding fertilizer. No concentration is inferred from “dilute.” If feeding is required, use the supplier’s bottom-watering option to avoid leaf residue. Monitor moisture and drainage; a room temperature reading does not establish medium temperature. No numerical light intensity or photoperiod is established by the inspected product page.

Distinguish failed emergence from seedlings that emerged and collapsed. Check saturation, airflow and temperature history before assigning a cause. Use the [mold/uncertain-growth discard response](../guides/microgreen-water-and-handling.md#mold-disposition); changing watering does not establish that a suspect crop is safe. Retain lot and condition records for supplier diagnosis and compare the next attempt only after actual observations.

## Harvest and follow up

<a id="cut"></a>
Harvest at developed cotyledons or emerging first true leaves, cutting with scissors or a sharp knife.[^johnny-bronze-fennel-micro]

Keep the cutting tool clear of medium and minimize handling. Use the [shared handling guide](../guides/microgreen-water-and-handling.md) to distinguish harvest packing from washing before use, and obtain a complete storage plan if the crop will be held. This initial route ends with fresh harvest; it claims no validated storage duration or commercial-sale readiness. Record date, stage, quality and discarded material. Do not count a second harvest or convert the supplier day range into a guaranteed yield.

[Source notes](../sources/fennel-microgreens-research.md). Floating hydroponics, aquaponics and aeroponics require separate operating evidence.


[^mumm-fennel-micro]: [Mumm’s Sprouting Seeds — Fennel, Growing Directions: Soil Method](https://sprouting.com/products/fennel).
[^johnny-bronze-fennel-micro]: [Johnny’s Selected Seeds — Bronze Fennel Organic Microgreen Seed, 784MG](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/fennel-bronze-organic-microgreen-seed-784MG.html).

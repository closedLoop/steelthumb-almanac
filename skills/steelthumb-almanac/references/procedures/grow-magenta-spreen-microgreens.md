---
type: Procedure
title: Grow magenta spreen microgreens in substrate trays
description: General extension tray method with explicit crop-specific unknowns.
status: draft
sources:
- id: umd-spreen-micro2026
  title: Jon Traunfeld, University of Maryland Extension — Growing Microgreens and Baby Greens Indoors;
    revised March 2026, page updated 8 May 2026
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fill
    kind: recommendation
    statement: Fill the tray with moist soilless medium 1–1½ inches deep.
    applicability:
      conditions: Maryland Extension general microgreen instructions applied editorially to its listed
        magenta spreen crop; not tested species-specific optimum.
    evidence:
    - source_id: umd-spreen-micro2026
      relation: supports
      locator: Sowing steps, step 1
    quantity:
      property: medium_depth
      unit: inches
      min: 1
      max: 1.5
      basis: Substrate depth, not overall tray depth.
  - id: spacing
    kind: recommendation
    statement: Use the general surface-sowing option of seeds 3/16–1/4 inch apart, then press gently into
      the medium.
    applicability:
      conditions: Maryland Extension general microgreen instructions applied editorially to its listed
        magenta spreen crop; not tested species-specific optimum.
    evidence:
    - source_id: umd-spreen-micro2026
      relation: supports
      locator: Sowing steps, steps 2–3
    quantity:
      property: seed_spacing
      unit: inches
      min: 0.1875
      max: 0.25
      basis: Generic spacing option, not a magenta spreen mass-per-tray optimum.
  - id: temperature
    kind: recommendation
    statement: Maryland gives 70–75°F as a general microgreen germination and growth range.
    applicability:
      conditions: Maryland Extension general microgreen instructions applied editorially to its listed
        magenta spreen crop; not tested species-specific optimum.
    evidence:
    - source_id: umd-spreen-micro2026
      relation: supports
      locator: Temperature
    quantity:
      property: growing_temperature
      unit: °F
      min: 70
      max: 75
      basis: General extension environment range, not crop-specific optimal germination.
  - id: light
    kind: recommendation
    statement: Provide about 16 hours of light daily under Maryland’s general microgreen guidance.
    applicability:
      conditions: Maryland Extension general microgreen instructions applied editorially to its listed
        magenta spreen crop; not tested species-specific optimum.
    evidence:
    - source_id: umd-spreen-micro2026
      relation: supports
      locator: Light
    quantity:
      property: daily_light_duration
      unit: hours
      value: 16
      basis: Daily exposure; light intensity and fixture height must be resolved separately.
  - id: care
    kind: recommendation
    statement: Keep medium moist without saturation, provide air circulation, and vent tray covers to
      limit excess humidity.
    applicability:
      conditions: Maryland Extension general microgreen instructions applied editorially to its listed
        magenta spreen crop; not tested species-specific optimum.
    evidence:
    - source_id: umd-spreen-micro2026
      relation: supports
      locator: Moisture and Airflow
  - id: harvest
    kind: recommendation
    statement: When true leaves have expanded, cut stems just above the medium with clean sharp scissors
      or a knife.
    applicability:
      conditions: Maryland Extension general microgreen instructions applied editorially to its listed
        magenta spreen crop; not tested species-specific optimum.
    evidence:
    - source_id: umd-spreen-micro2026
      relation: supports
      locator: Harvesting microgreens, step 1
  relations:
  - predicate: applies_to
    target: /crops/magenta-spreen-microgreens.md
---

# Grow magenta spreen microgreens in substrate trays

For [magenta spreen microgreens](../crops/magenta-spreen-microgreens.md). Use the maintained [draining tray and lightweight medium setup](../systems/indoor-microgreen-trays.md), labeled appropriate seed, light, thermometer, clean cutting tools and harvest container. This is a disclosed general-method transfer, not a measured crop-specific recipe.

Before sowing, resolve seed treatment suitability and [production water](../guides/microgreen-water-and-handling.md#water-quality). Apply the existing general microgreen [cleaning](../guides/corn-shoots-production.md#clean-before-sanitize), [sanitizer-label](../guides/corn-shoots-production.md#sanitizer-label) and [medium selection](../guides/corn-shoots-production.md#media-selection) guidance; corn-specific seed settings do not transfer.

<a id="fill"></a>
Fill the tray with moist soilless medium 1–1½ inches deep.[^umd-spreen-micro2026]

<a id="spacing"></a>
Use the general surface-sowing option of seeds 3/16–1/4 inch apart, then press gently into the medium.[^umd-spreen-micro2026]

<a id="temperature"></a>
Maryland gives 70–75°F as a general microgreen germination and growth range.[^umd-spreen-micro2026]

<a id="light"></a>
Provide about 16 hours of light daily under Maryland’s general microgreen guidance.[^umd-spreen-micro2026]

<a id="care"></a>
Keep medium moist without saturation, provide air circulation, and vent tray covers to limit excess humidity.[^umd-spreen-micro2026]

<a id="harvest"></a>
When true leaves have expanded, cut stems just above the medium with clean sharp scissors or a knife.[^umd-spreen-micro2026]

Editorial execution: sow one species per labeled tray, recording tray area and actual seed amount. The surface-spacing option is used rather than converting a general tablespoon measure into an unverified crop-specific seed mass. Do not apply the garden route's deep covering or nursery chilling automatically. If using a humidity cover, inspect and vent it regularly, removing it as seedlings emerge so they can receive light; no fixed crop-specific blackout duration is established.

Start with fresh nutrient-bearing potting mix and record its label. Maryland says its general short-cycle crop needs no added fertilizer; that is not evidence for an indefinite plain-water crop on an inert mat.[^umd-spreen-micro2026] If growth is prolonged or weak, inspect medium, light and moisture and obtain crop/product-specific advice before inventing a nutrient dose. Neither cited page supplies a species-specific pretreatment requirement; consult the actual seed supplier if emergence fails.

Distinguish seeds not emerging from emerged seedlings collapsing. Review seed identity/lot, actual temperature, wet/dry patches, saturation and ventilation. Apply the maintained [suspect-growth disposition](../guides/microgreen-water-and-handling.md#mold-disposition); improved conditions do not establish that an affected harvest is usable. Record losses and restart conditions separately from outcomes.

Keep cutting tools clear of substrate. Follow the [handling guide](../guides/microgreen-water-and-handling.md) for the distinction between packing and rinsing immediately before use. This route ends at fresh harvest and makes no refrigerated shelf-life claim. Plan a new sowing rather than assume regrowth; clean equipment and use fresh medium for the next attempt. Commercial handling and any holding period need additional evidence. [Sources](../sources/magenta-spreen-microgreens-research.md).


[^umd-spreen-micro2026]: [Jon Traunfeld, University of Maryland Extension — Growing Microgreens and Baby Greens Indoors; revised March 2026, page updated 8 May 2026](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors).

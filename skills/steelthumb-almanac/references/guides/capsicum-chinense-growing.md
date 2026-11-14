---
type: Guide
title: 'Growing Capsicum chinense: regional decisions'
description: Oregon orientation, site checks and unresolved system decisions.
status: draft
sources:
- id: osu-peppers
  title: Brooke Edmunds, James Myers and Ed Peachey — Grow your own peppers, OSU Extension
  resource: https://extension.oregonstate.edu/catalog/ec-1227-grow-your-own-peppers
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: oregon
    kind: recommendation
    statement: Outdoor Capsicum chinense production can be difficult in Oregon; OSU identifies warm microclimates
      and season extension as useful options.
    applicability:
      conditions: Oregon climate orientation, not a quantified cultivar comparison.
    evidence:
    - source_id: osu-peppers
      relation: supports
      locator: Capsicum chinense
  - id: transplant
    kind: recommendation
    statement: For its general pepper route, OSU waits until frost risk has passed and soil reaches at
      least 60°F; plant at the original rootball depth and water in.
    applicability:
      conditions: Oregon general pepper guidance, applied as a disclosed starting point for labeled chinense
        transplants.
    evidence:
    - source_id: osu-peppers
      relation: supports
      locator: Planting
    quantity:
      property: minimum_transplant_soil_temperature
      unit: degF
      value: 60
      basis: Soil, not night air; frost risk also must have passed.
  - id: moisture
    kind: recommendation
    statement: Maintain consistent soil moisture; dryness can contribute to flower loss.
    applicability:
      conditions: General pepper care, not a species-specific irrigation trial.
    evidence:
    - source_id: osu-peppers
      relation: supports
      locator: Irrigation; Bud and blossoms dropping or poor fruit set
  - id: cover
    kind: recommendation
    statement: Monitor covered plants and vent or remove row covers above 90°F.
    applicability:
      conditions: Temperature inside the cover; not an outdoor air or root-zone threshold.
    evidence:
    - source_id: osu-peppers
      relation: supports
      locator: Site selection and preparation — In-ground and raised beds
    quantity:
      property: cover_vent_threshold
      unit: degF
      value: 90
      basis: Inside row cover, remove or vent above this temperature.
---

# Growing Capsicum chinense: regional decisions

Start with labeled [Capsicum chinense](../crops/capsicum-chinense-peppers.md) stock, such as the [Hot Paper Lantern nursery route](../procedures/start-hot-paper-lantern.md). These paragraphs orient the next research and gardening decisions; they do not close a full greenhouse production protocol.

<a id="oregon"></a>
Outdoor Capsicum chinense production can be difficult in Oregon; OSU identifies warm microclimates and season extension as useful options.[^osu-peppers]

<a id="transplant"></a>
For its general pepper route, OSU waits until frost risk has passed and soil reaches at least 60°F; plant at the original rootball depth and water in.[^osu-peppers]

<a id="moisture"></a>
Maintain consistent soil moisture; dryness can contribute to flower loss.[^osu-peppers]

<a id="cover"></a>
Monitor covered plants and vent or remove row covers above 90°F.[^osu-peppers]

Choose drainage, space and fertility using local soil assessment and the cultivar’s instructions. The general OSU pot example is not adopted as a tested Hot Paper Lantern volume. Bed spacing and complete cultivar support/feeding decisions remain unresolved in this collection; inspect the current packet and local production guidance before laying out a planting. Obtain fertilizer rates from an appropriate test recommendation and product label, not from the species name.

## Investigate

Editorial check sequence: distinguish failure to flower from flowers dropping or fruit failing to color. Record cultivar, planting date, root-zone moisture, day/night conditions and covered-space temperature. Review drying and insufficient season length separately. Inspect leaves and roots when growth declines; persistent lesions or wilt require local diagnosis. Track subsequent flowers and fruit rather than treating lost flowers as recoverable. Do not infer calcium deficiency or apply extra fertilizer from poor set alone.

For ripe fruit use the [named harvest procedure](../procedures/harvest-hot-paper-lantern.md). [Evidence and limits](../sources/capsicum-chinense-research.md) retain the distinction between supplier nursery advice and Oregon general care. Full hardening, pot layout, support, tropical seasons, humidity/pollination control and nutrient-solution methods remain open.


[^osu-peppers]: [Brooke Edmunds, James Myers and Ed Peachey — Grow your own peppers, OSU Extension](https://extension.oregonstate.edu/catalog/ec-1227-grow-your-own-peppers).

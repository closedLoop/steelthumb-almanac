---
type: Guide
title: Ontario supplier cabbage planning inputs
description: OSC seed and field settings alongside a separate Brant County calendar.
status: draft
sources:
- id: osc-catalogue-2026
  title: OSC Seeds — 2026 Seed Catalogue, printed p. 10
  resource: https://www.oscseeds.com/wp-content/uploads/2025/11/OSC_Guide_2026_web.pdf
- id: walters-brant-calendar
  title: Walter’s Greenhouses — When to Plant Your Vegetable Garden!, HTML publication metadata 10 April
    2026
  resource: https://waltersgreenhouse.ca/when-to-plant-your-vegetable-garden/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed
    kind: descriptive
    statement: OSC advises indoor sowing in soilless mix five weeks before the last frost date, 6 mm deep,
      at 21°C for its stated 7–10-day germination period.
    applicability:
      conditions: OSC 2026 catalog general heading-cabbage guidance; supplier reference, not an Ontario-wide
        trial or calendar.
    evidence:
    - source_id: osc-catalogue-2026
      relation: supports
      locator: p. 10, How to Grow
  - id: plant-out
    kind: descriptive
    statement: OSC calls for slightly cooler growth after germination, hardening, and outdoor planting
      in late May.
    applicability:
      conditions: OSC 2026 catalog general heading-cabbage guidance; supplier reference, not an Ontario-wide
        trial or calendar.
    evidence:
    - source_id: osc-catalogue-2026
      relation: supports
      locator: p. 10, Transplanting
  - id: spacing
    kind: descriptive
    statement: OSC’s general cabbage spacing is 45 cm between plants and 75 cm between rows.
    applicability:
      conditions: OSC 2026 catalog general heading-cabbage guidance; supplier reference, not an Ontario-wide
        trial or calendar.
    evidence:
    - source_id: osc-catalogue-2026
      relation: supports
      locator: p. 10, Transplanting
  - id: brant-coldframe
    kind: descriptive
    statement: Walter’s Brant County calendar places cabbage sowing into a cold frame in April.
    applicability:
      conditions: Brant County, Ontario garden-centre guidance; no cold-frame temperature or cultivar
        specified.
    evidence:
    - source_id: walters-brant-calendar
      relation: supports
      locator: April
  - id: brant-direct
    kind: descriptive
    statement: Walter’s Brant County calendar includes cabbage among cold crops for direct sowing or planting
      purchased starts in early May.
    applicability:
      conditions: Brant County, Ontario garden-centre guidance; not all Ontario climates or all maturity
        classes.
    evidence:
    - source_id: walters-brant-calendar
      relation: supports
      locator: May
---

# Ontario supplier cabbage planning inputs

Plan [heading cabbage](../crops/cabbage.md) by matching the source, material and growing system to your location. The OSC catalog and Walter’s calendar are separate accounts; neither constitutes a complete tested regional program.

<a id="seed"></a>
OSC advises indoor sowing in soilless mix five weeks before the last frost date, 6 mm deep, at 21°C for its stated 7–10-day germination period.[^osc-catalogue-2026]

<a id="plant-out"></a>
OSC calls for slightly cooler growth after germination, hardening, and outdoor planting in late May.[^osc-catalogue-2026]

<a id="spacing"></a>
OSC’s general cabbage spacing is 45 cm between plants and 75 cm between rows.[^osc-catalogue-2026]

<a id="brant-coldframe"></a>
Walter’s Brant County calendar places cabbage sowing into a cold frame in April.[^walters-brant-calendar]

<a id="brant-direct"></a>
Walter’s Brant County calendar includes cabbage among cold crops for direct sowing or planting purchased starts in early May.[^walters-brant-calendar]

## Choose and complete a route

OSC’s late-May transplant example and Walter’s early-May planting/direct-sowing example are not interchangeable dates. Select a local frost/weather plan and cultivar before using either. A cold frame is not the same nursery environment as indoor soilless production. Do not average dates or infer a safe minimum temperature from the month names.

The OSC seed temperature is a germination setting; the later cooler temperature is not quantified. Container size, seed count/thinning, nursery watering/light/nutrients, hardening endpoint, field placement depth and subsequent care need separate inputs. Obtain those from current packet/product instructions and local extension guidance before sowing or transplanting. The [prairie tasks](../procedures/sow-cabbage-prairies.md) are separately scoped alternatives, not automatic missing steps for this plan.

[Red Express](../cultivars/cabbage-red-express.md) has a specific supplier spacing statement that differs from the general layout. The [OSC harvest task](../procedures/harvest-cabbage-osc.md) supplies a separate readiness and cutting method. [Source limits and next evidence](../sources/cabbage-ontario-research.md).


[^osc-catalogue-2026]: [OSC Seeds — 2026 Seed Catalogue, printed p. 10](https://www.oscseeds.com/wp-content/uploads/2025/11/OSC_Guide_2026_web.pdf).

[^walters-brant-calendar]: [Walter’s Greenhouses — When to Plant Your Vegetable Garden!, HTML publication metadata 10 April 2026](https://waltersgreenhouse.ca/when-to-plant-your-vegetable-garden/).

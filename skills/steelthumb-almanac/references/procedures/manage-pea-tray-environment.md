---
type: Procedure
title: Manage the environment around indoor pea-shoot trays
description: General extension light and temperature settings, with a supplier light-deficiency check
  and explicit cultivar limits.
status: draft
sources:
- id: usu-microgreens-2026
  title: Stephen Beck — Grow Your Own Microgreens, Utah State University Extension, updated January 2026
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
- id: mumms-dgs
  title: Mumm’s Sprouting Seeds — Pea, Dwarf Grey Sugar, PDG
  resource: https://commercial.sprouting.com/products/pea-dwarf-grey-sugar
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: light-cycle
    kind: recommendation
    statement: USU specifies 18 hours of light followed by 6 hours of darkness.
    applicability:
      conditions: USU general indoor microgreen guidance, explicitly listing pea; not a Dwarf Grey Sugar
        cultivar trial or a recirculating-system specification.
    evidence:
    - source_id: usu-microgreens-2026
      relation: supports
      locator: General Guidelines; Turn On the Lights
    quantity:
      property: daily_light_duration
      unit: h
      value: 18
      basis: Daily light phase after the covered germination stage; remaining 6 hours dark. No PPFD or
        daily light integral specified.
  - id: germination
    kind: recommendation
    statement: USU specifies 74°F during germination.
    applicability:
      conditions: USU general indoor microgreen guidance, explicitly listing pea; not a Dwarf Grey Sugar
        cultivar trial or a recirculating-system specification.
    evidence:
    - source_id: usu-microgreens-2026
      relation: supports
      locator: General Guidelines — Temperature
    quantity:
      property: growing_temperature
      unit: degF
      value: 74
      basis: General microgreen target for germination; source does not specify sensor location or a root-zone
        temperature.
  - id: lights-on
    kind: recommendation
    statement: USU specifies 72°F during the lights-on period.
    applicability:
      conditions: USU general indoor microgreen guidance, explicitly listing pea; not a Dwarf Grey Sugar
        cultivar trial or a recirculating-system specification.
    evidence:
    - source_id: usu-microgreens-2026
      relation: supports
      locator: General Guidelines — Temperature
    quantity:
      property: growing_temperature
      unit: degF
      value: 72
      basis: General microgreen target for the lights-on period; source does not specify sensor location
        or a root-zone temperature.
  - id: lights-off
    kind: recommendation
    statement: USU specifies 68°F during the lights-off period.
    applicability:
      conditions: USU general indoor microgreen guidance, explicitly listing pea; not a Dwarf Grey Sugar
        cultivar trial or a recirculating-system specification.
    evidence:
    - source_id: usu-microgreens-2026
      relation: supports
      locator: General Guidelines — Temperature
    quantity:
      property: growing_temperature
      unit: degF
      value: 68
      basis: General microgreen target for the lights-off period; source does not specify sensor location
        or a root-zone temperature.
  - id: airflow
    kind: recommendation
    statement: USU recommends continuous gentle air movement around the plants.
    applicability:
      conditions: USU general indoor microgreen guidance, explicitly listing pea; not a Dwarf Grey Sugar
        cultivar trial or a recirculating-system specification.
    evidence:
    - source_id: usu-microgreens-2026
      relation: supports
      locator: Airflow
  - id: leggy
    kind: recommendation
    statement: Mumm’s advises that unusually tall, leggy microgreens may need more light.
    applicability:
      conditions: General soil-method directions on the named Dwarf Grey Sugar product page; a possible
        cause, not a diagnosis or measured intensity prescription.
    evidence:
    - source_id: mumms-dgs
      relation: supports
      locator: Soil Method — step 7
  relations:
  - predicate: applies_to
    target: /crops/pea-shoots.md
  - predicate: applies_to
    target: /systems/indoor-microgreen-trays.md
---

# Manage the environment around indoor pea-shoot trays

Use this task to plan and monitor indoor conditions for green [pea shoots](../crops/pea-shoots.md) in [substrate trays](../systems/indoor-microgreen-trays.md). It complements a sowing/harvest procedure; it does not specify a nutrient solution, replace seed-lot directions or establish a hydroponic system. USU lists peas among its microgreen crops but does not name Dwarf Grey Sugar. Applying these general settings to the [Johnny’s tray route](grow-dwarf-grey-sugar-pea-shoots.md) is an editorial combination, not a tested combined recipe.

## Prepare and choose the method

Have a grow light and timer, an adjustable gentle fan, and a way to measure and manage the growing environment. Use equipment according to its instructions and keep its settings with the crop record. Choose the sowing and cover-removal procedure before starting. The Johnny’s route removes its contact cover when seedlings lift it; USU describes a different weighted-contact then inverted-cover sequence. This task does not add that USU blackout sequence to Johnny’s method.

## Set the light and temperature phases

<a id="light-cycle"></a>
USU specifies 18 hours of light followed by 6 hours of darkness.[^usu-microgreens-2026]

Set the timer for the exposed green-growth phase after removing the germination cover. Check an actual on/off cycle. Duration does not establish intensity: obtain fixture output and placement guidance, then assess the plants. Neither USU nor the inspected supplier page supplies a pea-specific PPFD target here.

<a id="germination"></a>
USU specifies 74°F during germination.[^usu-microgreens-2026]

<a id="lights-on"></a>
USU specifies 72°F during the lights-on period.[^usu-microgreens-2026]

<a id="lights-off"></a>
USU specifies 68°F during the lights-off period.[^usu-microgreens-2026]

Keep the three phases distinct. For implementation, record where temperature is measured beside the crop and observe both light and dark periods. The source does not identify sensor location or authorize setting a root-heating mat to these values. If the room cannot maintain the selected conditions, record the actual range and seek an appropriate regional/fixture plan rather than describe the target as achieved. These are general targets, not demonstrated optimum or tolerance limits for the named pea lot.

<a id="airflow"></a>
USU recommends continuous gentle air movement around the plants.[^usu-microgreens-2026]

Use gentle fan movement and monitor medium moisture under the actual airflow. The linked sowing procedure owns watering and drainage. Air movement is not a treatment that makes suspect greens edible; follow the [water and handling guide](../guides/microgreen-water-and-handling.md).

## Check growth and follow up

<a id="leggy"></a>
Mumm’s advises that unusually tall, leggy microgreens may need more light.[^mumms-dgs]

For tall weak growth, check whether the cover was removed at the chosen method's cue, whether the timer actually switches on, and whether the light reaches the whole tray. Then assess fixture placement and output against its instructions. This is an editorial diagnostic sequence: the supplier identifies insufficient light as a possible cause but supplies no numeric correction. Compare subsequent growth after the change; record the light, schedule, measured temperatures and response. A photoperiod alone cannot rule out inadequate intensity.

Do not change the intended harvest stage simply to satisfy a calendar. Return to the selected [Dwarf Grey Sugar harvest cue](grow-dwarf-grey-sugar-pea-shoots.md#size) if using that route. For collapsing, moldy or otherwise suspect growth, use its failure and handling guidance; diagnose moisture and plant health separately from leggy growth.

Nutrient charge and feeding, measured intensity, cultivar response, equipment capacity and regional heat/humidity management remain unresolved. These settings do not establish harvest yield, food safety or performance in aquaponics or aeroponics. No actual grower outcome supplied.

[Evidence and alternative methods](../sources/pea-tray-environment-research.md).

[^usu-microgreens-2026]: [Stephen Beck — Grow Your Own Microgreens, Utah State University Extension, updated January 2026](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens).

[^mumms-dgs]: [Mumm’s Sprouting Seeds — Pea, Dwarf Grey Sugar, PDG](https://commercial.sprouting.com/products/pea-dwarf-grey-sugar).

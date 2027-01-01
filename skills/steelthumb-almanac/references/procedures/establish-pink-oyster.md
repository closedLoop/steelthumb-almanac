---
type: Procedure
title: Fruit Field & Forest pink oyster blocks
description: Supplier-specific ready-to-fruit setup and monitoring; spawn production
  and substrate recipes remain separate research tasks.
status: draft
sources:
- id: ff-oyster-rtf
  title: How to Grow Oysters from Ready to Fruit Blocks — Field & Forest Products
  resource: https://fieldforest.net/how-to-grow-oysters-from-ready-to-fruit-blocks/
- id: ff-pink-spawn
  title: Pink Oyster (Pleurotus djamor) Grain Spawn — Field & Forest Products
  resource: https://fieldforest.net/pink-oyster-pleurotus-djamor-grain-spawn/
- id: cornell-indoor
  title: Indoor Mushroom Production — Cornell Small Farms
  resource: https://smallfarms.cornell.edu/resources/indoor-production/
- id: ccohs-hp-html
  title: CCOHS — Hypersensitivity Pneumonitis; fact sheet revised 2023-09-14, HTML
    inspected 2026-12-31
  resource: https://www.ccohs.ca/oshanswers/diseases/alveolitis.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rtf-start-now
    kind: recommendation
    statement: Start Field & Forest pink blocks on arrival; its refrigeration option
      excludes pink oysters.
    applicability:
      conditions: Field & Forest Pink Oyster ready-to-fruit blocks in a controlled
        grow space; not grain spawn, self-made substrates or another supplier’s kit.
    evidence:
    - source_id: ff-oyster-rtf
      relation: supports
      locator: At a glance, paragraph after Find the blocks
  - id: rtf-room-temperature
    kind: recommendation
    statement: Keep the fruiting space at 68–85°F.
    applicability:
      conditions: Field & Forest Pink Oyster ready-to-fruit blocks in a controlled
        grow space; not grain spawn, self-made substrates or another supplier’s kit.
    evidence:
    - source_id: ff-oyster-rtf
      relation: supports
      locator: 'Setting up, step 1: Pink temperature'
    quantity:
      property: fruiting_air_temperature
      unit: degF
      min: 68
      max: 85
      basis: Supplier Pink RTF room setting.
  - id: rtf-humidity
    kind: recommendation
    statement: The detailed setup specifies humidity above 90%; the summary instead
      says 90%.
    applicability:
      conditions: Field & Forest Pink Oyster ready-to-fruit blocks in a controlled
        grow space; not grain spawn, self-made substrates or another supplier’s kit.
    evidence:
    - source_id: ff-oyster-rtf
      relation: supports
      locator: At a glance versus Setting up step 1
  - id: rtf-light
    kind: recommendation
    statement: Provide indirect daylight or supplemental light; the supplier describes
      its daily duration as at least 10–12 hours.
    applicability:
      conditions: Field & Forest Pink Oyster ready-to-fruit blocks in a controlled
        grow space; not grain spawn, self-made substrates or another supplier’s kit.
    evidence:
    - source_id: ff-oyster-rtf
      relation: supports
      locator: Setting up step 1
    quantity:
      property: reported_minimum_daily_light_duration
      unit: h/d
      min: 10
      max: 12
      basis: Supplier minimum is phrased as at least 10–12 hours; this is not a maximum
        photoperiod or a lux target.
  - id: rtf-bag-openings
    kind: recommendation
    statement: Cut a 1-inch X on each of four sides and two on the base; tuck the
      folded bag top underneath the inverted block.
    applicability:
      conditions: Field & Forest Pink Oyster ready-to-fruit blocks in a controlled
        grow space; not grain spawn, self-made substrates or another supplier’s kit.
    evidence:
    - source_id: ff-oyster-rtf
      relation: supports
      locator: Setting up step 2; Figure 1 visually inspected
  - id: rtf-pins
    kind: recommendation
    statement: The supplier expects pins 6–21 days after opening.
    applicability:
      conditions: Field & Forest Pink Oyster ready-to-fruit blocks in a controlled
        grow space; not grain spawn, self-made substrates or another supplier’s kit.
    evidence:
    - source_id: ff-oyster-rtf
      relation: supports
      locator: Maintaining and monitoring
    quantity:
      property: time_to_pins
      unit: d
      min: 6
      max: 21
      basis: RTF oyster directions, not a pink-only trial or incubation time.
  - id: rtf-long-stems
    kind: recommendation
    statement: Long stems can reflect low light or excess CO2; inspect both light
      and fresh-air supply.
    applicability:
      conditions: Field & Forest Pink Oyster ready-to-fruit blocks in a controlled
        grow space; not grain spawn, self-made substrates or another supplier’s kit.
    evidence:
    - source_id: ff-oyster-rtf
      relation: supports
      locator: Maintaining and monitoring
  - id: rtf-dryness
    kind: recommendation
    statement: If humidity is low, mist blocks daily with fresh water; overly dry
      conditions can stop development.
    applicability:
      conditions: Field & Forest Pink Oyster ready-to-fruit blocks in a controlled
        grow space; not grain spawn, self-made substrates or another supplier’s kit.
    evidence:
    - source_id: ff-oyster-rtf
      relation: supports
      locator: Maintaining and monitoring
  relations:
  - predicate: applies_to
    target: /crops/pink-oyster.md
---

# Fruit Field & Forest pink oyster blocks

This is a route for [pink oyster](../crops/pink-oyster.md) ready-to-fruit blocks. Read the product label before starting. Cornell distinguishes spawn used to inoculate substrate from blocks ready for the fruiting space; the two purchases require different work.[^cornell-indoor]

## Before opening

Have the labeled block, clean shelf, clean knife, fresh water, temperature/humidity measurement and a controllable growing space. Plan lighting and fresh-air exchange before arrival. These are editorial prerequisites for implementing the supplier’s settings, not a room-construction design. If temperature, humidity or ventilation cannot be maintained, arrange a suitable space before ordering.

<a id="rtf-start-now"></a>
Start Field & Forest pink blocks on arrival; its refrigeration option excludes pink oysters.[^ff-oyster-rtf]

Keep harvested food separate from living blocks; [food refrigeration](store-pink-oyster.md) serves a different purpose.

## Set conditions and open the bag

<a id="rtf-room-temperature"></a>
Keep the fruiting space at 68–85°F.[^ff-oyster-rtf]

<a id="rtf-humidity"></a>
The detailed setup specifies humidity above 90%; the summary instead says 90%.[^ff-oyster-rtf]

<a id="rtf-light"></a>
Provide indirect daylight or supplemental light; the supplier describes its daily duration as at least 10–12 hours.[^ff-oyster-rtf]

<a id="rtf-bag-openings"></a>
Cut a 1-inch X on each of four sides and two on the base; tuck the folded bag top underneath the inverted block.[^ff-oyster-rtf]

Use the detailed humidity instruction provisionally; ask the supplier to clarify the summary discrepancy and upper limit. It is not evidence for a broader 85–95% range. The instructions specify regular fresh-air exchange but no fan rate or CO2 setpoint; do not copy another strain’s numbers. Record your measured conditions and obtain setup advice if airflow is unresolved.

The X-cut branch is selected here; diagonal cuts are a different supplier option. Figure 1 confirms the inverted arrangement. Do not strip away the bag or substitute top-fruiting directions from a different mushroom.

## Monitor development

<a id="rtf-pins"></a>
The supplier expects pins 6–21 days after opening.[^ff-oyster-rtf]

<a id="rtf-long-stems"></a>
Long stems can reflect low light or excess CO2; inspect both light and fresh-air supply.[^ff-oyster-rtf]

<a id="rtf-dryness"></a>
If humidity is low, mist blocks daily with fresh water; overly dry conditions can stop development.[^ff-oyster-rtf]

Editorial follow-up: log opening date, conditions and appearance. Compare elongated growth against both lighting and ventilation records rather than diagnosing CO2 from shape alone. Recheck new growth after a justified adjustment. For drying, compare measured humidity with the setup instruction; misting does not establish that an aborted cluster will recover. Contact the supplier with product identity and records if development fails or contamination is suspected; do not use suspect fruiting bodies as food.

## Harvest and restart

Continue with [picking and subsequent flush care](harvest-pink-oyster.md). That task links fresh-food storage. This route does not specify a mass yield or guarantee later flushes.

## Spawn and self-made substrate remain separate

<a id="fungi-not-plant"></a>
<a id="never-refrigerate-spawn"></a>
<a id="straw-and-fast-colonization"></a>
<a id="warm-fruiting-side-slits"></a>
The linked [source notes](../sources/pink-oyster-research.md#cultivation-scope) distinguish grain spawn, Mycelia M2708 incubation and RTF settings. Self-made straw/sawdust blocks still need a verified recipe, preparation method, spawn-rate basis, moisture endpoint and container ventilation. A reported colonization period does not fill those gaps.

<a id="pink-tent-vent-ppe"></a>
For respiratory exposure, CCOHS prioritizes dust controls and ventilation, with respirator selection based on the actual airborne hazard and a respiratory-protection program where required.[^ccohs-hp-html] This is general occupational guidance adapted as a planning boundary, not a demonstrated pink-oyster tent filter specification. Obtain competent assessment before scaling indoor production; a generic mask instruction is not a ventilation design.


[^ff-oyster-rtf]: [How to Grow Oysters from Ready to Fruit Blocks — Field & Forest Products](https://fieldforest.net/how-to-grow-oysters-from-ready-to-fruit-blocks/).

[^ff-pink-spawn]: [Pink Oyster (Pleurotus djamor) Grain Spawn — Field & Forest Products](https://fieldforest.net/pink-oyster-pleurotus-djamor-grain-spawn/).

[^cornell-indoor]: [Indoor Mushroom Production — Cornell Small Farms](https://smallfarms.cornell.edu/resources/indoor-production/).

[^ccohs-hp-html]: [CCOHS — Hypersensitivity Pneumonitis; fact sheet revised 2023-09-14, HTML inspected 2026-12-31](https://www.ccohs.ca/oshanswers/diseases/alveolitis.html).

---
type: Procedure
title: Care for lemongrass and investigate leaf damage
description: Moisture, nutrient decisions and distinguishing observations for rust versus mites.
status: draft
sources:
- id: rhs-lemongrass
  title: RHS Advice Team — How to Grow Lemon Grass
  resource: https://www.rhs.org.uk/herbs/lemongrass/grow-your-own
- id: usu-lemongrass
  title: Terra Linse and Dan Drost — How to Grow Lemongrass in Your Garden, May 2020
  resource: https://extension.usu.edu/yardandgarden/research/lemongrass-in-the-garden
- id: uc-lemongrass
  title: Shufang Tian and colleagues — Lemongrass Production Guidelines for Small-scale Growers in California,
    September 2026
  resource: https://ucanr.edu/program/uc-small-farms-network/article/lemongrass
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Keep container compost evenly moist during active growth; water ground plants until rooted
      and subsequently in dry spells in the RHS route.
    applicability:
      conditions: Cymbopogon citratus, RHS UK container/home-garden route.
    evidence:
    - source_id: rhs-lemongrass
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: For pots, RHS offers spring slow-release general fertilizer or general liquid feed every
      2–3 weeks through late summer.
    applicability:
      conditions: Cymbopogon citratus, RHS UK container/home-garden route.
    evidence:
    - source_id: rhs-lemongrass
      relation: supports
      locator: Feeding
    quantity:
      property: liquid_feed_interval
      unit: week
      min: 2
      max: 3
      basis: RHS active-season alternative; product concentration and dose must come from its label.
  - id: soil-test
    kind: recommendation
    statement: Determine ground fertilizer needs from a soil test and follow its recommendations.
    applicability:
      conditions: Cymbopogon citratus, USU Utah home-garden guidance.
    evidence:
    - source_id: usu-lemongrass
      relation: supports
      locator: Soil Preparation
  - id: rust
    kind: recommendation
    statement: Lemongrass rust can produce elongated dark-brown stripes on both leaf surfaces; reduce
      overhead watering, allow airflow and remove diseased material.
    applicability:
      conditions: Culinary lemongrass, predominantly Cymbopogon citratus, UC California small-farm guidance.
    evidence:
    - source_id: uc-lemongrass
      relation: supports
      locator: Disease Management
  - id: mites
    kind: recommendation
    statement: Spider mites can cause pale speckling and sometimes webbing; inspect leaf undersides and
      stems.
    applicability:
      conditions: Culinary lemongrass, predominantly Cymbopogon citratus, UC California small-farm guidance.
    evidence:
    - source_id: uc-lemongrass
      relation: supports
      locator: Pest Management
  relations:
  - predicate: applies_to
    target: /crops/lemongrass.md
---

# Care for lemongrass and investigate leaf damage

Start with the [stock and system record](establish-lemongrass.md). Keep weather, irrigation and fertilizer details. The UK moisture branch is not a California field irrigation budget; inspect the root zone rather than assigning a fixed timer.

<a id="water"></a>
Keep container compost evenly moist during active growth; water ground plants until rooted and subsequently in dry spells in the RHS route.[^rhs-lemongrass]

<a id="feed"></a>
For pots, RHS offers spring slow-release general fertilizer or general liquid feed every 2–3 weeks through late summer.[^rhs-lemongrass]

<a id="soil-test"></a>
Determine ground fertilizer needs from a soil test and follow its recommendations.[^usu-lemongrass]

<a id="rust"></a>
Lemongrass rust can produce elongated dark-brown stripes on both leaf surfaces; reduce overhead watering, allow airflow and remove diseased material.[^uc-lemongrass]

<a id="mites"></a>
Spider mites can cause pale speckling and sometimes webbing; inspect leaf undersides and stems.[^uc-lemongrass]

Choose one feeding branch and obtain the actual label rate and suitability for the compost; a frequency alone is not a dose. Soil fertility and large-field application rates are not transplanted into a small pot. This collection does not prescribe an untested combined Utah/UK fertilizer programme.

<a id="investigate"></a>
## Investigate damage and follow up

Editorial check: distinguish elongated brown lesions on both leaf surfaces from fine speckling with visible mites or webbing. Also record uniform tip drying, recent cold exposure and whether roots are dry or persistently wet. Brown tissue alone cannot identify rust; a photograph or local diagnosis may be needed before disease-specific action.

For the matching rust concern, use the sourced airflow, overhead-water and sanitation measures. For speckling, inspect for actual pests and obtain local identification before selecting treatment; no pesticide recipe is adopted. Record whether lesions spread and whether new leaves remain healthy after changing the relevant condition. Persistent collapse or unidentified stem damage needs plant-health referral. Existing dead tissue is not evidence of recovery.

Use [winter care](overwinter-lemongrass.md) when growth slows and [harvest readiness](harvest-lemongrass.md) before cutting stems. [Crop](../crops/lemongrass.md) · [Sources](../sources/lemongrass-research.md).


[^rhs-lemongrass]: [RHS Advice Team — How to Grow Lemon Grass](https://www.rhs.org.uk/herbs/lemongrass/grow-your-own).
[^usu-lemongrass]: [Terra Linse and Dan Drost — How to Grow Lemongrass in Your Garden, May 2020](https://extension.usu.edu/yardandgarden/research/lemongrass-in-the-garden).
[^uc-lemongrass]: [Shufang Tian and colleagues — Lemongrass Production Guidelines for Small-scale Growers in California, September 2026](https://ucanr.edu/program/uc-small-farms-network/article/lemongrass).

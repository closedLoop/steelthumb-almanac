---
type: Procedure
title: Care for rosemary indoors over winter
description: Iowa rosemary care with a disclosed general-herb supplemental-light branch.
status: draft
sources:
- id: isu-rosemary2024
  title: Aaron Steil, Iowa State University — Alternative Christmas Trees, Rosemary section; reviewed
    October 2024
  resource: https://yardandgarden.extension.iastate.edu/how-to/alternative-christmas-trees
- id: isu-indoor-herbs2024
  title: Aaron Steil, Iowa State University — Can I grow herbs indoors over the winter?; updated March
    19, 2024
  resource: https://yardandgarden.extension.iastate.edu/faq/can-i-grow-herbs-indoors-over-winter
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: winter
    kind: descriptive
    statement: Iowa State describes rosemary as not winter-hardy in Iowa, with indoor overwintering and
      outdoor summer container culture as an option.
    applicability:
      conditions: Iowa extension indoor rosemary care; established potted culinary plant, not an outdoor
        hardiness guarantee for other regions.
    evidence:
    - source_id: isu-rosemary2024
      relation: supports
      locator: Rosemary, second paragraph
  - id: sun
    kind: recommendation
    statement: Provide indoor rosemary at least six hours of direct sunlight daily.
    applicability:
      conditions: Iowa extension indoor rosemary care; established potted culinary plant, not an outdoor
        hardiness guarantee for other regions.
    evidence:
    - source_id: isu-rosemary2024
      relation: supports
      locator: Rosemary, first paragraph
    quantity:
      property: minimum_direct_sun_duration
      unit: h/day
      value: 6
      basis: Rosemary-specific indoor advice, not a grow-light intensity or photoperiod.
  - id: water
    kind: recommendation
    statement: Water thoroughly when the soil is dry to the touch, and empty water from sleeves or trays.
    applicability:
      conditions: Iowa extension indoor rosemary care; established potted culinary plant, not an outdoor
        hardiness guarantee for other regions.
    evidence:
    - source_id: isu-rosemary2024
      relation: supports
      locator: Rosemary, first paragraph
  - id: scout
    kind: recommendation
    statement: Inspect indoor rosemary frequently for spider mites and other indoor pests.
    applicability:
      conditions: Iowa extension indoor rosemary care; established potted culinary plant, not an outdoor
        hardiness guarantee for other regions.
    evidence:
    - source_id: isu-rosemary2024
      relation: supports
      locator: Rosemary, first paragraph
  - id: lamp
    kind: recommendation
    statement: Iowa State notes that rosemary may need supplemental light and gives a 12–16-hour daily
      grow-light timer schedule for indoor herbs.
    applicability:
      conditions: Iowa extension indoor rosemary care; established potted culinary plant, not an outdoor
        hardiness guarantee for other regions.
    evidence:
    - source_id: isu-indoor-herbs2024
      relation: supports
      locator: Answer, light paragraph
    quantity:
      property: grow_light_timer_duration
      unit: h/day
      min: 12
      max: 16
      basis: General indoor-herb schedule explicitly including rosemary; fixture intensity and distance
        unspecified.
  - id: stretch
    kind: recommendation
    statement: Long, lanky indoor-herb growth is a reason to check whether more light is needed.
    applicability:
      conditions: Iowa extension indoor rosemary care; established potted culinary plant, not an outdoor
        hardiness guarantee for other regions.
    evidence:
    - source_id: isu-indoor-herbs2024
      relation: supports
      locator: Answer, light paragraph
  relations:
  - predicate: applies_to
    target: /crops/rosemary.md
---

# Care for rosemary indoors over winter

Start with a labeled [culinary rosemary plant](../crops/rosemary.md) in a draining pot. This task covers indoor maintenance; the precise autumn move-in date, acclimation sequence and spring return still require local weather and stock-specific guidance. A decorative plant's treatment history must be suitable for the intended culinary use.

<a id="winter"></a>
Iowa State describes rosemary as not winter-hardy in Iowa, with indoor overwintering and outdoor summer container culture as an option.[^isu-rosemary2024]

The UK [outdoor care route](tend-rosemary.md) does not establish Iowa winter survival. Nor does Iowa's statement settle cultivar survival in Ontario, Sweden or every continental site. Choose indoor space and a local transition plan before winter exposure becomes unavoidable.

## Light and water

<a id="sun"></a>
Provide indoor rosemary at least six hours of direct sunlight daily.[^isu-rosemary2024]

<a id="water"></a>
Water thoroughly when the soil is dry to the touch, and empty water from sleeves or trays.[^isu-rosemary2024]

Inspect the actual potting medium before watering; this is not a fixed weekly schedule or a direction to dry the entire root ball completely. Container volume, medium and indoor conditions change the interval. Record watering and drainage if the plant declines.

<a id="lamp"></a>
Iowa State notes that rosemary may need supplemental light and gives a 12–16-hour daily grow-light timer schedule for indoor herbs.[^isu-indoor-herbs2024]

<a id="stretch"></a>
Long, lanky indoor-herb growth is a reason to check whether more light is needed.[^isu-indoor-herbs2024]

The lamp interval is a general-herb extension recommendation, explicitly linked here to a source that names rosemary. It is not a measured rosemary optimum. Direct-sun hours and lamp timer hours are different quantities; do not add them into an unsupported daily-light target. Select fixture intensity/distance using its instructions, and observe subsequent growth before changing several settings together.

## Inspect and follow up

<a id="scout"></a>
Inspect indoor rosemary frequently for spider mites and other indoor pests.[^isu-rosemary2024]

Editorial investigation: distinguish stretched growth from drying foliage, persistently wet medium and visible pest signs. Record observations before choosing a response. Scouting alone is not a diagnosis or a pesticide recommendation; obtain plant-health identification when needed. The [general care task](tend-rosemary.md) keeps wet-root and woody-growth checks separate.

No rosemary-specific indoor temperature, humidity, fertilizer concentration or harvest-frequency target is established by these passages. Do not borrow temperature limits from the source's adjacent conifer sections. Indoor survival is not proof of winter culinary yield. Use the [sprig-picking task](harvest-rosemary.md) only when the plant has sufficient growth, and record recovery. [Source notes](../sources/rosemary-research.md).


[^isu-rosemary2024]: [Aaron Steil, Iowa State University — Alternative Christmas Trees, Rosemary section; reviewed October 2024](https://yardandgarden.extension.iastate.edu/how-to/alternative-christmas-trees).
[^isu-indoor-herbs2024]: [Aaron Steil, Iowa State University — Can I grow herbs indoors over the winter?; updated March 19, 2024](https://yardandgarden.extension.iastate.edu/faq/can-i-grow-herbs-indoors-over-winter).

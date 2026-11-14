---
type: Procedure
title: Pot on naranjilla seedlings and plan acclimation
description: A disclosed general seedling-handling adaptation with lulo-specific outdoor eligibility.
status: draft
sources:
- id: rhs-prick
  title: RHS — How to prick out seedlings into modules; date unspecified
  resource: https://www.rhs.org.uk/education-learning/school-gardening/resources/getting-started/how-to-prick-out-seedlings-into-modules
- id: umd-seedlings
  title: University of Maryland Extension — Care of Vegetable Seedlings; updated 20 February 2023
  resource: https://extension.umd.edu/resource/care-vegetable-seedlings
- id: entresemillas-lulo-blog
  title: EntreSemillas — Cómo sembrar semillas de lulo o naranjilla paso a paso; 1 March 2026
  resource: https://entresemillas.com/blog/como-sembrar-semillas-de-lulo-o-naranjilla-paso-a-paso/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: prepare
    kind: recommendation
    statement: RHS advises watering seedlings before pricking out and preparing the receiving containers
      in advance.
    applicability:
      conditions: General seedling practice adapted editorially to seed-grown lulo; not a lulo-specific
        nursery trial.
    evidence:
    - source_id: rhs-prick
      relation: supports
      locator: Introduction; Step by step 1–3
  - id: handle
    kind: recommendation
    statement: RHS advises easing seedlings out with a dibber or similar tool while holding a leaf rather
      than the stem.
    applicability:
      conditions: General seedling practice adapted editorially to seed-grown lulo; not a lulo-specific
        nursery trial.
    evidence:
    - source_id: rhs-prick
      relation: supports
      locator: Step by step 4–5
  - id: water-in
    kind: recommendation
    statement: Maryland Extension advises firming medium around the moved seedling and watering gently.
    applicability:
      conditions: General seedling practice adapted editorially to seed-grown lulo; not a lulo-specific
        nursery trial.
    evidence:
    - source_id: umd-seedlings
      relation: supports
      locator: How to transplant seedlings
  - id: moisture
    kind: recommendation
    statement: Maryland Extension recommends keeping seedling growing medium moist rather than saturated.
    applicability:
      conditions: General seedling practice adapted editorially to seed-grown lulo; not a lulo-specific
        nursery trial.
    evidence:
    - source_id: umd-seedlings
      relation: supports
      locator: Water
  - id: feed
    kind: recommendation
    statement: Maryland Extension directs growers to follow fertilizer label instructions for indoor plants
      or transplants when additional feeding is needed.
    applicability:
      conditions: General seedling practice adapted editorially to seed-grown lulo; not a lulo-specific
        nursery trial.
    evidence:
    - source_id: umd-seedlings
      relation: supports
      locator: Growing media and fertilizer for transplants
  - id: outdoor
    kind: recommendation
    statement: EntreSemillas advises outdoor lulo transplanting only once night temperatures remain consistently
      above 15 °C.
    applicability:
      conditions: Supplier blog threshold for outdoor lulo placement; not a tested injury threshold or
        a general hardening temperature.
    evidence:
    - source_id: entresemillas-lulo-blog
      relation: supports
      locator: Cuándo plantar
    quantity:
      property: supplier_outdoor_night_temperature_lower_boundary
      unit: °C
      value: 15
      basis: Strictly above this value and stable; not a frost-hardiness claim.
  relations:
  - predicate: applies_to
    target: /crops/naranjilla.md
---

# Pot on naranjilla seedlings and plan acclimation

Use for healthy, seed-grown [naranjilla / lulo](../crops/naranjilla.md) from the [protected germination task](germinate-naranjilla-seed.md), at its supplier's true-leaf cue. This task moves crowded seedlings into individual containers and checks their establishment there. It does not cover grafting, cuttings, nutrient formulation or final field planting. General RHS and Maryland handling guidance is adapted here; the combined lulo procedure has not been tested.

## Prepare the next container

<a id="prepare"></a>
RHS advises watering seedlings before pricking out and preparing the receiving containers in advance.[^rhs-prick]

Have clean individual containers with drainage, fresh suitable potting medium, labels, water and a dibber or plant label ready. Choose containers that accept the roots without folding or compression and leave room for growth; this is an editorial fit criterion, not a measured lulo pot-size optimum. Follow medium directions for moistening and retain its ingredient/feed information. Keep a protected growing space available after the move.

## Lift, place and water

<a id="handle"></a>
RHS advises easing seedlings out with a dibber or similar tool while holding a leaf rather than the stem.[^rhs-prick]

<a id="water-in"></a>
Maryland Extension advises firming medium around the moved seedling and watering gently.[^umd-seedlings]

Work with one seedling at a time and support its root mass as you ease it free. Do not pull the stem to disentangle roots. Make a receiving hole that fits the roots, place the plant and settle the medium gently before watering. Preserve its previous growing depth as a conservative editorial choice for this adaptation: the sources' generic deep-stem-burial advice has not been verified for lulo. Do not apply this handling choice to an unidentified graft union.

Check that drainage water can escape and the label follows the plant. Keep freshly moved plants in protected conditions while observing whether they remain upright and resume growth. The task does not supply an exact recovery period or assert that a wilted plant will recover.

## Maintain and check the move

<a id="moisture"></a>
Maryland Extension recommends keeping seedling growing medium moist rather than saturated.[^umd-seedlings]

<a id="feed"></a>
Maryland Extension directs growers to follow fertilizer label instructions for indoor plants or transplants when additional feeding is needed.[^umd-seedlings]

Inspect moisture in the medium before adding water, rather than watering solely because foliage droops. Check drainage, root disturbance, stem injury and recent exposure changes if a plant declines. For soft or thinning stem bases, use the [seedling-collapse investigation](germinate-naranjilla-seed.md#collapse); do not assign a pathogen by appearance alone. Record persistent decline and obtain local diagnosis before selecting a treatment.

Read the medium's nutrient provision and any fertilizer label before feeding. This task does not import a generic seedling feed concentration or the field fertilizer table into a small pot. A long nursery stay needs a specific medium/product plan. The move is complete once the plant is individually potted, drained, labeled and showing continued growth without unresolved handling injury; inspect again as roots occupy the container.

## Prepare for outdoor conditions separately

<a id="outdoor"></a>
EntreSemillas advises outdoor lulo transplanting only once night temperatures remain consistently above 15 °C.[^entresemillas-lulo-blog]

Use the existing [hardening-off procedure](harden-indoor-raised-plants.md) as a general acclimation framework only when local weather is suitable for this tender crop. The supplier threshold governs outdoor transplant eligibility here; it is not permission to expose plants to damaging daytime conditions during acclimation. Retain an indoor return space and stop increasing exposure if plants deteriorate. Neither fleece nor elapsed time makes lulo frost hardy.

Do not copy the UK south-facing-shelter example into every climate. Choose locally suitable light and shelter, observe the actual conditions and retain protection when uncertain. Final field placement still requires a draining site, [material-specific layout](../guides/naranjilla-material-and-establishment.md), local nutrient/water inputs and a planting method. Pot geometry for fruit production and controlled-system nursery settings remain unresolved. [Source review](../sources/naranjilla-nursery-transition-research.md).


[^rhs-prick]: [RHS — How to prick out seedlings into modules; date unspecified](https://www.rhs.org.uk/education-learning/school-gardening/resources/getting-started/how-to-prick-out-seedlings-into-modules).
[^umd-seedlings]: [University of Maryland Extension — Care of Vegetable Seedlings; updated 20 February 2023](https://extension.umd.edu/resource/care-vegetable-seedlings).
[^entresemillas-lulo-blog]: [EntreSemillas — Cómo sembrar semillas de lulo o naranjilla paso a paso; 1 March 2026](https://entresemillas.com/blog/como-sembrar-semillas-de-lulo-o-naranjilla-paso-a-paso/).

Next field task: [plant naranjilla and check establishment](../procedures/plant-naranjilla-in-ground.md), with local site, climate and soil/nutrient inputs required before starting.

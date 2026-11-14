---
type: Procedure
title: Maintain culinary herbs indoors
description: Shared household care for sage, oregano, thyme and sweet marjoram.
status: draft
sources:
- id: isu-indoor-herbs2023
  title: Aaron Steil, Iowa State University — Growing Herbs Indoors; reviewed November 2023
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-herbs-indoors
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: scope
    kind: descriptive
    statement: Iowa State lists oregano and thyme among easier indoor herbs; sage and marjoram are in
      a group needing more light and/or attention to pests.
    applicability:
      conditions: General Iowa State indoor-herb maintenance advice, explicitly including culinary sage,
        oregano, thyme and marjoram; not species-specific controlled-production optima.
    evidence:
    - source_id: isu-indoor-herbs2023
      relation: supports
      locator: Best Herbs for Growing Indoors
  - id: pots
    kind: recommendation
    statement: Grow each herb species in its own appropriately sized draining container with a well-drained
      potting mix; oversized containers stay wet longer.
    applicability:
      conditions: General Iowa State indoor-herb maintenance advice, explicitly including culinary sage,
        oregano, thyme and marjoram; not species-specific controlled-production optima.
    evidence:
    - source_id: isu-indoor-herbs2023
      relation: supports
      locator: The Best Growing Conditions for Indoor Herbs, second and third paragraphs
  - id: water
    kind: recommendation
    statement: Allow the soil to dry between waterings rather than keep indoor herbs in wet soil.
    applicability:
      conditions: General Iowa State indoor-herb maintenance advice, explicitly including culinary sage,
        oregano, thyme and marjoram; not species-specific controlled-production optima.
    evidence:
    - source_id: isu-indoor-herbs2023
      relation: supports
      locator: The Best Growing Conditions for Indoor Herbs, second paragraph
  - id: lamp
    kind: recommendation
    statement: When supplementing light, Iowa State recommends an indoor-herb lamp timer of 12–16 hours
      daily.
    applicability:
      conditions: General Iowa State indoor-herb maintenance advice, explicitly including culinary sage,
        oregano, thyme and marjoram; not species-specific controlled-production optima.
    evidence:
    - source_id: isu-indoor-herbs2023
      relation: supports
      locator: Providing More Light, final paragraph
    quantity:
      property: supplemental_light_timer_duration
      unit: h/day
      min: 12
      max: 16
      basis: General indoor-herb timer setting; no crop-specific light intensity or daily light integral
        established.
  - id: winter-feed
    kind: recommendation
    statement: Avoid fertilizing indoor herbs during winter in this household-growing route.
    applicability:
      conditions: General Iowa State indoor-herb maintenance advice, explicitly including culinary sage,
        oregano, thyme and marjoram; not species-specific controlled-production optima.
    evidence:
    - source_id: isu-indoor-herbs2023
      relation: supports
      locator: The Best Growing Conditions for Indoor Herbs, fertilization paragraph
  - id: harvest
    kind: recommendation
    statement: Do not cut leafy perennial herbs as heavily as leafy annual herbs when harvesting indoors.
    applicability:
      conditions: General Iowa State indoor-herb maintenance advice, explicitly including culinary sage,
        oregano, thyme and marjoram; not species-specific controlled-production optima.
    evidence:
    - source_id: isu-indoor-herbs2023
      relation: supports
      locator: Harvesting Indoor Herbs, first paragraph
  relations:
  - predicate: applies_to
    target: /crops/sage.md
  - predicate: applies_to
    target: /crops/oregano.md
  - predicate: applies_to
    target: /crops/thyme.md
  - predicate: applies_to
    target: /crops/marjoram.md
---

# Maintain culinary herbs indoors

Use for already established potted [culinary sage](../crops/sage.md), [oregano](../crops/oregano.md), [common thyme](../crops/thyme.md) or [sweet marjoram](../crops/marjoram.md). Retain species/cultivar identity and the growing-medium label. This task begins indoors; digging, pest clearance, autumn move-in timing and seasonal acclimation need a separate local plan.

<a id="scope"></a>
Iowa State lists oregano and thyme among easier indoor herbs; sage and marjoram are in a group needing more light and/or attention to pests.[^isu-indoor-herbs2023]

## Set up and maintain

<a id="pots"></a>
Grow each herb species in its own appropriately sized draining container with a well-drained potting mix; oversized containers stay wet longer.[^isu-indoor-herbs2023]

<a id="water"></a>
Allow the soil to dry between waterings rather than keep indoor herbs in wet soil.[^isu-indoor-herbs2023]

<a id="lamp"></a>
When supplementing light, Iowa State recommends an indoor-herb lamp timer of 12–16 hours daily.[^isu-indoor-herbs2023]

<a id="winter-feed"></a>
Avoid fertilizing indoor herbs during winter in this household-growing route.[^isu-indoor-herbs2023]

Editorial implementation: assess the actual window light and monitor growth, rather than treating a bright-looking room as measured plant light. If using a lamp, follow the fixture's placement instructions and record its schedule. A timer interval alone does not establish adequate intensity. Do not add sunlight hours and lamp hours into an invented light-dose target.

Inspect the medium before watering, water so excess can drain, and recheck the plant afterward. The general dry-between-waterings wording does not specify a probe depth, percentage moisture or permission to desiccate the entire root ball. Use actual pot conditions to set the interval. Select potting medium and future growing-season feeding from product instructions; this source's unnamed fractional-strength feed is not a reproducible dose.

## Inspect, pick and follow up

<a id="harvest"></a>
Do not cut leafy perennial herbs as heavily as leafy annual herbs when harvesting indoors.[^isu-indoor-herbs2023]

Editorial investigation: distinguish elongated weak growth from wet-medium decline and visible insects or webbing. Inspect both leaf surfaces and new shoots, record symptoms and seek identification before selecting a pest treatment. Change one plausible care input at a time where practical and observe subsequent growth; a symptom alone is not a diagnosis.

For the physical picking action, use the relevant [sage](harvest-culinary-sage.md), [oregano](harvest-oregano.md), [thyme](harvest-thyme.md) or [marjoram](harvest-sweet-marjoram.md) task. Match removal to available growth and monitor recovery. Outdoor age/height branches are not automatically tested indoor harvest schedules. No numerical perennial removal fraction is adopted here for all four crops.

## Limits and next decisions

The source gives no measured temperature range, humidity target, crop-specific lighting intensity or complete indoor nutrient recipe. Its winter feeding advice concerns household seasonal growth, not heated commercial year-round production. Indoor maintenance does not establish a cold-storage method or exposed-pot winter survival. Before returning plants outdoors, resolve local weather and hardening requirements. [Inspection notes](../sources/indoor-culinary-herbs-research.md).


[^isu-indoor-herbs2023]: [Aaron Steil, Iowa State University — Growing Herbs Indoors; reviewed November 2023](https://yardandgarden.extension.iastate.edu/how-to/growing-herbs-indoors).

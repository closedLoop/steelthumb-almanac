---
type: Procedure
title: Cut common fenugreek leaves in the UK garden route
description: First-cut readiness and physical harvest, with repeated-cut identity and stage limitations.
status: draft
sources:
- id: go-methi
  title: Garden Organic — Fenugreek, Methi; revision unspecified
  resource: https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/how-to-grow-fenugreek
- id: go-factsheet
  title: Garden Organic, Sowing New Seeds — Growing Fenugreek, one-page factsheet; undated
  resource: https://garden-organic.files.svdcdn.com/production/documents/FactsheetFenugreek.pdf?dm=1726651540
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cut
    kind: recommendation
    statement: At about 25 cm plant height, cut leafy stems, retaining a few centimetres above the base.
    applicability:
      conditions: Garden Organic UK garden leaf route, restricted here to labeled common fenugreek (Trigonella
        foenum-graecum); unnamed selection. Not small-seeded methi, seed-field density or tray microgreens.
    evidence:
    - source_id: go-methi
      relation: supports
      locator: Harvesting and use
    quantity:
      property: plant_height_at_leaf_cut
      value: 25
      unit: cm
      basis: Approximate standing plant height, NOT retained cutting height; retained stem is qualitative.
  - id: timing
    kind: recommendation
    statement: Garden Organic anticipates leaf harvest by roughly six weeks from sowing, weather permitting.
    applicability:
      conditions: Garden Organic UK garden leaf route, restricted here to labeled common fenugreek (Trigonella
        foenum-graecum); unnamed selection. Not small-seeded methi, seed-field density or tray microgreens.
    evidence:
    - source_id: go-factsheet
      relation: supports
      locator: Harvesting
    quantity:
      property: leaf_harvest_after_sowing
      value: 6
      unit: week
      basis: Approximate source expectation; not a fixed deadline or repeated-cut interval.
  - id: buds
    kind: recommendation
    statement: Harvest leaf growth before flower buds develop.
    applicability:
      conditions: Garden Organic UK garden leaf route, restricted here to labeled common fenugreek (Trigonella
        foenum-graecum); unnamed selection. Not small-seeded methi, seed-field density or tray microgreens.
    evidence:
    - source_id: go-methi
      relation: supports
      locator: Harvesting and use
  relations:
  - predicate: applies_to
    target: /crops/fenugreek.md
---

# Cut common fenugreek leaves in the UK garden route

Start with identified [common fenugreek](../crops/fenugreek.md), a [leaf-purpose bed](sow-fenugreek-leaves-uk.md), clean scissors or a knife, and a clean collecting container. Inspect the actual plant stage, not just its sowing date. This task covers the first leaf cut; it does not promise another marketable harvest.

## Choose the cut

<a id="cut"></a>
At about 25 cm plant height, cut leafy stems, retaining a few centimetres above the base.[^go-methi]

<a id="timing"></a>
Garden Organic anticipates leaf harvest by roughly six weeks from sowing, weather permitting.[^go-factsheet]

<a id="buds"></a>
Harvest leaf growth before flower buds develop.[^go-methi]

Use the clean tool to detach the selected stems and collect the leafy portion without pulling the root system; that handling detail is an editorial implementation. Record plant height, flowering state and the actual stem left behind. The source leaves the residual height qualitative; do not turn it into an exact setting or confuse it with standing plant height.

If flowering begins before the height expectation, use the stage cue and decide whether to end the leaf crop or reserve plants for [seed](harvest-fenugreek-seed.md). Do not wait for a nominal height to pass a quality-sensitive stage. A seed continuation is a different objective, with no leaf/seed yield tradeoff quantified here.

## Follow-up and succession

Check the retained stems and record any new shoots separately from harvested mass. If regrowth is absent, first check the lot identity, flowering state and actual cut; do not automatically attribute it to a nutrient shortage. Obtain a selection-specific cutting method before budgeting repeated harvests.

The [source comparison](../sources/fenugreek-uk-leaf-research.md#regrowth) explains why succession is used for this route instead of a repeat-cut promise. Start later sowings through the same planting task within suitable conditions, with an interval based on actual household demand and crop observations; no fixed succession interval has been established here.

The existing [thinning-greens and Santa Clara harvest](harvest-fenugreek-leaves.md) remains a separate branch. Washing, cooking, refrigerated holding and leaf dehydration require their own food-handling guidance; this cutting task supplies no shelf-life or preservation endpoint.


[^go-methi]: [Garden Organic — Fenugreek, Methi; revision unspecified](https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/how-to-grow-fenugreek).
[^go-factsheet]: [Garden Organic, Sowing New Seeds — Growing Fenugreek, one-page factsheet; undated](https://garden-organic.files.svdcdn.com/production/documents/FactsheetFenugreek.pdf?dm=1726651540).

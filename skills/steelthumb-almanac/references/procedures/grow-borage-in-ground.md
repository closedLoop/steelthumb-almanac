---
type: Procedure
title: Grow borage in the ground
description: A UK direct-sown cultivation route; food-use clearance is a separate unresolved decision.
status: draft
sources:
- id: go-borage
  title: Garden Organic — Borage
  resource: https://www.gardenorganic.org.uk/how-to-grow-borage
- id: rhs-borage
  title: RHS — How to grow borage
  resource: https://www.rhs.org.uk/plants/borage/growing-guide
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: For the UK outdoor route, sow during March–May.
    applicability:
      conditions: Garden Organic UK outdoor borage guidance.
    evidence:
    - source_id: go-borage
      relation: supports
      locator: Growing calendar
  - id: depth
    kind: recommendation
    statement: Cover directly sown seed with 0.5 cm of soil.
    applicability:
      conditions: Garden Organic UK outdoor borage guidance.
    evidence:
    - source_id: go-borage
      relation: supports
      locator: How to grow borage
    quantity:
      property: sowing_depth
      unit: cm
      value: 0.5
      basis: Garden Organic direct-sown outdoor seed.
  - id: spacing
    kind: recommendation
    statement: Thin seedlings to 45 cm apart.
    applicability:
      conditions: Garden Organic UK outdoor borage guidance.
    evidence:
    - source_id: go-borage
      relation: supports
      locator: How to grow borage
    quantity:
      property: plant_spacing
      unit: cm
      value: 45
      basis: Final spacing after thinning; not row spacing.
  - id: site
    kind: recommendation
    statement: Choose sun, remove nearby weeds and water during prolonged dry weather.
    applicability:
      conditions: Garden Organic UK outdoor borage guidance.
    evidence:
    - source_id: go-borage
      relation: supports
      locator: How to grow borage
  - id: support
    kind: recommendation
    statement: Support tall stems with stakes when needed, especially on fertile soil.
    applicability:
      conditions: Garden Organic UK outdoor borage guidance.
    evidence:
    - source_id: go-borage
      relation: supports
      locator: How to grow borage
  - id: disturbance
    kind: recommendation
    statement: Prefer direct sowing because transplanting disturbs the taproot.
    applicability:
      conditions: Garden Organic UK outdoor borage guidance.
    evidence:
    - source_id: go-borage
      relation: supports
      locator: Tips for growing borage
  - id: feed
    kind: recommendation
    statement: Ground-grown borage usually needs no extra feed; any feed for poor soil should follow its
      label.
    applicability:
      conditions: RHS UK garden guidance for annual Borago officinalis; perennial borage excluded.
    evidence:
    - source_id: rhs-borage
      relation: supports
      locator: Feeding
  - id: mildew
    kind: descriptive
    statement: Powdery mildew may occur late in summer, often after most flowering has finished.
    applicability:
      conditions: RHS UK garden guidance for annual Borago officinalis; perennial borage excluded.
    evidence:
    - source_id: rhs-borage
      relation: supports
      locator: Problems
  - id: remove
    kind: recommendation
    statement: Remove spent plants; ripe seeds may already be present before the last flowers fade.
    applicability:
      conditions: RHS UK garden guidance for annual Borago officinalis; perennial borage excluded.
    evidence:
    - source_id: rhs-borage
      relation: supports
      locator: Caring for old plants; Top Tip
  relations:
  - predicate: applies_to
    target: /crops/borage-flowers.md
---

# Grow borage in the ground

Start with labeled Borago officinalis seed, a prepared weed-free bed, water and labels. This task grows the plant to flowering. It does not authorize consumption: consult the [crop food-use boundary](../guides/borage-food-use-evidence.md). Garden Organic supplies the direct-sown route; RHS supplies supplementary feeding and late-season observations. This combination is an editorial synthesis, not a trial.

## Sow and maintain

<a id="season"></a>
For the UK outdoor route, sow during March–May.[^go-borage]

<a id="depth"></a>
Cover directly sown seed with 0.5 cm of soil.[^go-borage]

<a id="spacing"></a>
Thin seedlings to 45 cm apart.[^go-borage]

<a id="site"></a>
Choose sun, remove nearby weeds and water during prolonged dry weather.[^go-borage]

<a id="support"></a>
Support tall stems with stakes when needed, especially on fertile soil.[^go-borage]

<a id="disturbance"></a>
Prefer direct sowing because transplanting disturbs the taproot.[^go-borage]

Editorial execution: make shallow drills, place seed and cover to the stated depth, then label the sowing date and lot. Check the seed zone as weather changes and gently water if it is drying. Thin once seedlings can be distinguished from weeds. Neither inspected source gives a universal irrigation volume. Retain drainage and avoid saturating the bed. Stake a leaning stem without tightly constricting it; recheck ties and adjacent growth.

<a id="feed"></a>
Ground-grown borage usually needs no extra feed; any feed for poor soil should follow its label.[^rhs-borage]

<a id="mildew"></a>
Powdery mildew may occur late in summer, often after most flowering has finished.[^rhs-borage]

<a id="remove"></a>
Remove spent plants; ripe seeds may already be present before the last flowers fade.[^rhs-borage]

<a id="investigate"></a>
## Investigate and follow up

If plants decline, record whether they have largely finished flowering, whether soil is dry or saturated, whether stems have fallen, and whether leaves show an unexplained coating. Correct an observed moisture or support problem and compare later growth. A coating alone does not establish powdery mildew; seek local diagnosis for unexplained early decline or spreading symptoms. The RHS removal advice concerns old, mostly flowered plants; it is not a treatment trial for young infected seedlings.

Keep unwanted seedlings separate from the labeled crop and remove them when identified. Removing the parent after flowering cannot guarantee that it has not already shed seed. Record flowering and later removal as observations, without inferring food safety or successful future self-seeding.

RHS gives a different approximate ground spacing and allows young transplants; these are retained as alternative guidance in the [source notes](../sources/borage-research.md), not averaged into this direct-sown route. Containers, exact fertilizer doses, commercial harvest yield and controlled systems remain unresolved. [Crop hub](../crops/borage-flowers.md).


[^go-borage]: [Garden Organic — Borage](https://www.gardenorganic.org.uk/how-to-grow-borage).
[^rhs-borage]: [RHS — How to grow borage](https://www.rhs.org.uk/plants/borage/growing-guide).

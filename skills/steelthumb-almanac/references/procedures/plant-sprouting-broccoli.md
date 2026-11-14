---
type: Procedure
title: Establish sprouting broccoli in UK beds
description: RHS module-to-field branch with cultivar and soil-plan inputs.
status: draft
sources:
- id: rhs-sprouting
  title: RHS Advice Team — How to grow broccoli
  resource: https://www.rhs.org.uk/vegetables/broccoli/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use fertile, drained soil in a sheltered sunny or lightly shaded position.
    applicability:
      conditions: RHS UK sprouting broccoli guidance; cultivar must determine summer versus overwintered
        route and exact spacing. Not calabrese, broccoli raab or microgreens.
    evidence:
    - source_id: rhs-sprouting
      relation: supports
      locator: Preparing The Ground
  - id: sow
    kind: recommendation
    statement: In damp peat-free seed compost, sow two seeds per module 2 cm deep; thin to one.
    applicability:
      conditions: RHS UK sprouting broccoli guidance; cultivar must determine summer versus overwintered
        route and exact spacing. Not calabrese, broccoli raab or microgreens.
    evidence:
    - source_id: rhs-sprouting
      relation: supports
      locator: Sowing indoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 2
      basis: RHS module branch; contrasting Garden Organic depth retained in sources.
  - id: transplant
    kind: recommendation
    statement: Harden rooted plants at 10–15 cm tall; preserve roots, water before and after moving, and
      set lowest leaves at soil level.
    applicability:
      conditions: RHS UK sprouting broccoli guidance; cultivar must determine summer versus overwintered
        route and exact spacing. Not calabrese, broccoli raab or microgreens.
    evidence:
    - source_id: rhs-sprouting
      relation: supports
      locator: Planting
    quantity:
      property: transplant_height
      unit: cm
      min: 10
      max: 15
      basis: Rooted, hardened plants; not age alone.
  - id: layout
    kind: recommendation
    statement: RHS uses 60–80 cm between plants and similar row spacing, subject to cultivar size.
    applicability:
      conditions: RHS UK sprouting broccoli guidance; cultivar must determine summer versus overwintered
        route and exact spacing. Not calabrese, broccoli raab or microgreens.
    evidence:
    - source_id: rhs-sprouting
      relation: supports
      locator: Planting
    quantity:
      property: plant_spacing
      unit: cm
      min: 60
      max: 80
      basis: Cultivar-dependent field layout; similar row spacing.
  - id: care
    kind: recommendation
    statement: Water during dry spells, weed, protect with mesh and support tall plants with canes.
    applicability:
      conditions: RHS UK sprouting broccoli guidance; cultivar must determine summer versus overwintered
        route and exact spacing. Not calabrese, broccoli raab or microgreens.
    evidence:
    - source_id: rhs-sprouting
      relation: supports
      locator: Plant Care
  relations:
  - predicate: applies_to
    target: /crops/sprouting-broccoli.md
---

# Establish sprouting broccoli in UK beds

Use labeled sprouting stock, modules, seed compost, water, a prepared bed, mesh and canes. Select a season from the exact packet before sowing: summer-cropping and overwintering selections are different choices. Resolve soil fertility and any fertilizer dose against a local soil/product plan; no universal dose is supplied.

<a id="site"></a>
Use fertile, drained soil in a sheltered sunny or lightly shaded position.[^rhs-sprouting]

<a id="sow"></a>
In damp peat-free seed compost, sow two seeds per module 2 cm deep; thin to one.[^rhs-sprouting]

<a id="transplant"></a>
Harden rooted plants at 10–15 cm tall; preserve roots, water before and after moving, and set lowest leaves at soil level.[^rhs-sprouting]

<a id="layout"></a>
RHS uses 60–80 cm between plants and similar row spacing, subject to cultivar size.[^rhs-sprouting]

<a id="care"></a>
Water during dry spells, weed, protect with mesh and support tall plants with canes.[^rhs-sprouting]

This is the [sprouting crop](../crops/sprouting-broccoli.md) RHS branch. [Garden Organic differs](../sources/sprouting-broccoli-research.md#alternative); do not average the two depths or silently switch spacing mid-route. Exact hardening schedule and nursery temperature need packet/local nursery guidance.

<a id="investigate"></a>
## Investigate and follow up

Editorial check: if a plant leans after wind, inspect whether its base moves in the soil and review support; if buds open early, record temperature, sowing date and cultivar instead of treating all small shoots as failed heading broccoli. Normal budded shoots are the harvest product. Use the [harvest response](harvest-sprouting-broccoli.md#early) for early clusters and inspect later side-shoot development separately. Persistent root damage, collapse or lesions need local diagnosis. Record the support or timing change and subsequent growth without assuming recovery.

Named seasonal packet, nutrition and winter protection remain required local decisions. This route is not evidence for a container volume or greenhouse climate recipe.


[^rhs-sprouting]: [RHS Advice Team — How to grow broccoli](https://www.rhs.org.uk/vegetables/broccoli/grow-your-own).

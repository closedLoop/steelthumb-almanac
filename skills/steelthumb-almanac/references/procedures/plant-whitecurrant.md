---
type: Procedure
title: Plant a whitecurrant bush
description: UK site/layout and a disclosed general-shrub planting application; container setup remains
  partial.
status: draft
sources:
- id: rhs-white
  title: RHS Advice Team — How to grow whitecurrants
  resource: https://www.rhs.org.uk/fruit/whitecurrants/grow-your-own
- id: rhs-red-prune
  title: 'RHS Advice Team — Redcurrants and whitecurrants: pruning and training'
  resource: https://www.rhs.org.uk/fruit/redcurrants/redcurrant-pruning-and-training
- id: rhs-shrub-plant
  title: 'RHS Advice Team — Trees and shrubs: planting'
  resource: https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Plant dormant whitecurrants in unfrozen, freely draining ground, in a sheltered sunny or
      lightly shaded site.
    applicability:
      conditions: RHS UK guidance; identified cultivated whitecurrant, ordinary bush form.
    evidence:
    - source_id: rhs-white
      relation: supports
      locator: Planting
  - id: spacing
    kind: recommendation
    statement: RHS whitecurrant growing guidance gives 1.2–1.5 m bush spacing; its shared pruning guide
      gives 1.5–1.8 m.
    applicability:
      conditions: RHS UK guidance; identified cultivated whitecurrant, ordinary bush form.
    evidence:
    - source_id: rhs-white
      relation: supports
      locator: Planting
    - source_id: rhs-red-prune
      relation: qualifies
      locator: 'Bushes – initial pruning and training: spacing paragraph'
    quantity:
      property: growing_guide_bush_spacing
      unit: m
      min: 1.2
      max: 1.5
      basis: Alternative pruning-guide range remains in statement; neither is an optimum.
  - id: planting-action
    kind: recommendation
    statement: For ordinary shrubs, RHS advises spreading bare roots, setting the first root flare at
      soil level, backfilling, gently firming and watering in.
    applicability:
      conditions: General shrub method; editorial application to ordinary whitecurrant nursery bushes,
        subject to stock-specific instructions.
    evidence:
    - source_id: rhs-shrub-plant
      relation: supports
      locator: Guide to planting
  - id: pot
    kind: recommendation
    statement: Use a pot at least 45 cm wide and soil-based peat-free compost, such as John Innes No.3.
    applicability:
      conditions: RHS UK guidance; identified cultivated whitecurrant, ordinary bush form.
    evidence:
    - source_id: rhs-white
      relation: supports
      locator: Planting in containers
    quantity:
      property: minimum_pot_width
      unit: cm
      value: 45
      basis: Width only; the source passage supplies no pot-depth value.
  relations:
  - predicate: applies_to
    target: /crops/whitecurrant.md
---

# Plant a whitecurrant bush

Choose labeled nursery whitecurrant stock in ordinary bush form. Have water, a planting tool and the nursery's stock-specific planting directions. Resolve local cultivar suitability first. Cordons, fans and grafted standards need separate training/support instructions.

<a id="season"></a>
Plant dormant whitecurrants in unfrozen, freely draining ground, in a sheltered sunny or lightly shaded site.[^rhs-white]

<a id="spacing"></a>
RHS whitecurrant growing guidance gives 1.2–1.5 m bush spacing; its shared pruning guide gives 1.5–1.8 m.[^rhs-white][^rhs-red-prune]

Confirm a cultivar/form-specific layout with the nursery rather than average conflicting ranges.

<a id="planting-action"></a>
For ordinary shrubs, RHS advises spreading bare roots, setting the first root flare at soil level, backfilling, gently firming and watering in.[^rhs-shrub-plant]

<a id="pot"></a>
Use a pot at least 45 cm wide and soil-based peat-free compost, such as John Innes No.3.[^rhs-white]

The shrub depth application is an editorial synthesis, not a whitecurrant depth trial. If nursery instructions prescribe a different depth, resolve that difference before planting. Do not import the extra burial used by the blackcurrant route. A separate [Finnish supplier task](plant-whitecurrant-finnish-supplier.md) has direct whitecurrant depth guidance for matching Lepaan Valkea stock; it is an alternative, not an additional step. Remove the nursery pot before setting a rootball; water potted stock before removal as directed in the general shrub guide.[^rhs-shrub-plant]

Container width alone does not choose depth, rootball fit, drainage or winter protection. Obtain those inputs before buying a pot or fabric bag; do not inherit blackcurrant depth. One bush per pot is a possible editorial layout, not an experimentally established optimum.

After planting, follow [whitecurrant care](care-for-whitecurrant.md) and the [RHS formative pruning branch](prune-redcurrant.md#uk-initial). Record planting date, cultivar, root placement and later growth. Poor establishment needs inspection of drainage, root-zone moisture and stock health before another depth change. [Crop](../crops/whitecurrant.md).


[^rhs-white]: [RHS Advice Team — How to grow whitecurrants](https://www.rhs.org.uk/fruit/whitecurrants/grow-your-own).
[^rhs-red-prune]: [RHS Advice Team — Redcurrants and whitecurrants: pruning and training](https://www.rhs.org.uk/fruit/redcurrants/redcurrant-pruning-and-training).
[^rhs-shrub-plant]: [RHS Advice Team — Trees and shrubs: planting](https://www.rhs.org.uk/plants/types/trees/planting-trees-shrubs).

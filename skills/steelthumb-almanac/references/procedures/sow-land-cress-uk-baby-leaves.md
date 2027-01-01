---
type: Procedure
title: Sow UK land cress for baby leaves
description: Supplier-scoped outdoor sowing with distinct calendar and seed-depth caveats.
status: draft
sources:
- id: fothergills-land
  title: Fothergill’s — Salad Leaves Cress American Land, SKU 13697
  resource: https://mr-fothergills.co.uk/products/salad-leaves-cress-american-land
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sowing-window
    kind: recommendation
    statement: Fothergill’s prose gives March–September outdoor sowing in watered, fertile soil with some
      shade.
    applicability:
      conditions: Fothergill’s UK American Land SKU 13697, Barbarea verna; outdoor soil baby-leaf branch,
        not mature rosettes or microgreens.
    evidence:
    - source_id: fothergills-land
      relation: supports
      locator: Sow & Grow — Outdoors
  - id: metric-depth
    kind: recommendation
    statement: The supplier gives 1.5 cm sowing depth.
    applicability:
      conditions: Fothergill’s UK American Land SKU 13697, Barbarea verna; outdoor soil baby-leaf branch,
        not mature rosettes or microgreens.
    evidence:
    - source_id: fothergills-land
      relation: supports
      locator: Sow & Grow — Outdoors; metric value retained
    quantity:
      property: sowing_depth
      value: 1.5
      unit: cm
      basis: Metric instruction; the accompanying half-inch is not an exact equivalent.
  - id: baby-row-layout
    kind: recommendation
    statement: Baby-leaf rows are 15 cm apart, thinly seeded without subsequent thinning.
    applicability:
      conditions: Fothergill’s UK American Land SKU 13697, Barbarea verna; outdoor soil baby-leaf branch,
        not mature rosettes or microgreens.
    evidence:
    - source_id: fothergills-land
      relation: supports
      locator: Sow & Grow — cut and come again baby leaves
    quantity:
      property: row_spacing
      value: 15
      unit: cm
      basis: Baby-leaf branch; not within-row plant spacing.
  - id: emergence-window
    kind: descriptive
    statement: The supplier reports usual emergence 7–14 days after sowing.
    applicability:
      conditions: Fothergill’s UK American Land SKU 13697, Barbarea verna; outdoor soil baby-leaf branch,
        not mature rosettes or microgreens.
    evidence:
    - source_id: fothergills-land
      relation: supports
      locator: Sow & Grow — Seedlings
    quantity:
      property: time_to_emergence
      min: 7
      max: 14
      unit: day
      basis: From sowing; usual supplier interval, not guaranteed or tied to a stated temperature.
  - id: retain-moisture
    kind: recommendation
    statement: The supplier directs keeping the crop moist.
    applicability:
      conditions: Fothergill’s UK American Land SKU 13697, Barbarea verna; outdoor soil baby-leaf branch,
        not mature rosettes or microgreens.
    evidence:
    - source_id: fothergills-land
      relation: supports
      locator: Sow & Grow — Keep moist
  relations:
  - predicate: applies_to
    target: /crops/land-cress.md
---

# Sow UK land cress for baby leaves

Use labeled [land cress](../crops/land-cress.md) from the named supplier branch. Have prepared soil with a locally appropriate fertility plan, water, markers and a depth measure. Confirm the actual packet and local season before starting: the [source record](../sources/land-cress-uk-research.md) retains conflicting calendar fields. No fertilizer dose is prescribed.

## Sow and establish

<a id="sowing-window"></a>
1. The supplier’s prose uses **March–September**, watered fertile ground and some shade.[^fothergills-land] Confirm September suitability with the packet/supplier because its calendar ends earlier.
<a id="metric-depth"></a>
2. Make drills **1.5 cm deep**, retaining the source’s metric instruction.[^fothergills-land] Do not treat its paired inch value as exact.
<a id="baby-row-layout"></a>
3. Separate rows by **15 cm**, sow thinly and cover the seed. This branch specifies no later thinning.[^fothergills-land] Covering and measuring drills are editorial implementation; a numeric seed rate is not supplied.
<a id="retain-moisture"></a>
4. Keep the crop moist.[^fothergills-land] Editorial implementation: use gentle water delivery that does not move seed; compare actual soil moisture before adding more water.
<a id="emergence-window"></a>
5. Record sowing and emergence separately. The supplier’s usual window is **7–14 days**.[^fothergills-land] It supplies no temperature range, so elapsed time alone cannot diagnose a failed lot.

## Check and continue

Editorial checks: distinguish seed that never emerged from seedlings that appeared and disappeared. Check packet identity/date, sowing depth, drying and standing water before repeating. Ask the supplier for lot-specific temperature and germination guidance if emergence remains poor. Inspect new seedlings and record whether the stand improves after correcting the observed condition; no guaranteed recovery is claimed.

Continue with [baby-leaf picking](pick-land-cress-uk-baby-leaves.md). The existing [moisture and damage checks](care-and-harvest-land-cress.md#inspect-and-follow-up) remain a separately reviewed dependency. The supplier’s pot reference lacks full geometry, medium and nutrition inputs; this task establishes outdoor rows only. Mature-plant layouts, protected winter production and microgreens require their own routes.

[^fothergills-land]: [Fothergill’s — American Land, SKU 13697, Sow & Grow](https://mr-fothergills.co.uk/products/salad-leaves-cress-american-land).

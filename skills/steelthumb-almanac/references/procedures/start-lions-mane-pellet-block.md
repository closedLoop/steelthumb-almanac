---
type: Procedure
title: Start a supplier-method lion’s mane pellet block
description: Prepare, incubate and open a Field & Forest DIY block, retaining material and finishing limits.
status: draft
sources:
- id: fieldforest-lion-diy
  title: Field & Forest Products — How to Make Lion’s Mane Grow Blocks; undated instruction sheet
  resource: https://fieldforest.net/how-to-make-lion-s-mane-grow-blocks/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pellets
    kind: recommendation
    statement: For one block, use five cups of hardwood fuel pellets.
    applicability:
      conditions: Field & Forest lion’s mane DIY pellet-block method with supplier-compatible materials
        and grain spawn; named strain unspecified; not a sterilization protocol or a transfer to other
        cultures.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Gather the Materials; Prepare the dry materials
    quantity:
      property: pellet_volume
      unit: cup
      basis: Per supplier DIY block; cups are source volume measures without a stated mL equivalence.
      value: 5
  - id: bran
    kind: recommendation
    statement: Add half a cup of bran and mix.
    applicability:
      conditions: Field & Forest lion’s mane DIY pellet-block method with supplier-compatible materials
        and grain spawn; named strain unspecified; not a sterilization protocol or a transfer to other
        cultures.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Prepare the dry materials
    quantity:
      property: bran_volume
      unit: cup
      basis: Per supplier DIY block; cups are source volume measures without a stated mL equivalence.
      value: 0.5
  - id: bag
    kind: recommendation
    statement: Use a filter-patch bag rated at 0.2 microns.
    applicability:
      conditions: Field & Forest lion’s mane DIY pellet-block method with supplier-compatible materials
        and grain spawn; named strain unspecified; not a sterilization protocol or a transfer to other
        cultures.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Prepare the dry materials
    quantity:
      property: filter_rating
      unit: micrometre
      basis: Supplier DIY incubation stage or bag specification, not a universal optimum.
      value: 0.2
  - id: water
    kind: recommendation
    statement: Add five cups of boiling water; close or tightly fold the bag.
    applicability:
      conditions: Field & Forest lion’s mane DIY pellet-block method with supplier-compatible materials
        and grain spawn; named strain unspecified; not a sterilization protocol or a transfer to other
        cultures.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Hydrate the fuel pellets
    quantity:
      property: water_volume
      unit: cup
      basis: Per supplier DIY block; cups are source volume measures without a stated mL equivalence.
      value: 5
  - id: cool
    kind: recommendation
    statement: Keep the folded bag in a clean, quiet area until completely cool before inoculation.
    applicability:
      conditions: Field & Forest lion’s mane DIY pellet-block method with supplier-compatible materials
        and grain spawn; named strain unspecified; not a sterilization protocol or a transfer to other
        cultures.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Cool the blocks
  - id: clean
    kind: recommendation
    statement: Clean the work surface and wash hands thoroughly or use gloves before inoculation.
    applicability:
      conditions: Field & Forest lion’s mane DIY pellet-block method with supplier-compatible materials
        and grain spawn; named strain unspecified; not a sterilization protocol or a transfer to other
        cultures.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Inoculate the blocks
  - id: spawn
    kind: recommendation
    statement: Immediately after cooling, add one and a half cups of lion’s mane grain spawn.
    applicability:
      conditions: Field & Forest lion’s mane DIY pellet-block method with supplier-compatible materials
        and grain spawn; named strain unspecified; not a sterilization protocol or a transfer to other
        cultures.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Inoculate the blocks
    quantity:
      property: spawn_volume
      unit: cup
      basis: Per supplier DIY block; cups are source volume measures without a stated mL equivalence.
      value: 1.5
  - id: seal
    kind: recommendation
    statement: Fold, shake to distribute spawn, and seal the bag without obstructing its filter.
    applicability:
      conditions: Field & Forest lion’s mane DIY pellet-block method with supplier-compatible materials
        and grain spawn; named strain unspecified; not a sterilization protocol or a transfer to other
        cultures.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Inoculate the blocks
  - id: temperature
    kind: recommendation
    statement: Incubate undisturbed at 68–72°F.
    applicability:
      conditions: Field & Forest lion’s mane DIY pellet-block method with supplier-compatible materials
        and grain spawn; named strain unspecified; not a sterilization protocol or a transfer to other
        cultures.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Incubate the blocks
    quantity:
      property: incubation_temperature
      unit: degF
      basis: Supplier DIY incubation stage or bag specification, not a universal optimum.
      min: 68
      max: 72
  - id: duration
    kind: recommendation
    statement: The detailed instructions specify twenty days of incubation before fruiting.
    applicability:
      conditions: Field & Forest lion’s mane DIY pellet-block method with supplier-compatible materials
        and grain spawn; named strain unspecified; not a sterilization protocol or a transfer to other
        cultures.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Incubate the blocks
    quantity:
      property: incubation_duration
      unit: day
      basis: Supplier DIY incubation stage or bag specification, not a universal optimum.
      value: 20
  - id: wispy
    kind: descriptive
    statement: Lion’s mane mycelium can look sparse and wispy.
    applicability:
      conditions: Field & Forest lion’s mane DIY pellet-block method with supplier-compatible materials
        and grain spawn; named strain unspecified; not a sterilization protocol or a transfer to other
        cultures.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Note before How to Make your Own Blocks
  - id: open
    kind: recommendation
    statement: After incubation, roll up excess bag, invert the block and cut a small X on each side.
    applicability:
      conditions: Field & Forest DIY lion’s mane pellet blocks after completed incubation; matching supplier
        materials and culture, not its purchased ready-to-fruit product.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: Open the blocks
  - id: fruit-temperature
    kind: recommendation
    statement: The DIY sheet specifies a fruiting temperature of 55–70°F.
    applicability:
      conditions: Field & Forest DIY lion’s mane pellet blocks after completed incubation; matching supplier
        materials and culture, not its purchased ready-to-fruit product.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: At a Glance
    quantity:
      property: fruiting_temperature
      unit: degF
      basis: Supplier DIY fruiting range; distinct from incubation and purchased ready-to-fruit blocks.
      min: 55
      max: 70
  - id: fruit-humidity
    kind: recommendation
    statement: The DIY sheet specifies 70–85% humidity for fruiting.
    applicability:
      conditions: Field & Forest DIY lion’s mane pellet blocks after completed incubation; matching supplier
        materials and culture, not its purchased ready-to-fruit product.
    evidence:
    - source_id: fieldforest-lion-diy
      relation: supports
      locator: At a Glance
    quantity:
      property: fruiting_relative_humidity
      unit: '%'
      basis: Supplier DIY fruiting range; distinct from incubation and purchased ready-to-fruit blocks.
      min: 70
      max: 85
  relations:
  - predicate: applies_to
    target: /crops/lions-mane.md
---

# Start a supplier-method lion’s mane pellet block

Use this task for the Field & Forest DIY method and matching supplier materials. Confirm the spawn label and compatible pellet, bran and heat-safe bag specifications with the supplier before starting; do not identify the culture as He-2 or M9514 from its common name. Have measuring cups, a clean workspace, gloves, a bag closure and a thermometer available. The source does not define cup capacity or the bran species; use the supplied kit specifications rather than converting volumes to ingredient weights.

## Prepare and inoculate

<a id="pellets"></a>For one block, use five cups of hardwood fuel pellets.[^fieldforest-lion-diy]

<a id="bran"></a>Add half a cup of bran and mix.[^fieldforest-lion-diy]

<a id="bag"></a>Use a filter-patch bag rated at 0.2 microns.[^fieldforest-lion-diy]

<a id="water"></a>Add five cups of boiling water; close or tightly fold the bag.[^fieldforest-lion-diy]

Handle boiling water with suitable heat protection and a stable container. This supplier method is not evidence of sterility; no pressure-cooker cycle is implied.

<a id="cool"></a>Keep the folded bag in a clean, quiet area until completely cool before inoculation.[^fieldforest-lion-diy]

<a id="clean"></a>Clean the work surface and wash hands thoroughly or use gloves before inoculation.[^fieldforest-lion-diy]

<a id="spawn"></a>Immediately after cooling, add one and a half cups of lion’s mane grain spawn.[^fieldforest-lion-diy]

<a id="seal"></a>Fold, shake to distribute spawn, and seal the bag without obstructing its filter.[^fieldforest-lion-diy]

Use any cleaning product according to its label. Record ingredient products, spawn lot, preparation time and actual cooling endpoint.

## Incubate and assess

<a id="temperature"></a>Incubate undisturbed at 68–72°F.[^fieldforest-lion-diy]

<a id="duration"></a>The detailed instructions specify twenty days of incubation before fruiting.[^fieldforest-lion-diy]

<a id="wispy"></a>Lion’s mane mycelium can look sparse and wispy.[^fieldforest-lion-diy]

Do not diagnose contamination solely from sparse whiteness. Compare growth with the supplier’s reference and your temperature/preparation record; if growth stalls or unexpected patches develop, ask the supplier to assess the batch before opening it for fruiting. Record the subsequent assessment and growth rather than assuming success from elapsed time.

## Open for fruiting

<a id="open"></a>After incubation, roll up excess bag, invert the block and cut a small X on each side.[^fieldforest-lion-diy]

<a id="fruit-temperature"></a>The DIY sheet specifies a fruiting temperature of 55–70°F.[^fieldforest-lion-diy]

<a id="fruit-humidity"></a>The DIY sheet specifies 70–85% humidity for fruiting.[^fieldforest-lion-diy]

Use a thermometer and hygrometer to record the stage change. This task now reaches opening; the DIY sheet does not provide a full harvest/recovery method. The [same supplier’s purchased-block route](fruit-fieldforest-lions-mane-block.md) documents a different product and is not automatically a tested finishing method for this DIY mixture. Confirm the lot-specific handoff before transferring it. The [environment-checking task](check-lions-mane-fruiting-environment.md) provides measurement guidance, while its M9514 settings remain separately scoped.

See [source review and timing conflict](../sources/lions-mane-diy-research.md). Yield, contamination rate, food handling and performance across climates remain untested here.

[^fieldforest-lion-diy]: [Field & Forest Products — How to Make Lion’s Mane Grow Blocks; undated instruction sheet](https://fieldforest.net/how-to-make-lion-s-mane-grow-blocks/).

[Crop profile](../crops/lions-mane.md) · [Indoor block system](../systems/indoor-mushroom-fruiting-blocks.md).

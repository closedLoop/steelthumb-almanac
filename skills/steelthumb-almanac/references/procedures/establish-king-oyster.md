---
type: Procedure
title: Establish purchased king oyster blocks
description: Separate Field & Forest and North Spore opening and care instructions,
  with unresolved product details retained.
status: draft
sources:
- id: ff-king-rtf
  title: How to Grow King Oyster from Ready to Fruit Blocks — Field & Forest Products
  resource: https://fieldforest.net/how-to-grow-king-oyster-from-ready-to-fruit-blocks/
- id: ns-king-kit
  title: Grow Your Own King Trumpets — North Spore
  resource: https://northspore.com/products/grow-your-own-king-trumpets
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ff-room
    kind: recommendation
    statement: Use indirect sun or supplemental light for at least 10 hours daily
      and a growing space at 50–62°F.
    applicability:
      conditions: Field & Forest King Oyster ready-to-fruit blocks only; confirm current
        lot instructions and unresolved opening/RH details.
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: Setting Up, 1) Select a growing space
  - id: ff-rh-text
    kind: descriptive
    statement: Field & Forest specifies room humidity below 65% in its setup prose,
      while its overview uses ≤65%.
    applicability:
      conditions: Field & Forest King Oyster ready-to-fruit blocks only; confirm current
        lot instructions and unresolved opening/RH details.
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: At a glance; Setting Up, 1) Select a growing space
  - id: ff-open
    kind: recommendation
    statement: Keep the bag intact until pins are ½–1 inch tall, then cut off its
      top while retaining 6 inches of sidewall.
    applicability:
      conditions: Field & Forest King Oyster ready-to-fruit blocks only; confirm current
        lot instructions and unresolved opening/RH details.
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: Setting Up, 2) Setting up your King Oyster blocks
  - id: ff-selection
    kind: descriptive
    statement: Field & Forest says pin selection is unnecessary for this culture.
    applicability:
      conditions: Field & Forest King Oyster ready-to-fruit blocks only; confirm current
        lot instructions and unresolved opening/RH details.
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: 3) Maintaining and monitoring
  - id: ff-airflow-response
    kind: recommendation
    statement: If mushrooms develop long stems and small caps, cut the bag sides lower
      after pins develop to increase fresh-air exchange.
    applicability:
      conditions: Field & Forest King Oyster ready-to-fruit blocks only; confirm current
        lot instructions and unresolved opening/RH details.
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: 3) Maintaining and monitoring, carbon dioxide response
  - id: ff-no-direct-water
    kind: recommendation
    statement: Avoid direct watering and keep the fruiting area cool and clean.
    applicability:
      conditions: Field & Forest King Oyster ready-to-fruit blocks only; confirm current
        lot instructions and unresolved opening/RH details.
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: 3) Maintaining and monitoring, bacterial problem paragraph
  - id: ns-receive
    kind: recommendation
    statement: Unfold the bag top to provide air space and check that the filter patch
      is unobstructed.
    applicability:
      conditions: North Spore King Trumpet fruiting block only; follow its own chamber
        and stage instructions.
    evidence:
    - source_id: ns-king-kit
      relation: supports
      locator: Receiving and Storage; Preparing your block
  - id: ns-slit
    kind: recommendation
    statement: Cut a 2–3-inch slit below the bag’s top seam, stand the block upright
      in its fruiting chamber and let it pin inside the bag.
    applicability:
      conditions: North Spore King Trumpet fruiting block only; follow its own chamber
        and stage instructions.
    evidence:
    - source_id: ns-king-kit
      relation: supports
      locator: How to initiate fruiting, first two bullets
  - id: ns-collar
    kind: recommendation
    statement: After pinning, remove the bag top, leaving sidewalls about 4 inches
      above the block, and return it to the chamber.
    applicability:
      conditions: North Spore King Trumpet fruiting block only; follow its own chamber
        and stage instructions.
    evidence:
    - source_id: ns-king-kit
      relation: supports
      locator: How to initiate fruiting, final two bullets
  - id: ns-stage-conditions
    kind: descriptive
    statement: North Spore lists 50–65°F, 95–100% RH at primordia, and 85–95% RH with
      CO₂ below 2,000 ppm at the fruitbody stage.
    applicability:
      conditions: North Spore King Trumpet fruiting block only; follow its own chamber
        and stage instructions.
    evidence:
    - source_id: ns-king-kit
      relation: supports
      locator: Temp, Humidity, & CO2 Guide
  - id: ns-slow-pin-option
    kind: recommendation
    statement: For a block slow to pin, North Spore offers approximately eight hours
      in the refrigerator before returning the bagged block to its fruiting chamber.
    applicability:
      conditions: North Spore King Trumpet fruiting block only; follow its own chamber
        and stage instructions.
    evidence:
    - source_id: ns-king-kit
      relation: supports
      locator: How to initiate fruiting, third bullet
  - id: ns-blotch
    kind: descriptive
    statement: North Spore warns that excess humidity or direct moisture can cause
      dark blotches on its king trumpet fruiting bodies.
    applicability:
      conditions: North Spore King Trumpet fruiting block only; follow its own chamber
        and stage instructions.
    evidence:
    - source_id: ns-king-kit
      relation: supports
      locator: Special considerations
  relations:
  - predicate: applies_to
    target: /crops/king-oyster.md
---

# Establish purchased king oyster blocks

Choose the branch matching the purchased block's label; retain supplier, species and batch identity. These are separate prepared-block routes for [king oyster](../crops/king-oyster.md), not instructions to manufacture substrate. Before starting, have a controllable growing space, temperature/RH monitoring, the supplier's ventilation/light plan, scissors and a harvest plan. Confirm any discrepancy between the current lot instructions and these pages with the supplier.

## Field & Forest prepared blocks

<a id="ff-room"></a>
Use indirect sun or supplemental light for at least 10 hours daily and a growing space at 50–62°F.[^ff-king-rtf]

<a id="ff-rh-text"></a>
Field & Forest specifies room humidity below 65% in its setup prose, while its overview uses ≤65%.[^ff-king-rtf]

The source does not provide a lower room-RH bound or measurement position inside the collar. Confirm these before configuring humidification. Do not replace this instruction with another supplier’s chamber targets. Its pin-set note says below 62°F, whereas the setup range includes 62°F; retain that boundary difference when confirming controls.[^ff-king-rtf]

<a id="ff-open"></a>
Keep the bag intact until pins are ½–1 inch tall, then cut off its top while retaining 6 inches of sidewall.[^ff-king-rtf]

This uses the numbered setup instructions. The same page also says blocks should be opened immediately and later describes pinning after opening; those statements conflict with keeping the bag intact through pin formation. If arrival-stage instructions do not settle the opening decision, obtain supplier clarification before cutting.

<a id="ff-selection"></a>
Field & Forest says pin selection is unnecessary for this culture.[^ff-king-rtf]

<a id="ff-airflow-response"></a>
If mushrooms develop long stems and small caps, cut the bag sides lower after pins develop to increase fresh-air exchange.[^ff-king-rtf]

<a id="ff-no-direct-water"></a>
Avoid direct watering and keep the fruiting area cool and clean.[^ff-king-rtf]

The source associates rust-colored stem streaks and discolored caps with bacterial problems.[^ff-king-rtf] These signs are reasons to document conditions and consult the supplier, not a laboratory identification or proof of edibility. Record room readings, collar position and changes; observe subsequent growth after an adjustment. These recordkeeping/referral steps are editorial.

## North Spore prepared blocks

<a id="ns-receive"></a>
Unfold the bag top to provide air space and check that the filter patch is unobstructed.[^ns-king-kit]

<a id="ns-slit"></a>
Cut a 2–3-inch slit below the bag’s top seam, stand the block upright in its fruiting chamber and let it pin inside the bag.[^ns-king-kit]

<a id="ns-collar"></a>
After pinning, remove the bag top, leaving sidewalls about 4 inches above the block, and return it to the chamber.[^ns-king-kit]

<a id="ns-stage-conditions"></a>
North Spore lists 50–65°F, 95–100% RH at primordia, and 85–95% RH with CO₂ below 2,000 ppm at the fruitbody stage.[^ns-king-kit]

The primordia entry says to retain high CO₂ inside the bag without specifying a concentration.[^ns-king-kit] It does not prescribe adding CO₂ to an occupied room. Confirm sensor positions, lighting and ventilation capacity for the chamber; the web table supplies no photoperiod. The research study’s 12-hour light treatment is not substituted here.

<a id="ns-slow-pin-option"></a>
For a block slow to pin, North Spore offers approximately eight hours in the refrigerator before returning the bagged block to its fruiting chamber.[^ns-king-kit]

This is an optional product instruction, not a proven rescue for every cause of failed pinning. Refrigerator temperature and the delay that counts as slow are not defined there; consult the supplier if the lot instructions do not resolve them. Check identity, stage, actual chamber conditions and filter obstruction first. Do not chill an unidentified oyster product by analogy.

<a id="ns-blotch"></a>
North Spore warns that excess humidity or direct moisture can cause dark blotches on its king trumpet fruiting bodies.[^ns-king-kit]

Record unusual growth and refer unresolved contamination to the supplier before food use. Neither branch supplies a universal contamination diagnosis, room-engineering design or respiratory-protection programme.

## Handoff and other production systems

Continue to [harvest and fresh handling](harvest-king-oyster.md). Pre-opening storage, rehydration and repeat-flush rescue need their own product-specific decisions; do not apply a generic multi-species FAQ without resolving its fit to the block.

The [Fengyuan No.2 research-method guide](../guides/king-oyster-fengyuan-research.md) preserves experimental controls separately. Complete home substrate preparation, sterile inoculation, regional outdoor/cased methods and strain comparisons remain research tasks. [Source notes](../sources/king-oyster-research.md) explain the remaining discrepancies.

[^ff-king-rtf]: [How to Grow King Oyster from Ready to Fruit Blocks — Field & Forest Products](https://fieldforest.net/how-to-grow-king-oyster-from-ready-to-fruit-blocks/).
[^ns-king-kit]: [Grow Your Own King Trumpets — North Spore](https://northspore.com/products/grow-your-own-king-trumpets).

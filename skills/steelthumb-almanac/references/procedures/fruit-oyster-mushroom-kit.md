---
type: Procedure
title: Fruit and harvest an oyster mushroom kit
description: North Spore oyster Spray & Grow kit; first fruiting of purchased colonized block.
status: draft
sources:
- id: ns-faq
  title: Spray & Grow Kit FAQ — North Spore
  resource: https://northspore.com/pages/grow-at-home-kit-faq
- id: ns-booklet
  title: Spray & Grow Kit Instructions — North Spore
  resource: https://cdn.shopify.com/s/files/1/2418/8179/files/SprayandGrowKitInstructionsforweb.pdf?v=1679503103
- id: ns-oyster-care
  title: Taking Care of Your Oyster Kit — North Spore
  resource: https://north-spore.reamaze.com/kb/troubleshooting-your-spray-and-grow-kit/taking-care-of-your-oyster-kit
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: inspect
    kind: recommendation
    statement: Retain the batch label and packaging; report green/black discoloration or foul smells on
      arrival to the supplier before opening.
    applicability:
      conditions: North Spore oyster Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-faq
      relation: supports
      locator: Troubleshooting — My block has cracks, looks dry, or seems off
  - id: open
    kind: recommendation
    statement: Leave the block in its bag and box; remove the front panel, cut an X in exposed plastic,
      and retain the flaps.
    applicability:
      conditions: North Spore oyster Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-faq
      relation: supports
      locator: Getting started — Should I take the block out of the box and bag?
  - id: site
    kind: recommendation
    statement: Place the kit in a humid indoor location outside direct sunlight.
    applicability:
      conditions: North Spore oyster Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-booklet
      relation: supports
      locator: PDF page 2 — activating, step 4
  - id: mist
    kind: recommendation
    statement: Spritz the X-cut area with tap water at least twice daily, increasing attention in dry
      conditions.
    applicability:
      conditions: North Spore oyster Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-booklet
      relation: supports
      locator: PDF page 2 — activating, step 3
    quantity:
      property: minimum_misting_frequency
      unit: session/day
      value: 2
      basis: Supplier kit care, not an irrigation volume or universal mushroom frequency.
  - id: tent
    kind: recommendation
    statement: For dry conditions, drape a loose bag with many ½-inch holes over the kit; mist inside
      daily and remove it when pins form.
    applicability:
      conditions: North Spore oyster Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-booklet
      relation: supports
      locator: PDF page 2 — Humidity check
    quantity:
      property: tent_hole_diameter
      unit: in
      value: 0.5
      basis: Supplier humidity-tent example; hole count and air-exchange rate unspecified.
  - id: airflow-check
    kind: recommendation
    statement: For stringy growth, improve access to fresh air; for drying mushrooms, review humidity.
    applicability:
      conditions: North Spore oyster Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-booklet
      relation: supports
      locator: PDF page 2 — Troubleshooting & Considerations
  - id: harvest
    kind: recommendation
    statement: Harvest oyster clusters while cap edges still turn slightly under; grasp the cluster base
      and twist it off, or cut with a knife.
    applicability:
      conditions: North Spore oyster Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-oyster-care
      relation: supports
      locator: Harvesting paragraphs
  - id: cook
    kind: recommendation
    statement: Remove attached substrate debris and cook the harvested mushrooms thoroughly before eating.
    applicability:
      conditions: North Spore oyster Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-faq
      relation: supports
      locator: Harvesting — How do I harvest?; Do I need to cook?
  - id: further-flush
    kind: recommendation
    statement: After harvest, remove loose debris and continue misting if attempting another flush.
    applicability:
      conditions: North Spore oyster Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-oyster-care
      relation: supports
      locator: Harvesting; Getting more flushes
  - id: booklet-reboot
    kind: descriptive
    statement: The booklet describes a 20-minute soak for most species when its post-first-flush reboot
      is needed.
    applicability:
      conditions: Reported supplier instruction; unresolved alternative, not selected in this first-flush
        procedure.
    evidence:
    - source_id: ns-booklet
      relation: supports
      locator: PDF page 2 — Kit reboot
    quantity:
      property: reported_soaking_duration
      value: 20
      unit: min
      basis: Source-specific repeat-flush branch; not a recommended averaged range.
  - id: faq-dry-oyster
    kind: descriptive
    statement: The FAQ instead describes an hour-long soak for oyster blocks that are dry after producing
      once or twice.
    applicability:
      conditions: Reported supplier instruction; unresolved alternative, not selected in this first-flush
        procedure.
    evidence:
    - source_id: ns-faq
      relation: supports
      locator: Troubleshooting — My block has cracks, looks dry, or seems off
    quantity:
      property: reported_soaking_duration
      value: 60
      unit: min
      basis: Source-specific repeat-flush branch; not a recommended averaged range.
  relations:
  - predicate: applies_to
    target: /crops/oyster-mushroom.md
  - predicate: applies_to
    target: /systems/indoor-mushroom-fruiting-blocks.md
---

# Fruit and harvest an oyster mushroom kit

Use a labeled oyster Spray & Grow kit and its supplied instructions. Have tap water, the mister, a knife or scissors for opening, a humid location with indirect natural light, and the original batch label. Choose the first-flush route here; making a block from raw substrate is a different task.

<a id="inspect"></a>
Retain the batch label and packaging; report green/black discoloration or foul smells on arrival to the supplier before opening.[^ns-faq]

<a id="open"></a>
Leave the block in its bag and box; remove the front panel, cut an X in exposed plastic, and retain the flaps.[^ns-faq]

<a id="site"></a>
Place the kit in a humid indoor location outside direct sunlight.[^ns-booklet]

<a id="mist"></a>
Spritz the X-cut area with tap water at least twice daily, increasing attention in dry conditions.[^ns-booklet]

<a id="tent"></a>
For dry conditions, drape a loose bag with many ½-inch holes over the kit; mist inside daily and remove it when pins form.[^ns-booklet]

<a id="airflow-check"></a>
For stringy growth, improve access to fresh air; for drying mushrooms, review humidity.[^ns-booklet]

<a id="harvest"></a>
Harvest oyster clusters while cap edges still turn slightly under; grasp the cluster base and twist it off, or cut with a knife.[^ns-oyster-care]

<a id="cook"></a>
Remove attached substrate debris and cook the harvested mushrooms thoroughly before eating.[^ns-faq]

<a id="further-flush"></a>
After harvest, remove loose debris and continue misting if attempting another flush.[^ns-oyster-care]

## Investigate and follow up

Suggested check: distinguish failure to form pins from pins that formed and dried, and from elongated/stringy clusters. Record recent misting, whether the cut surface dries between sessions, tent ventilation and room conditions. Use the source-supported moisture/airflow response above; observe subsequent development rather than assuming an earlier damaged cluster recovers. Unexpected colors, odor or uncertain identity require supplier diagnosis, not a visual declaration of edibility.

Keep a dated record of pins, cap shape and harvest stage. No first-flush mass or guaranteed day count is established here. Other oyster species, other kits and larger fruiting rooms require their own settings. The [system](../systems/indoor-mushroom-fruiting-blocks.md) records scale-up gaps.

## Rehydration conflict

<a id="booklet-reboot"></a>
The booklet describes a 20-minute soak for most species when its post-first-flush reboot is needed.[^ns-booklet]

<a id="faq-dry-oyster"></a>
The FAQ instead describes an hour-long soak for oyster blocks that are dry after producing once or twice.[^ns-faq]

The supplier's care article and booklet describe a 20-minute soak for the reboot branch, while its current FAQ also gives an hour for dry oyster blocks after production. Waiting periods differ too. This procedure does not select or average those conflicting rescue settings: obtain instructions for the actual kit and stage before soaking. Continuing routine misting does not guarantee another flush. See the [source review](../sources/oyster-mushroom-research.md) for passages.

[Crop card](../crops/oyster-mushroom.md). This is a proposed reusable procedure, not an observed outcome.


[^ns-faq]: [Spray & Grow Kit FAQ — North Spore](https://northspore.com/pages/grow-at-home-kit-faq).
[^ns-booklet]: [Spray & Grow Kit Instructions — North Spore](https://cdn.shopify.com/s/files/1/2418/8179/files/SprayandGrowKitInstructionsforweb.pdf?v=1679503103).
[^ns-oyster-care]: [Taking Care of Your Oyster Kit — North Spore](https://north-spore.reamaze.com/kb/troubleshooting-your-spray-and-grow-kit/taking-care-of-your-oyster-kit).

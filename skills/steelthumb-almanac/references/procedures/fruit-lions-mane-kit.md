---
type: Procedure
title: Fruit and harvest a lion’s mane kit
description: North Spore Lion's Mane Spray & Grow kit; first fruiting of purchased colonized block.
status: draft
sources:
- id: ns-faq
  title: Spray & Grow Kit FAQ — North Spore
  resource: https://northspore.com/pages/grow-at-home-kit-faq
- id: ns-booklet
  title: Spray & Grow Kit Instructions — North Spore
  resource: https://cdn.shopify.com/s/files/1/2418/8179/files/SprayandGrowKitInstructionsforweb.pdf?v=1679503103
- id: ns-lion-care
  title: Taking Care of Your Lion's Mane Kit — North Spore
  resource: https://north-spore.reamaze.com/kb/troubleshooting-your-spray-and-grow-kit/taking-care-of-your-lions-mane-kit
- id: ff-block-faq
  title: Table Top Farm FAQs — Field & Forest Products, 2026-01-09
  resource: https://fieldforest.net/blog/table-top-farm-faqs/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: inspect
    kind: recommendation
    statement: Keep the batch label and packaging; contact the supplier about green or black discoloration
      or foul smells before opening.
    applicability:
      conditions: North Spore Lion's Mane Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-faq
      relation: supports
      locator: 'Troubleshooting: My block has cracks, looks dry, or seems off'
  - id: open
    kind: recommendation
    statement: Leave the block in its bag and box; remove the front panel, cut an X in the exposed plastic
      and retain its flaps.
    applicability:
      conditions: North Spore Lion's Mane Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-faq
      relation: supports
      locator: 'Getting started: Should I take the block out of the box and bag?'
  - id: site
    kind: recommendation
    statement: Place the kit in a humid part of the home outside direct sunlight.
    applicability:
      conditions: North Spore Lion's Mane Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-booklet
      relation: supports
      locator: 'PDF page 2: Activating your kit, step 4'
  - id: mist
    kind: recommendation
    statement: Mist the cut area with tap water at least twice daily, increasing attention in dry conditions.
    applicability:
      conditions: North Spore Lion's Mane Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-booklet
      relation: supports
      locator: 'PDF page 2: Activating your kit, step 3'
    quantity:
      property: minimum_misting_frequency
      unit: session/day
      value: 2
      basis: Kit activation/care, not an irrigation volume.
  - id: spray-distance
    kind: recommendation
    statement: Avoid spraying developing mushrooms directly; mist from 1–2 feet away.
    applicability:
      conditions: North Spore Lion's Mane Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-lion-care
      relation: supports
      locator: Pin development paragraph
    quantity:
      property: misting_distance
      unit: ft
      min: 1
      max: 2
      basis: Distance from developing mushrooms.
  - id: tent
    kind: recommendation
    statement: For dry conditions, drape a loose bag with many ½-inch holes over the kit; mist inside
      daily and remove it at pinning.
    applicability:
      conditions: North Spore Lion's Mane Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-booklet
      relation: supports
      locator: 'PDF page 2: Humidity check'
    quantity:
      property: tent_hole_diameter
      unit: in
      value: 0.5
      basis: Many ventilation holes; count unspecified.
  - id: yellowing
    kind: descriptive
    statement: Both excessive wetness and dryness can cause developing lion’s mane mushrooms to yellow.
    applicability:
      conditions: North Spore Lion's Mane Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-lion-care
      relation: supports
      locator: Pin development paragraph
  - id: branching
    kind: recommendation
    statement: Excessively branchy lion’s mane growth can indicate trapped CO₂; ventilate a humidity cover
      with holes or loose sheeting and regular lifting.
    applicability:
      conditions: Field & Forest indoor blocks; qualitative diagnostic guidance, not proof from shape
        alone.
    evidence:
    - source_id: ff-block-faq
      relation: supports
      locator: High CO₂
  - id: harvest
    kind: recommendation
    statement: Harvest before yellowing when teeth are ¼–½ inch long; grasp the mushroom and twist it
      off the block.
    applicability:
      conditions: North Spore Lion's Mane Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-lion-care
      relation: supports
      locator: Harvesting; physical harvest paragraphs
    quantity:
      property: harvest_tooth_length
      unit: in
      min: 0.25
      max: 0.5
      basis: Supplier preferred harvest stage, not organism identification.
  - id: cook
    kind: recommendation
    statement: Cook harvested mushrooms thoroughly before eating.
    applicability:
      conditions: North Spore Lion's Mane Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-lion-care
      relation: supports
      locator: Cooking
  - id: continue
    kind: recommendation
    statement: Remove loose block debris after harvest and continue misting if attempting another flush.
    applicability:
      conditions: North Spore Lion's Mane Spray & Grow kit; first fruiting of purchased colonized block.
    evidence:
    - source_id: ns-lion-care
      relation: supports
      locator: Physical harvest; Getting more flushes
  relations:
  - predicate: applies_to
    target: /crops/lions-mane.md
  - predicate: applies_to
    target: /systems/indoor-mushroom-fruiting-blocks.md
---

# Fruit and harvest a lion’s mane kit

Use the named purchased kit with its supplied instructions, mister, tap water and a knife or scissors for opening. Retain the original packaging. Compare the current instructions with this route; another supplier's block needs its own opening and care method.

## Activate and maintain

<a id="inspect"></a>
Keep the batch label and packaging; contact the supplier about green or black discoloration or foul smells before opening.[^ns-faq]

<a id="open"></a>
Leave the block in its bag and box; remove the front panel, cut an X in the exposed plastic and retain its flaps.[^ns-faq]

<a id="site"></a>
Place the kit in a humid part of the home outside direct sunlight.[^ns-booklet]

<a id="mist"></a>
Mist the cut area with tap water at least twice daily, increasing attention in dry conditions.[^ns-booklet]

<a id="spray-distance"></a>
Avoid spraying developing mushrooms directly; mist from 1–2 feet away.[^ns-lion-care]

<a id="tent"></a>
For dry conditions, drape a loose bag with many ½-inch holes over the kit; mist inside daily and remove it at pinning.[^ns-booklet]

## Investigate growth changes

<a id="yellowing"></a>
Both excessive wetness and dryness can cause developing lion’s mane mushrooms to yellow.[^ns-lion-care]

<a id="branching"></a>
Excessively branchy lion’s mane growth can indicate trapped CO₂; ventilate a humidity cover with holes or loose sheeting and regular lifting.[^ff-block-faq]

Editorial check: distinguish dry surfaces, persistently wet fruiting bodies and branchy growth in an enclosed cover. Record recent spraying, covering and room conditions. Yellow color alone does not select a watering response or prove senescence; inspect tooth development and moisture together. Follow the source-specific responses above, and observe subsequent growth after changing conditions. The kit tent is removed at pinning; the Field & Forest advice explains why a sealed cover is not an appropriate substitute. It does not supply a CO₂ concentration or fan setting.

For unexplained discoloration, odor, arrested growth or uncertain identity, contact the supplier with batch information and photographs before eating. This task is not a contamination-removal procedure or proof that affected mushrooms are fit to eat.

## Harvest and follow up

<a id="harvest"></a>
Harvest before yellowing when teeth are ¼–½ inch long; grasp the mushroom and twist it off the block.[^ns-lion-care]

<a id="cook"></a>
Cook harvested mushrooms thoroughly before eating.[^ns-lion-care]

<a id="continue"></a>
Remove loose block debris after harvest and continue misting if attempting another flush.[^ns-lion-care]

Record harvest date, tooth stage, condition and mass if measured. Further fruiting is an attempt, not a guaranteed result. Rehydration is deliberately unresolved: the supplier's species care article and general FAQ differ in waiting time and soak duration. Obtain instructions for the actual kit before soaking; see [source comparison](../sources/lions-mane-research.md). Storage and preservation need separate evidence.

[Crop profile](../crops/lions-mane.md) · [Indoor fruiting-block system](../systems/indoor-mushroom-fruiting-blocks.md).


[^ns-faq]: [Spray & Grow Kit FAQ — North Spore](https://northspore.com/pages/grow-at-home-kit-faq).
[^ns-booklet]: [Spray & Grow Kit Instructions — North Spore](https://cdn.shopify.com/s/files/1/2418/8179/files/SprayandGrowKitInstructionsforweb.pdf?v=1679503103).
[^ns-lion-care]: [Taking Care of Your Lion's Mane Kit — North Spore](https://north-spore.reamaze.com/kb/troubleshooting-your-spray-and-grow-kit/taking-care-of-your-lions-mane-kit).
[^ff-block-faq]: [Table Top Farm FAQs — Field & Forest Products, 2026-01-09](https://fieldforest.net/blog/table-top-farm-faqs/).

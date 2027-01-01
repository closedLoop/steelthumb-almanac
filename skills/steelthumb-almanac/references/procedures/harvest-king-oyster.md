---
type: Procedure
title: Harvest and handle cultivated king oysters
description: Product-specific harvest cues, supplier refrigeration advice and a separately
  scoped retail-study interval.
status: draft
sources:
- id: ff-king-rtf
  title: How to Grow King Oyster from Ready to Fruit Blocks — Field & Forest Products
  resource: https://fieldforest.net/how-to-grow-king-oyster-from-ready-to-fruit-blocks/
- id: ns-king-kit
  title: Grow Your Own King Trumpets — North Spore
  resource: https://northspore.com/products/grow-your-own-king-trumpets
- id: schill-2021
  title: Schill et al., Microbiological Safety and Sensory Quality of Cultivated Mushrooms
    — Foods (PMC8070540), 2021
  resource: https://www.mdpi.com/2304-8158/10/4/816
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ff-pick
    kind: recommendation
    statement: For Field & Forest blocks, pick when the cap is nearly open and flat,
      before its edge becomes wavy; twist and pull the mushroom or cluster, then trim
      sawdust from the base with scissors.
    applicability:
      conditions: Field & Forest King Oyster ready-to-fruit blocks only; confirm current
        lot instructions and unresolved opening/RH details.
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: 4) Mushroom harvest and storage
  - id: ns-pick
    kind: recommendation
    statement: Harvest North Spore king trumpets just before their caps flatten.
    applicability:
      conditions: North Spore King Trumpet fruiting block only; follow its own chamber
        and stage instructions.
    evidence:
    - source_id: ns-king-kit
      relation: supports
      locator: Harvesting your mushrooms
  - id: ff-refrigerate
    kind: recommendation
    statement: Store harvested Field & Forest king oysters in the refrigerator in
      a breathable container.
    applicability:
      conditions: Field & Forest King Oyster ready-to-fruit blocks only; confirm current
        lot instructions and unresolved opening/RH details.
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: 4) Mushroom harvest and storage
  - id: schill-storage-design
    kind: descriptive
    statement: Schill and colleagues stored king-oyster retail samples at 4°C for
      an average of 12 days, following a retail chain’s packaging-based best-before
      dates.
    applicability:
      conditions: Austrian retail sampling study, January 2018–May 2019; study design,
        not a household storage recommendation.
    evidence:
    - source_id: schill-2021
      relation: supports
      locator: 2.2 Mushroom Samples
  - id: ff-first-crop
    kind: descriptive
    statement: Field & Forest describes its king oyster culture as a single-fruiting
      variety prone to contamination after the initial crop.
    applicability:
      conditions: Field & Forest King Oyster ready-to-fruit blocks only; confirm current
        lot instructions and unresolved opening/RH details.
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: 5) Second and subsequent crops
  relations:
  - predicate: applies_to
    target: /crops/king-oyster.md
---

# Harvest and handle cultivated king oysters

Use this page for labeled cultivated [king oyster](../crops/king-oyster.md) blocks following their [matching setup branch](establish-king-oyster.md). Confirm the supplied species and harvest identity; this page does not identify wild mushrooms or determine whether abnormal growth is fit to eat. Obtain an appropriate cooking method before serving.

## Pick the matching product

<a id="ff-pick"></a>
For Field & Forest blocks, pick when the cap is nearly open and flat, before its edge becomes wavy; twist and pull the mushroom or cluster, then trim sawdust from the base with scissors.[^ff-king-rtf]

<a id="ns-pick"></a>
Harvest North Spore king trumpets just before their caps flatten.[^ns-king-kit]

The North Spore passage supplies the readiness cue but not a picking technique; obtain that from its lot instructions rather than silently adopting another product’s mechanics. No fixed days-to-harvest schedule or harvest mass is promised here.

## Fresh handling

<a id="ff-refrigerate"></a>
Store harvested Field & Forest king oysters in the refrigerator in a breathable container.[^ff-king-rtf]

The supplier does not establish a numerical refrigerator setting, storage deadline or cooking schedule in this passage. Label harvest time and seek applicable local food-handling guidance before storing for sale or serving. Abnormal colors, odors or wet deterioration require assessment; this page does not provide a salvage method.

<a id="schill-storage-design"></a>
Schill and colleagues stored king-oyster retail samples at 4°C for an average of 12 days, following a retail chain’s packaging-based best-before dates.[^schill-2021]

That is the study’s observation interval, not proof of a universally safe 12-day home shelf life. It does not establish a cooking procedure or justify comparing home storage across species under different conditions.

## After the first crop

<a id="ff-first-crop"></a>
Field & Forest describes its king oyster culture as a single-fruiting variety prone to contamination after the initial crop.[^ff-king-rtf]

Do not generalize this to every strain or supplier. Agree on spent-block handling locally; no universal outdoor disposal method is supplied here. Record harvest mass and the block/batch basis if comparing yields. A supplier percentage without an explicit substrate denominator is not biological efficiency.

[Source inspection](../sources/king-oyster-research.md) · [Setup](establish-king-oyster.md). Complete cooking, preservation, market handling and repeat-flush research remain open.

[^ff-king-rtf]: [How to Grow King Oyster from Ready to Fruit Blocks — Field & Forest Products](https://fieldforest.net/how-to-grow-king-oyster-from-ready-to-fruit-blocks/).
[^ns-king-kit]: [Grow Your Own King Trumpets — North Spore](https://northspore.com/products/grow-your-own-king-trumpets).
[^schill-2021]: [Schill et al., Microbiological Safety and Sensory Quality of Cultivated Mushrooms — Foods (PMC8070540), 2021](https://www.mdpi.com/2304-8158/10/4/816).

---
type: Crop
title: Asian pear
description: A scoped home-orchard entry for identified Asian pear stock, with thinning and tree-ripe
  harvest tasks.
status: draft
sources:
- id: umd-pear
  title: Jon Traunfeld; reviewed Miri Talabac — Growing Apple and Pear Trees in a Home Garden; updated
    20 January 2026
  resource: https://www.extension.umd.edu/resource/growing-apple-and-pear-trees-home-garden
- id: psu-asian
  title: Daniel Weber — Asian Pears in the Home Orchard - Variety Selection; updated 5 January 2024
  resource: https://extension.psu.edu/asian-pears-in-the-home-orchard-variety-selection
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Maryland Extension identifies Asian pear as Pyrus pyrifolia.
    applicability:
      conditions: Identity of this regional crop category; not a taxonomic assignment to every Asian pear
        or hybrid.
    evidence:
    - source_id: umd-pear
      relation: supports
      locator: Asian pear (Pyrus pyrifolia) and European pear (Pyrus communis)
  - id: partners
    kind: recommendation
    statement: Penn State recommends planting at least two Asian pear varieties for cross-pollination.
    applicability:
      conditions: Pennsylvania home-orchard guidance; exact compatible pair and local bloom overlap still
        required.
    evidence:
    - source_id: psu-asian
      relation: supports
      locator: Paragraph following Harvesting Asian Pears
    quantity:
      property: cultivar_count
      unit: cultivar
      value: 2
      basis: Minimum different Asian pear varieties in source recommendation
  - id: blight
    kind: descriptive
    statement: Fire blight can damage pear blossoms, shoots, limbs and whole trees.
    applicability:
      conditions: Asian pear home-orchard adaptation concern; symptoms do not by themselves confirm diagnosis.
    evidence:
    - source_id: psu-asian
      relation: supports
      locator: Paragraph following Harvesting Asian Pears
---

# Asian pear

<a id="identity"></a>
Maryland Extension identifies Asian pear as Pyrus pyrifolia.[^umd-pear]

<a id="partners"></a>
Penn State recommends planting at least two Asian pear varieties for cross-pollination.[^psu-asian]

<a id="blight"></a>
Fire blight can damage pear blossoms, shoots, limbs and whole trees.[^psu-asian]

This hub starts with identified cultivated fruit stock. Record the nursery's cultivar and rootstock, including any stated hybrid identity. Do not identify an unknown tree from its fruit shape or apply this species label to all Chinese, Korean or Japanese pear lineages. [European pears](pear-european.md) have a separate hub.

## Quick reference

| Decision | Supported route or missing input |
| --- | --- |
| Material | Labeled cultivar/rootstock and locally suitable partner; [named Japanese donor examples](../guides/japanese-pear-pollen-compatibility.md); [pollination limits](../sources/asian-pear-research.md) remain visible. |
| Hand pollination | [Prepared dry-pollen application](../procedures/hand-pollinate-japanese-pear.md); [stored-pollen conditioning](../procedures/condition-japanese-pear-pollen.md) is scoped separately; viability testing remains a prerequisite. |
| Establish | [Maryland bare-root planting](../procedures/plant-asian-pear.md); rootstock layout and support remain inputs. |
| Early care | [Maryland moisture, mulch and nutrient decisions](../guides/asian-pear-establishment-care.md); [Saga young-tree framework and care](../guides/japanese-pear-young-tree-management.md). |
| Crop load | [Penn State early thinning](../procedures/thin-asian-pear-fruit.md). |
| Picking | [Sample and harvest tree-ripe fruit](../procedures/harvest-asian-pears.md). |
| Poor crop or dieback | Record blossom survival, bloom overlap, weather and lesions separately; seek local diagnosis before assigning fire blight or nutrient deficiency. |
| Containers and controlled systems | Unassessed; European quince-rootstock pot dimensions do not transfer automatically. |

## Research queue

Extend the Maryland route with training, exact local input decisions, stock support and fire-blight investigation. Inspect named cultivar pairs and original performance trials. Pennsylvania/Maryland/Iowa guidance is not a substitute for Japanese, Chinese or Korean production evidence, northern cold-climate selections or warm-winter cultivation. The [Japanese compatibility guide](../guides/japanese-pear-pollen-compatibility.md) begins that coverage; complete regional production routes still need their own sources. Preserve distinct taxonomy and local practices. Greenhouse, hydroponic, aquaponic and aeroponic routes, food profiles and preservation remain open.

[Inspected sources and differences](../sources/asian-pear-research.md). No field outcomes supplied; this is a partial draft collection.


[^umd-pear]: [Jon Traunfeld; reviewed Miri Talabac — Growing Apple and Pear Trees in a Home Garden; updated 20 January 2026](https://www.extension.umd.edu/resource/growing-apple-and-pear-trees-home-garden).
[^psu-asian]: [Daniel Weber — Asian Pears in the Home Orchard - Variety Selection; updated 5 January 2024](https://extension.psu.edu/asian-pears-in-the-home-orchard-variety-selection).

[Assess pollen germination](../methods/assess-japanese-pear-pollen-germination.md): laboratory inputs and assay comparability remain explicit.

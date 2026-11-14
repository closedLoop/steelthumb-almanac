---
type: Guide
title: Choose pear material and harvest type
description: Resolve nursery identity and harvest category before applying pear picking or ripening guidance.
status: draft
sources:
- id: rhs-pear
  title: RHS Advice Team — How to grow pears
  resource: https://www.rhs.org.uk/fruit/pears/grow-your-own
- id: isu-pear
  title: Iowa State University Extension — How to Harvest, Ripen, and Store Pears
  resource: https://yardandgarden.extension.iastate.edu/how-to/how-harvest-ripen-and-store-pears
- id: umn-pear
  title: Emily E. Hoover, Emily S. Tepe and Doug Foulk — Growing pears in the home garden; reviewed 2024
  resource: https://extension.umn.edu/fruit/growing-pears
- id: rhs-pear-selection
  title: 'RHS Advice Team — Pears: choosing cultivars'
  resource: https://www.rhs.org.uk/fruit/pears/choosing-cultivars
- id: op-conference
  title: Orange Pippin staff — Conference pear; description last checked 18 August 2026
  resource: https://www.orangepippintrees.co.uk/trees/pear-trees/dessert-pears/conference
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: partner
    kind: recommendation
    statement: For most pears, choose a compatible different cultivar flowering at the same time.
    applicability:
      conditions: UK pear selection; not a universal exclusion of self-fruitful selections.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Choosing What To Grow — pollination paragraphs
  - id: rootstock
    kind: descriptive
    statement: Rootstock choice controls pear-tree vigor and the available tree forms.
    applicability:
      conditions: UK European pear nursery selection.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Choosing What To Grow — rootstocks
  - id: asian
    kind: descriptive
    statement: Asian pears are generally ripened on the tree and assessed by cultivar-appropriate color
      and taste.
    applicability:
      conditions: Iowa Asian-pear guidance; not European pear conditioning.
    evidence:
    - source_id: isu-pear
      relation: supports
      locator: Asian Pears
  - id: summercrisp
    kind: recommendation
    statement: Minnesota advises picking Summercrisp green with a red blush and eating it without further
      ripening.
    applicability:
      conditions: Summercrisp only; do not transfer to all cold-hardy hybrids.
    evidence:
    - source_id: umn-pear
      relation: supports
      locator: Harvest and storage — final exception paragraph
  - id: conference-partner
    kind: recommendation
    statement: Orange Pippin recommends Doyenné du Comice or Williams as nearby partners for Conference.
    applicability:
      conditions: Supplier UK Conference guidance; no quantified yield gain or universal local overlap.
    evidence:
    - source_id: op-conference
      relation: supports
      locator: Growing and Training
  - id: conference-exception
    kind: descriptive
    statement: RHS says Conference can set fruit without pollination.
    applicability:
      conditions: UK Conference selection; do not equate this wording with demonstrated self-fertilization.
    evidence:
    - source_id: rhs-pear-selection
      relation: supports
      locator: Cultivar selection — Conference
  - id: incompatible-comice
    kind: recommendation
    statement: Onward and Doyenné du Comice are unsuitable pollination partners for one another.
    applicability:
      conditions: Named UK pear compatibility exception.
    evidence:
    - source_id: rhs-pear-selection
      relation: supports
      locator: Cultivar selection — Onward
  - id: incompatible-williams
    kind: recommendation
    statement: Louise Bonne of Jersey and Williams’ Bon Chrétien are unsuitable partners for one another.
    applicability:
      conditions: Named UK pear compatibility exception.
    evidence:
    - source_id: rhs-pear-selection
      relation: supports
      locator: Cultivar selection — Louise Bonne of Jersey; Williams’ Bon Chrétien
---

# Choose pear material and harvest type

<a id="partner"></a>
For most pears, choose a compatible different cultivar flowering at the same time.[^rhs-pear]

<a id="rootstock"></a>
Rootstock choice controls pear-tree vigor and the available tree forms.[^rhs-pear]

<a id="asian"></a>
Asian pears are generally ripened on the tree and assessed by cultivar-appropriate color and taste.[^isu-pear]

<a id="summercrisp"></a>
Minnesota advises picking Summercrisp green with a red blush and eating it without further ripening.[^umn-pear]

## Editorial selection record

Record the cultivar, rootstock, nursery identity, intended eating/cooking use, local climate and proposed pollination partner. Ask for local flowering overlap and stock suitability; tree size alone does not resolve cold hardiness or compatibility. Neither a nearby unidentified pear nor an apple tree is the verified partner in this record.

Before harvest, establish whether the labeled cultivar follows a European off-tree ripening route, an Asian on-tree route or a named exception. Unknown identity is a reason to seek identification rather than apply every pear instruction in sequence. Summercrisp remains explicitly separate even when a broad regional article groups it with European-origin cultivars.

For eligible quince-rooted stock, continue to [UK ground planting](../procedures/plant-european-pear.md).

## Investigating fruit problems

Editorial checks: distinguish no blossom, blossom without set, fruit dropping before the expected maturity window, and fruit picked but failing to soften. Keep flowering and weather records for pollination investigation; keep picking date, identity and postharvest conditions for ripening investigation. Do not diagnose all four from a single photograph or assume that a hard pear is immature.

[European pear hub](../crops/pear-european.md) · [European picking task](../procedures/harvest-european-pears.md) · [Evidence boundaries](../sources/pear-research.md).


[^rhs-pear]: [RHS Advice Team — How to grow pears](https://www.rhs.org.uk/fruit/pears/grow-your-own).
[^isu-pear]: [Iowa State University Extension — How to Harvest, Ripen, and Store Pears](https://yardandgarden.extension.iastate.edu/how-to/how-harvest-ripen-and-store-pears).
[^umn-pear]: [Emily E. Hoover, Emily S. Tepe and Doug Foulk — Growing pears in the home garden; reviewed 2024](https://extension.umn.edu/fruit/growing-pears).

## Named UK options and exceptions

<a id="conference-partner"></a>
Orange Pippin recommends Doyenné du Comice or Williams as nearby partners for Conference.[^op-conference]

<a id="conference-exception"></a>
RHS says Conference can set fruit without pollination.[^rhs-pear-selection]

<a id="incompatible-comice"></a>
Onward and Doyenné du Comice are unsuitable pollination partners for one another.[^rhs-pear-selection]

<a id="incompatible-williams"></a>
Louise Bonne of Jersey and Williams’ Bon Chrétien are unsuitable partners for one another.[^rhs-pear-selection]

Editorial application: confirm stock names and local bloom overlap with the supplier before using a pair. Matching group labels alone do not override a named incompatibility. The Conference claims describe different propositions: fruit set without pollination and a supplier recommendation to improve cropping with partners. No universal self-fertilization mechanism or yield increase is inferred. [Evidence notes](../sources/pear-care-and-pollination-research.md).

[^rhs-pear-selection]: [RHS Advice Team — Pears: choosing cultivars](https://www.rhs.org.uk/fruit/pears/choosing-cultivars).

[^op-conference]: [Orange Pippin staff — Conference pear; description last checked 18 August 2026](https://www.orangepippintrees.co.uk/trees/pear-trees/dessert-pears/conference).

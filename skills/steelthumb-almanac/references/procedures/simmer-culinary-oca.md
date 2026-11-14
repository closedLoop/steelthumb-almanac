---
type: Procedure
title: Simmer culinary oca tubers
description: A New Zealand cooking route for identified food-market oca.
status: draft
sources:
- id: veg-nz-yams
  title: Vegetables.co.nz — Yams / Uwhiuwhi
  resource: https://www.vegetables.co.nz/vegetable-a-z/vegetables-a-z/yams-uwhiuwhi
- id: veg-nz-cooking
  title: Vegetables.co.nz — Cooking vegetables
  resource: https://www.vegetables.co.nz/in-the-kitchen/tips-and-advice/cooking-methods
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: prepare
    kind: recommendation
    statement: Scrub culinary New Zealand yams as needed and remove blemishes; peeling is not required.
    applicability:
      conditions: Identified culinary New Zealand yam/oca tubers, Oxalis tuberosa; not Dioscorea or sweet
        potato.
    evidence:
    - source_id: veg-nz-yams
      relation: supports
      locator: How to prepare
  - id: pieces
    kind: recommendation
    statement: Wash and cut into similarly sized pieces, then cover with cold salted water in a saucepan.
    applicability:
      conditions: Identified culinary New Zealand yam/oca tubers, Oxalis tuberosa; not Dioscorea or sweet
        potato.
    evidence:
    - source_id: veg-nz-cooking
      relation: supports
      locator: 'Boiling, Cold water start: yam list and first two steps'
  - id: simmer
    kind: recommendation
    statement: Cover, bring to a boil, then simmer gently until tender when tested with a fork, knife
      or skewer.
    applicability:
      conditions: Identified culinary New Zealand yam/oca tubers, Oxalis tuberosa; not Dioscorea or sweet
        potato.
    evidence:
    - source_id: veg-nz-cooking
      relation: supports
      locator: Boiling, Cold water start, third step
  - id: finish
    kind: recommendation
    statement: Add boiling water if needed to maintain coverage, then drain and serve when cooked.
    applicability:
      conditions: Identified culinary New Zealand yam/oca tubers, Oxalis tuberosa; not Dioscorea or sweet
        potato.
    evidence:
    - source_id: veg-nz-cooking
      relation: supports
      locator: Boiling, Cold water start, final steps
  relations:
  - predicate: applies_to
    target: /crops/oca.md
---

# Simmer culinary oca tubers

Use identified food-market [oca](../crops/oca.md), clean water, salt, a saucepan with lid, knife, cutting board, checking utensil and draining equipment. Vegetables.co.nz explicitly identifies its New Zealand yams as oca; its cooking guide includes those yams in the cold-water-start group. This is an editorial combination of those two pages from the same publisher.

<a id="prepare"></a>
Scrub culinary New Zealand yams as needed and remove blemishes; peeling is not required.[^veg-nz-yams]

<a id="pieces"></a>
Wash and cut into similarly sized pieces, then cover with cold salted water in a saucepan.[^veg-nz-cooking]

<a id="simmer"></a>
Cover, bring to a boil, then simmer gently until tender when tested with a fork, knife or skewer.[^veg-nz-cooking]

<a id="finish"></a>
Add boiling water if needed to maintain coverage, then drain and serve when cooked.[^veg-nz-cooking]

Editorial check: test the interior of a representative larger piece and continue simmering if it remains firm. No exact piece size or universal cooking time is supplied here. The page's broad timing range is not adopted as a required minimum or a safety guarantee.

This method is for the stated culinary stock. It does not establish preparation for every bitter Andean accession, plant leaves, unidentified Oxalis, or treated planting material. Resolve unusual stock with its food supplier or a documented local culinary method before use. The procedure makes no quantified oxalate-removal, medical, preservation or storage claim. Record actual identity, piece size and cooking duration if documenting an attempt; no observed outcome is supplied.

[Maritime harvest](harvest-oca-tubers.md) · [Andean harvest](harvest-oca-andes.md) · [Source scope](../sources/oca-research.md).


[^veg-nz-yams]: [Vegetables.co.nz — Yams / Uwhiuwhi](https://www.vegetables.co.nz/vegetable-a-z/vegetables-a-z/yams-uwhiuwhi).
[^veg-nz-cooking]: [Vegetables.co.nz — Cooking vegetables](https://www.vegetables.co.nz/in-the-kitchen/tips-and-advice/cooking-methods).

---
type: Procedure
title: Boil culinary white puna yam
description: A Nigerian preparation method for identified food-market white puna yam.
status: draft
sources:
- id: flo-boiled-yam
  title: Flo, All Nigerian Recipes — Boiled Yam
  resource: https://www.allnigerianrecipes.com/yam/boiled-yam/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: slice
    kind: recommendation
    statement: Cut the tuber crosswise into slices 1 inch thick, remove the peel and optionally halve
      the rounds.
    applicability:
      conditions: Identified culinary white puna yam tubers; recipe scope, not all Dioscorea species or
        planting stock.
    evidence:
    - source_id: flo-boiled-yam
      relation: supports
      locator: Cooking Directions, steps 1–2
    quantity:
      property: slice_thickness
      unit: in
      value: 1
      basis: White puna yam recipe; not peel-removal depth.
  - id: water
    kind: recommendation
    statement: Rinse the pieces and place them in a pot with enough water to cover them.
    applicability:
      conditions: Identified culinary white puna yam tubers; recipe scope, not all Dioscorea species or
        planting stock.
    evidence:
    - source_id: flo-boiled-yam
      relation: supports
      locator: Cooking Directions, step 3
  - id: endpoint
    kind: recommendation
    statement: Boil until the pieces are soft enough for a fork to enter easily, then drain.
    applicability:
      conditions: Identified culinary white puna yam tubers; recipe scope, not all Dioscorea species or
        planting stock.
    evidence:
    - source_id: flo-boiled-yam
      relation: supports
      locator: Cooking Directions, steps 4 and 6
  relations:
  - predicate: applies_to
    target: /crops/yam-dioscorea-rotundata.md
---

# Boil culinary white puna yam

Use culinary white puna yam, clean water, a stable cutting board, knife, pot, heat source, fork and draining equipment. Confirm the food supplier's stock identity and intended culinary use first. For use from the [white Guinea yam crop](../crops/yam-dioscorea-rotundata.md), confirm the supplied D. rotundata stock is appropriate for this white-puna preparation. The recipe's market name alone does not establish botanical identity. Wild or unidentified tubers and chemically treated planting stock are outside this procedure.

## Preparation

<a id="slice"></a>
Cut the tuber crosswise into slices 1 inch thick, remove the peel and optionally halve the rounds.[^flo-boiled-yam]

<a id="water"></a>
Rinse the pieces and place them in a pot with enough water to cover them.[^flo-boiled-yam]

<a id="endpoint"></a>
Boil until the pieces are soft enough for a fork to enter easily, then drain.[^flo-boiled-yam]

This follows the source's unsalted option. Editorial check: test a representative thick piece with the fork and continue cooking if its interior is still firm. The source provides a texture endpoint rather than an overall cooking time; do not substitute a timer for that observation.

## Follow-up and limits

Prepare the cooked pieces for the intended meal. This is a culinary method, not a toxicology assessment, a preservation process or proof that unidentified yam is edible. Cultivar-specific suitability remains a supplier/local culinary question. Storage and reheating need separate evidence. If recording an attempt, retain stock identity, slice thickness, duration and observed texture; no observed cooking outcome has been supplied here.

[Harvest](harvest-white-yam-tubers.md) · [Source scope](../sources/white-yam-research.md).


[^flo-boiled-yam]: [Flo, All Nigerian Recipes — Boiled Yam](https://www.allnigerianrecipes.com/yam/boiled-yam/).

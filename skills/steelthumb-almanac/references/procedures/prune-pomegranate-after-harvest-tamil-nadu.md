---
type: Procedure
title: Prune a pomegranate after harvest in the TNAU routine
description: Scoped annual bearing-tree pruning with the removed shoot fraction explicit.
status: draft
sources:
- id: tnau-pom
  title: TNAU Agritech — Pomegranate
  resource: https://agritech.tnau.ac.in/horticulture/horti_fruits_pomegranate.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fruiting-wood
    kind: descriptive
    statement: Pomegranate fruit forms terminally on shoots arising from mature wood.
    applicability:
      conditions: TNAU bearing-tree pruning context.
    evidence:
    - source_id: tnau-pom
      relation: supports
      locator: Training and pruning
  - id: shorten
    kind: recommendation
    statement: After harvest is complete, shorten the previous season’s shoots by removing one third of
      their length.
    applicability:
      conditions: Tamil Nadu advisory annual postharvest routine; not juvenile scaffold formation or bahar
        tipping.
    evidence:
    - source_id: tnau-pom
      relation: supports
      locator: Training and pruning — annual December routine
    quantity:
      property: shoot_length_fraction_removed
      unit: fraction
      value: 0.3333333333333333
      basis: One third removed, approximately two thirds retained; not one third retained.
  - id: remove
    kind: recommendation
    statement: Remove dried, diseased and crossing branches and root suckers.
    applicability:
      conditions: Bearing-tree maintenance within the stated TNAU routine.
    evidence:
    - source_id: tnau-pom
      relation: supports
      locator: Training and pruning
  relations:
  - predicate: applies_to
    target: /crops/pomegranate.md
---

# Prune a pomegranate after harvest in the TNAU routine

## Before cutting

Use an established bearing [pomegranate](../crops/pomegranate.md) for which the TNAU annual routine fits the local cropping plan. Its stated timing is December after harvest completion; an unfinished crop or different flowering cycle needs a different plan. Read the [Indian season/material guide](../guides/pomegranate-india-material-and-seasons.md) first. This is not an initial tree-training procedure.

Editorial preparation: identify last season's growth and the permanent framework before selecting cuts. If age boundaries or the next crop's wood cannot be identified, obtain local pruning guidance rather than cutting every branch to a fraction. Arrange clean, suitable tools and reachable working access; suspected disease also needs a local sanitation/diagnosis plan.

<a id="fruiting-wood"></a>
Pomegranate fruit forms terminally on shoots arising from mature wood.[^tnau-pom]

<a id="shorten"></a>
After harvest is complete, shorten the previous season’s shoots by removing one third of their length.[^tnau-pom]

<a id="remove"></a>
Remove dried, diseased and crossing branches and root suckers.[^tnau-pom]

Editorial execution: estimate the length of the identified seasonal shoot, mark the portion to remove and make the cut with an appropriate pruning tool. Preserve the remaining framework. Avoid using this fraction on whole scaffold limbs. A disease-removal instruction alone does not identify a pathogen or specify how far beyond a lesion to cut; seek diagnosis for suspicious wood before proceeding.

Record crop completion, cuts and removed material. Reinspect subsequent shoot growth, crossing growth and suckers, and compare the next flowering pattern with the recorded cuts. No yield increase is guaranteed. Nutrient dosing, disease treatment, flower thinning, tool-disinfection formulation and disposal of infected wood are not supplied by this scoped task. [Source record](../sources/pomegranate-india-research.md).


[^tnau-pom]: [TNAU Agritech — Pomegranate](https://agritech.tnau.ac.in/horticulture/horti_fruits_pomegranate.html).

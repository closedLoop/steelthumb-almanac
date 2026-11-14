---
type: Procedure
title: Collect ripe ground cherries
description: Repeated collection with ripe-fruit checks and end-of-season cleanup.
status: draft
sources:
- id: psu-ground-cherry
  title: Penn State Extension — Growing Ground Cherries, updated 12 August 2026
  resource: https://extension.psu.edu/growing-ground-cherries
- id: umn-tomatillo
  title: Jill MacKenzie — Growing tomatillos and ground cherries in home gardens, Minnesota Extension,
    reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-tomatillos-and-ground-cherries
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: collect
    kind: recommendation
    statement: Collect fallen fruit in dry, beige-to-tan husks and confirm that the berry inside is ripe
      golden-yellow.
    applicability:
      conditions: Labeled cultivated ground cherries, not wild Physalis identification.
    evidence:
    - source_id: psu-ground-cherry
      relation: supports
      locator: Ripening/harvest and food-use paragraphs
  - id: exclude
    kind: recommendation
    statement: Do not eat unripe ground-cherry fruit, stems or leaves.
    applicability:
      conditions: Penn State identifies toxins in these parts; no detoxification method supplied.
    evidence:
    - source_id: psu-ground-cherry
      relation: supports
      locator: Warning paragraph
  - id: cleanup
    kind: recommendation
    statement: Remove fallen fruit even when not harvesting it for food to reduce volunteer seedlings.
    applicability:
      conditions: Garden cleanup; dropped fruit is not automatically fit to eat.
    evidence:
    - source_id: umn-tomatillo
      relation: supports
      locator: Harvest
  relations:
  - predicate: applies_to
    target: /crops/ground-cherry.md
---

# Collect ripe ground cherries

Use fruit from correctly labeled [ground-cherry plants](../crops/ground-cherry.md), clean hands and a clean collection container. Keep the planted identity known throughout harvest.

<a id="collect"></a>
Collect fallen fruit in dry, beige-to-tan husks and confirm that the berry inside is ripe golden-yellow.[^psu-ground-cherry]

<a id="exclude"></a>
Do not eat unripe ground-cherry fruit, stems or leaves.[^psu-ground-cherry]

<a id="cleanup"></a>
Remove fallen fruit even when not harvesting it for food to reduce volunteer seedlings.[^umn-tomatillo]

Lift fallen husks from the ground or clean mulch, open enough to inspect the berry and separate damaged or deteriorated fruit. A fall alone is insufficient when color or condition is wrong. Leave attached immature fruit to develop; this task supplies no indoor ripening rescue. Record harvest date and usable fruit, then revisit as more ripen.

No storage duration or preserves recipe is asserted. Keep cleanup separate from edible collection. For low production, use the [care investigation](care-for-ground-cherry.md#investigate-poor-fruiting). [Source notes](../sources/ground-cherry-research.md) retain conflicting storage and spacing advice.


[^psu-ground-cherry]: [Penn State Extension — Growing Ground Cherries, updated 12 August 2026](https://extension.psu.edu/growing-ground-cherries).
[^umn-tomatillo]: [Jill MacKenzie — Growing tomatillos and ground cherries in home gardens, Minnesota Extension, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-tomatillos-and-ground-cherries).

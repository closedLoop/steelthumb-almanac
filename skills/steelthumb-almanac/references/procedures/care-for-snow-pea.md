---
type: Procedure
title: Care for snow peas
description: Moisture, weed control and distinguishing checks for poor pod set and leaf symptoms.
status: draft
sources:
- id: umd-peas
  title: University of Maryland Extension — Growing Green Peas in a Home Garden, updated 9 January 2024
  resource: https://www.extension.umd.edu/resource/growing-green-peas-home-garden
- id: umn-peas
  title: Cindy Tong, Marissa Schuh and Jill MacKenzie — Growing peas in home gardens, reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-peas
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Keep the root zone moist through dry spells, with closer watering attention as pods develop.
    applicability:
      conditions: Maryland ground guidance; container frequency requires direct moisture checks.
    evidence:
    - source_id: umd-peas
      relation: supports
      locator: Growing and care of peas, Watering
  - id: weeds
    kind: recommendation
    statement: Cut young weeds at the soil surface rather than disturbing pea roots.
    applicability:
      conditions: Established ground peas.
    evidence:
    - source_id: umd-peas
      relation: supports
      locator: Growing and care of peas, Weeding
  - id: heat
    kind: descriptive
    statement: Hot days and nights can cause flower loss and reduced pod production.
    applicability:
      conditions: Possible pea failure cause, not a diagnosis from flower loss alone.
    evidence:
    - source_id: umn-peas
      relation: supports
      locator: Managing pests, diseases and disorders, Disorders
  - id: aphids
    kind: descriptive
    statement: Curling, discoloration and sticky leaves can accompany aphid colonies.
    applicability:
      conditions: Inspect for insects before attributing symptoms.
    evidence:
    - source_id: umn-peas
      relation: supports
      locator: Managing pests, diseases and disorders, Insects
  relations:
  - predicate: applies_to
    target: /crops/snow-pea.md
---

# Care for snow peas

Start with established, correctly identified snow peas and a record of cultivar, sowing date and growing system. Inspect the root zone, supports, leaves and developing pods; retain weather and irrigation observations.

<a id="water"></a>
Keep the root zone moist through dry spells, with closer watering attention as pods develop.[^umd-peas]

<a id="weeds"></a>
Cut young weeds at the soil surface rather than disturbing pea roots.[^umd-peas]

<a id="heat"></a>
Hot days and nights can cause flower loss and reduced pod production.[^umn-peas]

<a id="aphids"></a>
Curling, discoloration and sticky leaves can accompany aphid colonies.[^umn-peas]

For weak pod set, compare the flowering period with recent weather and check moisture before proposing fertilizer. For sticky or curled leaves, inspect both leaf surfaces and shoots for insects; symptoms alone are insufficient. Record affected versus unaffected plants, photographs and any action. If decline persists without an identified cause, seek a local diagnostic service rather than treating from this short symptom list.

After changes, inspect new growth and subsequent flowers/pods. An observation of recovery is not proof of the suspected cause. Nitrogen rates, inoculation, disease-specific treatment and greenhouse climate targets remain unestablished; [source differences](../sources/snow-pea-research.md) must be resolved for the site. Continue [harvesting](harvest-snow-peas.md); [crop hub](../crops/snow-pea.md).


[^umd-peas]: [University of Maryland Extension — Growing Green Peas in a Home Garden, updated 9 January 2024](https://www.extension.umd.edu/resource/growing-green-peas-home-garden).
[^umn-peas]: [Cindy Tong, Marissa Schuh and Jill MacKenzie — Growing peas in home gardens, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-peas).

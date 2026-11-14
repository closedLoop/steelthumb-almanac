---
type: Procedure
title: Harvest white-lupin grain for assessment
description: Harvest-stage recognition, labeled collection and postharvest limits.
status: draft
sources:
- id: white-practice
  title: Christine Arncken, Matthias Klaiss, Marina Wendling and Monika Messmer — Cultivation of white
    lupin, FiBL/Legumes Translated, 2020
  resource: https://legumehub.eu/is_article/cultivation-of-white-lupin/
- id: fibl-alkaloid
  title: Ivraina Brändle, Christine Arncken, Ursula Kretzschmar, Ludivine Nicod and Mariateresa Lazzaro
    — Alkaloid analysis in lupins, FiBL 1763, 2024
  resource: https://www.fibl.org/fileadmin/documents/shop/1763-alkaloid-analysis-lupins.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: White lupin is ready for threshing when seeds rattle and most straw is brown.
    applicability:
      conditions: Central European white-lupin field route; not a food-safety or storage endpoint.
    evidence:
    - source_id: white-practice
      relation: supports
      locator: Cultivation and harvest, Harvesting
  - id: batch
    kind: recommendation
    statement: Clean the harvest promptly and retain separate field batches pending alkaloid results.
    applicability:
      conditions: After threshing; avoid mixing unlike lots before assessment.
    evidence:
    - source_id: fibl-alkaloid
      relation: supports
      locator: Page 4, When does the sampling take place?
  relations:
  - predicate: applies_to
    target: /crops/lupin-edible-cultivars.md
---

# Harvest white-lupin grain for assessment

Plan collection containers, a drying arrangement and the laboratory/processor route before harvest. Retain cultivar and field identity. Inspect multiple parts of the stand rather than relying on one dry pod.

<a id="stage"></a>
White lupin is ready for threshing when seeds rattle and most straw is brown.[^white-practice]

<a id="batch"></a>
Clean the harvest promptly and retain separate field batches pending alkaloid results.[^fibl-alkaloid]

Editorial small-plot adaptation: cut mature material into a clean labeled collection vessel, retain any shed seed, and separate seed from pods over a clean surface. This hand-collection sequence is an adaptation of a source that describes combine threshing; it is not a tested home threshing method or a calibrated machine setup.

Obtain a local drying/storage method and a representative sampling plan before holding the crop or consuming it. The cited field-harvest stage does not establish measured grain moisture, absence of contamination or acceptable alkaloids. Do not mix seed from different varieties or sites merely to simplify storage. Keep any assessed food batch distinguishable from treated planting stock and unassessed grain.

Proceed to [food-batch assessment](../guides/lupin-food-assessment.md). Detailed drying, storage, milling, fermentation and cooking remain incomplete research tasks. [Crop hub](../crops/lupin-edible-cultivars.md).


[^white-practice]: [Christine Arncken, Matthias Klaiss, Marina Wendling and Monika Messmer — Cultivation of white lupin, FiBL/Legumes Translated, 2020](https://legumehub.eu/is_article/cultivation-of-white-lupin/).
[^fibl-alkaloid]: [Ivraina Brändle, Christine Arncken, Ursula Kretzschmar, Ludivine Nicod and Mariateresa Lazzaro — Alkaloid analysis in lupins, FiBL 1763, 2024](https://www.fibl.org/fileadmin/documents/shop/1763-alkaloid-analysis-lupins.pdf).

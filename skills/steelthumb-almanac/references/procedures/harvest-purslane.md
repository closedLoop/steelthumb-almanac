---
type: Procedure
title: Harvest cultivated purslane leaves and stems
description: Physical picking with a retained base and separately scoped leaf-age flavour guidance.
status: draft
sources:
- id: johnny-purslane
  title: 'Johnny’s — Purslane: Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/purslane-key-growing-information.html
- id: atoll-purslane
  title: 'Lyons, Dean and Kiata — Nutritious Leafy Vegetables for Atolls, Factsheet 12: Purslane'
  resource: https://piras.lrd.spc.int/sites/default/files/2021-01/Factsheet12_PURSLANE.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cut
    kind: recommendation
    statement: Pick leaves and stems as needed, leaving about 2 inches above the plant base for further
      growth.
    applicability:
      conditions: Johnny’s cultivated edible purslane instructions; labeled seed, ground production.
    evidence:
    - source_id: johnny-purslane
      relation: supports
      locator: Harvest
    quantity:
      property: retained_basal_height
      unit: in
      value: 2
      basis: Supplier regrowth picking method; no guaranteed number of cuts.
  - id: leaf-stage
    kind: descriptive
    statement: The atoll factsheet describes older leaves as more sour than younger leaves.
    applicability:
      conditions: Atoll factsheet guidance for Portulaca oleracea in Kiribati/Tuvalu context.
    evidence:
    - source_id: atoll-purslane
      relation: supports
      locator: Harvesting, PDF page 2
  relations:
  - predicate: applies_to
    target: /crops/purslane.md
---

# Harvest cultivated purslane leaves and stems

Harvest only the identified cultivated edible crop. Have a collection container and keep crop identity attached to the harvest. The inspected guidance uses useful leaves and stems rather than a universal maturity date.

<a id="cut"></a>
Pick leaves and stems as needed, leaving about 2 inches above the plant base for further growth.[^johnny-purslane]

<a id="leaf-stage"></a>
The atoll factsheet describes older leaves as more sour than younger leaves.[^atoll-purslane]

Editorial implementation: a clean cutting tool may help retain the basal section; the source says to pick and does not specify a tool. Observe subsequent new growth before planning another cut. For poor regrowth, record the retained base, moisture, temperature and any damage, and return to [care](care-for-purslane.md). Regrowth is not a guaranteed yield or duration.

Washing, refrigeration, microbial controls and preservation require a separate complete handling route. Nutritional and medicinal claims in discovered material are not adopted. [Crop](../crops/purslane.md).


[^johnny-purslane]: [Johnny’s — Purslane: Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/greens/purslane-key-growing-information.html).
[^atoll-purslane]: [Lyons, Dean and Kiata — Nutritious Leafy Vegetables for Atolls, Factsheet 12: Purslane](https://piras.lrd.spc.int/sites/default/files/2021-01/Factsheet12_PURSLANE.pdf).

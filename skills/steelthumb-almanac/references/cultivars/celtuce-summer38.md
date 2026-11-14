---
type: Cultivar
title: 'Celtuce: Summer 38'
description: Preliminary Davis seasonal observations for a named stem-lettuce cultivar.
status: draft
sources:
- id: davis-celtuce2025
  title: UC Davis SCOPE — Celtuce Variety Trial Preliminary Results, Fall 2024–Spring 2025
  resource: https://plantbreeding.ucdavis.edu/sites/g/files/dgvnsk776/files/media/documents/2025%20Field%20Day%20celtuce%20preliminary%20results%20A.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: descriptive
    statement: The Davis trial summary lists Summer 38 for spring planting, with good spring yield but
      low fall yield.
    applicability:
      conditions: UC Davis SCOPE preliminary Fall 2024–Spring 2025 parental-variety field trial, Davis
        California; qualitative summary without raw data.
    evidence:
    - source_id: davis-celtuce2025
      relation: supports
      locator: Page 2, Summer 38 panel
  - id: phenology
    kind: descriptive
    statement: The same preliminary summary describes Summer 38 as late bolting and somewhat frost tolerant.
    applicability:
      conditions: UC Davis SCOPE preliminary Fall 2024–Spring 2025 parental-variety field trial, Davis
        California; qualitative summary without raw data.
    evidence:
    - source_id: davis-celtuce2025
      relation: supports
      locator: Page 2, Summer 38 panel
  relations:
  - predicate: cultivar_of
    target: /crops/celtuce.md
---

# Celtuce: Summer 38

<a id="season"></a>
The Davis trial summary lists Summer 38 for spring planting, with good spring yield but low fall yield.[^davis-celtuce2025]

<a id="phenology"></a>
The same preliminary summary describes Summer 38 as late bolting and somewhat frost tolerant.[^davis-celtuce2025]

A named cultivar of [celtuce](../crops/celtuce.md). These qualitative observations do not specify sowing dates, minimum survival temperature, yield quantities or harvest duration. “Late” is a relative description in this comparison, not immunity to flowering. Exact lot identity and present seed availability require supplier confirmation.

The same cultivar name appears in the [NC State hydroponic research](../guides/celtuce-production-evidence.md#hydroponic-study). A matching name does not establish matching lots or allow field seasonal results to be combined with hydroponic nutrient treatments as a validated package.

Use the [crop's sowing and harvest navigation](../crops/celtuce.md) for baseline tasks, while retaining the difference between general supplier instructions and this cultivar's trial evidence. Local planting windows, complete nutrition, containers and controlled-system performance remain unresolved. No raw trial data or independent replication reviewed. [Sources](../sources/celtuce-research.md).


[^davis-celtuce2025]: [UC Davis SCOPE — Celtuce Variety Trial Preliminary Results, Fall 2024–Spring 2025](https://plantbreeding.ucdavis.edu/sites/g/files/dgvnsk776/files/media/documents/2025%20Field%20Day%20celtuce%20preliminary%20results%20A.pdf).

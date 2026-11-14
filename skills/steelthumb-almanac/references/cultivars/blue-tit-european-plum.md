---
type: Cultivar
title: Blue Tit European plum
description: Compact cultivar distinguished from the rootstock that controls its growth.
status: draft
sources:
- id: rhs-blue-tit
  title: RHS — Prunus domestica Blue Tit cultivar profile
  resource: https://www.rhs.org.uk/plants/55784/prunus-domestica-blue-tit-c-d/details
- id: rhs-plum
  title: RHS Advice Team — How to grow plums
  resource: https://www.rhs.org.uk/fruit/plums/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: habit
    kind: descriptive
    statement: RHS describes Blue Tit as compact and self-fertile.
    applicability:
      conditions: Named UK cultivar advisory, not an independent compatibility experiment.
    evidence:
    - source_id: rhs-blue-tit
      relation: supports
      locator: Description
  - id: rootstock
    kind: recommendation
    statement: RHS recommends compact Blue Tit on Pixy or VVA-1 for container growing.
    applicability:
      conditions: UK cultivar/rootstock combination; actual stock and site suitability still need confirmation.
    evidence:
    - source_id: rhs-plum
      relation: supports
      locator: Planting in a container
  - id: vigour
    kind: descriptive
    statement: The rootstock largely determines the vigour of the grafted tree.
    applicability:
      conditions: RHS Blue Tit profile; compact scion name alone does not fix mature dimensions.
    evidence:
    - source_id: rhs-blue-tit
      relation: supports
      locator: Propagation
  relations:
  - predicate: cultivar_of
    target: /crops/european-plum.md
---

# Blue Tit European plum

<a id="habit"></a>
RHS describes Blue Tit as compact and self-fertile.[^rhs-blue-tit]

<a id="rootstock"></a>
RHS recommends compact Blue Tit on Pixy or VVA-1 for container growing.[^rhs-plum]

<a id="vigour"></a>
The rootstock largely determines the vigour of the grafted tree.[^rhs-blue-tit]

Use with the [European plum hub](../crops/european-plum.md). Retain nursery scion/rootstock identity and intended training form. The [container-care guide](../guides/european-plum-container-care-uk.md) links pot dimensions, medium and moisture to their existing claim owners.

Self-fertility is not proof of adequate pollen transfer or frost-free flowering at a particular site. For missing fruit, distinguish flowering, initial set and later loss in the [care investigation](../guides/european-plum-care-and-selection.md). Obtain locally relevant nursery advice before selecting a site or importing a UK harvest calendar.

Planting level, winter root protection, support and root-pruning severity remain unresolved for the supplied tree. No current nursery availability or guaranteed pot size is inferred. [Source review](../sources/european-plum-container-research.md).


[^rhs-blue-tit]: [RHS — Prunus domestica Blue Tit cultivar profile](https://www.rhs.org.uk/plants/55784/prunus-domestica-blue-tit-c-d/details).
[^rhs-plum]: [RHS Advice Team — How to grow plums](https://www.rhs.org.uk/fruit/plums/grow-your-own).

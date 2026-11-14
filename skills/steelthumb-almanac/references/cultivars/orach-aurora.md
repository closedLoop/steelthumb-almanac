---
type: Cultivar
title: 'Garden orach: Aurora'
description: Breeder-attributed multicoloured orach with unresolved regional performance.
status: draft
sources:
- id: ossi-aurora
  title: Open Source Seed Initiative — Aurora orach registry; accessed 2026-09-28
  resource: https://osseeds.org/ossi_variety/aurora-2/
- id: wildgarden-orach
  title: Wild Garden Seed — Orach and Aurora catalog description; accessed 2026-09-28
  resource: https://www.wildgardenseed.com/index.php?cPath=47
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: breeder
    kind: descriptive
    statement: The OSSI Aurora record identifies Frank Morton of Wild Garden Seed as the breeder of this
      Atriplex hortensis variety.
    applicability:
      conditions: Registry attribution, not a local performance trial.
    evidence:
    - source_id: ossi-aurora
      relation: supports
      locator: Crop and Breeder fields
  - id: colors
    kind: descriptive
    statement: Wild Garden Seed describes Aurora as a population with red, gold, green, pink, carmine
      and purple colours.
    applicability:
      conditions: Breeder description of variety diversity; not every colour on each individual plant.
    evidence:
    - source_id: wildgarden-orach
      relation: supports
      locator: Aurora catalog entry
  relations:
  - predicate: cultivar_of
    target: /crops/orach.md
---

# Garden orach: Aurora

<a id="breeder"></a>
The OSSI Aurora record identifies Frank Morton of Wild Garden Seed as the breeder of this Atriplex hortensis variety.[^ossi-aurora]

<a id="colors"></a>
Wild Garden Seed describes Aurora as a population with red, gold, green, pink, carmine and purple colours.[^wildgarden-orach]

A named variety of [garden orach](../crops/orach.md). The registry records an OSSI pledge date and a release-date field in November 2015, while its description and the breeder catalog report introduction to the seed trade in 2002. Preserve those records separately; the later registry field does not establish first introduction.[^ossi-aurora][^wildgarden-orach]

Use the [crop's sowing and leaf-harvest tasks](../crops/orach.md) as general guidance, not as Aurora-specific trial settings. Keep the current supplier packet, seed lot and breeding attribution. For propagation, consult the [seed-saving route](../procedures/save-orach-seed.md); selecting only one leaf colour changes which parents contribute and should be recorded as selection rather than assumed preservation of the full population.

Consult the linked registry and supplied seed documentation for the OSSI pledge. This knowledge page's MIT metadata applies to authored text and does not relicense seed material. Exact maturity, yield, climate adaptation, colour proportions and controlled-system suitability have not been established. [Sources](../sources/orach-research.md).


[^ossi-aurora]: [Open Source Seed Initiative — Aurora orach registry; accessed 2026-09-28](https://osseeds.org/ossi_variety/aurora-2/).
[^wildgarden-orach]: [Wild Garden Seed — Orach and Aurora catalog description; accessed 2026-09-28](https://www.wildgardenseed.com/index.php?cPath=47).

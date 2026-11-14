---
type: Cultivar
title: Plein Blanc Inerme cardoon — Vilmorin
description: Named French selection with tied-stalk blanching and moisture-care evidence.
status: draft
sources:
- id: vilmorin-plein-blanc
  title: Vilmorin Jardin — Cardon Plein Blanc Inerme, Gencod 3211500012210
  resource: https://eshop.vilmorin-jardin.fr/fr_FR/produits/cardon-plein-blanc-inerme-la
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Vilmorin describes Plein Blanc Inerme as having broad, thick, spineless ribs that blanch
      naturally once tied together.
    applicability:
      conditions: Vilmorin Jardin Plein Blanc Inerme, product 3211500012210; supplier description and
        named care instructions, not independently verified performance.
    evidence:
    - source_id: vilmorin-plein-blanc
      relation: supports
      locator: Descriptif
  - id: water
    kind: recommendation
    statement: Vilmorin recommends regular, generous watering and notes that soil mulch can reduce watering
      needs.
    applicability:
      conditions: Vilmorin Jardin Plein Blanc Inerme, product 3211500012210; supplier description and
        named care instructions, not independently verified performance.
    evidence:
    - source_id: vilmorin-plein-blanc
      relation: supports
      locator: Complément arrosage
  - id: rot
    kind: descriptive
    statement: The supplier warns of rot during blanching.
    applicability:
      conditions: Vilmorin Jardin Plein Blanc Inerme, product 3211500012210; supplier description and
        named care instructions, not independently verified performance.
    evidence:
    - source_id: vilmorin-plein-blanc
      relation: supports
      locator: Maladie / Soin
  relations:
  - predicate: cultivar_of
    target: /crops/cardoon.md
---

# Plein Blanc Inerme cardoon — Vilmorin

<a id="identity"></a>
Vilmorin describes Plein Blanc Inerme as having broad, thick, spineless ribs that blanch naturally once tied together.[^vilmorin-plein-blanc]

<a id="water"></a>
Vilmorin recommends regular, generous watering and notes that soil mulch can reduce watering needs.[^vilmorin-plein-blanc]

<a id="rot"></a>
The supplier warns of rot during blanching.[^vilmorin-plein-blanc]

A named selection within [cardoon](../crops/cardoon.md). Keep the Vilmorin product identity with the seed lot; similar names from other sellers are not assumed to have identical instructions. The blanching description requires tying; it is not evidence for leaving plants untreated or skipping cooking.

## Before execution

This page does not supply seed depth, final layout, tying readiness, blanching duration or a physical cutting method. Obtain those from the current packet or a compatible local route. The [French direct-sowing guide](../guides/cardoon-french-direct-sowing.md) and [Porto Spineless task](../procedures/blanch-and-harvest-cardoon.md) remain separate branches.

Editorial monitoring: record wrapping/tying date and inspect stalk condition during the attempted treatment. The rot warning identifies a failure to watch for but does not specify monitoring frequency or a cure. Do not treat elapsed time or a cultivar name as proof of an acceptable harvest.

No disease immunity, optimum watering volume, long storage life, companion-plant effect or guaranteed winter survival adopted. [Source limits](../sources/cardoon-research.md#france).


[^vilmorin-plein-blanc]: [Vilmorin Jardin — Cardon Plein Blanc Inerme, Gencod 3211500012210](https://eshop.vilmorin-jardin.fr/fr_FR/produits/cardon-plein-blanc-inerme-la).

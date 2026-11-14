---
type: Procedure
title: Assess and harvest tannia cormels
description: Regional readiness cues with an editorial small-garden lifting sequence.
status: draft
sources:
- id: kau-harvesting
  title: 'Kerala Agricultural University — Xanthosoma: Harvesting'
  resource: https://celkau.in/crops/tuber/xanthosoma/harvesting.php
- id: jackson
  title: 'G. V. H. Jackson — Regeneration guidelines: major aroids (2008)'
  resource: https://genebanks.cgiar.org/resources/publications/major-aroids-eng/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: time
    kind: descriptive
    statement: KAU gives a harvest period of 9–11 months after planting.
    applicability:
      conditions: Regional estimate; not a maturity guarantee.
    evidence:
    - source_id: kau-harvesting
      relation: supports
      locator: Harvesting period
    quantity:
      property: harvest_estimate
      unit: month
      min: 9
      max: 11
      basis: After planting under KAU production context.
  - id: ready
    kind: descriptive
    statement: Older leaves yellowing and drying are KAU harvest cues.
    applicability:
      conditions: Interpret with crop age and health, not alone.
    evidence:
    - source_id: kau-harvesting
      relation: supports
      locator: Harvesting indices
  - id: damage
    kind: recommendation
    statement: Avoid injuring corms and cormels during harvest.
    applicability:
      conditions: Food-crop harvest; not a storage treatment.
    evidence:
    - source_id: kau-harvesting
      relation: supports
      locator: Closing paragraph
  - id: delay
    kind: descriptive
    statement: Jackson warns that prolonged harvest delay can increase root-rot risk.
    applicability:
      conditions: Genebank management context; risk qualifies claims of indefinite in-ground keeping.
    evidence:
    - source_id: jackson
      relation: supports
      locator: Page 3, When to regenerate — Xanthosoma
  relations:
  - predicate: applies_to
    target: /crops/cocoyam.md
---

# Assess and harvest tannia cormels

For identified culinary [tannia](../crops/cocoyam.md), retain planting date, cultivar and recent growth history. Have a digging fork or spade and collection surface. This task targets lateral cormels and does not supply a leaf-harvest route.

<a id="time"></a>
KAU gives a harvest period of 9–11 months after planting.[^kau-harvesting]

<a id="ready"></a>
Older leaves yellowing and drying are KAU harvest cues.[^kau-harvesting]

<a id="damage"></a>
Avoid injuring corms and cormels during harvest.[^kau-harvesting]

<a id="delay"></a>
Jackson warns that prolonged harvest delay can increase root-rot risk.[^jackson]

Editorial physical sequence: inspect a sample plant, loosen soil outside and beneath its underground cluster, lift with support and separate the cormels carefully. The inspected sources support avoiding injury but do not prescribe this hand-tool sequence. Record development, damage and any soft/rotting tissue before deciding whether the rest of the stand is ready. Do not treat diseased decline as ordinary maturity.

KAU's broad claim that unharvested underground parts do not deteriorate is not adopted: the same page describes reduced food quality after sprouting, and Jackson supplies the rot qualification above. No in-ground storage duration or food-storage treatment is authorized by this draft. Seed-tuber curing advice is not a fresh-food storage protocol.

Before consumption, obtain a documented cooking method for the identified cultivar and part. This page does not supply raw-tasting tests or transfer another aroid's preparation. [Growing route](plant-care-tannia-kerala.md) · [Source review](../sources/cocoyam-research.md).


[^kau-harvesting]: [Kerala Agricultural University — Xanthosoma: Harvesting](https://celkau.in/crops/tuber/xanthosoma/harvesting.php).
[^jackson]: [G. V. H. Jackson — Regeneration guidelines: major aroids (2008)](https://genebanks.cgiar.org/resources/publications/major-aroids-eng/).

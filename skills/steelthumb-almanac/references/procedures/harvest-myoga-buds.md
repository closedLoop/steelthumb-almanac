---
type: Procedure
title: Harvest myoga flower buds
description: Pre-flowering bud cutting with establishment and crowding checks.
status: draft
sources:
- id: saga-myoga
  title: JA Saga — ミョウガ, home-garden guidance; date unspecified
  resource: https://jasaga.or.jp/kateisaien/yasai/myouga
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cut
    kind: recommendation
    statement: Cut tight myoga buds at ground level before their flowers open.
    applicability:
      conditions: JA Saga bud-harvest guidance; applied to identified cultivated myoga.
    evidence:
    - source_id: saga-myoga
      relation: supports
      locator: 収穫 (Harvest)
  - id: establishment
    kind: descriptive
    statement: JA Saga notes that some harvest is possible in the planting year, but substantial harvesting
      begins in the second year.
    applicability:
      conditions: Regional expectation, not a guaranteed yield or universal maturity date.
    evidence:
    - source_id: saga-myoga
      relation: supports
      locator: 収穫 (Harvest)
  - id: renewal
    kind: recommendation
    statement: JA Saga recommends lifting and replanting crowded rhizomes into a new site or medium every
      three to four years.
    applicability:
      conditions: JA Saga renewal interval; separate from other sources’ intervals and not proof that
        every decline is crowding.
    evidence:
    - source_id: saga-myoga
      relation: supports
      locator: 栽培のポイント (Cultivation points)
    quantity:
      property: renewal_interval
      unit: year
      min: 3
      max: 4
      basis: Regional suggested interval, not measured lifespan.
  relations:
  - predicate: applies_to
    target: /crops/myoga.md
---

# Harvest myoga flower buds

Use on established identified [myoga](../crops/myoga.md). Inspect the base of the plant for the bud crop rather than digging up the planting rhizome. The [planter procedure](plant-myoga-planter.md) owns initial placement and moisture care.

## Pick at the bud stage

<a id="cut"></a>
Cut tight myoga buds at ground level before their flowers open.[^saga-myoga]

Editorial implementation: expose the harvest point enough to see the bud base and use a clean cutting tool for the source's ground-level cut. Avoid turning the bud task into removal of the whole clump. The exact tool and sanitation process are not specified in the source. Record whether the selected bud was tight or had already flowered; this collection does not establish storage life for either stage.

## Investigate sparse bud production

<a id="establishment"></a>
JA Saga notes that some harvest is possible in the planting year, but substantial harvesting begins in the second year.[^saga-myoga]

Compare a newly planted clump with an older one before interpreting sparse buds as failure. For older material, inspect actual crowding alongside moisture, light and visible damage.

<a id="renewal"></a>
JA Saga recommends lifting and replanting crowded rhizomes into a new site or medium every three to four years.[^saga-myoga]

Renewal details—division size, timing and root handling—need a supported procedure for the actual site. Do not uproot a young clump solely because it has not produced a promised yield. After a justified renewal, record establishment and subsequent bud production separately. No source inspected here proves a universal response to renewal.

Detailed food preparation and storage remain unresolved. [Inspected sources](../sources/myoga-research.md).


[^saga-myoga]: [JA Saga — ミョウガ, home-garden guidance; date unspecified](https://jasaga.or.jp/kateisaien/yasai/myouga).

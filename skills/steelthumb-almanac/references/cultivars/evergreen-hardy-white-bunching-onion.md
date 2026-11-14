---
type: Cultivar
title: Evergreen Hardy White bunching onion
description: Named supplier reference with an explicit availability and lifecycle caveat.
status: draft
sources:
- id: johnny-bunching
  title: Johnny’s Selected Seeds — Evergreen Hardy White, item 502
  resource: https://www.johnnyseeds.com/vegetables/onions/bunching-onions/evergreen-hardy-white-onion-seed-502.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: descriptive
    statement: Johnny’s identifies Evergreen Hardy White as open-pollinated Allium fistulosum with little
      or no bulbing.
    applicability:
      conditions: Supplier item 502; not comparative proof of superiority.
    evidence:
    - source_id: johnny-bunching
      relation: supports
      locator: Quick Facts; Product description
  - id: maturity
    kind: descriptive
    statement: The supplier lists 65 days from direct seeding to harvest for Evergreen Hardy White.
    applicability:
      conditions: Supplier planning estimate; actual size and conditions govern harvest.
    evidence:
    - source_id: johnny-bunching
      relation: supports
      locator: Days To Maturity; Growing Information — DAYS TO MATURITY
    quantity:
      property: maturity_estimate
      unit: day
      value: 65
      basis: From direct seeding; not transplanting or perennial regrowth.
  - id: bolt
    kind: descriptive
    statement: Overwintered Evergreen Hardy White may flower in spring.
    applicability:
      conditions: Supplier cultivar warning; winter survival itself is not guaranteed.
    evidence:
    - source_id: johnny-bunching
      relation: supports
      locator: Product description
  relations:
  - predicate: cultivar_of
    target: /crops/bunching-onion.md
---

# Evergreen Hardy White bunching onion

<a id="stock"></a>
Johnny’s identifies Evergreen Hardy White as open-pollinated Allium fistulosum with little or no bulbing.[^johnny-bunching]

<a id="maturity"></a>
The supplier lists 65 days from direct seeding to harvest for Evergreen Hardy White.[^johnny-bunching]

<a id="bolt"></a>
Overwintered Evergreen Hardy White may flower in spring.[^johnny-bunching]

A selection of [bunching onion](../crops/bunching-onion.md). On inspection, Johnny’s marked item 502 discontinued. A suggested replacement is not evidence that it has identical traits. Retain the actual seed supplier and lot when using this cultivar reference.

The product quick-fact panel labels it Annual, while its prose discusses overwintering and the species profile describes a perennial. Treat a one-season harvest plan separately from biological lifespan; the catalog does not resolve the label mismatch. [Sowing/care](../procedures/sow-care-bunching-onions.md) · [Harvest](../procedures/harvest-bunching-onions.md) · [Sources](../sources/bunching-onion-research.md).


[^johnny-bunching]: [Johnny’s Selected Seeds — Evergreen Hardy White, item 502](https://www.johnnyseeds.com/vegetables/onions/bunching-onions/evergreen-hardy-white-onion-seed-502.html).

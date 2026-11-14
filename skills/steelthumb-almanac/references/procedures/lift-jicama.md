---
type: Procedure
title: Inspect and lift jicama roots
description: Root-stage inspection, manual lifting and damage checks without a storage-life promise.
status: draft
sources:
- id: uc-postharvest
  title: Marita Cantwell — Jicama, UC Davis (August 2000)
  resource: https://postharvest.ucdavis.edu/produce-facts-sheets/jicama
- id: uc-handbook
  title: Johnson, Orozco, Cantwell de Trejo and Hernandez — Jicama, Yam Bean, handbook excerpt
  resource: https://gms.ctahr.hawaii.edu/gs/handler/getmedia.ashx?dt=3&g=12&moid=3204
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: descriptive
    statement: Jicama roots may be harvested at different developmental stages; mature roots have a developed
      outer skin.
    applicability:
      conditions: Root harvest and market quality, not a universal calendar or minimum weight.
    evidence:
    - source_id: uc-postharvest
      relation: supports
      locator: Maturity Indices
  - id: lift
    kind: descriptive
    statement: The handbook describes lifting mature roots by hand in Mexico.
    applicability:
      conditions: Descriptive Mexican harvest practice; no prescribed tool depth or root size.
    evidence:
    - source_id: uc-handbook
      relation: supports
      locator: Printed p.72, Harvest and postharvest practices
  - id: damage
    kind: recommendation
    statement: Avoid damaging the root skin during harvest to reduce subsequent decay.
    applicability:
      conditions: Freshly harvested intact roots. Part of quality handling, not a food-safety certification.
    evidence:
    - source_id: uc-postharvest
      relation: supports
      locator: Postharvest Handling and Storage, final sentence of Optimum Temperature
  - id: quality
    kind: recommendation
    statement: Choose firm, smooth roots without skin injury; good internal quality is crisp, juicy and
      white.
    applicability:
      conditions: Quality indicators are not a pathogen test.
    evidence:
    - source_id: uc-postharvest
      relation: supports
      locator: Quality Indices
  relations:
  - predicate: applies_to
    target: /crops/jicama.md
---

# Inspect and lift jicama roots

For an identified [jicama crop](../crops/jicama.md) approaching its locally supported harvest period. Singapore timing and northern frost limits are separate planning contexts; do not wait for poisonous seed pods to become an edible harvest.

<a id="readiness"></a>
Jicama roots may be harvested at different developmental stages; mature roots have a developed outer skin.[^uc-postharvest]

<a id="lift"></a>
The handbook describes lifting mature roots by hand in Mexico.[^uc-handbook]

<a id="damage"></a>
Avoid damaging the root skin during harvest to reduce subsequent decay.[^uc-postharvest]

<a id="quality"></a>
Choose firm, smooth roots without skin injury; good internal quality is crisp, juicy and white.[^uc-postharvest]

Editorial workflow: expose a sample root carefully to assess development, lift by hand where soil permits, and inspect for injuries. If soil binds the root, obtain a local lifting technique rather than yanking the vine or assuming an unverified tool clearance. Keep damaged roots distinguishable from intact ones and record maturity, weather and lifting damage. The manual Mexican practice combined with Singapore timing is an editorial route connection, not a tested Singapore harvest protocol.

Follow the [peeled-root food boundary](../crops/jicama.md#food-parts). Washing, peeling workflow, recipes, fresh-cut handling and validated preservation are separate research tasks. No root is declared safe solely from its white color or firmness.

## Storage decision remains separate

The [source review](../sources/jicama-research.md) records conflicting refrigeration language. Do not turn the warm commercial intact-root storage guidance into a rule for peeled/cut food. This procedure ends at lifted, inspected roots; a complete household storage protocol is not yet supplied.


[^uc-postharvest]: [Marita Cantwell — Jicama, UC Davis (August 2000)](https://postharvest.ucdavis.edu/produce-facts-sheets/jicama).
[^uc-handbook]: [Johnson, Orozco, Cantwell de Trejo and Hernandez — Jicama, Yam Bean, handbook excerpt](https://gms.ctahr.hawaii.edu/gs/handler/getmedia.ashx?dt=3&g=12&moid=3204).

---
type: Procedure
title: Harvest ubi tubers
description: Philippine readiness cues and hand-tool lifting of culinary Dioscorea alata.
status: draft
sources:
- id: da-ubi
  title: Philippine Department of Agriculture RFO 02 — Ubi Production Guide, November 2012; writer/editor
    Prisca B. Baquiran
  resource: https://cagayanvalley.da.gov.ph/wp-content/uploads/2018/02/ube_production_guide.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: descriptive
    statement: RFO 02 gives 10–11 months after planting, with foliage yellowing and drying, as harvest
      guidance.
    applicability:
      conditions: Philippine mature tuber harvest; cultivar and market stage matter.
    evidence:
    - source_id: da-ubi
      relation: supports
      locator: Printed page 14, Harvesting
    quantity:
      property: harvest_estimate
      unit: month
      min: 10
      max: 11
      basis: After planting; not a universal maturity interval.
  - id: lift
    kind: recommendation
    statement: Loosen surrounding soil with a shovel or fork, lift and clean the tuber, and cut near its
      base without injury.
    applicability:
      conditions: Physical tuber harvest; not a storage-duration guarantee.
    evidence:
    - source_id: da-ubi
      relation: supports
      locator: Printed page 14, Harvesting
  relations:
  - predicate: applies_to
    target: /crops/yam-dioscorea-alata.md
---

# Harvest ubi tubers

Retain [crop identity](../crops/yam-dioscorea-alata.md), cultivar, planting date and growth history. Gather a shovel or digging fork, cutting tool and a surface for examining the harvest.

<a id="ready"></a>
RFO 02 gives 10–11 months after planting, with foliage yellowing and drying, as harvest guidance.[^da-ubi]

<a id="lift"></a>
Loosen surrounding soil with a shovel or fork, lift and clean the tuber, and cut near its base without injury.[^da-ubi]

Editorial follow-up: assess one plant first and record tuber development and damage before lifting the rest. Distinguish ordinary seasonal decline from early collapse or lesions using the [care investigation](plant-care-ubi-philippines.md). Keep stock identities separate and resolve unexpected decay with local advice; this document does not establish food suitability from appearance alone.

The Kerala guide uses a different regional maturity estimate, retained in [source notes](../sources/greater-yam-research.md), not averaged with this one. Earlier market harvest and planting-stock harvest need their own decisions. No curing, cold-storage duration or treatment is supplied. Continue to [cooking preparation](prepare-ubi-for-mashing.md) for identified culinary tubers.


[^da-ubi]: [Philippine Department of Agriculture RFO 02 — Ubi Production Guide, November 2012; writer/editor Prisca B. Baquiran](https://cagayanvalley.da.gov.ph/wp-content/uploads/2018/02/ube_production_guide.pdf).

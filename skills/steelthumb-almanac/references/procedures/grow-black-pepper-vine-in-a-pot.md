---
type: Procedure
title: Establish a climbing black-pepper vine in a pot
description: Singapore-informed container route with unresolved mature geometry and feeding.
status: draft
sources:
- id: nparks-pepper
  title: NParks — Piper nigrum
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/5/2/5262
- id: sg-pepper
  title: GardeningSG — Common Pepper, 17 August 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/common-pepper/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Provide bright indirect light and well-drained soil rich in organic matter.
    applicability:
      conditions: Tropical climbing pepper.
    evidence:
    - source_id: nparks-pepper
      relation: supports
      locator: Cultivation
  - id: depth
    kind: recommendation
    statement: GardeningSG recommends loamy pot soil at least 30 cm deep.
    applicability:
      conditions: Root-zone depth, not pot width or container volume.
    evidence:
    - source_id: sg-pepper
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: minimum_soil_depth
      unit: cm
      value: 30
      basis: Loamy soil depth in Singapore container guidance.
  - id: support
    kind: recommendation
    statement: Provide a tall, sturdy trellis for the climbing vine.
    applicability:
      conditions: Not the lateral-branch bush form.
    evidence:
    - source_id: sg-pepper
      relation: supports
      locator: Growing
  - id: prune
    kind: recommendation
    statement: Remove dead leaves and vines and prune crowded growth to improve light and ventilation.
    applicability:
      conditions: Singapore vine care; no prescribed pruning severity.
    evidence:
    - source_id: sg-pepper
      relation: supports
      locator: Growing
  relations:
  - predicate: applies_to
    target: /crops/black-pepper.md
---

# Establish a climbing black-pepper vine in a pot

Begin with an authenticated healthy rooted climbing plant, a draining container, loamy medium, water and an anchored trellis. Seed sowing and production of rooted cuttings are separate tasks. Allow space for future root and canopy growth; the inspected guide does not specify final pot width or a proven plant count.

<a id="site"></a>
Provide bright indirect light and well-drained soil rich in organic matter.[^nparks-pepper]

<a id="depth"></a>
GardeningSG recommends loamy pot soil at least 30 cm deep.[^sg-pepper]

<a id="support"></a>
Provide a tall, sturdy trellis for the climbing vine.[^sg-pepper]

<a id="prune"></a>
Remove dead leaves and vines and prune crowded growth to improve light and ventilation.[^sg-pepper]

Editorial establishment: install support before disturbing roots, remove the nursery sleeve, place the rooted plant at its existing medium level, backfill and water to settle. Guide new shoots onto the support without constricting them. Record planting-stock type and date. These handling steps implement the source's arrangement; they are not a published transplant-depth trial.

Check root-zone moisture and drainage during establishment and hot weather. Water when needed to prevent drying, then allow excess water to drain. The source's heat-wilt response is conditional on heat and water loss; wet-soil wilt needs investigation before adding more water. Inspect leaves, shoot tips and the collar, including pests or decay, and use the [regional decline check](establish-black-pepper-on-living-supports.md#decline) as a referral cue rather than a diagnosis.

GardeningSG's optional flowering feed lacks a product concentration and dose. Select an appropriate labeled product using the medium's existing nutrients and local advice; do not substitute a plantation rate. Record applications and subsequent growth. Numeric feed requirements, mature width/count and winter protection remain unresolved; this limits a complete container prescription. [Harvest by intended use](harvest-black-pepper-spikes.md) · [Crop](../crops/black-pepper.md).


[^nparks-pepper]: [NParks — Piper nigrum](https://www.nparks.gov.sg/florafaunaweb/flora/5/2/5262).
[^sg-pepper]: [GardeningSG — Common Pepper, 17 August 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/common-pepper/).

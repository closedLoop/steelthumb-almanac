---
type: Procedure
title: Plant a compact raspberry in a container
description: A scoped RHS pot route for a nursery selection labeled suitable for containers.
status: draft
sources:
- id: rhs-raspberry
  title: RHS — How to grow raspberries
  resource: https://www.rhs.org.uk/fruit/raspberries/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny, sheltered site for the raspberry.
    applicability:
      conditions: UK outdoor compact raspberry container; siting adapted from general crop guidance.
    evidence:
    - source_id: rhs-raspberry
      relation: supports
      locator: Planting — choosing the site
  - id: pot
    kind: recommendation
    statement: Use a pot at least 40 cm wide and 30 cm deep for a compact raspberry.
    applicability:
      conditions: Compact selection, not a size prescription for every raspberry.
    evidence:
    - source_id: rhs-raspberry
      relation: supports
      locator: Planting in containers
    quantity:
      property: minimum_pot_width
      unit: cm
      value: 40
      basis: Minimum width; minimum depth 30 cm retained in statement.
  - id: medium
    kind: recommendation
    statement: Use approximately two parts peat-free multipurpose compost to one part loam-based potting
      compost.
    applicability:
      conditions: RHS container mixture; not garden soil alone.
    evidence:
    - source_id: rhs-raspberry
      relation: supports
      locator: Planting in containers
    quantity:
      property: multipurpose_fraction
      unit: fraction
      value: 0.6666666666666666
      basis: Approximate two-thirds multipurpose and one-third loam-based potting compost.
  - id: plant
    kind: recommendation
    statement: Place one cane centrally in the 40 cm-wide pot at its previous growing level.
    applicability:
      conditions: RHS compact selection example.
    evidence:
    - source_id: rhs-raspberry
      relation: supports
      locator: Planting in containers
    quantity:
      property: initial_plant_count
      unit: plant/pot
      value: 1
      basis: One nursery cane/plant initially; later cane growth is not a new planting count.
  - id: support
    kind: recommendation
    statement: Insert sturdy bamboo canes or poles and tie in new growth.
    applicability:
      conditions: Compact potted raspberry.
    evidence:
    - source_id: rhs-raspberry
      relation: supports
      locator: Planting in containers
  - id: water-in
    kind: recommendation
    statement: Water well immediately after planting.
    applicability:
      conditions: Newly planted raspberry.
    evidence:
    - source_id: rhs-raspberry
      relation: supports
      locator: Watering
  relations:
  - predicate: applies_to
    target: /crops/raspberry.md
---

# Plant a compact raspberry in a container

## Prepare

Use a labeled compact red/yellow [raspberry](../crops/raspberry.md); record summer- or autumn-bearing habit. Obtain nursery instructions for planting season and initial cane treatment, particularly if sold as a long cane. Do not infer container suitability from fruit color alone.

<a id="site"></a>
Choose a sunny, sheltered site for the raspberry.[^rhs-raspberry]

<a id="pot"></a>
Use a pot at least 40 cm wide and 30 cm deep for a compact raspberry.[^rhs-raspberry]

<a id="medium"></a>
Use approximately two parts peat-free multipurpose compost to one part loam-based potting compost.[^rhs-raspberry]

<a id="plant"></a>
Place one cane centrally in the 40 cm-wide pot at its previous growing level.[^rhs-raspberry]

<a id="support"></a>
Insert sturdy bamboo canes or poles and tie in new growth.[^rhs-raspberry]

<a id="water-in"></a>
Water well immediately after planting.[^rhs-raspberry]

Editorial execution: choose a pot with functioning drainage, prepare the mixture, remove the nursery container and position the plant before filling around the roots. Settle gently and recheck the old growing level after watering. Do not bury it deeper to fit the support. If the rootball cannot fit without compression or major damage, choose an appropriately larger pot or seek nursery advice; the stated minimum does not require forcing a large plant into it.

Keep the cultivar label and original cane-treatment instructions. This planting task does not prescribe a generic initial cut that could remove purchased long-cane fruiting wood. Inspect support ties and drainage, then follow [moisture and feeding care](../guides/raspberry-care-and-cane-decline.md). Apply [seasonal pruning](prune-red-yellow-raspberries.md) only after identifying type and cane history.

Repotting, pot-specific winter protection and eventual division are unresolved. [Source scope](../sources/raspberry-research.md). The initial planting route is supported; year-round container performance remains unverified.


[^rhs-raspberry]: [RHS — How to grow raspberries](https://www.rhs.org.uk/fruit/raspberries/grow-your-own).

For labeled [Raspberry Shortcake (NR7)](../cultivars/raspberry-shortcake.md), consult its separate supplier route: support, medium and cane retention must not be copied between routes without checking applicability.

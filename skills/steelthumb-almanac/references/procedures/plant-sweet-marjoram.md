---
type: Procedure
title: Plant sweet marjoram
description: Young-plant placement with separate UK container and Cyprus field branches.
status: draft
sources:
- id: rhs-marjoram
  title: RHS Advice Team — How to Grow Marjoram; date unspecified
  resource: https://www.rhs.org.uk/herbs/marjoram/grow-your-own
- id: cyprus-marjoram-2021
  title: Ευστάθιος Ευαγγελίδης, Cyprus Department of Agriculture — Αρωματικά και φαρμακευτικά φυτά
    και η καλλιέργειά τους, 2021, printed page 15
  resource: https://publications.gov.cy/assets/user/publications/2021/2021_239/HTML/15/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: In the UK route, move hardened plants outdoors in late spring or summer to a warm
      sunny position with freely draining soil.
    applicability:
      conditions: RHS UK marjoram guidance applied to sweet marjoram, Origanum majorana; outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-marjoram
      relation: supports
      locator: Planting, second paragraph
  - id: spacing
    kind: recommendation
    statement: Leave at least 20 cm between marjoram and neighbouring plants.
    applicability:
      conditions: RHS UK marjoram guidance applied to sweet marjoram, Origanum majorana; outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-marjoram
      relation: supports
      locator: Planting, final sentence
    quantity:
      property: minimum_neighbour_spacing
      unit: cm
      value: 20
      basis: Minimum source interval, not a maximum mature spread.
  - id: pot
    kind: recommendation
    statement: For one young plant, use a pot at least 15 cm wide and deep, with peat-free soil-based
      compost and up to 25% grit by volume.
    applicability:
      conditions: RHS UK marjoram guidance applied to sweet marjoram, Origanum majorana; outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-marjoram
      relation: supports
      locator: Planting, first paragraph
    quantity:
      property: minimum_pot_width_and_depth
      unit: cm
      value: 15
      basis: Single young plant; future repotting needs separate assessment.
  - id: cyprus-site
    kind: recommendation
    statement: For the Cyprus field branch, choose rich, well-drained soil in a mild climate and
      provide irrigation.
    applicability:
      conditions: Cyprus Department of Agriculture guidance for Origanum majorana; regional field
        crop, no named cultivar.
    evidence:
    - source_id: cyprus-marjoram-2021
      relation: supports
      locator: Printed page 15, Μαντζουράνα — Εδαφοκλιματικές συνθήκες
  - id: cyprus-season
    kind: recommendation
    statement: The Cyprus transplanting window runs from autumn through spring, with early autumn
      preferred.
    applicability:
      conditions: Cyprus Department of Agriculture guidance for Origanum majorana; regional field
        crop, no named cultivar.
    evidence:
    - source_id: cyprus-marjoram-2021
      relation: supports
      locator: Printed page 15, Μαντζουράνα — Εποχή και τρόπος φύτευσης
  - id: cyprus-plants
    kind: recommendation
    statement: Space plants 40–45 cm apart within the row.
    applicability:
      conditions: Cyprus Department of Agriculture guidance for Origanum majorana; regional field
        crop, no named cultivar.
    evidence:
    - source_id: cyprus-marjoram-2021
      relation: supports
      locator: Printed page 15, Μαντζουράνα — Εποχή και τρόπος φύτευσης
    quantity:
      property: within_row_spacing
      unit: cm
      min: 40
      max: 45
      basis: Cyprus field transplants, not the UK minimum-neighbour interval.
  - id: cyprus-rows
    kind: recommendation
    statement: Use 45 cm–1.5 m between rows, choosing access width for the weeding equipment.
    applicability:
      conditions: Cyprus Department of Agriculture guidance for Origanum majorana; regional field
        crop, no named cultivar.
    evidence:
    - source_id: cyprus-marjoram-2021
      relation: supports
      locator: Printed page 15, Μαντζουράνα — Εποχή και τρόπος φύτευσης
    quantity:
      property: row_spacing
      unit: m
      min: 0.45
      max: 1.5
      basis: Source lower bound 45 cm converted to 0.45 m; equipment-dependent field access.
  relations:
  - predicate: applies_to
    target: /crops/marjoram.md
---


# Plant sweet marjoram

## UK young-plant branch

Start with labeled [sweet marjoram](../crops/marjoram.md). Obtain acclimated stock or follow nursery hardening instructions before outdoor placement. Select a container with working drainage holes and access for later movement if winter protection is planned.

<a id="site"></a>
In the UK route, move hardened plants outdoors in late spring or summer to a warm sunny position with freely draining soil.[^rhs-marjoram]

<a id="spacing"></a>
Leave at least 20 cm between marjoram and neighbouring plants.[^rhs-marjoram]

<a id="pot"></a>
For one young plant, use a pot at least 15 cm wide and deep, with peat-free soil-based compost and up to 25% grit by volume.[^rhs-marjoram]

Editorial planting implementation: prepare space for the root ball, remove the nursery pot, set the plant and backfill gently. Retain its existing soil level as a practical transplant convention; the inspected crop passage does not specify planting depth. Record this implementation choice rather than treating it as a crop-tested depth recommendation. Check drainage and continue with [watering and care](tend-sweet-marjoram.md).

The minimum pot dimensions describe a young plant, not a permanent production vessel. The grit fraction is an upper limit, not a required exact recipe. Local frost timing, hardening duration, feed dose and mature-pot sizing remain inputs. [Sources](../sources/marjoram-research.md).


[^rhs-marjoram]: [RHS Advice Team — How to Grow Marjoram; date unspecified](https://www.rhs.org.uk/herbs/marjoram/grow-your-own).

## Cyprus field branch

Start with identified, acclimated nursery plants suitable for the local season. This is an alternative to the UK calendar and layout above, not an additional spacing instruction.

<a id="cyprus-site"></a>
For the Cyprus field branch, choose rich, well-drained soil in a mild climate and provide irrigation.[^cyprus-marjoram-2021]

<a id="cyprus-season"></a>
The Cyprus transplanting window runs from autumn through spring, with early autumn preferred.[^cyprus-marjoram-2021]

<a id="cyprus-plants"></a>
Space plants 40–45 cm apart within the row.[^cyprus-marjoram-2021]

<a id="cyprus-rows"></a>
Use 45 cm–1.5 m between rows, choosing access width for the weeding equipment.[^cyprus-marjoram-2021]

The source does not supply a transplant depth, nursery-readiness test or irrigation volume. Obtain those for the actual stock and soil before planting. The rootball placement described above is an editorial implementation, not a Cyprus field trial. Record the chosen layout and inspect root-zone moisture and new growth; persistent wilt needs a moisture/drainage and plant-condition check rather than irrigation based on appearance alone. Local fertility inputs and winter suitability remain unresolved. [Cyprus source scope](../sources/marjoram-cyprus-research.md) · [Product-specific field cutting](cut-marjoram-cyprus.md).

[^cyprus-marjoram-2021]: [Ευστάθιος Ευαγγελίδης, Cyprus Department of Agriculture — Αρωματικά και φαρμακευτικά φυτά και η καλλιέργειά τους, 2021, printed page 15](https://publications.gov.cy/assets/user/publications/2021/2021_239/HTML/15/).

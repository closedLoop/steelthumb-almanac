---
type: Procedure
title: Grow collards in containers
description: A North Carolina container route combining collard geometry with general transplant and care
  instructions.
status: draft
sources:
- id: nc-containers
  title: NC State Extension Gardener Handbook — 18. Plants Grown in Containers
  resource: https://content.ces.ncsu.edu/extension-gardener-handbook/18-plants-grown-in-containers
- id: nc-small-space
  title: Lucy Bradley, NC State Extension — Vegetable Gardening in Small Spaces, 25 August 2026
  resource: https://content.ces.ncsu.edu/mini-gardening
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: volume
    kind: recommendation
    statement: NC State lists a minimum container volume of 3 gallons per collard plant.
    applicability:
      conditions: NC State outdoor container guidance, applied to labeled collard transplants; ordinary
        freely draining pots.
    evidence:
    - source_id: nc-containers
      relation: supports
      locator: Size; Table 18–1, Collards row
    quantity:
      property: minimum_container_volume
      unit: gallon
      value: 3
      basis: Source US extension gallon wording; per-plant basis in preceding Size paragraph.
  - id: depth
    kind: recommendation
    statement: Use a container at least 12 inches deep.
    applicability:
      conditions: NC State outdoor container guidance, applied to labeled collard transplants; ordinary
        freely draining pots.
    evidence:
    - source_id: nc-containers
      relation: supports
      locator: Table 18–1, Collards row, Minimum Container Depth
    quantity:
      property: minimum_container_depth
      unit: inch
      value: 12
      basis: Container depth, not root-ball planting depth.
  - id: spacing
    kind: recommendation
    statement: The container table gives collards 12-inch plant spacing.
    applicability:
      conditions: NC State outdoor container guidance, applied to labeled collard transplants; ordinary
        freely draining pots.
    evidence:
    - source_id: nc-containers
      relation: supports
      locator: Table 18–1, Collards row, Spacing
    quantity:
      property: plant_spacing
      unit: inch
      value: 12
      basis: Plant spacing; not stated as pot diameter.
  - id: medium
    kind: recommendation
    statement: Use purchased potting soil rather than garden soil, and a container with drainage holes.
    applicability:
      conditions: NC State outdoor container guidance, applied to labeled collard transplants; ordinary
        freely draining pots.
    evidence:
    - source_id: nc-small-space
      relation: supports
      locator: Opening container and potting-soil paragraphs
  - id: plant
    kind: recommendation
    statement: Set transplants at their original growing depth, with at least 3 inches of potting mix
      below the root ball; water thoroughly.
    applicability:
      conditions: NC State outdoor container guidance, applied to labeled collard transplants; ordinary
        freely draining pots.
    evidence:
    - source_id: nc-containers
      relation: supports
      locator: Growing Vegetables, Fruits, and Herbs — planting paragraph following thinning
    quantity:
      property: minimum_mix_below_rootball
      unit: inch
      value: 3
      basis: General container transplant guidance applied to collards.
  - id: water
    kind: recommendation
    statement: For established container plants, check the mix 2–3 inches down; water if dry, until drainage
      begins, then empty the saucer.
    applicability:
      conditions: NC State outdoor container guidance, applied to labeled collard transplants; ordinary
        freely draining pots.
    evidence:
    - source_id: nc-containers
      relation: supports
      locator: Irrigation — Frequency
    quantity:
      property: moisture_check_depth
      unit: inch
      min: 2
      max: 3
      basis: General established-container guidance; not a seedbed surface-drying instruction.
  - id: feed
    kind: recommendation
    statement: Fertilizer amount and timing depend on the plant, growth stage, fertilizer and irrigation;
      follow the product’s labeled rate.
    applicability:
      conditions: NC State outdoor container guidance, applied to labeled collard transplants; ordinary
        freely draining pots.
    evidence:
    - source_id: nc-containers
      relation: supports
      locator: Fertilizer — Timing; Nutrient Management
  relations:
  - predicate: applies_to
    target: /crops/collard.md
---

# Grow collards in containers

## Select material and setup

Use labeled, locally season-appropriate collard transplants ready for outdoor planting. This route starts after nursery raising and acclimation; obtain those instructions from the plant supplier if plants are not ready. Have a draining pot, potting mix, water and the mix/fertilizer labels. Use the [crop's light guidance](sow-collards.md#light); planting dates require a local transplant calendar rather than the South Carolina direct-sowing date.

The following combines a collard-specific table with the same institution’s general container practice. It is an editorial synthesis, not a reported container trial.

<a id="volume"></a>
NC State lists a minimum container volume of 3 gallons per collard plant.[^nc-containers]

<a id="depth"></a>
Use a container at least 12 inches deep.[^nc-containers]

<a id="spacing"></a>
The container table gives collards 12-inch plant spacing.[^nc-containers]

<a id="medium"></a>
Use purchased potting soil rather than garden soil, and a container with drainage holes.[^nc-small-space]

Select one plant per minimum-volume container using the source’s per-plant basis. In larger shared containers, preserve both volume allowance and plant spacing. The spacing is not evidence for a pot diameter; check actual usable dimensions rather than the nominal marketing size. Fabric use is an adaptation: this source does not test collard performance or overwintering in bags.

## Plant and maintain

<a id="plant"></a>
Set transplants at their original growing depth, with at least 3 inches of potting mix below the root ball; water thoroughly.[^nc-containers]

<a id="water"></a>
For established container plants, check the mix 2–3 inches down; water if dry, until drainage begins, then empty the saucer.[^nc-containers]

<a id="feed"></a>
Fertilizer amount and timing depend on the plant, growth stage, fertilizer and irrigation; follow the product’s labeled rate.[^nc-containers]

Read the potting-mix label for existing fertilizer and its intended duration before adding more; obtain an appropriate container-vegetable product schedule if the label does not resolve it. No fixed dose or feeding interval is established for every mix. The ground soil-test procedure is not a substitute for container nutrient directions.

## Follow up and harvest

Editorial check: observe drainage after watering and record moisture, wilting and new leaf growth. For persistent wilt, compare dry mix with wet mix and blocked outlets before adding more water; seek local diagnosis for continuing decline or lesions. Recheck conditions after a change rather than treating wilt as proof of drought. Avoid leaving the entire root ball dry while waiting for a calendar watering date.

Use the maintained [leaf-readiness and picking instructions](harvest-collards.md); their transfer to this container arrangement is explicit and has no new yield evidence. Container winter protection, indoor lighting, cultivar-specific harvest timing and nutrient-solution production remain unfinished.

[Crop hub](../crops/collard.md) · [Source inspection notes](../sources/collard-research.md).


[^nc-containers]: [NC State Extension Gardener Handbook — 18. Plants Grown in Containers](https://content.ces.ncsu.edu/extension-gardener-handbook/18-plants-grown-in-containers).
[^nc-small-space]: [Lucy Bradley, NC State Extension — Vegetable Gardening in Small Spaces, 25 August 2026](https://content.ces.ncsu.edu/mini-gardening).

---
type: Guide
title: Raspberry Shortcake container care decisions
description: Supplier-specific pot, cane and winter decisions with remaining operating inputs.
status: draft
sources:
- id: bb-rasp-care
  title: Bushel and Berry — Raspberry Planting & Care
  resource: https://www.bushelandberry.com/raspberry-care
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: container
    kind: recommendation
    statement: Use a container at least 16 inches across and 12 inches deep with regular potting soil.
    applicability:
      conditions: Supplier guidance for Raspberry Shortcake (NR7); not all compact raspberries or independently
        tested climate performance.
    evidence:
    - source_id: bb-rasp-care
      relation: supports
      locator: Plant In Container — steps 1–4
    quantity:
      property: minimum_container_diameter
      unit: in
      value: 16
      basis: Supplier ideal minimum dimensions; minimum depth 12 in retained in statement.
  - id: heat
    kind: recommendation
    statement: In extreme heat, provide afternoon shade.
    applicability:
      conditions: Supplier guidance for Raspberry Shortcake (NR7); not all compact raspberries or independently
        tested climate performance.
    evidence:
    - source_id: bb-rasp-care
      relation: supports
      locator: Opening paragraph
  - id: canes
    kind: recommendation
    statement: Leave canes unpruned through dormancy; in early spring retain those showing new growth
      and remove dead canes at ground level.
    applicability:
      conditions: Supplier guidance for Raspberry Shortcake (NR7); not all compact raspberries or independently
        tested climate performance.
    evidence:
    - source_id: bb-rasp-care
      relation: supports
      locator: Pruning
  - id: winter
    kind: recommendation
    statement: For harsh winters, insulate containers or move them to an unheated garage or basement.
    applicability:
      conditions: Supplier guidance for Raspberry Shortcake (NR7); not all compact raspberries or independently
        tested climate performance.
    evidence:
    - source_id: bb-rasp-care
      relation: supports
      locator: Winter Care
  - id: stored-moisture
    kind: recommendation
    statement: Keep the medium moist, not soaked, while containers are sheltered for winter.
    applicability:
      conditions: Supplier guidance for Raspberry Shortcake (NR7); not all compact raspberries or independently
        tested climate performance.
    evidence:
    - source_id: bb-rasp-care
      relation: supports
      locator: Winter Care — final paragraph
---

# Raspberry Shortcake container care decisions

Use only for labeled [Raspberry Shortcake / NR7](../cultivars/raspberry-shortcake.md). This guide supplements the crop collection; it does not establish that every winter shelter or climate is suitable.

## Container and site

<a id="container"></a>
Use a container at least 16 inches across and 12 inches deep with regular potting soil.[^bb-rasp-care]

<a id="heat"></a>
In extreme heat, provide afternoon shade.[^bb-rasp-care]

The supplier's planting sequence loosens roots and fills around the plant, but does not explicitly define the pot planting level. Obtain that input with the stock or disclose use of the general RHS previous-level guidance as an editorial combination. Choose functioning drainage and sufficient space for the actual rootball. Do not compress a large rootball to satisfy a minimum pot dimension.

The supplier's early/late-spring balanced-liquid-feed approach differs from the RHS monthly container cadence. Choose the actual supplier/product plan and dose; do not stack both schedules. Irrigation still needs observed moisture and drainage rather than a fixed daily volume. Yellow leaves alone do not establish a fertilizer deficiency.

## Cane and winter decisions

<a id="canes"></a>
Leave canes unpruned through dormancy; in early spring retain those showing new growth and remove dead canes at ground level.[^bb-rasp-care]

<a id="winter"></a>
For harsh winters, insulate containers or move them to an unheated garage or basement.[^bb-rasp-care]

<a id="stored-moisture"></a>
Keep the medium moist, not soaked, while containers are sheltered for winter.[^bb-rasp-care]

Editorial task walk: retain the plant label and cane history; inspect spring growth before deciding which canes are dead; record cuts and distinguish surviving old canes from new shoots. If dormancy has not ended or cane viability is unclear, obtain local nursery advice before removing potential fruiting wood.

For winter planning, record shelter conditions, pot moisture and observed bud development. Insulation material, duration, safe root temperature, light during any active growth and spring acclimation are not specified here. An unheated room is not automatically frost-free or cool enough to maintain dormancy. Resolve those inputs for the actual site rather than interpreting the supplier's broad recommendation as a guaranteed protection method.

Continue to the [harvest task](../procedures/harvest-raspberries.md) when fruit develops. Track winter survival, flowering and harvest separately; survival alone is not evidence of reliable yield. [Source limitations](../sources/raspberry-shortcake-research.md).


[^bb-rasp-care]: [Bushel and Berry — Raspberry Planting & Care](https://www.bushelandberry.com/raspberry-care).

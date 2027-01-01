---
type: Procedure
title: Plant a bare-root redcurrant in a Polish garden
description: Attributed household planting and initial pruning, with separate local
  layout and soil decisions.
status: draft
sources:
- id: poradnik-red
  title: 'Redakcja PoradnikOgrodniczy.pl — Porzeczka czerwona: odmiany, uprawa, sadzenie,
    cięcie (2013-09-28)'
  resource: https://poradnikogrodniczy.pl/porzeczka-czerwona.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Plant bare-root redcurrants around October–November or in March–April.
    applicability:
      conditions: Attributed Polish household guidance for ordinary redcurrant bushes;
        branch here selects labeled rooted bare-root stock, excluding cuttings, grafted
        standards and container production.
    evidence:
    - source_id: poradnik-red
      relation: supports
      locator: Kiedy sadzić porzeczki? Termin sadzenia
  - id: depth
    kind: recommendation
    statement: Plant approximately 5–7 cm below the nursery soil level.
    applicability:
      conditions: Attributed Polish household guidance for ordinary redcurrant bushes;
        branch here selects labeled rooted bare-root stock, excluding cuttings, grafted
        standards and container production.
    evidence:
    - source_id: poradnik-red
      relation: supports
      locator: Głębokość i rozstawa sadzenia porzeczki
    quantity:
      property: additional_planting_depth
      unit: cm
      min: 5
      max: 7
      basis: Below previous nursery soil level; approximate; ordinary rooted bush,
        not grafted standard.
  - id: set
    kind: recommendation
    statement: Allow roots to fit without bending, backfill with soil mixed with compost,
      and water thoroughly.
    applicability:
      conditions: Attributed Polish household guidance for ordinary redcurrant bushes;
        branch here selects labeled rooted bare-root stock, excluding cuttings, grafted
        standards and container production.
    evidence:
    - source_id: poradnik-red
      relation: supports
      locator: Jaka ziemia do porzeczki czerwonej?; Głębokość i rozstawa sadzenia
        porzeczki
  - id: cut
    kind: recommendation
    statement: After planting, retain at most 4–5 shoots, remove the others at the
      base, and shorten retained shoots to 2–4 buds.
    applicability:
      conditions: Attributed Polish household guidance for ordinary redcurrant bushes;
        branch here selects labeled rooted bare-root stock, excluding cuttings, grafted
        standards and container production.
    evidence:
    - source_id: poradnik-red
      relation: supports
      locator: Cięcie porzeczki po sadzeniu
    quantity:
      property: retained_buds_per_shoot
      unit: bud
      min: 2
      max: 4
      basis: Buds remaining on each retained shoot after the initial cut; not buds
        removed.
  relations:
  - predicate: applies_to
    target: /crops/redcurrant.md
---

# Plant a bare-root redcurrant in a Polish garden

This branch uses a Polish household article for the physical planting and initial cut. Start with identified, rooted, ordinary [redcurrant](../crops/redcurrant.md) nursery bushes, water, a planting tool and clean pruning tools. It does not cover rooting hardwood cuttings or grafted standards. Obtain nursery advice on cultivar suitability and stock condition before beginning.

Resolve the [soil-test and free-standing layout](../guides/redcurrant-polish-ground-planning.md) first. Using that guide’s nursery-confirmed layout with this household method is an editorial combination, not a tested planting package. Amendment selection and quantities require the soil assessment; no uncalibrated ash handful or fertilizer dose is imported from the household article.

## Plant and make the initial cut

<a id="season"></a>
Plant bare-root redcurrants around October–November or in March–April.[^poradnik-red]

Treat the months as the source’s Polish seasonal window, not a global calendar. Editorial prerequisite: confirm workable soil and the actual nursery stock’s condition before selecting a day; postpone if frozen or waterlogged conditions prevent the planting operation.

<a id="depth"></a>
Plant approximately 5–7 cm below the nursery soil level.[^poradnik-red]

Keep the original nursery mark available while measuring. Do not add this extra depth to an Ontario top-root-depth setting or to another regional burial increment. If the old level or training form is uncertain, resolve it with the nursery before digging to a final depth.

<a id="set"></a>
Allow roots to fit without bending, backfill with soil mixed with compost, and water thoroughly.[^poradnik-red]

Prepare enough room for the actual root system while maintaining the selected finished level. The source’s physical sequence supplies no compost ratio or liters per bush. Obtain those inputs for the site rather than treating “thoroughly” as a fixed dose. Confirm that water infiltrates instead of leaving a standing pool.

<a id="cut"></a>
After planting, retain at most 4–5 shoots, remove the others at the base, and shorten retained shoots to 2–4 buds.[^poradnik-red]

Choose this initial cut as one branch; do not subsequently apply an Ontario or UK formative cut to the same shoots. The establishment cut does not establish a complete Polish annual pruning programme.

## Follow establishment

Editorial follow-up: record cultivar, stock form, date, original and final soil levels, layout, watering and retained shoots/buds. Check root-zone moisture and drainage as growth begins, using the [ground-monitoring distinctions](../guides/redcurrant-polish-ground-planning.md#sensor) without assuming that mature-ground wetting depth is a new transplant’s root depth. If growth stalls, inspect actual roots/soil moisture and stock condition before changing planting depth or adding fertilizer. Ask the nursery or local adviser to distinguish establishment stress from disease when those checks do not explain the failure; record subsequent bud and shoot development separately from the suspected cause.

This completes the scoped planting operation through initial follow-up. Watering intervals, winter protection, sustained nutrition, annual training and Polish harvest performance remain open. [Other regional planting branches](plant-redcurrant.md) · [Source inspection](../sources/redcurrant-polish-ground-research.md#household).

[^poradnik-red]: [Redakcja PoradnikOgrodniczy.pl — Porzeczka czerwona (2013-09-28)](https://poradnikogrodniczy.pl/porzeczka-czerwona.php).

---
type: Procedure
title: Raise couve seedlings using Epagri nursery guidance
description: A Brazilian regional adaptation of shared vegetable nursery instructions to seed-grown leaf
  couve.
status: draft
sources:
- id: epagri-hortalicas-2014
  title: Epagri — Produção de hortaliças em Santa Catarina, Boletim Didático 107, September 2014; José
    Angelo Rebelo, coordinator
  resource: https://publicacoes.epagri.sc.gov.br/BD/article/download/1517/1338/10261
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: tray
    kind: descriptive
    statement: The brassica nursery section specifies 128-cell trays for on-farm seedling production.
    applicability:
      conditions: Epagri Santa Catarina vegetable nursery guidance, applied as an editorial adaptation
        to seed-grown couve; not vegetatively propagated shoots.
    evidence:
    - source_id: epagri-hortalicas-2014
      relation: supports
      locator: Printed page 84, Produção de mudas
    quantity:
      property: tray_cell_count
      unit: cell
      value: 128
      basis: Cells per tray; cell volume not specified.
  - id: sow
    kind: recommendation
    statement: Sow one seed per cell and cover to three times the seed’s largest diameter with clod-free
      substrate.
    applicability:
      conditions: Epagri Santa Catarina vegetable nursery guidance, applied as an editorial adaptation
        to seed-grown couve; not vegetatively propagated shoots.
    evidence:
    - source_id: epagri-hortalicas-2014
      relation: supports
      locator: Printed page 38, Semeadura
    quantity:
      property: sowing_depth_multiplier
      unit: ratio
      value: 3
      basis: Times largest seed diameter; one seed per cell.
  - id: medium
    kind: recommendation
    statement: Use a uniform, light, porous nursery substrate that retains water and air and forms a removable
      root ball.
    applicability:
      conditions: Epagri Santa Catarina vegetable nursery guidance, applied as an editorial adaptation
        to seed-grown couve; not vegetatively propagated shoots.
    evidence:
    - source_id: epagri-hortalicas-2014
      relation: supports
      locator: Printed page 40, Substrato — Físicas and Homogeneidade
  - id: water
    kind: recommendation
    statement: Distribute water evenly across cells, moistening the substrate without dripping beneath
      the tray; allow its surface to dry between irrigations.
    applicability:
      conditions: Epagri Santa Catarina vegetable nursery guidance, applied as an editorial adaptation
        to seed-grown couve; not vegetatively propagated shoots.
    evidence:
    - source_id: epagri-hortalicas-2014
      relation: supports
      locator: Printed page 41, Irrigação
  - id: feed
    kind: descriptive
    statement: With suitable substrate and irrigation, Epagri says additional feeding is unnecessary during
      the normal nursery period.
    applicability:
      conditions: Epagri Santa Catarina vegetable nursery guidance, applied as an editorial adaptation
        to seed-grown couve; not vegetatively propagated shoots.
    evidence:
    - source_id: epagri-hortalicas-2014
      relation: supports
      locator: Printed page 41, Adubação
  - id: remove
    kind: recommendation
    statement: Water trays before transplanting so seedlings can be removed with intact root balls.
    applicability:
      conditions: Epagri Santa Catarina vegetable nursery guidance, applied as an editorial adaptation
        to seed-grown couve; not vegetatively propagated shoots.
    evidence:
    - source_id: epagri-hortalicas-2014
      relation: supports
      locator: Printed page 43, Transplante
  - id: plant
    kind: recommendation
    statement: Bury only the root ball, keeping the stem and growing point clear of soil, then water the
      planted bed.
    applicability:
      conditions: Epagri Santa Catarina vegetable nursery guidance, applied as an editorial adaptation
        to seed-grown couve; not vegetatively propagated shoots.
    evidence:
    - source_id: epagri-hortalicas-2014
      relation: supports
      locator: Printed page 43, Transplante
  relations:
  - predicate: applies_to
    target: /crops/collard.md
---

# Raise couve seedlings using Epagri nursery guidance

## Scope and prerequisites

Use labeled couve seed suited to the local season, nursery trays, a commercial seedling substrate with known nutrient content, clean irrigation water and a suitable nursery shelter. This applies shared Epagri vegetable/brassica guidance to [Brazilian couve](../guides/couve-brazil.md); it is not a couve-specific trial or a shoot-rooting procedure. Confirm local nursery light, ventilation and acclimation with the supplier or extension service; no complete shelter-control recipe is supplied here.

## Sow and tend

<a id="tray"></a>
The brassica nursery section specifies 128-cell trays for on-farm seedling production.[^epagri-hortalicas-2014]

<a id="sow"></a>
Sow one seed per cell and cover to three times the seed’s largest diameter with clod-free substrate.[^epagri-hortalicas-2014]

<a id="medium"></a>
Use a uniform, light, porous nursery substrate that retains water and air and forms a removable root ball.[^epagri-hortalicas-2014]

<a id="water"></a>
Distribute water evenly across cells, moistening the substrate without dripping beneath the tray; allow its surface to dry between irrigations.[^epagri-hortalicas-2014]

<a id="feed"></a>
With suitable substrate and irrigation, Epagri says additional feeding is unnecessary during the normal nursery period.[^epagri-hortalicas-2014]

The source leaves cell volume unspecified. Obtain a nursery tray/substrate combination suitable for the intended planting material instead of treating cell count as a volume. The no-additional-feed statement depends on a nutritionally adequate substrate; check the mix label before using it. No universal fertilizer dose is inferred. Surface drying does not mean drying the whole root ball.

## Transfer to the prepared bed

Use the [historical seedling-stage reference](../guides/couve-brazil.md#seedling-stage) only as a separately sourced starting point; local cultivar readiness and acclimation remain inputs. Prepare the actual bed layout, season and fertility plan before removal. Those field decisions are not resolved by this nursery procedure.

<a id="remove"></a>
Water trays before transplanting so seedlings can be removed with intact root balls.[^epagri-hortalicas-2014]

<a id="plant"></a>
Bury only the root ball, keeping the stem and growing point clear of soil, then water the planted bed.[^epagri-hortalicas-2014]

Editorial follow-up: record seed lot, substrate, tray type, emergence, moisture and root-ball condition. If seedlings develop unevenly, compare wet and dry cells and check distribution and mix consistency before adding fertilizer. Persistent lesions or collapse need local diagnosis. After planting, record recovery and new leaf growth; do not infer success merely from transplant completion.

[Crop hub](../crops/collard.md) · [Brazilian context and remaining field gaps](../guides/couve-brazil.md) · [Sources](../sources/collard-research.md). Vegetative propagation and a complete regional seed-to-harvest route remain unfinished.


[^epagri-hortalicas-2014]: [Epagri — Produção de hortaliças em Santa Catarina, Boletim Didático 107, September 2014; José Angelo Rebelo, coordinator](https://publicacoes.epagri.sc.gov.br/BD/article/download/1517/1338/10261).

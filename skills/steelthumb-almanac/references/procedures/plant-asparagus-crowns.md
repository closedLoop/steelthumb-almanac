---
type: Procedure
title: Plant asparagus crowns
description: Prepare a permanent bed and establish crowns using the Minnesota field branch.
status: draft
sources:
- id: umn-asparagus-plant2023
  title: Klodd, Fritz, Tong and Hoidal — Planting asparagus, UMN (reviewed 2023)
  resource: https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/planting-asparagus
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose full sun, well-drained medium-textured soil and irrigation access; soil-test and
      address perennial weeds before planting.
    applicability:
      conditions: UMN commercial asparagus crown-establishment guidance for Minnesota; medium-textured,
        drained soil, field or hand-dug bed.
    evidence:
    - source_id: umn-asparagus-plant2023
      relation: supports
      locator: Choosing a planting site; Step 1
  - id: timing
    kind: recommendation
    statement: In Minnesota, plant crowns from early May through the first week of June; arrange delivery
      near planting and refrigerate until use.
    applicability:
      conditions: UMN commercial asparagus crown-establishment guidance for Minnesota; medium-textured,
        drained soil, field or hand-dug bed.
    evidence:
    - source_id: umn-asparagus-plant2023
      relation: supports
      locator: 'Step 2: Schedule crown delivery'
  - id: furrows
    kind: recommendation
    statement: Dig furrows 8–10 inches deep and space rows 4 feet apart; retain the excavated soil for
      later backfilling.
    applicability:
      conditions: UMN commercial asparagus crown-establishment guidance for Minnesota; medium-textured,
        drained soil, field or hand-dug bed.
    evidence:
    - source_id: umn-asparagus-plant2023
      relation: supports
      locator: 'Step 4: Digging furrows'
    quantity:
      property: furrow_depth
      unit: in
      min: 8
      max: 10
      basis: Medium-textured soil branch; rows 4 feet apart.
  - id: placement
    kind: recommendation
    statement: Place crowns head-to-toe along the furrow, with crown buds 12 inches apart.
    applicability:
      conditions: UMN commercial asparagus crown-establishment guidance for Minnesota; medium-textured,
        drained soil, field or hand-dug bed.
    evidence:
    - source_id: umn-asparagus-plant2023
      relation: supports
      locator: 'Step 5: Plant the crowns'
    quantity:
      property: bud_spacing
      unit: in
      value: 12
      basis: Between crown buds along the row, not between root tips.
  - id: cover
    kind: recommendation
    statement: Promptly cover crowns with 2–3 inches of soil and irrigate.
    applicability:
      conditions: UMN commercial asparagus crown-establishment guidance for Minnesota; medium-textured,
        drained soil, field or hand-dug bed.
    evidence:
    - source_id: umn-asparagus-plant2023
      relation: supports
      locator: 'Step 6: Cover the crowns with soil'
    quantity:
      property: initial_soil_cover
      unit: in
      min: 2
      max: 3
      basis: Initial soil over planted crowns, not total furrow depth.
  - id: backfill
    kind: recommendation
    statement: When shoots are sturdy and several inches tall, add 3–4 inches of soil carefully; return
      all displaced soil by August to level the bed.
    applicability:
      conditions: UMN commercial asparagus crown-establishment guidance for Minnesota; medium-textured,
        drained soil, field or hand-dug bed.
    evidence:
    - source_id: umn-asparagus-plant2023
      relation: supports
      locator: After planting
    quantity:
      property: subsequent_backfill
      unit: in
      min: 3
      max: 4
      basis: Added after shoots become sturdy; final leveling by August in Minnesota.
  relations:
  - predicate: applies_to
    target: /crops/asparagus.md
---

# Plant asparagus crowns

## Purpose and prerequisites

Establish [asparagus](../crops/asparagus.md) from labeled dormant crowns. Select locally suitable stock and reserve a permanent bed. This branch uses the source's medium-textured soil recommendation; do not apply its default depth to an unsuitable waterlogged site. Obtain soil-test amendment instructions and an irrigation plan before starting. Tools: shovel, ruler, row markers and watering equipment.

## Steps

<a id="site"></a>
Choose full sun, well-drained medium-textured soil and irrigation access; soil-test and address perennial weeds before planting.[^umn-asparagus-plant2023]

<a id="timing"></a>
In Minnesota, plant crowns from early May through the first week of June; arrange delivery near planting and refrigerate until use.[^umn-asparagus-plant2023]

<a id="furrows"></a>
Dig furrows 8–10 inches deep and space rows 4 feet apart; retain the excavated soil for later backfilling.[^umn-asparagus-plant2023]

<a id="placement"></a>
Place crowns head-to-toe along the furrow, with crown buds 12 inches apart.[^umn-asparagus-plant2023]

<a id="cover"></a>
Promptly cover crowns with 2–3 inches of soil and irrigate.[^umn-asparagus-plant2023]

<a id="backfill"></a>
When shoots are sturdy and several inches tall, add 3–4 inches of soil carefully; return all displaced soil by August to level the bed.[^umn-asparagus-plant2023]

The numbered source stages are presented here in working order. Large dry clods can be avoided by handling the backfill gently. Record actual crown identity, planting date, furrow depth and bud spacing before covering them.

## Follow-up

Use the [care procedure](care-for-asparagus.md) through establishment and follow the [home-garden harvest gate](harvest-asparagus.md), rather than harvesting merely because a spear appears. Investigate poor emergence by checking planting records, soil moisture and drainage before assuming a failed cultivar. Refer unexplained decline for local diagnosis.

The source gives other soil-texture depths, but these are not merged into this branch. Fertilizer rates require the site's soil test; the inspected article supplies no universally transferable product dose. Pots, seed-grown transplants and forcing are separate tasks. [Source differences](../sources/asparagus-research.md).


[^umn-asparagus-plant2023]: [Klodd, Fritz, Tong and Hoidal — Planting asparagus, UMN (reviewed 2023)](https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/planting-asparagus).

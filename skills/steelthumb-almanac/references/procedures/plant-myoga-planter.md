---
type: Procedure
title: Plant and tend myoga in a planter
description: JA Atsugi rhizome placement and moisture care with nutrient and geometry inputs retained.
status: draft
sources:
- id: atsugi-myoga2019
  title: Hisashi Fujimaki (藤巻久志), JA Atsugi — ミョウガ（ショウガ科ショウガ属）, updated December 15, 2019
  resource: https://www.ja-atsugi.or.jp/learn/garden/balcony/2019/12.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: timing
    kind: recommendation
    statement: Plant rhizomes before their buds start growing; JA Atsugi gives January–March for its Japanese
      planter context.
    applicability:
      conditions: JA Atsugi balcony-planter guidance, Japan, 2019; unidentified summer/autumn myoga type.
        Calendar and overwintering need local adaptation outside this context.
    evidence:
    - source_id: atsugi-myoga2019
      relation: supports
      locator: Paragraph beginning 植え付けは種茎
  - id: light
    kind: recommendation
    statement: Place the planter in partial shade.
    applicability:
      conditions: JA Atsugi balcony-planter guidance, Japan, 2019; unidentified summer/autumn myoga type.
        Calendar and overwintering need local adaptation outside this context.
    evidence:
    - source_id: atsugi-myoga2019
      relation: supports
      locator: Paragraph beginning ミョウガは半日陰
  - id: container
    kind: recommendation
    statement: Use a planter at least 20 cm deep, filled with commercial growing mix.
    applicability:
      conditions: JA Atsugi balcony-planter guidance, Japan, 2019; unidentified summer/autumn myoga type.
        Calendar and overwintering need local adaptation outside this context.
    evidence:
    - source_id: atsugi-myoga2019
      relation: supports
      locator: Paragraph beginning 植え付けは種茎
    quantity:
      property: minimum_planter_depth
      unit: cm
      value: 20
      basis: Planter depth, not a prescribed soil fill height or total volume.
  - id: placement
    kind: recommendation
    statement: Make grooves about 5 cm deep; lay rhizomes horizontally at 20 cm intervals and cover lightly.
    applicability:
      conditions: JA Atsugi balcony-planter guidance, Japan, 2019; unidentified summer/autumn myoga type.
        Calendar and overwintering need local adaptation outside this context.
    evidence:
    - source_id: atsugi-myoga2019
      relation: supports
      locator: Paragraph beginning 植え付けは種茎
    quantity:
      property: groove_depth
      unit: cm
      value: 5
      basis: Approximate groove depth before placement; interval separately retained, not 5 cm of overlying
        soil.
  - id: moisture
    kind: recommendation
    statement: Apply straw mulch and water sufficiently to prevent the soil surface from drying.
    applicability:
      conditions: JA Atsugi balcony-planter guidance, Japan, 2019; unidentified summer/autumn myoga type.
        Calendar and overwintering need local adaptation outside this context.
    evidence:
    - source_id: atsugi-myoga2019
      relation: supports
      locator: Paragraph beginning 植え付けは種茎
  relations:
  - predicate: applies_to
    target: /crops/myoga.md
---

# Plant and tend myoga in a planter

Use labeled cultivated [myoga](../crops/myoga.md) rhizomes intended as planting material. Determine the local dormant planting window, choose the actual planter and medium, and obtain feeding instructions for that medium before starting. The source gives no rhizome-piece length for this planter route; use supplier-ready material rather than importing a bed division size.

## Select the site and plant

<a id="timing"></a>
Plant rhizomes before their buds start growing; JA Atsugi gives January–March for its Japanese planter context.[^atsugi-myoga2019]

<a id="light"></a>
Place the planter in partial shade.[^atsugi-myoga2019]

<a id="container"></a>
Use a planter at least 20 cm deep, filled with commercial growing mix.[^atsugi-myoga2019]

<a id="placement"></a>
Make grooves about 5 cm deep; lay rhizomes horizontally at 20 cm intervals and cover lightly.[^atsugi-myoga2019]

<a id="moisture"></a>
Apply straw mulch and water sufficiently to prevent the soil surface from drying.[^atsugi-myoga2019]

Editorial layout: use the actual internal width to fit the stated interval; no universal rhizome count or pot volume is established. Record planter dimensions, rhizome identity, planting date and the medium used. A depth threshold alone does not establish long-term root capacity.

## Feeding and observation

JA Atsugi supplies a liquid-feed dilution/frequency without naming its formulation. This procedure does not transfer that dilution to an arbitrary fertilizer. Resolve a product-specific rate and frequency suitable for the growing medium and crop before claiming complete maintenance instructions. Exact water volume and local winter care also remain inputs.

Editorial check: distinguish a dry surface from persistently wet medium when investigating weak growth. Record watering, drainage, shade, plant age and visible stem/leaf damage; do not diagnose every weak plant as hungry. Follow the supported moisture instruction and seek local diagnosis for decline that persists under appropriate conditions. Record subsequent growth after each change. No pesticide or rescue dose is established here.

Use the [bud-harvest procedure](harvest-myoga-buds.md) when the target appears. That task includes a JA Saga cutting method joined editorially to this planter route; it is not a trial of the combined instructions.


[^atsugi-myoga2019]: [Hisashi Fujimaki (藤巻久志), JA Atsugi — ミョウガ（ショウガ科ショウガ属）, updated December 15, 2019](https://www.ja-atsugi.or.jp/learn/garden/balcony/2019/12.html).

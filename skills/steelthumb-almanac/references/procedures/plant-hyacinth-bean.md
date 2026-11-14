---
type: Procedure
title: 'Plant hyacinth bean: choose a regional branch'
description: Separate supplier establishment and Tamil Nadu bush/pandal layouts.
status: draft
sources:
- id: johnny-lablab
  title: 'Johnny’s Selected Seeds — Hyacinth Bean: Key Growing Information, undated'
  resource: https://www.johnnyseeds.com/growers-library/flowers/hyacinth-bean/hyacinth-bean-key-growing-information.html
- id: tnau-lablab
  title: Tamil Nadu Agricultural University — Lab lab, updated December 2022
  resource: https://agritech.tnau.ac.in/horticulture/horti_vegetables_lab%20lab.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: supplier-depth
    kind: recommendation
    statement: Johnny’s directs outdoor sowing after frost danger, ½ inch deep.
    applicability:
      conditions: Supplier’s climbing hyacinth-bean guidance; food cultivar and local flowering fit need
        separate confirmation.
    evidence:
    - source_id: johnny-lablab
      relation: supports
      locator: SOWING
    quantity:
      property: sowing_depth
      unit: in
      value: 0.5
      basis: Depth in soil; not a Tamil Nadu recommendation.
  - id: supplier-stand
    kind: recommendation
    statement: Johnny’s gives plant spacing of 6–12 inches and thinning after the first true leaves develop.
    applicability:
      conditions: Same supplier branch; seed count and row spacing unspecified.
    evidence:
    - source_id: johnny-lablab
      relation: supports
      locator: SOWING and PLANT SPACING
    quantity:
      property: plant_spacing
      unit: in
      min: 6
      max: 12
      basis: Final plant spacing; not an initial seed rate.
  - id: bush-layout
    kind: recommendation
    statement: TNAU’s bush route places one seed every 30 cm on one side of ridges 60 cm apart.
    applicability:
      conditions: Tamil Nadu bush-type field layout; sowing depth absent.
    evidence:
    - source_id: tnau-lablab
      relation: supports
      locator: Preparation of field and Sowing
    quantity:
      property: seed_station_spacing
      unit: cm
      value: 30
      basis: Along the ridge; 60 cm between ridges retained in statement.
  - id: pandal-layout
    kind: recommendation
    statement: TNAU’s general pandal route uses 2–3 seeds per pit at 2 × 3 m spacing, but CO 1 is listed
      at 1 × 1 m.
    applicability:
      conditions: Tamil Nadu climbing types; the source does not label the two spacing axes.
    evidence:
    - source_id: tnau-lablab
      relation: supports
      locator: Sowing
    quantity:
      property: seeds_per_pit
      unit: seed
      min: 2
      max: 3
      basis: Initial general pandal sowing, not final thinned stand.
  relations:
  - predicate: applies_to
    target: /crops/hyacinth-bean.md
---

# Plant hyacinth bean: choose a regional branch

Before sowing, record the cultivar/seed lot, food purpose, growth habit, local season and chosen branch. Have draining ground, water, labels and the required support available. Confirm a soil-specific nutrient plan rather than presuming all legumes have identical needs.

## Supplier branch

<a id="supplier-depth"></a>
Johnny’s directs outdoor sowing after frost danger, ½ inch deep.[^johnny-lablab]

<a id="supplier-stand"></a>
Johnny’s gives plant spacing of 6–12 inches and thinning after the first true leaves develop.[^johnny-lablab]

Mark the selected plant positions, sow and cover at the stated depth, label the date and inspect emergence. Thin at the stated stage to the selected final distance. Row access and initial seed count need the actual packet/site plan. The supplier article is primarily ornamental: its establishment directions are not evidence of vegetable quality or flowering suitability for an unnamed local food cultivar.

## Tamil Nadu alternatives

<a id="bush-layout"></a>
TNAU’s bush route places one seed every 30 cm on one side of ridges 60 cm apart.[^tnau-lablab]

<a id="pandal-layout"></a>
TNAU’s general pandal route uses 2–3 seeds per pit at 2 × 3 m spacing, but CO 1 is listed at 1 × 1 m.[^tnau-lablab]

Choose a bush or pandal layout according to the seed label. These field passages do not supply sowing depth or a final thinning instruction for the multiple-seed pits. Obtain cultivar-specific inputs before implementing this branch; borrowing the supplier depth would be an untested adaptation, not the TNAU protocol. The regional seasonal calendar is not adopted for other climates.

After emergence, record surviving plants separately from seed count. For repeated gaps, inspect moisture, seed condition and physical damage before repeating the same sowing. Continue [care and support](care-for-hyacinth-bean.md) and [young-pod harvest](harvest-hyacinth-bean-pods.md). [Crop hub](../crops/hyacinth-bean.md).


[^johnny-lablab]: [Johnny’s Selected Seeds — Hyacinth Bean: Key Growing Information, undated](https://www.johnnyseeds.com/growers-library/flowers/hyacinth-bean/hyacinth-bean-key-growing-information.html).
[^tnau-lablab]: [Tamil Nadu Agricultural University — Lab lab, updated December 2022](https://agritech.tnau.ac.in/horticulture/horti_vegetables_lab%20lab.html).

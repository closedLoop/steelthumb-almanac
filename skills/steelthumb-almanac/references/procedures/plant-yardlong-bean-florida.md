---
type: Procedure
title: 'Plant yardlong beans: Florida raised-bed branch'
description: A source-specific layout, with local season and fertility decisions kept explicit.
status: draft
sources:
- id: uf-long
  title: Liu, Wang, Li, Dinkins, Wells and Khatri — Long Bean—an Asian Vegetable Emerging in Florida,
    HS1268
  resource: https://ask.ifas.ufl.edu/publication/HS1268
- id: uf-lester
  title: 'William Lester — Growing Summer Vegetables in Hernando County: Yard Long Beans, 31 July 2023'
  resource: https://blogs.ifas.ufl.edu/hernandoco/2023/07/31/growing-summer-vegetables-in-hernando-county-yard-long-beans/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: descriptive
    statement: HS1268 distinguishes spring and fall production in north Florida from September or October
      through April in south Florida.
    applicability:
      conditions: UF/IFAS HS1268 Florida raised-bed production; regional seasons and local soil inputs
        required.
    evidence:
    - source_id: uf-long
      relation: supports
      locator: Long Bean Can Be Grown Twice a Year in Florida
  - id: layout
    kind: recommendation
    statement: Sow about 2 inches deep on raised beds, with plants 3 ft apart and beds 6 ft apart.
    applicability:
      conditions: UF/IFAS HS1268 Florida raised-bed production; regional seasons and local soil inputs
        required.
    evidence:
    - source_id: uf-long
      relation: supports
      locator: Planting
    quantity:
      property: sowing_depth
      unit: in
      value: 2
      basis: HS1268 raised-bed layout; 3 ft plant and 6 ft bed spacing remain distinct.
  - id: support
    kind: recommendation
    statement: Use a trellis about 6 ft tall to support the climbing vines and permit harvest.
    applicability:
      conditions: UF/IFAS HS1268 Florida raised-bed production; regional seasons and local soil inputs
        required.
    evidence:
    - source_id: uf-long
      relation: supports
      locator: Planting
    quantity:
      property: trellis_height
      unit: ft
      value: 6
      basis: Florida raised-bed support; not maximum vine length.
  - id: water
    kind: recommendation
    statement: Keep the soil moist through regular watering, avoiding waterlogging; mulch can help conserve
      moisture.
    applicability:
      conditions: William Lester, West Central Florida home-garden guidance.
    evidence:
    - source_id: uf-lester
      relation: supports
      locator: Watering and maintenance
  - id: fertility-gap
    kind: descriptive
    statement: HS1268 states that a UF/IFAS fertilizer recommendation for long bean was not yet available
      in that publication.
    applicability:
      conditions: Statement about the inspected edition, not proof of current statewide absence.
    evidence:
    - source_id: uf-long
      relation: supports
      locator: Fertilizer Application
  relations:
  - predicate: applies_to
    target: /crops/yardlong-bean.md
---

# Plant yardlong beans: Florida raised-bed branch

Use labeled climbing yardlong stock, prepared well-drained soil, irrigation, a depth measure and stable supports. Obtain local cultivar, frost and soil-test fertility guidance. The source's regional seasons are not a calendar for every site within Florida or for other countries.

<a id="season"></a>
HS1268 distinguishes spring and fall production in north Florida from September or October through April in south Florida.[^uf-long]

<a id="layout"></a>
Sow about 2 inches deep on raised beds, with plants 3 ft apart and beds 6 ft apart.[^uf-long]

<a id="support"></a>
Use a trellis about 6 ft tall to support the climbing vines and permit harvest.[^uf-long]

<a id="water"></a>
Keep the soil moist through regular watering, avoiding waterlogging; mulch can help conserve moisture.[^uf-lester]

<a id="fertility-gap"></a>
HS1268 states that a UF/IFAS fertilizer recommendation for long bean was not yet available in that publication.[^uf-long]

The watering paragraph is a disclosed addition from a separate West Central Florida home-garden article. It is not evidence of a trial combining these settings. HS1268 suggests borrowing other legumes' fertility guidance; this procedure does not convert that suggestion into an invented long-bean dose. Resolve nutrition with current local extension and soil testing before planting at production scale.

Other Florida county articles give much closer spacing and different depths. Those are alternatives with different context, not numbers to average with this bed layout. Record the chosen source, cultivar, planting date and emergence. Investigate emergence losses with actual soil moisture/temperature and the seed supplier. Continue [care](care-for-yardlong-bean.md) and [harvest](harvest-yardlong-bean-pods.md). [Crop hub](../crops/yardlong-bean.md).


[^uf-long]: [Liu, Wang, Li, Dinkins, Wells and Khatri — Long Bean—an Asian Vegetable Emerging in Florida, HS1268](https://ask.ifas.ufl.edu/publication/HS1268).
[^uf-lester]: [William Lester — Growing Summer Vegetables in Hernando County: Yard Long Beans, 31 July 2023](https://blogs.ifas.ufl.edu/hernandoco/2023/07/31/growing-summer-vegetables-in-hernando-county-yard-long-beans/).

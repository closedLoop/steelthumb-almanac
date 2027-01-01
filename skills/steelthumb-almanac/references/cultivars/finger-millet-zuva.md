---
type: Cultivar
title: Zuva finger millet
description: Zimbabwe supplier-listed finger millet with distinct flowering and maturity estimates.
status: draft
sources:
- id: k2-zuva
  title: K2 Zimbabwe — Finger Millet Zuva; publication date unspecified
  resource: https://k2.co.zw/shop/millet/finger-millet-zuva/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: K2 Zimbabwe lists Zuva as a finger-millet variety with light-brown seed.
    applicability:
      conditions: Supplier catalog description inspected 2026-12-31; not seed-lot authentication or inventory confirmation.
    evidence:
    - source_id: k2-zuva
      relation: supports
      locator: Product title and Light brown seed colour bullet
  - id: flowering
    kind: descriptive
    statement: K2 gives an average of 77 days to flowering for Zuva.
    applicability:
      conditions: Supplier estimate; starting event, location, season and trial design unspecified.
    evidence:
    - source_id: k2-zuva
      relation: supports
      locator: Average days to flowering bullet
    quantity:
      property: reported_average_days_to_flowering
      unit: day
      value: 77
      basis: Supplier flowering estimate; starting event not defined, and not a harvest endpoint.
  - id: maturity
    kind: descriptive
    statement: K2 separately gives an average of 140 days to maturity.
    applicability:
      conditions: Supplier estimate; starting event, maturity criterion and trial conditions unspecified.
    evidence:
    - source_id: k2-zuva
      relation: supports
      locator: Average days to maturity bullet
    quantity:
      property: reported_average_days_to_maturity
      unit: day
      value: 140
      basis: Supplier maturity estimate; not a guaranteed duration from sowing or a storage-moisture result.
  relations:
  - predicate: cultivar_of
    target: /crops/finger-millet.md
---

# Zuva finger millet

<a id="identity"></a>
K2 Zimbabwe lists Zuva as a finger-millet variety with light-brown seed.[^k2-zuva]

This entry is a named-material option within [finger millet](../crops/finger-millet.md). Obtain a labeled grain-purpose lot and retain its origin, treatment and germination information. Seed color alone does not authenticate a cultivar. Confirm availability and local suitability directly before planning around this listing.

<a id="flowering"></a>
K2 gives an average of 77 days to flowering for Zuva.[^k2-zuva]

<a id="maturity"></a>
K2 separately gives an average of 140 days to maturity.[^k2-zuva]

## Planning and remaining decisions

Flowering is not maturity. Neither estimate defines whether counting starts at sowing or emergence, and the page gives no environment or maturity test. Do not subtract the two values to invent a tested grain-filling interval or turn either into a guaranteed harvest date. Ask for regional trial results and the timing definitions before fitting the crop into an available season.

| Decision | Owner and remaining input |
| --- | --- |
| Establish | [Zimbabwe row evidence and depth conflict](../procedures/plant-finger-millet.md#zimbabwe-layout); obtain Zuva-specific seed-lot directions before sowing. |
| Maintain | [Care and blast investigation](../procedures/care-for-finger-millet.md); general regional guidance does not establish Zuva's resistance. |
| Harvest | [Head readiness and handling](../procedures/harvest-finger-millet.md); distinguish an observed endpoint from a catalog average. |
| Store / use | Calibrated food drying, storage acceptance and locally attributed preparation remain separate research tasks. |

The supplier page does not resolve planting depth, seed rate, irrigation, nutrient dose or local season. No yield guarantee, pest resistance, container or nutrient-solution performance is adopted. No trial or household outcome is recorded here.

[Source inspection](../sources/finger-millet-research.md#zuva-review).

[^k2-zuva]: [K2 Zimbabwe — Finger Millet Zuva](https://k2.co.zw/shop/millet/finger-millet-zuva/), product description; publication date unspecified, inspected 2026-12-31.

---
type: Procedure
title: Plant and care for yacon crown pieces in Peruvian field conditions
description: Peruvian field yacon; explicit synthesis of CIP/UNC 2003 crown/layout guidance and INIA 2019
  placement/care, not one tested combined protocol.
status: draft
sources:
- id: cip-yacon2003
  title: 'Seminario, Valderrama and Manrique — El yacón: fundamentos (2003)'
  resource: https://cipotato.org/wp-content/uploads/2014/07/Yacon_Fundamentos_password.pdf
- id: inia-yacon2019
  title: INIA — Manual de manejo agronómico del yacón (2019)
  resource: https://repositorio.inia.gob.pe/bitstreams/9cdf6af6-5958-4183-8dee-0296eebeec2f/download
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pieces
    kind: recommendation
    statement: Divide crowns into roughly 60–80 g pieces with a minimum of 3–4 buds.
    applicability:
      conditions: Peruvian field yacon; explicit synthesis of CIP/UNC 2003 crown/layout guidance and INIA
        2019 placement/care, not one tested combined protocol.
    evidence:
    - source_id: cip-yacon2003
      relation: supports
      locator: Printed p.33, section 7.1.1
    quantity:
      property: crown_piece_mass
      unit: g
      min: 60
      max: 80
      basis: Approximate fresh crown piece; source minimum bud wording retained in statement.
  - id: site
    kind: recommendation
    statement: Use deep, loose, well-drained loamy soil containing organic matter.
    applicability:
      conditions: Peruvian field yacon; explicit synthesis of CIP/UNC 2003 crown/layout guidance and INIA
        2019 placement/care, not one tested combined protocol.
    evidence:
    - source_id: cip-yacon2003
      relation: supports
      locator: Printed p.34, section 7.2
  - id: spacing
    kind: recommendation
    statement: Space plants 0.50–0.70 m apart, with 0.8–1.0 m between furrows.
    applicability:
      conditions: Peruvian field yacon; explicit synthesis of CIP/UNC 2003 crown/layout guidance and INIA
        2019 placement/care, not one tested combined protocol.
    evidence:
    - source_id: cip-yacon2003
      relation: supports
      locator: Printed p.34, section 7.2
    quantity:
      property: within_row_spacing
      unit: m
      min: 0.5
      max: 0.7
      basis: Between plants; furrow interval 0.8–1.0 m in statement.
  - id: one
    kind: recommendation
    statement: Place one propagule at each planting station.
    applicability:
      conditions: Peruvian field yacon; explicit synthesis of CIP/UNC 2003 crown/layout guidance and INIA
        2019 placement/care, not one tested combined protocol.
    evidence:
    - source_id: cip-yacon2003
      relation: supports
      locator: Printed pp.34 and 36, section 7.2 across figure page
  - id: place
    kind: recommendation
    statement: In moist soil at field capacity, plant crown pieces buds upward on the ridge and cover
      with soil.
    applicability:
      conditions: Peruvian field yacon; explicit synthesis of CIP/UNC 2003 crown/layout guidance and INIA
        2019 placement/care, not one tested combined protocol.
    evidence:
    - source_id: inia-yacon2019
      relation: supports
      locator: Printed p.13, section 7.3
  - id: weed
    kind: recommendation
    statement: First weed 30–45 days after planting; weed again when weeds return, and earth up after
      the first weeding.
    applicability:
      conditions: Peruvian field yacon; explicit synthesis of CIP/UNC 2003 crown/layout guidance and INIA
        2019 placement/care, not one tested combined protocol.
    evidence:
    - source_id: inia-yacon2019
      relation: supports
      locator: Printed p.14, section 9
    quantity:
      property: first_weeding_interval
      unit: day
      min: 30
      max: 45
      basis: After planting, regional source schedule; later pass driven by weed return.
  - id: water
    kind: recommendation
    statement: Irrigate lightly and frequently, avoiding waterlogging, especially during root filling
      and maturation.
    applicability:
      conditions: Peruvian field yacon; explicit synthesis of CIP/UNC 2003 crown/layout guidance and INIA
        2019 placement/care, not one tested combined protocol.
    evidence:
    - source_id: inia-yacon2019
      relation: supports
      locator: Printed p.15, section 11
  - id: soil-test
    kind: recommendation
    statement: Use soil analysis to guide fertilization.
    applicability:
      conditions: Peruvian field yacon; explicit synthesis of CIP/UNC 2003 crown/layout guidance and INIA
        2019 placement/care, not one tested combined protocol.
    evidence:
    - source_id: inia-yacon2019
      relation: supports
      locator: Printed p.15, section 10, final sentence
  relations:
  - predicate: applies_to
    target: /crops/yacon.md
---

# Plant and care for yacon crown pieces in Peruvian field conditions


## Scope and prerequisites

Use identified [yacon](../crops/yacon.md) crowns with visible buds, a cutting tool and scale, a prepared field, irrigation access and a locally interpreted soil test. Obtain planting-stock handling and hygiene advice before dividing crowns. Neither inspected guide specifies the starting bleach concentration sufficiently to reproduce its disinfection treatment; no bleach or ash treatment is prescribed here.

Select the local planting season with the grower or regional adviser, based on rainfall, irrigation and available stock. The source calendars are Peruvian examples, not dates for every hemisphere. This route combines explicitly labeled passages from two related guides. It is not an independent trial or complete container method.

## Establish and maintain

<a id="pieces"></a>
Divide crowns into roughly 60–80 g pieces with a minimum of 3–4 buds.[^cip-yacon2003]

<a id="site"></a>
Use deep, loose, well-drained loamy soil containing organic matter.[^cip-yacon2003]

<a id="spacing"></a>
Space plants 0.50–0.70 m apart, with 0.8–1.0 m between furrows.[^cip-yacon2003]

<a id="one"></a>
Place one propagule at each planting station.[^cip-yacon2003]

<a id="place"></a>
In moist soil at field capacity, plant crown pieces buds upward on the ridge and cover with soil.[^inia-yacon2019]

<a id="weed"></a>
First weed 30–45 days after planting; weed again when weeds return, and earth up after the first weeding.[^inia-yacon2019]

<a id="water"></a>
Irrigate lightly and frequently, avoiding waterlogging, especially during root filling and maturation.[^inia-yacon2019]

<a id="soil-test"></a>
Use soil analysis to guide fertilization.[^inia-yacon2019]

The source describes the bud minimum as a range; choosing pieces retaining four or more visible buds is a conservative editorial implementation, not a separately tested threshold. Numeric soil-cover depth remains unresolved: obtain a stock- and soil-specific instruction before field execution. Ridge height and furrow depth are not substitutes for cover over the crown piece.

## Differences to retain

The older guide's crown-mass lower bound differs from INIA's later range; this route uses the older specification without averaging. Weeding here follows the later manual's earlier first pass. The older guide schedules its first pass later and explicitly lacks experimental evidence of earthing-up effects on yield/cost. Do not present that operation as a proven yield increase.

## Observe and follow up

Editorial record: retain accession/cultivar, propagule mass and visible buds, chosen spacing, actual cover depth, planting date, rain/irrigation and amendments. Distinguish delayed emergence from pieces with visible decay; review cover and wetness before attributing every missing shoot to disease. For patchy decline or suspected root damage, seek local diagnosis and inspect drainage rather than applying an unverified pesticide recipe.

Observe weed return and moisture during establishment; adjust attention to actual conditions rather than assuming a source calendar guarantees canopy closure. The soil-test requirement does not itself supply a fertilizer rate. Record the product, analysis and local recommendation once obtained.

Use the [Peruvian harvest task](harvest-yacon-andes.md) for mature storage-root lifting. Keep propagation crowns and edible roots identified separately. [Source review](../sources/yacon-research.md) · [Separate maritime route](grow-yacon-maritime.md).


[^cip-yacon2003]: [Seminario, Valderrama and Manrique — El yacón: fundamentos (2003)](https://cipotato.org/wp-content/uploads/2014/07/Yacon_Fundamentos_password.pdf).
[^inia-yacon2019]: [INIA — Manual de manejo agronómico del yacón (2019)](https://repositorio.inia.gob.pe/bitstreams/9cdf6af6-5958-4183-8dee-0296eebeec2f/download).

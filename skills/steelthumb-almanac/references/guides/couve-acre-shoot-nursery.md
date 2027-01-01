---
type: Guide
title: Interpret couve shoot propagation in Rio Branco
description: Experimental shoot selection, covered rooting and post-transplant transition, with operational
  gaps.
status: draft
sources:
- id: moura-couve2018
  title: Kelceane de Souza Azevedo Moura — Crescimento e produtividade da couve de folhas em sistema slab
    com diferentes substratos; UFAC doctoral thesis, 2018
  resource: https://www2.ufac.br/ppga/menu/dissertacoes/teses/2018/kelceane-moura.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: context
    kind: descriptive
    statement: Moura’s experiment ran in Rio Branco, Acre, from August to December 2016, using material
      identified as couve manteiga.
    applicability:
      conditions: Rio Branco 2016 couve manteiga experimental nursery and transition to outdoor substrate
        slabs; unnamed clone, not all collards or a validated home propagation protocol.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 38, Material e métodos
  - id: shoots
    kind: descriptive
    statement: Side shoots 4–5 cm tall, with two “folíolos,” were collected from the basal third of pest-
      and disease-free mother plants.
    applicability:
      conditions: Rio Branco 2016 couve manteiga experimental nursery and transition to outdoor substrate
        slabs; unnamed clone, not all collards or a validated home propagation protocol.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 41, section 3.3, first paragraph
    quantity:
      property: collected_shoot_height
      min: 4
      max: 5
      unit: cm
      basis: Height at collection; source also specifies two folíolos, retained without redefining the
        leaf stage.
  - id: medium
    kind: descriptive
    statement: The shoots rooted in beds of expanded vermiculite.
    applicability:
      conditions: Rio Branco 2016 couve manteiga experimental nursery and transition to outdoor substrate
        slabs; unnamed clone, not all collards or a validated home propagation protocol.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 41, section 3.3, second paragraph
  - id: cover
    kind: descriptive
    statement: The nursery greenhouse had transparent 150 μm polyethylene and monofilament screening described
      as providing 50% luminosity.
    applicability:
      conditions: Rio Branco 2016 couve manteiga experimental nursery and transition to outdoor substrate
        slabs; unnamed clone, not all collards or a validated home propagation protocol.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 41, section 3.3, second paragraph
    quantity:
      property: nursery_cover_film_thickness
      value: 150
      unit: μm
      basis: Transparent polyethylene; screen described as 50% luminosity, not a measured canopy light
        target.
  - id: duration
    kind: descriptive
    statement: The nursery period lasted 40 days, by which time plants were 15–20 cm tall.
    applicability:
      conditions: Rio Branco 2016 couve manteiga experimental nursery and transition to outdoor substrate
        slabs; unnamed clone, not all collards or a validated home propagation protocol.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 41, section 3.3, second paragraph
    quantity:
      property: reported_nursery_duration
      value: 40
      unit: day
      basis: Reported period for this nursery material to reach 15–20 cm; not first-root emergence or
        a guaranteed transplant date.
  - id: selection
    kind: descriptive
    statement: Transplants selected for the slabs were well formed, rooted and free of pests and diseases.
    applicability:
      conditions: Rio Branco 2016 couve manteiga experimental nursery and transition to outdoor substrate
        slabs; unnamed clone, not all collards or a validated home propagation protocol.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 41, section 3.3, third paragraph
  - id: transition
    kind: descriptive
    statement: After transplanting, plants remained under screening described as 50% luminosity for 15
      days.
    applicability:
      conditions: Rio Branco 2016 couve manteiga experimental nursery and transition to outdoor substrate
        slabs; unnamed clone, not all collards or a validated home propagation protocol.
    evidence:
    - source_id: moura-couve2018
      relation: supports
      locator: Printed p. 41, section 3.3, third paragraph
    quantity:
      property: post_transplant_screen_period
      value: 15
      unit: day
      basis: After transplanting into the study slabs; screen wording retained, not an independently calibrated
        radiation dose.
---

# Interpret the Rio Branco couve shoot nursery

Use this reference to compare vegetative propagation methods for [collards and Brazilian couve](../crops/collard.md). It documents a nursery used before an outdoor substrate experiment; it is not a complete household cutting protocol. Retain the mother-plant identity and actual site conditions before adapting it.

## Material and starting stage

<a id="context"></a>
Moura’s experiment ran in Rio Branco, Acre, from August to December 2016, using material identified as couve manteiga.[^moura-couve2018]

<a id="shoots"></a>
Side shoots 4–5 cm tall, with two “folíolos,” were collected from the basal third of pest- and disease-free mother plants.[^moura-couve2018]

The named material does not establish a registered cultivar or clone equivalent to a purchased plant. The source term “folíolos” is retained because its leaf-stage meaning is not illustrated or operationally defined here. Do not silently translate it into two pairs of true leaves, cotyledons, or a trimming instruction. Obtain a practical demonstration of shoot selection and removal from the relevant grower before cutting stock.

## Nursery environment and progression

<a id="medium"></a>
The shoots rooted in beds of expanded vermiculite.[^moura-couve2018]

<a id="cover"></a>
The nursery greenhouse had transparent 150 μm polyethylene and monofilament screening described as providing 50% luminosity.[^moura-couve2018]

<a id="duration"></a>
The nursery period lasted 40 days, by which time plants were 15–20 cm tall.[^moura-couve2018]

Screen percentage is a source description, not a measured PPFD, daily light integral or guarantee that another greenhouse has the same environment. The period and resulting height describe this nursery sequence; neither identifies the first day roots formed or proves every shoot succeeded.

Before attempting this method, resolve bed depth, shoot spacing and insertion depth, cutting/tool preparation, material grade, nursery water/feed management and environmental monitoring. The later slab fertigation schedule is a different phase and is not assigned to this nursery. Likewise, the [IAC container dimensions and medium](couve-brazil.md#shoot-container) belong to a separate method; they do not fill the absent dimensions here.

## Transplant handoff

<a id="selection"></a>
Transplants selected for the slabs were well formed, rooted and free of pests and diseases.[^moura-couve2018]

<a id="transition"></a>
After transplanting, plants remained under screening described as 50% luminosity for 15 days.[^moura-couve2018]

Rooted and well formed are qualitative criteria; the passage gives no root-length threshold or removal demonstration. Obtain a matched readiness and lifting method rather than using height or elapsed days alone. The study's subsequent outdoor substrate slabs are not the [São Paulo soil-field route](../procedures/grow-couve-sao-paulo.md). Neither planting design is substituted for the other.

Editorial investigation: if shoots wilt or collapse, compare rooting-stage records, actual medium moisture/drainage, cover exposure and visible stem lesions before changing several inputs. Separate apparent dryness from persistent wetness; obtain nursery assessment for continuing collapse rather than assuming a fertilizer shortage. Record each adjustment and subsequent root/leaf condition separately. This is an observation sequence, not a diagnosis or a tested rescue treatment.

The [seed-grown nursery](../procedures/raise-couve-seedlings.md) remains a different propagation branch. Cutting technique, sanitation, irrigation, feeding and regional transfer still need evidence before this experimental reference becomes an executable nursery task. [Inspection scope and next sources](../sources/couve-acre-research.md).

[^moura-couve2018]: [Kelceane de Souza Azevedo Moura — Crescimento e produtividade da couve de folhas em sistema slab com diferentes substratos; UFAC doctoral thesis, 2018](https://www2.ufac.br/ppga/menu/dissertacoes/teses/2018/kelceane-moura.pdf).

[Support and harvest measurements after transplanting](couve-acre-harvest-measures.md) have a separate study-method reference. This does not close the nursery's operating gaps or turn the experimental evaluation calendar into a harvest recommendation.

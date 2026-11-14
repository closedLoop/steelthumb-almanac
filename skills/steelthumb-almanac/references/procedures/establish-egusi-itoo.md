---
type: Procedure
title: Establish supported egusi-itoo vines
description: A disclosed combination of regional trial placement and species-specific support guidance.
status: draft
sources:
- id: koffi-itoo
  title: Koffi et al. (2008) — Morphological and allozyme variation in a collection of Cucumeropsis mannii
    from Côte d’Ivoire
  resource: https://orbi.uliege.be/bitstream/2268/34218/1/Koffi%2C%202008.PDF
- id: prota-itoo
  title: Egunjobi and Adebisi (2004) — Cucumeropsis mannii, PROTA
  resource: https://plantuse.plantnet.org/en/Cucumeropsis_mannii_(PROTA)
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: trial-depth
    kind: descriptive
    statement: The Manfla study planted in holes 3 cm deep.
    applicability:
      conditions: Manfla, central Côte d’Ivoire, May–November 2005 morphology study; methodological example,
        not a spacing/depth optimization trial.
    evidence:
    - source_id: koffi-itoo
      relation: supports
      locator: PDF printed page 779, section 2.2.1
    quantity:
      property: sowing_depth
      unit: cm
      value: 3
      basis: Reported trial planting-hole depth, not an optimized general recommendation.
  - id: trial-grid
    kind: descriptive
    statement: The Manfla study used 4 m between and within planting rows.
    applicability:
      conditions: Manfla, central Côte d’Ivoire, May–November 2005 morphology study; methodological example,
        not a spacing/depth optimization trial.
    evidence:
    - source_id: koffi-itoo
      relation: supports
      locator: PDF printed page 779, section 2.2.1
    quantity:
      property: station_spacing
      unit: m
      value: 4
      basis: Both dimensions of trial station grid.
  - id: seed-count
    kind: recommendation
    statement: PROTA describes sowing 3–4 seeds per hole at the start of the rainy season.
    applicability:
      conditions: West/Central African seed-purpose egusi-itoo, historically Cucumeropsis mannii; not
        Citrullus egusi.
    evidence:
    - source_id: prota-itoo
      relation: supports
      locator: Propagation and planting
    quantity:
      property: seeds_per_station
      unit: seed
      min: 3
      max: 4
      basis: Initial sowing count; retained count not supplied.
  - id: support
    kind: recommendation
    statement: Provide stakes or a strong trellis at least 1 m tall for egusi-itoo.
    applicability:
      conditions: West/Central African seed-purpose egusi-itoo, historically Cucumeropsis mannii; not
        Citrullus egusi.
    evidence:
    - source_id: prota-itoo
      relation: supports
      locator: Propagation and planting
    quantity:
      property: minimum_trellis_height
      unit: m
      value: 1
      basis: Source minimum; does not size posts, anchors, load capacity or total vine space.
  relations:
  - predicate: applies_to
    target: /crops/egusi-itoo.md
---

# Establish supported egusi-itoo vines

Prerequisites: confirmed seed-purpose identity, locally suitable season, adequate ground space, and a support design appropriate to the expected vines and fruit. Resolve local soil preparation, exposure, water and nutrient inputs before planting. The initial route is a ground plot with climbing support.

<a id="trial-depth"></a>
The Manfla study planted in holes 3 cm deep.[^koffi-itoo]

<a id="trial-grid"></a>
The Manfla study used 4 m between and within planting rows.[^koffi-itoo]

<a id="seed-count"></a>
PROTA describes sowing 3–4 seeds per hole at the start of the rainy season.[^prota-itoo]

<a id="support"></a>
Provide stakes or a strong trellis at least 1 m tall for egusi-itoo.[^prota-itoo]

Editorial establishment plan: mark the study's station grid where space allows, erect the selected supports, place the PROTA seed count at the study depth, cover and label the lot/date. This combines two sources; it is not a replication of either source's full protocol. Observe emergence and guide established vines toward supports. The Manfla researchers used trellises, but did not test the PROTA minimum height as a treatment.

Do not substitute the Citrullus egusi grid or a supplier's uncertain-species directions. The retained seedling count, thinning stage, support dimensions/load, local calendar and irrigation/fertilizer amounts remain unresolved. Trial non-use of irrigation or fertilizer describes that site and season; it does not establish zero requirements elsewhere. Record actual establishment conditions and consult the [care checks](care-for-egusi-itoo.md) for missing or declining plants. [Crop hub](../crops/egusi-itoo.md).


[^koffi-itoo]: [Koffi et al. (2008) — Morphological and allozyme variation in a collection of Cucumeropsis mannii from Côte d’Ivoire](https://orbi.uliege.be/bitstream/2268/34218/1/Koffi%2C%202008.PDF).
[^prota-itoo]: [Egunjobi and Adebisi (2004) — Cucumeropsis mannii, PROTA](https://plantuse.plantnet.org/en/Cucumeropsis_mannii_(PROTA)).

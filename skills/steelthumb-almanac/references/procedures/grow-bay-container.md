---
type: Procedure
title: Grow bay in a container
description: Purchased-plant establishment, moisture, renewal and winter planning.
status: draft
sources:
- id: illinois-bay
  title: Illinois Extension — Bay Laurel; date unspecified
  resource: https://extension.illinois.edu/herbs/bay-laurel
- id: rhs-bay
  title: RHS Advice Team — How to Grow Bay; date unspecified
  resource: https://www.rhs.org.uk/herbs/bay/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Illinois recommends starting bay with an established greenhouse plant because seed germination
      is slow and poor and cuttings are difficult to root.
    applicability:
      conditions: Illinois home-growing material selection.
    evidence:
    - source_id: illinois-bay
      relation: supports
      locator: 'Growing: Tender Perennial'
  - id: pot
    kind: recommendation
    statement: Choose a pot slightly larger than the nursery container and use loam-based compost such
      as peat-free John Innes No 2 or No 3.
    applicability:
      conditions: Purchased Laurus nobilis, RHS UK container guidance.
    evidence:
    - source_id: rhs-bay
      relation: supports
      locator: Planting in containers
  - id: site
    kind: recommendation
    statement: Give bay a warm, sheltered site in full sun or light shade.
    applicability:
      conditions: Purchased Laurus nobilis, RHS UK container guidance.
    evidence:
    - source_id: rhs-bay
      relation: supports
      locator: Planting, opening sentence
  - id: water
    kind: recommendation
    statement: In the Illinois outdoor-container route, water when the medium starts drying and avoid
      keeping it excessively wet.
    applicability:
      conditions: Illinois bay container guidance.
    evidence:
    - source_id: illinois-bay
      relation: supports
      locator: Outside, watering bullets
  - id: feed
    kind: recommendation
    statement: Illinois recommends general-purpose liquid fertilizer about every two weeks during the
      growing season.
    applicability:
      conditions: Illinois bay container guidance; product dilution not specified.
    evidence:
    - source_id: illinois-bay
      relation: supports
      locator: Outside, final bullet
    quantity:
      property: approximate_feeding_interval
      unit: weeks
      value: 2
      basis: Growing-season interval only; not a dose.
  - id: winter
    kind: recommendation
    statement: In Illinois, move bay indoors before frost, provide the brightest available position, avoid
      overwatering and greatly reduce feeding.
    applicability:
      conditions: Illinois indoor winter branch; not a universal frost threshold.
    evidence:
    - source_id: illinois-bay
      relation: supports
      locator: Move Inside
  - id: repot
    kind: recommendation
    statement: RHS recommends repotting container bay every two or three years into a slightly larger
      pot with fresh peat-free soil-based compost.
    applicability:
      conditions: Purchased Laurus nobilis, RHS UK container guidance.
    evidence:
    - source_id: rhs-bay
      relation: supports
      locator: Repotting
    quantity:
      property: repotting_interval
      unit: years
      min: 2
      max: 3
      basis: RHS routine interval; large permanent containers need separate root-pruning guidance.
  - id: decline
    kind: descriptive
    statement: Spotted or yellowing bay leaves may signal overly damp roots or a need to repot; also inspect
      for bay suckers and scale insects.
    applicability:
      conditions: Purchased Laurus nobilis, RHS UK container guidance.
    evidence:
    - source_id: rhs-bay
      relation: supports
      locator: Problem Solving, final paragraph
  relations:
  - predicate: applies_to
    target: /crops/bay-laurel.md
---

# Grow bay in a container

Use labeled [culinary bay](../crops/bay-laurel.md), a container with drainage holes, suitable medium and access to the winter location before planting. The pot/media route below is UK guidance; the water/feed/indoor branch is Illinois guidance. Their combination is an editorial home-container adaptation, not a trial result.

<a id="stock"></a>
Illinois recommends starting bay with an established greenhouse plant because seed germination is slow and poor and cuttings are difficult to root.[^illinois-bay]

<a id="pot"></a>
Choose a pot slightly larger than the nursery container and use loam-based compost such as peat-free John Innes No 2 or No 3.[^rhs-bay]

<a id="site"></a>
Give bay a warm, sheltered site in full sun or light shade.[^rhs-bay]

Editorial planting: transfer one plant with its root ball intact at its previous soil level, settle medium around it and allow excess water to drain. Plant count/depth are implementation choices, not numerical source settings. A slightly larger pot is relative to the actual purchased root ball; do not interpret it as a permanent mature-tree volume.

<a id="water"></a>
In the Illinois outdoor-container route, water when the medium starts drying and avoid keeping it excessively wet.[^illinois-bay]

<a id="feed"></a>
Illinois recommends general-purpose liquid fertilizer about every two weeks during the growing season.[^illinois-bay]

<a id="winter"></a>
In Illinois, move bay indoors before frost, provide the brightest available position, avoid overwatering and greatly reduce feeding.[^illinois-bay]

<a id="repot"></a>
RHS recommends repotting container bay every two or three years into a slightly larger pot with fresh peat-free soil-based compost.[^rhs-bay]

For fertilizer, obtain the current product's dilution appropriate to an edible container crop and account for nutrients already present in the medium. Neither the dose nor reduced winter interval is established here. Before returning an indoor plant outdoors, use [gradual acclimation](harden-indoor-raised-plants.md) with local weather and crop checks. This general method adds another disclosed regional adaptation.

UK outdoor protection advice does not prove survival of an exposed Illinois, Ontario or Swedish pot. Select a local winter plan before cold arrives. Large specimens that cannot be moved or potted up require a separate protection/root-pruning plan; do not cut roots using this task alone.

## Investigate decline

<a id="decline"></a>
Spotted or yellowing bay leaves may signal overly damp roots or a need to repot; also inspect for bay suckers and scale insects.[^rhs-bay]

Editorial follow-up: compare moisture and drainage, inspect the root ball for crowding when accessible, and distinguish visible insects from unexplained leaf discoloration. Correct the identified moisture/container issue, record later growth, and obtain local diagnosis for persistent decline. Yellow leaves alone do not justify extra fertilizer or pesticide treatment. For curled leaf margins, use the [bay-sucker investigation](investigate-bay-sucker.md); scale identification and other treatment originals remain to be researched.

Use [leaf harvest](harvest-bay-leaves.md) when suitable foliage is present. [Sources](../sources/bay-laurel-research.md).


[^illinois-bay]: [Illinois Extension — Bay Laurel; date unspecified](https://extension.illinois.edu/herbs/bay-laurel).
[^rhs-bay]: [RHS Advice Team — How to Grow Bay; date unspecified](https://www.rhs.org.uk/herbs/bay/grow-your-own).

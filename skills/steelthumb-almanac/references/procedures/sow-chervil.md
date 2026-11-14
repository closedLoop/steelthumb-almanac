---
type: Procedure
title: Sow chervil
description: Select and retain a source-specific sowing method for leaf chervil.
status: draft
sources:
- id: rhs-chervil
  title: RHS Advice Team — How to grow chervil
  resource: https://www.rhs.org.uk/herbs/chervil/grow-your-own
- id: johnny-chervil
  title: Johnny’s Selected Seeds — Fine Curled chervil, growing information
  resource: https://www.johnnyseeds.com/herbs/chervil/fine-curled-organic-chervil-seed-3523G.11.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: uk-bed
    kind: recommendation
    statement: In the UK, sow April–August in light shade, about 1 cm deep; space rows 30 cm apart and
      thin to 15 cm.
    applicability:
      conditions: RHS UK cultivated leaf chervil; regional seasonal guidance.
    evidence:
    - source_id: rhs-chervil
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: RHS approximate cover; row and final spacing retained in statement.
  - id: container
    kind: recommendation
    statement: Use a container at least 25 cm deep and wide, with peat-free multipurpose compost; sow
      thinly under about 1 cm of compost.
    applicability:
      conditions: RHS UK cultivated leaf chervil; regional seasonal guidance.
    evidence:
    - source_id: rhs-chervil
      relation: supports
      locator: Sowing in containers
    quantity:
      property: minimum_container_depth
      unit: cm
      value: 25
      basis: Minimum width is also 25 cm; not a volume or plant count.
  - id: supplier
    kind: recommendation
    statement: For Fine Curled, Johnny’s recommends early-spring direct sowing at 1–2 seeds per inch,
      barely covered for light; thin to 6 inches in rows at least 12 inches apart.
    applicability:
      conditions: Supplier Fine Curled instructions; distinct from RHS cover method.
    evidence:
    - source_id: johnny-chervil
      relation: supports
      locator: Growing Information — SOWING, direct seed
    quantity:
      property: linear_seed_rate
      unit: seed/in
      min: 1
      max: 2
      basis: Direct sowing before thinning; not final plant spacing.
  relations:
  - predicate: applies_to
    target: /crops/chervil.md
---

# Sow chervil

Have labeled seed, a prepared weed-free bed or a container, medium and water. Select one source method before sowing; the depth difference below is unresolved, not a unit conversion. For the UK bed, prepare a fine surface without stones or hard lumps as described in the source.

<a id="uk-bed"></a>
In the UK, sow April–August in light shade, about 1 cm deep; space rows 30 cm apart and thin to 15 cm.[^rhs-chervil]

<a id="container"></a>
Use a container at least 25 cm deep and wide, with peat-free multipurpose compost; sow thinly under about 1 cm of compost.[^rhs-chervil]

<a id="supplier"></a>
For Fine Curled, Johnny’s recommends early-spring direct sowing at 1–2 seeds per inch, barely covered for light; thin to 6 inches in rows at least 12 inches apart.[^johnny-chervil]

For a pot, applying the UK final spacing is an editorial layout adaptation; the source gives no tested plant count. Check the medium's nutrient provision and obtain product-specific feeding guidance before extending production beyond it. No universal fertilizer rate is inferred. Container geometry does not itself establish a fabric-bag trial.

After sowing use the [moisture guidance](care-for-chervil.md#water). Record source method, seed lot, cover and emergence. For poor emergence, review those inputs and surface moisture before resowing; no arbitrary depth average is proposed. Indoor module sowing and transplanting were inspected but need their own complete route if adopted. [Crop card](../crops/chervil.md).


[^rhs-chervil]: [RHS Advice Team — How to grow chervil](https://www.rhs.org.uk/herbs/chervil/grow-your-own).
[^johnny-chervil]: [Johnny’s Selected Seeds — Fine Curled chervil, growing information](https://www.johnnyseeds.com/herbs/chervil/fine-curled-organic-chervil-seed-3523G.11.html).

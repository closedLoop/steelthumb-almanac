---
type: Procedure
title: Plant a blackcurrant bush
description: Establish an ordinary bush in ground or a large container.
status: draft
sources:
- id: rhs-black
  title: RHS — How to grow blackcurrants
  resource: https://www.rhs.org.uk/fruit/blackcurrants/grow-your-own
- id: martat-currants
  title: Martat — Herukoiden kasvatus
  resource: https://www.martat.fi/puutarha/hyotykasvit/puutarhamarjat/herukoiden-kasvatus/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depth
    kind: recommendation
    statement: Plant ordinary bushes 5 cm deeper than their previous soil level.
    applicability:
      conditions: RHS UK guidance for ordinary multi-stemmed blackcurrant bushes, not standard-trained
        plants.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Planting in the ground
    quantity:
      property: additional_planting_depth
      unit: cm
      value: 5
      basis: Below previous nursery/rootball surface; not below root tips; standards excluded.
  - id: spacing
    kind: recommendation
    statement: Space UK bushes 1.5–1.8 m apart.
    applicability:
      conditions: RHS UK guidance for ordinary multi-stemmed blackcurrant bushes, not standard-trained
        plants.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Planting in the ground
    quantity:
      property: bush_spacing
      unit: m
      min: 1.5
      max: 1.8
      basis: Use wider spacing for vigorous cultivars.
  - id: pot
    kind: recommendation
    statement: Use a pot at least 45 cm wide and deep, with soil-based peat-free compost.
    applicability:
      conditions: RHS UK guidance for ordinary multi-stemmed blackcurrant bushes, not standard-trained
        plants.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Planting in a container
    quantity:
      property: minimum_container_dimension
      unit: cm
      value: 45
      basis: Both width and depth; not litres.
  - id: finland-depth
    kind: recommendation
    statement: Martat plants bushes 5–10 cm below their former pot level.
    applicability:
      conditions: Finnish home-garden advice for ordinary blackcurrant bushes; excludes standards and
        exposed pots.
    evidence:
    - source_id: martat-currants
      relation: supports
      locator: Istutus
    quantity:
      property: additional_planting_depth
      unit: cm
      min: 5
      max: 10
      basis: Relative to previous pot soil level, not root tips; raised relative to surrounding ground.
  - id: finland-spacing
    kind: recommendation
    statement: Martat spaces individual bushes about 2 m apart, or about 1 m in rows.
    applicability:
      conditions: Finnish home-garden advice for ordinary blackcurrant bushes; excludes standards and
        exposed pots.
    evidence:
    - source_id: martat-currants
      relation: supports
      locator: Istutus
    quantity:
      property: bush_spacing
      unit: m
      basis: Approximate individual-bush spacing; the separate 1 m within-row alternative is stated in
        prose. Interrow distance unspecified.
      value: 2
  relations:
  - predicate: applies_to
    target: /crops/blackcurrant.md
---

# Plant a blackcurrant bush

For Ontario sites near pines, first resolve the [white-pine site and cultivar question](../guides/blackcurrant-white-pine-site.md).

Choose a labeled bush such as [Ben Sarek](../cultivars/blackcurrant-ben-sarek.md), with local site and plant-health advice. The supported form is a multi-stemmed bush; standard-trained plants have different depth, staking and pruning decisions and are outside this procedure.

## UK ground and container branch

RHS favors sun and moisture-retentive, well-drained ground, avoiding late-frost sites. Plant while dormant when soil is workable, not frozen or very wet.[^rhs-black] Those are UK conditions, not an instruction to use UK calendar months worldwide.

<a id="depth"></a>
Plant ordinary bushes 5 cm deeper than their previous soil level.[^rhs-black]

<a id="spacing"></a>
Space UK bushes 1.5–1.8 m apart.[^rhs-black]

<a id="pot"></a>
Use a pot at least 45 cm wide and deep, with soil-based peat-free compost.[^rhs-black]

Work sequence: arrange the chosen bed or container, retain the previous soil-level mark, spread the roots in the planting hole, backfill, firm and water in.[^rhs-black] For the pot branch, use a draining container and retain watering access; applying the ordinary-bush depth to potting is an editorial interpretation of the general planting direction, not a separate pot-depth trial. One nursery bush per selected pot is the editorial layout used here.

Then follow [establishment pruning](prune-blackcurrant.md#initial) and [moisture checks](care-for-blackcurrant.md). Record cultivar, planting date, form, planting level and container dimensions. If water remains standing or the rootball dries while surrounding medium stays wet, inspect drainage and wetting before treating poor growth as a fertilizer deficiency.

RHS describes pots as a limited-duration option rather than permanent equivalent to the ground.[^rhs-black] Plan access to a bed or a locally supported replacement/repotting route. Exposed-pot frost protection for Ontario/Nordic conditions and fabric-bag transfer remain unfinished.


[^rhs-black]: [RHS — How to grow blackcurrants](https://www.rhs.org.uk/fruit/blackcurrants/grow-your-own).

## Finnish ground branch

Select labeled nursery material with local suitability advice; the [Mikael](../cultivars/blackcurrant-mikael.md) and [Marski](../cultivars/blackcurrant-marski.md) descriptions alone do not establish performance at your site. Choose this branch as a whole; do not add its depth to the UK depth.

Martat favors a sunny, sheltered but lightly aired site with loose, humus-rich soil; avoid standing water. Plant in moist spring or late autumn soil.[^martat-currants]

<a id="finland-depth"></a>
Martat plants bushes 5–10 cm below their former pot level.[^martat-currants]

<a id="finland-spacing"></a>
Martat spaces individual bushes about 2 m apart, or about 1 m in rows.[^martat-currants]

Water plant and hole, backfill and firm, leaving the planting mound above its surroundings. Mulch and maintain watering through establishment, approximately two months.[^martat-currants] Keep the original pot-level mark visible while measuring: deeper within a raised mound does not mean lowering the whole site into a basin. That distinction is an editorial explanation of the source's two reference levels.

Use the [Finnish initial cut](prune-blackcurrant.md#finland-initial), not the UK retained-bud branch. Record layout, original level and finished level. Check both rootball moisture and drainage if growth stalls; use [care investigations](care-for-blackcurrant.md) within their stated source regions. The source does not establish a cultivar-specific row width, amendment dose or exposed-container winter method; obtain those inputs locally before adopting a commercial row or pot layout. This branch covers establishing a nursery bush, not propagation from cuttings or complete Finnish production.

[Source inspection](../sources/blackcurrant-finnish-home-pruning-research.md).

[Blackcurrant crop](../crops/blackcurrant.md).

[^martat-currants]: [Martat — Herukoiden kasvatus](https://www.martat.fi/puutarha/hyotykasvit/puutarhamarjat/herukoiden-kasvatus/).

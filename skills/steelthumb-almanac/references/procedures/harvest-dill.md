---
type: Procedure
title: Harvest dill leaves, krondill or ripe seed
description: Separate physical picking and cutting tasks for three culinary purposes.
status: draft
sources:
- id: rhs-dill
  title: How to Grow Dill — RHS Advice Team
  resource: https://www.rhs.org.uk/herbs/dill/grow-your-own
- id: runabergs-dill
  title: Dill — Runåbergs fröer, sowing, spacing and harvest guidance
  resource: https://www.runabergsfroer.se/?sc=78
- id: usu-dill
  title: How to Grow Dill in Your Garden — Adam Oakley and Dan Drost, Utah State University Extension,
    March 2020
  resource: https://extension.usu.edu/yardandgarden/research/dill-in-the-garden
- id: nelson-como-85279
  title: Nelson Garden — Dill Como, article 85279, Swedish product directions
  resource: https://www.nelsongarden.se/produkter/dill-p-l60630
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: leaves
    kind: recommendation
    statement: Snip leaves lightly from young dill; leave at least one-third of the plant for continued
      growth.
    applicability:
      conditions: RHS UK home-garden dill guidance; outdoor soil or specified compost-filled container.
    evidence:
    - source_id: rhs-dill
      relation: supports
      locator: Harvesting
    quantity:
      property: minimum_retained_plant_fraction
      unit: fraction
      value: 0.3333333333333333
      basis: RHS repeated leaf harvest; not an experimentally optimized removal fraction.
  - id: krondill
    kind: recommendation
    statement: For culinary krondill, Runåbergs advises cutting the heads when flowering is almost finished.
    applicability:
      conditions: Runåbergs Swedish supplier directions; regional calendar requires local soil and season
        assessment.
    evidence:
    - source_id: runabergs-dill
      relation: supports
      locator: Skörd
  - id: seed
    kind: recommendation
    statement: Collect ripe seed when heads are brown and seeds loosen readily; hang cut mature heads
      upside down in a paper bag.
    applicability:
      conditions: USU Utah home-garden dill guidance; no controlled-environment trial implied.
    evidence:
    - source_id: usu-dill
      relation: supports
      locator: How to Harvest and Store Dill
  - id: swedish-leaf-stage
    kind: recommendation
    statement: Runåbergs advises harvesting leaves intended for drying or freezing before flowering.
    applicability:
      conditions: Runåbergs Swedish supplier directions; regional calendar requires local soil and season
        assessment.
    evidence:
    - source_id: runabergs-dill
      relation: supports
      locator: Skörd
  - id: utah-flavor-stage
    kind: descriptive
    statement: USU instead identifies the start of flowering as its preferred flavor stage for leaf harvest.
    applicability:
      conditions: USU Utah home-garden dill guidance; no controlled-environment trial implied.
    evidence:
    - source_id: usu-dill
      relation: supports
      locator: How to Harvest and Store Dill
  - id: como-heads
    kind: recommendation
    statement: For Como krondill, Nelson Garden specifies harvest at the end of flowering.
    applicability:
      conditions: Nelson Garden Swedish Como article 85279; supplier instructions, not all-Sweden field
        validation, a Mammuth synonym or seed-tape depth.
    evidence:
    - source_id: nelson-como-85279
      relation: supports
      locator: Product description
  relations:
  - predicate: applies_to
    target: /crops/dill.md
---
# Harvest dill leaves, krondill or ripe seed


Have a correctly labeled crop, scissors and a collection vessel; use a paper bag for the ripe-seed branch. Mark plants reserved for heads or seed so routine [leaf care](care-for-dill.md) does not remove their flower stems.

<a id="leaves"></a>
Snip leaves lightly from young dill; leave at least one-third of the plant for continued growth.[^rhs-dill]

<a id="krondill"></a>
For culinary krondill, Runåbergs advises cutting the heads when flowering is almost finished.[^runabergs-dill]

<a id="seed"></a>
Collect ripe seed when heads are brown and seeds loosen readily; hang cut mature heads upside down in a paper bag.[^usu-dill]

<a id="swedish-leaf-stage"></a>
Runåbergs advises harvesting leaves intended for drying or freezing before flowering.[^runabergs-dill]

<a id="utah-flavor-stage"></a>
USU instead identifies the start of flowering as its preferred flavor stage for leaf harvest.[^usu-dill]

## Como culinary heads

<a id="como-heads"></a>
For Como krondill, Nelson Garden specifies harvest at the end of flowering.[^nelson-como-85279]

Use the existing head-cutting task above with [Como’s sowing plan](plant-dill.md#como-season). This named stage is not the brown, loose-seed endpoint. Reserve head plants from leaf-oriented flower-stem removal; it does not establish a safe pickling process.

## Choose the endpoint and record it

The two leaf-stage recommendations have different purposes and remain alternatives; there is no taste trial here establishing one universal optimum. Editorial record: note cultivar, leaf tenderness, flowering stage and intended use. For immediate leaves, use the light-cutting branch; for Swedish culinary heads, cut at the head-stage cue; for ripe spice seed, wait for the separate seed cue. These stages must not share a single “days to maturity” field.

Inspect remaining leaf plants for new usable growth and follow the [replacement-sowing route](plant-dill.md) as needed. Record whether a removed head was nearly finished flowering or already brown with loose seed; a head intended as krondill is not automatically ripe seed for sowing.

The seed step ends at collection. Final drying conditions, moisture endpoints, storage duration, seed germination quality, freezing and safe pickling recipes remain separate research tasks. Neither culinary-use history nor a bagged seedhead validates preservation. No yield per plant or repeated-cut count is established.

[Crop](../crops/dill.md) · [Source review](../sources/dill-research.md).


[^rhs-dill]: [How to Grow Dill — RHS Advice Team](https://www.rhs.org.uk/herbs/dill/grow-your-own).
[^runabergs-dill]: [Dill — Runåbergs fröer, sowing, spacing and harvest guidance](https://www.runabergsfroer.se/?sc=78).
[^usu-dill]: [How to Grow Dill in Your Garden — Adam Oakley and Dan Drost, Utah State University Extension, March 2020](https://extension.usu.edu/yardandgarden/research/dill-in-the-garden).

[^nelson-como-85279]: [Nelson Garden — Dill Como, article 85279, Swedish product directions](https://www.nelsongarden.se/produkter/dill-p-l60630).

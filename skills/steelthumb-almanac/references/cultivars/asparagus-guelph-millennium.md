---
type: Cultivar
title: Guelph Millennium asparagus
description: Named Canadian hybrid identity with cold-climate breeding context and a supplier nursery
  reference.
status: draft
sources:
- id: cfia-millennium
  title: CFIA — Guelph Millennium variety description (modified 2023-09-18)
  resource: https://active.inspection.gc.ca/english/plaveg/pbrpov/cropreport/asp/app00002484e.shtml
- id: guelph-millennium2019
  title: University of Guelph Research Innovation — Stalk Market Success (2019-10-09)
  resource: https://www.uoguelph.ca/research/innovation/news/2019/10/stalk-market-success
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: CFIA identifies Guelph Millennium as an Asparagus officinalis hybrid bred by David Wolyn
      at the University of Guelph from female clone G24 and supermale clone G305.
    applicability:
      conditions: Guelph Millennium, Asparagus officinalis; CFIA variety identity and University of Guelph
        breeding context, not a cold-survival guarantee.
    evidence:
    - source_id: cfia-millennium
      relation: supports
      locator: Denomination, Botanical Name, Breeder; Origin & Breeding History
  - id: sex
    kind: descriptive
    statement: The CFIA description records male flowers both with and without styles.
    applicability:
      conditions: Guelph Millennium, Asparagus officinalis; CFIA variety identity and University of Guelph
        breeding context, not a cold-survival guarantee.
    evidence:
    - source_id: cfia-millennium
      relation: supports
      locator: Variety Description — Description
  - id: climate-context
    kind: descriptive
    statement: The University of Guelph describes Millennium as a result of breeding for cold northern
      climates.
    applicability:
      conditions: Guelph Millennium, Asparagus officinalis; CFIA variety identity and University of Guelph
        breeding context, not a cold-survival guarantee.
    evidence:
    - source_id: guelph-millennium2019
      relation: supports
      locator: Opening paragraph and following Millennium sentence
  relations:
  - predicate: cultivar_of
    target: /crops/asparagus.md
---

# Guelph Millennium asparagus

<a id="identity"></a>
CFIA identifies Guelph Millennium as an Asparagus officinalis hybrid bred by David Wolyn at the University of Guelph from female clone G24 and supermale clone G305.[^cfia-millennium]

<a id="sex"></a>
The CFIA description records male flowers both with and without styles.[^cfia-millennium]

<a id="climate-context"></a>
The University of Guelph describes Millennium as a result of breeding for cold northern climates.[^guelph-millennium2019]

A named selection within [asparagus](../crops/asparagus.md). Keep the supplier lot and exact cultivar name with the planting record. [Johnny’s Millennium seed-start settings](../guides/asparagus-millennium-seed-start.md) provide a nursery branch; they do not validate every growing system or climate.

The [Minnesota crown procedure](../procedures/plant-asparagus-crowns.md) is a regional crop procedure, not a Millennium-specific trial. Use it only after checking local stock suitability and soil conditions. A named cultivar does not eliminate the [harvest age and vigor gates](../procedures/harvest-asparagus.md).

## Evidence boundaries

No minimum winter temperature, chill-hour requirement, tropical suitability or pot winter-survival threshold has been established here. The official description distinguishes the variety; its stem measurements are not a home-garden yield forecast. The supplier's comparative yield and disease-resistance statements have not been promoted into independently verified performance claims.

Next evidence: regional multi-year cultivar trials, seasonal acclimation methods and stock-specific overwintering instructions. [Source inspection and differences](../sources/asparagus-research.md#millennium).


[^cfia-millennium]: [CFIA — Guelph Millennium variety description (modified 2023-09-18)](https://active.inspection.gc.ca/english/plaveg/pbrpov/cropreport/asp/app00002484e.shtml).
[^guelph-millennium2019]: [University of Guelph Research Innovation — Stalk Market Success (2019-10-09)](https://www.uoguelph.ca/research/innovation/news/2019/10/stalk-market-success).

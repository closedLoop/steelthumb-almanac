---
type: Procedure
title: Harvest and clean quinoa seed
description: Physical harvest and initial cleaning, with food-storage boundaries.
status: draft
sources:
- id: wsu-quinoa-home
  title: 'Grains: Growing Quinoa in Home Gardens, FS258E — Julianne A. Kellogg and Kevin M. Murphy, WSU
    Extension, May 2017'
  resource: https://wpcdn.web.wsu.edu/wp-ecommerce/uploads/sites/2/product-3670-sku-FS258E.pdf
- id: usu-quinoa
  title: Quinoa for Utah — Kristine Buckland, Earl Creech, Jennifer Reeve, Grant Cardon and Mike Pace,
    USU Extension, December 2017
  resource: https://extension.usu.edu/crops/research/quinoa-in-utah
- id: inia-quinoa362
  title: El cultivo de la quínoa en Chile, Boletín INIA 362 — Iván Matus Tejos (ed.), INIA Rayentué, 2015;
    CIREN copy
  resource: https://bibliotecadigital.ciren.cl/server/api/core/bitstreams/0ba118b8-49c6-43c1-8568-60a1729e27b3/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: descriptive
    statement: Harvest when a fingernail barely dents the seed and seed releases readily from the head.
    applicability:
      conditions: WSU 2017 Pacific Northwest home-garden seed route; named cultivar and local conditions
        still require selection.
    evidence:
    - source_id: wsu-quinoa-home
      relation: supports
      locator: p. 8, Harvest and Storage
  - id: cut
    kind: recommendation
    statement: For garden harvest, cut stalks, dry the plants, then thresh the dry seed.
    applicability:
      conditions: USU December 2017 Utah guidance and reported local trials; not universal quinoa behavior.
    evidence:
    - source_id: usu-quinoa
      relation: supports
      locator: Harvest, final sentence
  - id: thresh
    kind: recommendation
    statement: Rub dry heads by hand or strike them over clean collection material.
    applicability:
      conditions: WSU 2017 Pacific Northwest home-garden seed route; named cultivar and local conditions
        still require selection.
    evidence:
    - source_id: wsu-quinoa-home
      relation: supports
      locator: p. 9, Harvest and Storage
  - id: winnow
    kind: recommendation
    statement: Winnow with a fan over cloth; screen out larger debris.
    applicability:
      conditions: WSU 2017 Pacific Northwest home-garden seed route; named cultivar and local conditions
        still require selection.
    evidence:
    - source_id: wsu-quinoa-home
      relation: supports
      locator: p. 9, Harvest and Storage
  - id: wash
    kind: recommendation
    statement: For saponin-coated seed, repeatedly soak, agitate and replace water until washing produces
      no soapy bubbles.
    applicability:
      conditions: WSU 2017 Pacific Northwest home-garden seed route; named cultivar and local conditions
        still require selection.
    evidence:
    - source_id: wsu-quinoa-home
      relation: supports
      locator: p. 9, End Uses, first paragraph
  - id: chile-harvest-season
    kind: descriptive
    statement: The bulletin describes April–May hand harvest in the Altiplano, sometimes earlier locally,
      and February–April harvest on the central coast.
    applicability:
      conditions: INIA Chile 2015 synthesis; individual regions and chapter authors retained. Historical
        guidance, not a current survey or community-authored account.
    evidence:
    - source_id: inia-quinoa362
      relation: supports
      locator: Chapter 1, printed pp. 10–11, Sistemas tradicionales de cultivo
  relations:
  - predicate: applies_to
    target: /crops/quinoa.md
---

# Harvest and clean quinoa seed

Arrange collection material, cutting tools, sheltered drying space, a fan and suitable screens for identified [quinoa](../crops/quinoa.md). Keep planting lots and intended food lots identifiable. The seed check below is readiness guidance, not a moisture-meter calibration.

## Check and cut

<a id="ready"></a>
Harvest when a fingernail barely dents the seed and seed releases readily from the head.[^wsu-quinoa-home]

<a id="cut"></a>
For garden harvest, cut stalks, dry the plants, then thresh the dry seed.[^usu-quinoa]

Examine several heads and record maturity differences rather than assuming the entire planting is ready at once. If unsure, compare with the cultivar producer or an experienced grower. Keep abnormal or damaged material separate for assessment. Arrange sheltered drying when rain threatens.[^wsu-quinoa-home] The cut/dry method does not supply a guaranteed drying duration or final moisture content.

## Chilean calendar comparison

<a id="chile-harvest-season"></a>
The bulletin describes April–May hand harvest in the Altiplano, sometimes earlier locally, and February–April harvest on the central coast.[^inia-quinoa362]

Use these reported seasonal windows for local planning questions, not as harvest-readiness tests or current forecasts. Match the actual cultivar, site and seed condition. This comparison does not validate transferring the northern garden calendar to Chile, nor does it supply a measured drying or food-storage endpoint.

## Separate seed and debris

<a id="thresh"></a>
Rub dry heads by hand or strike them over clean collection material.[^wsu-quinoa-home]

<a id="winnow"></a>
Winnow with a fan over cloth; screen out larger debris.[^wsu-quinoa-home]

Work on a small portion first and inspect both collected seed and discarded material for losses. Fan speed and screen aperture need adjustment to the actual lot; no universal equipment setting is supplied. Clean appearance does not establish food quality.

## Remove the coating before food preparation

<a id="wash"></a>
For saponin-coated seed, repeatedly soak, agitate and replace water until washing produces no soapy bubbles.[^wsu-quinoa-home]

Use the washing step as the source's small-batch preparation method. Absence of foam is its practical endpoint, not a quantified residual-saponin assay or general food-safety test. Obtain a complete food-handling and cooking protocol for the lot; do not infer storage readiness after wet washing. A planting-seed viability moisture target is not a food-storage specification. Measured drying, storage conditions, cooking and any processing of compromised grain remain unresolved. [Source review](../sources/quinoa-research.md) keeps those follow-ups visible.


[^wsu-quinoa-home]: [Grains: Growing Quinoa in Home Gardens, FS258E — Julianne A. Kellogg and Kevin M. Murphy, WSU Extension, May 2017](https://wpcdn.web.wsu.edu/wp-ecommerce/uploads/sites/2/product-3670-sku-FS258E.pdf).
[^usu-quinoa]: [Quinoa for Utah — Kristine Buckland, Earl Creech, Jennifer Reeve, Grant Cardon and Mike Pace, USU Extension, December 2017](https://extension.usu.edu/crops/research/quinoa-in-utah).

[^inia-quinoa362]: [El cultivo de la quínoa en Chile, Boletín INIA 362 — Iván Matus Tejos (ed.), INIA Rayentué, 2015; CIREN copy](https://bibliotecadigital.ciren.cl/server/api/core/bitstreams/0ba118b8-49c6-43c1-8568-60a1729e27b3/content).

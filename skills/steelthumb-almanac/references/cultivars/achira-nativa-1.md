---
type: Cultivar
title: Nativa 1 achira ecotype
description: Named Colombian starch-crop material with collection provenance and reproductive observations.
status: draft
sources:
- id: corpoica-achira2003
  title: 'Caicedo Díaz, Rozo Wilches and Rengifo Benítez — La achira: alternativa agroindustrial para
    áreas de economía campesina (2003)'
  resource: https://repository.agrosavia.co/server/api/core/bitstreams/e6bf880d-1c6a-4a2d-9abe-b5f3fdce06d4/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: origin
    kind: descriptive
    statement: Nativa 1 was collected in El Grifo, Altamira, Huila, in 1994.
    applicability:
      conditions: Nativa 1, named Colombian starch achira ecotype described in CORPOICA 2003; observations
        do not establish universal sterility.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Section 5.3, printed p.29
  - id: seed-observation
    kind: descriptive
    statement: The manual describes Nativa 1 with red flowers and ovaries that do not develop seeds.
    applicability:
      conditions: Nativa 1, named Colombian starch achira ecotype described in CORPOICA 2003; observations
        do not establish universal sterility.
    evidence:
    - source_id: corpoica-achira2003
      relation: supports
      locator: Section 5.3, printed p.29, inflorescence paragraph
  relations:
  - predicate: cultivar_of
    target: /crops/achira.md
---

# Nativa 1 achira ecotype

<a id="origin"></a>
Nativa 1 was collected in El Grifo, Altamira, Huila, in 1994.[^corpoica-achira2003]

<a id="seed-observation"></a>
The manual describes Nativa 1 with red flowers and ovaries that do not develop seeds.[^corpoica-achira2003]

## Scope and selection

This uses the project's Cultivar concept for a named agricultural ecotype; it does not assert formal cultivar registration or genetically uniform stock from every supplier using the name. Obtain provenance for the supplied rhizomes and retain supplier/batch details. Flower color alone is not an identification key.

## Growing and harvest decisions

Use the [achira field route](../procedures/grow-harvest-achira-huila.md) as a regional starting reference, with its stock-preparation, placement and fertility inputs. That link does not prove every generic step has been independently tested for the supplied clone. No stature class is assigned solely from this profile; verify mature size locally before choosing spacing.

**Do not require seed drying before harvest for this material.** The source's general maturity wording needs this ecotype exception. Confirm rhizome development and intended processing suitability locally; absence of seed is not evidence of crop failure. No fixed harvest date or comparative yield guarantee is supplied.

Record flowering, any actual seed formation, rhizome development and harvest timing separately. Unexpected observations should be retained with photographs and stock identity, not discarded to match the description. Seek local diagnosis for unexplained decline. Containers, greenhouse and hydro/aqua/aeroponic production remain unassessed.

[Achira hub](../crops/achira.md) · [Source boundaries](../sources/achira-research.md#ecotype-follow-up). Food processing remains a separate incomplete task.


[^corpoica-achira2003]: [Caicedo Díaz, Rozo Wilches and Rengifo Benítez — La achira: alternativa agroindustrial para áreas de economía campesina (2003)](https://repository.agrosavia.co/server/api/core/bitstreams/e6bf880d-1c6a-4a2d-9abe-b5f3fdce06d4/content).

---
type: Cultivar
title: Embrapa-36 annatto
description: Named Pará selection; regional soil applicability retained.
status: draft
sources:
- id: embrapa-2009
  title: Castro et al. — A cultura do urucum, 2nd revised edition, Embrapa, 2009
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/256923/1/PLANTARUrucumed022009.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: Embrapa-36 is progeny 0097, created in 2001 and recommended for Pará.
    applicability:
      conditions: Brazilian production guidance, 2009; regional field route.
    evidence:
    - source_id: embrapa-2009
      relation: supports
      locator: Printed p. 24 — Tipos e Variedades
  - id: soil
    kind: descriptive
    statement: Embrapa-36 is recommended for well-drained upland soils of medium to very clayey texture.
    applicability:
      conditions: Brazilian production guidance, 2009; regional field route.
    evidence:
    - source_id: embrapa-2009
      relation: supports
      locator: Printed p. 25 — Embrapa-36
  relations:
  - predicate: cultivar_of
    target: /crops/annatto.md
---

# Embrapa-36 annatto

<a id="selection"></a>
Embrapa-36 is progeny 0097, created in 2001 and recommended for Pará.[^embrapa-2009]

<a id="soil"></a>
Embrapa-36 is recommended for well-drained upland soils of medium to very clayey texture.[^embrapa-2009]

Obtain labeled nursery material and its propagation history; a seed lot bearing the name does not establish clonal identity. The book describes Embrapa-37 separately and gives it a different soil-texture range. Neither name establishes waterlogging tolerance.

Reported height and yield are not adopted as a pot-size calculation or an expectation for another climate. Inspect the original release and comparative trials before making performance or disease-resistance claims. [Field task](../procedures/establish-and-care-for-annatto.md) · [Annatto](../crops/annatto.md) · [Sources](../sources/annatto-research.md).


[^embrapa-2009]: [Castro et al. — A cultura do urucum, 2nd revised edition, Embrapa, 2009](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/256923/1/PLANTARUrucumed022009.pdf).

---
type: Cultivar
title: Amarela de Senador Amaral arracacha
description: Named Brazilian arracacha selection with breeder origin, root description and qualified harvest
  timing.
status: draft
sources:
- id: embrapa-senador2003
  title: 'Embrapa — Amarela de Senador Amaral: colheu, vendeu (2003)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/773158/1/digitalizar0019.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: origin
    kind: descriptive
    statement: Amarela de Senador Amaral was selected from clones originating in botanical seed collected
      from traditionally cultivated material in southern Minas Gerais.
    applicability:
      conditions: Embrapa cultivar leaflet for Amarela de Senador Amaral, Brazilian production context;
        descriptive breeder guidance, not guaranteed performance elsewhere.
    evidence:
    - source_id: embrapa-senador2003
      relation: supports
      locator: PDF page 2, Origem
  - id: form
    kind: descriptive
    statement: Embrapa describes Amarela de Senador Amaral as upright, with intensely yellow, straight
      roots and an oblong tip.
    applicability:
      conditions: Embrapa cultivar leaflet for Amarela de Senador Amaral, Brazilian production context;
        descriptive breeder guidance, not guaranteed performance elsewhere.
    evidence:
    - source_id: embrapa-senador2003
      relation: supports
      locator: 'PDF page 2, Características table: architecture, root color and shape'
  - id: harvest-window
    kind: descriptive
    statement: The Amarela de Senador Amaral leaflet describes harvest beginning from eight months.
    applicability:
      conditions: Embrapa cultivar leaflet for Amarela de Senador Amaral, Brazilian production context;
        descriptive breeder guidance, not guaranteed performance elsewhere.
    evidence:
    - source_id: embrapa-senador2003
      relation: supports
      locator: PDF page 2, Características table, Início da colheita
    quantity:
      property: reported_harvest_start
      unit: month
      value: 8
      basis: Crop-age context in breeder leaflet; nursery versus field starting event is not explicitly
        defined. Not a maturity guarantee.
  relations:
  - predicate: cultivar_of
    target: /crops/arracacha.md
---

# Amarela de Senador Amaral arracacha

<a id="origin"></a>
Amarela de Senador Amaral was selected from clones originating in botanical seed collected from traditionally cultivated material in southern Minas Gerais.[^embrapa-senador2003]

<a id="form"></a>
Embrapa describes Amarela de Senador Amaral as upright, with intensely yellow, straight roots and an oblong tip.[^embrapa-senador2003]

<a id="harvest-window"></a>
The Amarela de Senador Amaral leaflet describes harvest beginning from eight months.[^embrapa-senador2003]

## Selecting and using this profile

Obtain labeled clonal planting material and retain supplier, batch and cultivar name. A breeding origin in botanical seed does not establish that new seed offspring reproduce the named clone. These descriptions are not sufficient to authenticate an unlabeled plant.

| Decision | Guidance |
| --- | --- |
| Identity and expected form | See [breeding origin](#origin) and [description](#form) |
| Calendar | [Leaflet harvest context](#harvest-window); ask the stock provider to define the starting event and local season |
| Establishment | [Nursery management](../procedures/preroot-arracacha-nursery-brazil.md) or supplied pre-rooted plants, then [field transplanting](../procedures/transplant-care-arracacha-brazil.md) |
| Harvest action | [Brazilian lifting](../procedures/lift-arracacha-brazil.md); confirm actual root development locally |
| Other systems | No cultivar-specific container, hydroponic, aquaponic, aeroponic or full greenhouse route established |

## Applicability and follow-up

The linked field and nursery methods are crop-level references. Applying them to this stock is a disclosed synthesis; the leaflet does not validate every step of the combined route. Resolve stock preparation, nursery insertion depth, local fertility and seasonal timing before using that route.

Record actual root development and harvest date alongside the calendar estimate. Seek local diagnosis for unexplained decline; the leaflet's resistance wording is not a diagnostic test or assurance that stock is free of nematodes. Comparative yield, disease resistance and current planting-stock availability remain unverified here. No field outcome or preservation method is supplied.

[Arracacha hub](../crops/arracacha.md) · [Source inspection](../sources/arracacha-research.md#cultivar-follow-up).


[^embrapa-senador2003]: [Embrapa — Amarela de Senador Amaral: colheu, vendeu (2003)](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/773158/1/digitalizar0019.pdf).

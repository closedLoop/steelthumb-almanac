---
type: Procedure
title: Lift arracacha storage roots in the Brazilian field route
description: Manual harvest handling after a separately established readiness decision.
status: draft
sources:
- id: embrapa-arr-harvest
  title: 'Embrapa — Mandioquinha-salsa: Colheita (June 2008)'
  resource: https://sistemasdeproducao.cnptia.embrapa.br/FontesHTML/Mandioquinha/MandioquinhaSalsa/colheita.html
- id: embrapa-arr2021
  title: 'Embrapa — Mandioquinha-salsa: sistema de produção (2021)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1132911/1/Sistema-de-Producao-1-12-jul-2021-internet.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soften
    kind: recommendation
    statement: In dry conditions, a light irrigation the day before lifting can ease harvest.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-harvest
      relation: supports
      locator: Opening manual harvest paragraphs
  - id: lift
    kind: recommendation
    statement: Pull plants from the soil, using a heavy hoe to loosen plants that remain firmly anchored.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-harvest
      relation: supports
      locator: Opening manual harvest paragraph
    - source_id: embrapa-arr2021
      relation: supports
      locator: Printed p.41, Colheita, opening paragraph
  - id: separate
    kind: recommendation
    statement: Detach the storage roots and place them in boxes for transport.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-harvest
      relation: supports
      locator: Opening manual harvest paragraph
    - source_id: embrapa-arr2021
      relation: supports
      locator: Printed p.41, Colheita, opening paragraph
  relations:
  - predicate: applies_to
    target: /crops/arracacha.md
---

# Lift arracacha storage roots in the Brazilian field route


## Scope and prerequisites

For identified [arracacha](../crops/arracacha.md) already judged ready using local cultivar guidance. The inspected harvest chapter does not establish a maturity cue or a universal planting-to-harvest interval; resolve that input before scheduling harvest. Have a digging tool and boxes available.

<a id="soften"></a>
In dry conditions, a light irrigation the day before lifting can ease harvest.[^embrapa-arr-harvest]

<a id="lift"></a>
Pull plants from the soil, using a heavy hoe to loosen plants that remain firmly anchored.[^embrapa-arr-harvest]

<a id="separate"></a>
Detach the storage roots and place them in boxes for transport.[^embrapa-arr-harvest]

## Inspect and follow up

Editorial record: note root size, cuts, breakage and decay separately. Observe whether roots remain attached before applying more lifting force. No exact excavation offset is specified by this passage. Record tool and soil conditions so damage can be compared next time.

This procedure ends at root separation and transport. It does not adopt the older chapter's stream-washing examples as food-safety guidance, diagnose decay, or specify safe storage duration. [Growing route](transplant-care-arracacha-brazil.md) · [Source review](../sources/arracacha-research.md).


[^embrapa-arr-harvest]: [Embrapa — Mandioquinha-salsa: Colheita (June 2008)](https://sistemasdeproducao.cnptia.embrapa.br/FontesHTML/Mandioquinha/MandioquinhaSalsa/colheita.html).

The 2021 Embrapa harvest chapter also supports these lifting and separation actions; it does not add a harvest-readiness criterion.[^embrapa-arr2021] For a separate regional sampling approach, see [Peruvian harvest](harvest-arracacha-peru.md).

[^embrapa-arr2021]: [Embrapa — Mandioquinha-salsa: sistema de produção (2021)](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1132911/1/Sistema-de-Producao-1-12-jul-2021-internet.pdf).

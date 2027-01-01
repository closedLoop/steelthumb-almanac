---
type: Guide
title: 'Brazilian couve: crop and growing context'
description: Brazilian leaf-couve terminology, culinary context and historical establishment guidance.
status: draft
sources:
- id: embrapa-couve-food
  title: Embrapa Hortaliças — Couve; updated Milza Moreira Lana, November 2022
  resource: https://www.embrapa.br/en/web/hortalicas/hortalica-nao-e-so-salada/couve
- id: embrapa-hortalicas-1993
  title: Nozomu Makishima, Embrapa — O cultivo de hortaliças, Brasília, 1993
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/112928/1/Ocultivodehortalicas.pdf
- id: epagri-hortalicas-2014
  title: Epagri — Produção de hortaliças em Santa Catarina, Boletim Didático 107, September 2014; José
    Angelo Rebelo, coordinator
  resource: https://publicacoes.epagri.sc.gov.br/BD/article/download/1517/1338/10261
- id: iac-couve-2015
  title: 'Trani and colleagues, Instituto Agronômico — Couve de folha: do plantio à pós-colheita, Boletim
    Técnico IAC 214, 2015'
  resource: https://www.iac.sp.gov.br/media/publicacoes/iacbt214.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: group
    kind: descriptive
    statement: Embrapa describes manteiga as the most common group of smooth-leaved couves grown in Brazil.
    applicability:
      conditions: Brazilian couve-de-folha context; preserve local group and planting-material names rather
        than equate every collard cultivar.
    evidence:
    - source_id: embrapa-couve-food
      relation: supports
      locator: Como comprar
  - id: kitchen
    kind: descriptive
    statement: Embrapa describes finely sliced couve, subsequently cooked or sautéed, as a traditional
      preparation in Minas Gerais.
    applicability:
      conditions: Brazilian couve-de-folha context; preserve local group and planting-material names rather
        than equate every collard cultivar.
    evidence:
    - source_id: embrapa-couve-food
      relation: supports
      locator: Como consumir
  - id: soup
    kind: descriptive
    statement: The same source identifies couve and potato as principal ingredients of Portuguese caldo
      verde.
    applicability:
      conditions: Reported culinary use; not an identity claim that every Portuguese cultivar is interchangeable.
    evidence:
    - source_id: embrapa-couve-food
      relation: supports
      locator: Como consumir
  - id: seedling-stage
    kind: descriptive
    statement: Embrapa’s 1993 brassica guide describes transplanting seedlings with 4–5 leaves and a height
      of 10–15 cm.
    applicability:
      conditions: Historical shared section for couve, broccoli, cauliflower and cabbage; not a current
        cultivar-specific nursery protocol.
    evidence:
    - source_id: embrapa-hortalicas-1993
      relation: supports
      locator: Printed page 76, Transplantio
    quantity:
      property: transplant_seedling_height
      unit: cm
      min: 10
      max: 15
      basis: Also 4–5 leaves; source does not specify cotyledon counting.
  - id: shoots
    kind: descriptive
    statement: For couve, the guide also permits shoots taken from plants already in production as transplant
      material.
    applicability:
      conditions: Brazilian couve-de-folha context; preserve local group and planting-material names rather
        than equate every collard cultivar.
    evidence:
    - source_id: embrapa-hortalicas-1993
      relation: supports
      locator: Printed page 76, Transplantio
  - id: regional-identity
    kind: descriptive
    statement: Epagri identifies couve-manteiga as Brassica oleracea var. acephala.
    applicability:
      conditions: Botanical wording in the 2014 Santa Catarina manual, retained as source-specific nomenclature.
    evidence:
    - source_id: epagri-hortalicas-2014
      relation: supports
      locator: Printed page 81, Brassicáceas — Importância econômica
  - id: shoot-container
    kind: descriptive
    statement: IAC describes rooting couve shoots in bags 5–6 cm in diameter and 10–15 cm tall, or in
      128-cell plastic trays.
    applicability:
      conditions: IAC vegetative nursery guidance for shoot-producing couve cultivars; not mature-plant
        container dimensions.
    evidence:
    - source_id: iac-couve-2015
      relation: supports
      locator: Printed page 9, section 4.1
    quantity:
      property: rooting_bag_diameter
      unit: cm
      min: 5
      max: 6
      basis: Bag height 10–15 cm; 128-cell tray is an alternative.
  - id: rooting-medium
    kind: descriptive
    statement: IAC fills the shoot-rooting containers with substrate or soil rich in organic matter.
    applicability:
      conditions: Reported IAC nursery options, not a complete standardized medium recipe.
    evidence:
    - source_id: iac-couve-2015
      relation: supports
      locator: Printed page 9, section 4.1
---

# Brazilian couve: crop and growing context

## Identify the intended crop

This is a regional entry point linked from [collards](../crops/collard.md). Keep the actual local cultivar or clone label. A culinary name does not establish a botanical synonym or prove that US seed-grown collards, Brazilian planting material and perennial tree-collard clones share every trait.

<a id="group"></a>
Embrapa describes manteiga as the most common group of smooth-leaved couves grown in Brazil.[^embrapa-couve-food]

<a id="kitchen"></a>
Embrapa describes finely sliced couve, subsequently cooked or sautéed, as a traditional preparation in Minas Gerais.[^embrapa-couve-food]

<a id="soup"></a>
The same source identifies couve and potato as principal ingredients of Portuguese caldo verde.[^embrapa-couve-food]

These are attributed culinary descriptions, not complete recipes, nutritional comparisons or preservation methods. Manteiga is retained as a group in this guide; no single cultivar identity is manufactured from that name.

## Starting material changes the task

<a id="seedling-stage"></a>
Embrapa’s 1993 brassica guide describes transplanting seedlings with 4–5 leaves and a height of 10–15 cm.[^embrapa-hortalicas-1993]

<a id="shoots"></a>
For couve, the guide also permits shoots taken from plants already in production as transplant material.[^embrapa-hortalicas-1993]

The shoot mention does not specify shoot size, rooting medium, sanitation, rooting duration or planting depth. Obtain a complete local propagation method before cutting or planting shoots. The seedling stage can inform a local nursery discussion, but it does not fill those missing steps or provide a universal transplant date.

The 1993 guide supplies a paired spacing without explicitly naming the two axes in the passage. Its harvest interval also refers to sowing or transplanting without resolving their different starting points. Neither becomes a numerical recommendation here.[^embrapa-hortalicas-1993] Its fixed watering and fertilizer schedules are not transferred to arbitrary climates, soils or pots.

## Select the next local evidence

Before establishing this route, obtain named planting material and current local guidance for regional season, irrigation and soil-test-based fertility. The nursery and IAC field extensions below supply scoped establishment references. A historical national guide is not evidence for every Brazilian climate. The existing [soil-bed tasks](../procedures/sow-collards.md), [care](../procedures/care-for-collards.md), [leaf picking](../procedures/harvest-collards.md) and [container route](../procedures/grow-collards-in-containers.md) retain their North American provenance; applying them to this material would be an adaptation.

Editorial follow-up: distinguish seed-origin plants from vegetatively propagated material in records. Record original stock, establishment steps, leaf development and any persistent collapse or lesions; local diagnosis is needed rather than treating the regional common name as a diagnostic clue. This guide does not supply a shoot-rescue treatment.

[Source inspection notes](../sources/collard-research.md). Brazilian regional trials, protected crops, nutrient-solution methods and market handling remain unfinished.


[^embrapa-couve-food]: [Embrapa Hortaliças — Couve; updated Milza Moreira Lana, November 2022](https://www.embrapa.br/en/web/hortalicas/hortalica-nao-e-so-salada/couve).
[^embrapa-hortalicas-1993]: [Nozomu Makishima, Embrapa — O cultivo de hortaliças, Brasília, 1993](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/112928/1/Ocultivodehortalicas.pdf).


## Santa Catarina nursery reference

<a id="regional-identity"></a>
Epagri identifies couve-manteiga as Brassica oleracea var. acephala.[^epagri-hortalicas-2014]

[Raise seed-grown couve seedlings](../procedures/raise-couve-seedlings.md) supplies a shared regional nursery adaptation. It does not close shoot propagation or the full regional growing route; the IAC extension below supplies field spacing. The manual itself is dated September 2014; the portal’s 2022 listing is not a new edition.

[^epagri-hortalicas-2014]: [Epagri — Produção de hortaliças em Santa Catarina, Boletim Didático 107, September 2014; José Angelo Rebelo, coordinator](https://publicacoes.epagri.sc.gov.br/BD/article/download/1517/1338/10261).


## IAC shoot and field extension

<a id="shoot-container"></a>
IAC describes rooting couve shoots in bags 5–6 cm in diameter and 10–15 cm tall, or in 128-cell plastic trays.[^iac-couve-2015]

<a id="rooting-medium"></a>
IAC fills the shoot-rooting containers with substrate or soil rich in organic matter.[^iac-couve-2015]

These details narrow the nursery gap but do not specify shoot cutting length, insertion depth or a rooting-readiness test. Obtain the remaining local propagation instructions before making cuttings. They are distinct from the seed-cell sowing method above. IAC's seedling passage says leaf *pairs*, unlike the earlier Embrapa leaf count; that interval has not been adopted or normalized into an equivalent stage.

For already-rooted plants, use the [IAC field and harvest route](../procedures/grow-couve-sao-paulo.md), which supplies explicit row/plant axes and a transplant-based harvest estimate. The earlier 1993 source's ambiguities remain historical limitations rather than silently corrected quotations.

[^iac-couve-2015]: [Trani and colleagues, Instituto Agronômico — Couve de folha: do plantio à pós-colheita, Boletim Técnico IAC 214, 2015](https://www.iac.sp.gov.br/media/publicacoes/iacbt214.pdf).

## Acre experimental nursery

[The Rio Branco shoot method](couve-acre-shoot-nursery.md) now supplies a separate reference for shoot selection, rooting environment and transition. It does not resolve the historical sources’ missing instructions or validate combining their containers, media and seedling stages. Nursery operating details and the full slab-production route remain unfinished.

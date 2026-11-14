---
type: Guide
title: Choosing a sumac propagation route
description: Evidence for nursery-stock questions and unresolved Rhus coriaria seed protocols.
status: draft
sources:
- id: aub-people
  title: American University of Beirut — Plants and People, Rhus coriaria, printed p. 40
  resource: https://aub.edu.lb/natureconservation/Documents/Plant%20%26%20People%20Book.pdf
- id: native-sumac
  title: Native Nurseries, Lebanon — Rhus coriaria L. Summac
  resource: https://native.com.lb/product/rhus-coriaria-l-summac-%D8%B3%D9%85%D9%91%D8%A7%D9%82/
- id: shouf
  title: Pedro Regato — Forest Landscape Restoration Guidelines, Shouf Biosphere Reserve, 2019, printed
    p. 254
  resource: https://www.medforval.org/wp-content/uploads/2019/12/Forest-Landscape-Restoration-Guidelines_Shouf_2019.pdf
- id: aub-trees
  title: American University of Beirut — tree guide, Rhus coriaria, printed pp. 134–137
  resource: https://www.aub.edu.lb/natureconservation/Documents/treeguide6.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: descriptive
    statement: AUB describes Lebanese Rhus coriaria as drought-tolerant and preferring sunny locations.
    applicability:
      conditions: AUB account of Lebanese Rhus coriaria; descriptive cultural/growing context.
    evidence:
    - source_id: aub-people
      relation: supports
      locator: Printed p. 40 — Where does it grow?
  - id: shoots
    kind: descriptive
    statement: AUB reports Lebanese farmers moving shoots arising from underground stems to new sites.
    applicability:
      conditions: AUB account of Lebanese Rhus coriaria; descriptive cultural/growing context.
    evidence:
    - source_id: aub-people
      relation: supports
      locator: Printed p. 40 — Where does it grow?
  - id: fruiting
    kind: descriptive
    statement: Native Nurseries describes separate male and female trees and advises choosing a female
      plant for the spice crop.
    applicability:
      conditions: Lebanese supplier guidance; not a tested pollinator design or authenticated nursery
        lot.
    evidence:
    - source_id: native-sumac
      relation: supports
      locator: English product description
  - id: spread
    kind: descriptive
    statement: Native Nurseries warns that irrigated sumac can spread strongly through underground root
      shoots.
    applicability:
      conditions: Supplier account for Rhus coriaria in Lebanon; not a legal invasive classification.
    evidence:
    - source_id: native-sumac
      relation: supports
      locator: English product description
  - id: low-germination
    kind: descriptive
    statement: The Shouf nursery account reports that only a few sumac seeds germinate after its pretreatment
      and calls for further research.
    applicability:
      conditions: 2019 forest-restoration nursery guidance; no numerical germination percentage supplied.
    evidence:
    - source_id: shouf
      relation: supports
      locator: Printed p. 254 — Seed pre-treatment
  - id: shouf-cold
    kind: descriptive
    statement: The Shouf treatment includes two months of cold stratification after its hot-water stages.
    applicability:
      conditions: Descriptive component of the Shouf sequence, not a standalone germination instruction.
    evidence:
    - source_id: shouf
      relation: supports
      locator: Printed p. 254 — Seed pre-treatment
    quantity:
      property: cold_stratification_duration
      unit: month
      value: 2
      basis: Reported duration within the full Shouf pretreatment sequence.
  - id: aub-cold
    kind: descriptive
    statement: The AUB tree guide describes six months of refrigerated stratification after several soaking
      and washing stages.
    applicability:
      conditions: Descriptive component of a separate AUB protocol; not combined with Shouf.
    evidence:
    - source_id: aub-trees
      relation: supports
      locator: Printed p. 136 — Propagation
    quantity:
      property: cold_stratification_duration
      unit: month
      value: 6
      basis: Reported duration within the AUB tree-guide pretreatment sequence.
---

# Choosing a sumac propagation route

Use this guide to decide what information to obtain before starting a fruit-producing planting. It does not replace a complete nursery or cultivation protocol.

## Material and site questions

<a id="site"></a>
AUB describes Lebanese Rhus coriaria as drought-tolerant and preferring sunny locations.[^aub-people]

<a id="shoots"></a>
AUB reports Lebanese farmers moving shoots arising from underground stems to new sites.[^aub-people]

<a id="fruiting"></a>
Native Nurseries describes separate male and female trees and advises choosing a female plant for the spice crop.[^native-sumac]

<a id="spread"></a>
Native Nurseries warns that irrigated sumac can spread strongly through underground root shoots.[^native-sumac]

Ask a supplier for species identification, propagation method, mother-plant or accession identity where known, demonstrated fruiting history, and local advice about pollination. A female label alone does not establish a pollination arrangement, crop yield or time to first harvest. For an existing nonfruiting plant, record whether it flowers at all and obtain identification of its flowers before attributing failure to plant sex. Lack of fruit by itself is insufficient diagnosis.

The reported shoot-moving practice lacks a season, root requirements, separation method and establishment care. Do not fill those gaps from an unrelated shrub. Likewise, drought tolerance of established plants is not a no-water instruction for newly moved stock. Assess the space available for spreading shoots with a local nursery before planting.

<a id="seed-evidence"></a>
## Seed evidence is unresolved

<a id="low-germination"></a>
The Shouf nursery account reports that only a few sumac seeds germinate after its pretreatment and calls for further research.[^shouf]

<a id="shouf-cold"></a>
The Shouf treatment includes two months of cold stratification after its hot-water stages.[^shouf]

<a id="aub-cold"></a>
The AUB tree guide describes six months of refrigerated stratification after several soaking and washing stages.[^aub-trees]

These are different complete source sequences, not two interchangeable waiting times. Shouf uses seed cleaning, hot-water stages and cold storage; AUB additionally describes salt selection, oak-ash and citric-acid stages. The AUB excerpt does not report a measured success rate, sample size or comparison. Neither inspected account proves a reliable home seed route or guarantees fruiting females.

The Shouf sumac section is the left-hand page, printed p. 254. The facing dog-rose section on p. 255 describes a warm-plus-cold sequence that must not be assigned to sumac. Its nursery instructions also describe later handling and regional planting, but they do not supply a complete food-fruit production route. Seed-collection months there are not established culinary-harvest maturity criteria.

## Before expanding the growing procedure

1. Obtain a complete protocol tied to the actual seed accession or authenticated vegetative stock, with reported germination/rooting results and subsequent plant survival.
2. Resolve fruiting biology and pollination for the supplied material with nursery or production evidence; do not invent a male-to-female ratio.
3. Inspect regional establishment guidance for spacing, depth, irrigation, nutrition and shoot management. Keep planted-stock survival separate from later spice production.
4. Inspect food-crop harvest and processing instructions with recognizable maturity, physical picking, drying endpoint and separation of the usable fruit fraction. Nursery seed cleaning is not spice preparation.

If a source fails to establish one of these decisions, retain the missing input and obtain local specialist advice. A failed germination attempt needs lot, treatment, dates and conditions recorded before choosing a change; no successful intervention is claimed here. [Crop hub](../crops/sumac-culinary-species.md) · [Source record](../sources/sumac-research.md).


[^aub-people]: [American University of Beirut — Plants and People, Rhus coriaria, printed p. 40](https://aub.edu.lb/natureconservation/Documents/Plant%20%26%20People%20Book.pdf).
[^native-sumac]: [Native Nurseries, Lebanon — Rhus coriaria L. Summac](https://native.com.lb/product/rhus-coriaria-l-summac-%D8%B3%D9%85%D9%91%D8%A7%D9%82/).
[^shouf]: [Pedro Regato — Forest Landscape Restoration Guidelines, Shouf Biosphere Reserve, 2019, printed p. 254](https://www.medforval.org/wp-content/uploads/2019/12/Forest-Landscape-Restoration-Guidelines_Shouf_2019.pdf).
[^aub-trees]: [American University of Beirut — tree guide, Rhus coriaria, printed pp. 134–137](https://www.aub.edu.lb/natureconservation/Documents/treeguide6.pdf).

## Additional regional evidence

The [Turkish field-production guide](sumac-turkish-field-evidence.md#flowers) allows bisexual or unisexual flowers and says sexes are generally on separate trees. Treat the nursery wording above as supplier advice, not an absolute species rule. The new guide also discusses rooted basal shoots and care, with explicit remaining planting and harvest gaps.

## Primary-study follow-up

The [fruiting and selection review](sumac-fruiting-and-selection.md) supplies a scoped pollinizer recommendation and documents conflicting harvest dates and selection-data limits.

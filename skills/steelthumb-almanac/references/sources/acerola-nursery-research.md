---
type: Source
title: 'Acerola nursery: mini-cuttings and rootstock evidence'
description: Inspected Brazilian nursery sources, their lineage and limits on rooting, rootstock resistance and
  growth-stimulant transfer.
status: draft
tags:
- source-catalog
- acerola
- propagation
sources:
- id: ritzinger-2018
  title: Rogério Ritzinger, Cecilia Helena Silvino Prata Ritzinger, Nelson Fonseca and Cristina de Fátima Machado
    — Advances in the propagation of acerola (2018), Revista Brasileira de Fruticultura 40(3), DOI 10.1590/0100-29452018928
  resource: https://www.scielo.br/j/rbf/a/jqZp4wHyZbn3zxDDzdP9qLr/?lang=en
- id: embrapa-doc253
  title: Ana Lúcia Borges (technical editor) and coauthors — Boas práticas agrícolas para produção orgânica de acerola,
    Documentos 253 (June 2022)
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1144495/1/Documento253-AnaLucia-2022-AINFO-1-1.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: reported-rooting-window
    kind: descriptive
    statement: The 2022 manual reports rooting in 40–60 days, with efficiency varying by variety.
    applicability:
      conditions: Brazilian cultivated Malpighia emarginata nursery guidance; cultivar and local nursery controls
        remain consequential.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 22, Mudas por estaquia
    quantity:
      property: reported_cutting_rooting_time
      unit: d
      min: 40
      max: 60
  - id: rootstock-use-not-resistance
    kind: descriptive
    statement: The 2022 manual reports CMF102 use as a rootstock while stating that no acerola varieties were then
      recommended specifically as rootstocks.
    applicability:
      conditions: Brazilian cultivated Malpighia emarginata nursery guidance; cultivar and local nursery controls
        remain consequential.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 18, Mudas por enxertia
  - id: seaweed-other-species
    kind: descriptive
    statement: The manual’s seaweed-extract example concerns Hyptis marrubioides, not an acerola experiment.
    applicability:
      conditions: Brazilian cultivated Malpighia emarginata nursery guidance; cultivar and local nursery controls
        remain consequential.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 22, first paragraph, citation to Batista et al. (2015)
---

# Acerola nursery: mini-cuttings and rootstock evidence

Inspected 2027-01-01. Supports the [covered-tray starting task](../procedures/start-acerola-minicuttings.md) and the [acerola collection](../crops/acerola.md).

## Sources and lineage

**Ritzinger and coauthors (2018):** read the HTML propagation sections, substrate discussion and references. Inspected the full-resolution Figure 4 showing cultivated *M. emarginata*, rather than transferring the adjacent *M. coccigera* method. This is a review, and its mini-cutting passage attributes the method to Ritzinger and Grazziotti (2005). The original two-page *Acerola em Foco* 10 leaflet was located bibliographically but not retrieved and inspected; the 2018 review is the actual supporting source.[^ritzinger-2018]

**Borges (technical editor) and coauthors (2022):** read nursery pp. 16–23 and the relevant references; visually inspected pp. 22–23 with their nursery photographs. This overlaps the older research tradition and is not independent replication.[^embrapa-doc253]

<a id="reported-rooting-window"></a>
The manual's **40–60 days** is a reported, variety-dependent rooting interval, not a guaranteed potting deadline.[^embrapa-doc253] Confirm actual roots and obtain the next-stage nursery inputs.

<a id="rootstock-use-not-resistance"></a>
**CMF102 use does not demonstrate resistance.** The manual records its use but no specific rootstock-variety recommendation at publication.[^embrapa-doc253] Retrieve nematode-species/genotype trials and current nursery availability before selecting resistant stock. Do not equate tolerance, host status and resistance.

<a id="seaweed-other-species"></a>
The cited seaweed example is **Hyptis**, not acerola.[^embrapa-doc253] The underlying Batista experiment was not inspected. An acerola product/dose claim needs its own crop evidence.

## What still prevents a complete nursery route

- Numerical insertion depth, density, temperature and humidity controls are not supplied by the covered-tray task. Local nursery commissioning and observations are needed before scale-up.
- Substrate sanitation, water quality, rooting hormone choice and product instructions require a matched protocol; no sterilization endpoint or pooled hormone range is prescribed.
- Potting medium, container size, watering, cover removal and readiness for sun acclimation remain to be connected as one cultivar-specific continuation. The [field task](../procedures/establish-acerola.md) starts later.
- A functioning nursery is not evidence for greenhouse fruit yield, hydroponic fruiting or a global climate claim.

Original summaries only; no source images or long passages are redistributed. No field result or verification event is created.

[^ritzinger-2018]: [Rogério Ritzinger, Cecilia Helena Silvino Prata Ritzinger, Nelson Fonseca and Cristina de Fátima Machado — Advances in the propagation of acerola (2018), Revista Brasileira de Fruticultura 40(3), DOI 10.1590/0100-29452018928](https://www.scielo.br/j/rbf/a/jqZp4wHyZbn3zxDDzdP9qLr/?lang=en).
[^embrapa-doc253]: [Ana Lúcia Borges (technical editor) and coauthors — Boas práticas agrícolas para produção orgânica de acerola, Documentos 253 (June 2022)](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1144495/1/Documento253-AnaLucia-2022-AINFO-1-1.pdf).

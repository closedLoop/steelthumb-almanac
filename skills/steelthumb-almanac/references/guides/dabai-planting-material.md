---
type: Guide
title: Dabai planting-material decisions
description: Regional stock-selection and budding-readiness evidence without a complete
  propagation recipe.
status: draft
sources:
- id: nparks-dabai
  title: NParks — Canarium odontophyllum Miq., Flora & Fauna Web; species record updated
    19 January 2024
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/7/3776
- id: sarawak-dabai-propagation
  title: Pearlycia Brooke and Lau Cheng Yuon — Dabai Planting Material and Propagation
    Technique, Agriculture Research Centre, Semongok; publication date unspecified
  resource: https://doa.sarawak.gov.my/web/attachment/show/?docid=ZWpqR3I0aEkxOUQxem04c1lIQ1Rldz09OjrAZH0m8C5y5dIRW6fGIAqo
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sex
    kind: descriptive
    statement: NParks describes male and female trees; the Sarawak propagation guide
      instead describes male and hermaphrodite trees.
    applicability:
      conditions: Documentary terminology conflict; no pollination design inferred.
    evidence:
    - source_id: nparks-dabai
      relation: supports
      locator: Description and Ethnobotany — Cultivation
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 2, Dabai Trees
  - id: material
    kind: recommendation
    statement: Brooke and Lau recommend budding from hermaphrodite trees to avoid
      uncertain seedling sex.
    applicability:
      conditions: Sarawak planting-material guidance; not proof of self-fertility.
    evidence:
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 2, Dabai Trees
  - id: diameter
    kind: descriptive
    statement: The Sarawak guide specifies rootstock stem diameter of 2–3 cm for budding.
    applicability:
      conditions: Rootstock readiness, not donor branch diameter or planting depth.
    evidence:
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 3, Preparation of Planting Material
    quantity:
      property: rootstock_stem_diameter
      min: 2
      max: 3
      unit: cm
      basis: Budding readiness in the named regional guide; measurement height unspecified.
  - id: leaves
    kind: recommendation
    statement: Rootstock leaves should be fully expanded and mature at budding.
    applicability:
      conditions: Readiness criterion in the Sarawak guide, not a numeric leaf count.
    evidence:
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 3, Preparation of Planting Material
---

# Dabai planting-material decisions

Use this guide for identified [dabai](../crops/dabai.md). Record whether stock is seed-raised or budded and which donor supplied it. A name or supplier label alone does not authenticate the plant's reproductive behaviour.

## Fruiting-stock decision

<a id="sex"></a>NParks describes male and female trees; the Sarawak propagation guide instead describes male and hermaphrodite trees.[^nparks-dabai][^sarawak-dabai-propagation] Keep the disagreement visible. Neither statement establishes a universal pollinator ratio, self-fertility or permission to remove an existing tree. Obtain local flowering and fruit-set evidence for the actual material before making that decision.

<a id="material"></a>Brooke and Lau recommend budding from hermaphrodite trees to avoid uncertain seedling sex.[^sarawak-dabai-propagation] Ask the nursery for donor identity and observed fruiting records; do not invent those records or treat every grafted plant as proven fruiting stock.

## Rootstock readiness

<a id="diameter"></a>The Sarawak guide specifies rootstock stem diameter of 2–3 cm for budding.[^sarawak-dabai-propagation] Resolve the nursery's measurement convention before using this range as a pass/fail test.

<a id="leaves"></a>Rootstock leaves should be fully expanded and mature at budding.[^sarawak-dabai-propagation] Assess both criteria rather than substituting elapsed age for readiness. Continue with the [patch-budding sequence](../procedures/patch-bud-dabai.md) for donor preparation, joining and initial inspection. Locally resolved hygiene and union care remain prerequisites; bud-break management and hardening are still incomplete.

If material history is unknown, seek nursery records. If a plant has not flowered, absence of fruit does not by itself establish its sex. Record flowering separately from fruit set; persistent failure needs local assessment. These are editorial checks, not field results.

[Research boundaries](../sources/dabai-research.md) identify the inspected source sections and unadopted instructions. Nursery readiness does not validate a mature controlled-system route.

[^nparks-dabai]: [NParks — Canarium odontophyllum Miq., Flora & Fauna Web; species record updated 19 January 2024](https://www.nparks.gov.sg/florafaunaweb/flora/3/7/3776).

[^sarawak-dabai-propagation]: [Pearlycia Brooke and Lau Cheng Yuon — Dabai Planting Material and Propagation Technique, Agriculture Research Centre, Semongok; publication date unspecified](https://doa.sarawak.gov.my/web/attachment/show/?docid=ZWpqR3I0aEkxOUQxem04c1lIQ1Rldz09OjrAZH0m8C5y5dIRW6fGIAqo).

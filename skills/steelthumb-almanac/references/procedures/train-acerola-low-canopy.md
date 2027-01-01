---
type: Procedure
title: Form a low open canopy on young acerola
description: Select and shorten a low framework using the Brazilian manual; keep training geometry separate from
  fruiting-prune claims.
status: draft
tags:
- procedure
- acerola
- pruning
- training
sources:
- id: embrapa-doc253
  title: Ana Lúcia Borges (technical editor) and coauthors — Boas práticas agrícolas para produção orgânica de acerola,
    Documentos 253 (June 2022)
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1144495/1/Documento253-AnaLucia-2022-AINFO-1-1.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/acerola.md
  claims:
  - id: framework-branch-count
    kind: recommendation
    statement: Retain three or four main branches, distributed symmetrically at different trunk heights.
    applicability:
      conditions: Brazilian acerola training in Embrapa Documentos 253 (2022); lower framework alternative for established
        young plants, not a rooting-stage operation.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed pp. 53–54, Poda de formação
    quantity:
      property: main_framework_branch_count
      unit: count
      min: 3
      max: 4
  - id: lower-framework-height
    kind: recommendation
    statement: For the lower framework alternative, select main branches attached 30–50 cm high on the trunk.
    applicability:
      conditions: Brazilian acerola training in Embrapa Documentos 253 (2022); lower framework alternative for established
        young plants, not a rooting-stage operation.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 54, continuation of Poda de formação
    quantity:
      property: lower_framework_attachment_height
      unit: cm
      min: 30
      max: 50
  - id: framework-heading-distance
    kind: recommendation
    statement: Shorten main branches 50–60 cm from the trunk to encourage lateral growth.
    applicability:
      conditions: Brazilian acerola training in Embrapa Documentos 253 (2022); lower framework alternative for established
        young plants, not a rooting-stage operation.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed p. 54, Poda de formação, second sentence
    quantity:
      property: framework_heading_distance_from_trunk
      unit: cm
      min: 50
      max: 60
  - id: avoid-severe-fruiting-pruning
    kind: recommendation
    statement: Avoid severe fruiting pruning; the manual warns that canopy reduction can impair production.
    applicability:
      conditions: Embrapa Documentos 253 (2022), production-stage acerola; distinct from young-plant framework training.
    evidence:
    - source_id: embrapa-doc253
      relation: supports
      locator: Printed pp. 54–55, Poda de frutificação
---

# Form a low open canopy on young acerola

For an established young [acerola](../crops/acerola.md) with suitable branches, following the lower framework alternative in the Brazilian manual. The task forms a framework; it is not a treatment for failed rooting or a promise of more fruit. Local timing and cultivar suitability need a nursery or orchard plan first.

## Before cutting

Have a ruler/tape, suitable clean pruning tools and the plant's training history. Follow the [picker-protection guidance](harvest-acerola.md#morton-picker-protection) for irritating foliage. Identify the main trunk and branch attachments before marking cuts. If the plant has no suitable framework yet, obtain a nursery training plan; do not invent a trunk-topping height from the branch-shortening distance below.

<a id="framework-branch-count"></a>
<a id="lower-framework-height"></a>
1. Mark **three or four** main branches, balanced around the trunk and staggered within the **30–50 cm attachment-height band**.[^embrapa-doc253] This task selects the manual's lower alternative; it does not merge it with the separate higher framework.

<a id="framework-heading-distance"></a>
2. Shorten these branches **50–60 cm from the trunk**.[^embrapa-doc253] Measure outward along each branch. This distance is not height above the soil, and the instruction does not require cutting a branch that has not reached that length.

## Follow-up

Editorial check: record attachment heights and the selected branches before cutting, then inspect the position and balance of new lateral growth. If the framework becomes one-sided, compare which retained branches produced new shoots and review the plan with the nursery before further removal. Record the response to the next correction. Poor growth alone does not identify a nutrient deficiency or disease.

<a id="avoid-severe-fruiting-pruning"></a>
Do not apply severe fruiting pruning to chase a yield response.[^embrapa-doc253] The source itself distinguishes training from its unresolved research basis for fruit-stimulating pruning. Routine removal of damaged branches and mature-canopy management are separate tasks. For young plants, continue the site's water and nutrition plan; neither the branch count nor these distances supply those inputs.

[^embrapa-doc253]: [Ana Lúcia Borges (technical editor) and coauthors — Boas práticas agrícolas para produção orgânica de acerola, Documentos 253 (June 2022)](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1144495/1/Documento253-AnaLucia-2022-AINFO-1-1.pdf).

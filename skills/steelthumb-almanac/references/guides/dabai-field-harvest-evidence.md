---
type: Guide
title: Dabai field layout and fruit-stage evidence
description: Regional site/layout guidance and a narrowly scoped maturation study
  with unresolved harvest handling.
status: draft
sources:
- id: sarawak-dabai-package
  title: Department of Agriculture Sarawak — Dabai Technology Package; publication
    date unspecified
  resource: https://doa.sarawak.gov.my/web/attachment/show/?docid=UHlZSGViL2tCT3Z6S2doMHFPRVgrUT09OjrnVUoRHjYdTFW2D9HnNkXj
- id: lau-brooke-dabai-maturation
  title: Lau Cheng Yuon and Pearlycia Brooke — Changes to Dabai Fruit during Maturation
    Process, Agriculture Research Centre, Semongok; publication date unspecified
  resource: https://doa.sarawak.gov.my/web/attachment/show/?docid=Sytnc1hqNmVkNmMyamtibkJWK3dCZz09OjopNYNxzzJLLOcTkA9wbeUz
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: descriptive
    statement: The Sarawak package favours well-drained loamy alluvial soil and flat
      to gently sloping land.
    applicability:
      conditions: Regional field guidance; soil suitability and amendments require
        local assessment.
    evidence:
    - source_id: sarawak-dabai-package
      relation: supports
      locator: p. 1, Soil Requirement
  - id: layout
    kind: descriptive
    statement: The Sarawak package specifies a 9 × 9 m field layout.
    applicability:
      conditions: Regional layout, not an optimum for every clone or a container dimension.
    evidence:
    - source_id: sarawak-dabai-package
      relation: supports
      locator: p. 1, Spacing
    quantity:
      property: square_field_spacing
      value: 9
      unit: m
      basis: Distance on each axis; no optimal density or small-garden transfer established.
  - id: colour
    kind: descriptive
    statement: The observed fruit stages progressed from white through mixed reddish-black-white
      to purplish-black.
    applicability:
      conditions: Preliminary observations of 14-year-old Tarat tree No. 115 at ARC
        Semongok in the 2009/2010 season.
    evidence:
    - source_id: lau-brooke-dabai-maturation
      relation: supports
      locator: p. 1, development stages; p. 2, semi-ripe stage
  - id: mixed
    kind: descriptive
    statement: Different maturity stages occurred together on fruit bunches during
      the transition.
    applicability:
      conditions: Same single-tree study; no uniform whole-bunch readiness inferred.
    evidence:
    - source_id: lau-brooke-dabai-maturation
      relation: supports
      locator: p. 2, semi-ripe stage
  - id: decline
    kind: descriptive
    statement: Overripe fruit developed wrinkling, cracks and more prominent exudates,
      and began dropping.
    applicability:
      conditions: Same single-tree study; descriptive quality deterioration, not a
        food-safety assay.
    evidence:
    - source_id: lau-brooke-dabai-maturation
      relation: supports
      locator: p. 2, paragraph beginning The mature fruit
---

# Dabai field layout and fruit-stage evidence

For identified [dabai](../crops/dabai.md), first resolve [planting material and reproductive questions](dabai-planting-material.md). These references support planning and observation; they do not supply a complete orchard or harvest procedure.

## Site and layout

<a id="site"></a>The Sarawak package favours well-drained loamy alluvial soil and flat to gently sloping land.[^sarawak-dabai-package] Obtain site-specific drainage and soil advice before choosing amendments; the source is not a universal fertility prescription.

<a id="layout"></a>The Sarawak package specifies a 9 × 9 m field layout.[^sarawak-dabai-package] Keep this package separate from the propagation guide's field-budding arrangement. No comparison proves either layout optimal. Resolve mature access, local stock and pollination needs before planting; physical root-ball placement and establishment watering remain missing.

## Observe fruit stage

The following observations come from a preliminary single-tree study, not a replicated cultivar comparison. Its scope is retained in the claim metadata and [source record](../sources/dabai-research.md).

<a id="colour"></a>The observed fruit stages progressed from white through mixed reddish-black-white to purplish-black.[^lau-brooke-dabai-maturation]

<a id="mixed"></a>Different maturity stages occurred together on fruit bunches during the transition.[^lau-brooke-dabai-maturation] As an editorial observation plan, record the range of stages across a bunch rather than assigning the entire bunch the appearance of one fruit.

<a id="decline"></a>Overripe fruit developed wrinkling, cracks and more prominent exudates, and began dropping.[^lau-brooke-dabai-maturation] Separate visibly deteriorating fruit from the assessment lot and seek applicable handling advice. This does not establish that apparently sound fruit is safe or supply a rescue process.

## Follow-up and unresolved decisions

Record stock identity, flowering observations, inspection dates and observed stages. Keep observations separate from inferred causes and later outcomes. If stage appearance differs from this account, seek local selection-specific guidance instead of forcing a calendar rule.

No numerical harvest-delay or on-tree holding recommendation is adopted. Obtain a suitable collection technique, stage acceptance criteria, preparation endpoint and storage method before treating this as an executable food-harvest route. Nursery and field references do not validate greenhouse, container or water-based production.

[^sarawak-dabai-package]: [Department of Agriculture Sarawak — Dabai Technology Package; publication date unspecified](https://doa.sarawak.gov.my/web/attachment/show/?docid=UHlZSGViL2tCT3Z6S2doMHFPRVgrUT09OjrnVUoRHjYdTFW2D9HnNkXj).

[^lau-brooke-dabai-maturation]: [Lau Cheng Yuon and Pearlycia Brooke — Changes to Dabai Fruit during Maturation Process, Agriculture Research Centre, Semongok; publication date unspecified](https://doa.sarawak.gov.my/web/attachment/show/?docid=Sytnc1hqNmVkNmMyamtibkJWK3dCZz09OjopNYNxzzJLLOcTkA9wbeUz).

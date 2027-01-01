---
type: Procedure
title: Sow Tahitian chestnut for nursery establishment
description: Whole-fruit sowing and initial nursery care from a Pacific agroforestry
  profile.
status: draft
sources:
- id: pauku-inocarpus2006
  title: Richard L. Pauku — Inocarpus fagifer (Tahitian chestnut), version 2.1, April
    2006; in C. R. Elevitch (ed.), Species Profiles for Pacific Island Agroforestry,
    Permanent Agriculture Resources
  resource: https://raskisimani.com/wp-content/uploads/2013/01/inocarpus-tahitian-chestnut.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: whole
    kind: recommendation
    statement: Sow the whole fruit, retaining its mesocarp.
    applicability:
      conditions: Pauku 2006 Pacific agroforestry seed guidance; local nursery controls
        and stock-specific performance unresolved.
    evidence:
    - source_id: pauku-inocarpus2006
      relation: supports
      locator: Printed p. 7, Propagation by seed — Seed processing
  - id: medium
    kind: recommendation
    statement: Use a well-drained soil, potting mix or coir.
    applicability:
      conditions: Pauku 2006 Pacific agroforestry seed guidance; local nursery controls
        and stock-specific performance unresolved.
    evidence:
    - source_id: pauku-inocarpus2006
      relation: supports
      locator: Printed p. 7, Propagation by seed — Media
  - id: depth
    kind: recommendation
    statement: Pauku specifies a sowing depth of 3–5 cm.
    applicability:
      conditions: Pauku 2006 Pacific agroforestry seed guidance; local nursery controls
        and stock-specific performance unresolved.
    evidence:
    - source_id: pauku-inocarpus2006
      relation: supports
      locator: Printed p. 7, Propagation by seed — Germination
    quantity:
      property: sowing_depth
      unit: cm
      min: 3
      max: 5
      basis: Source-stated burial depth; reference point on the large fruit is not
        specified.
  - id: shade
    kind: recommendation
    statement: Provide 30–50% shade for germinated seeds.
    applicability:
      conditions: Pauku 2006 Pacific agroforestry seed guidance; local nursery controls
        and stock-specific performance unresolved.
    evidence:
    - source_id: pauku-inocarpus2006
      relation: supports
      locator: Printed p. 7, Propagation by seed — Growing area
    quantity:
      property: nursery_shade
      unit: '%'
      min: 30
      max: 50
      basis: Shade described in the source; not a measured PPFD target or final field-light
        requirement.
  - id: water
    kind: recommendation
    statement: Water regularly until first leaves emerge; avoid excessive watering.
    applicability:
      conditions: Pauku 2006 Pacific agroforestry seed guidance; local nursery controls
        and stock-specific performance unresolved.
    evidence:
    - source_id: pauku-inocarpus2006
      relation: supports
      locator: Printed p. 7, Propagation by seed — Growing area
  relations:
  - predicate: applies_to
    target: /crops/tahitian-chestnut.md
---

# Sow Tahitian chestnut for nursery establishment

## Prepare the nursery

Start with confirmed [Tahitian chestnut](../crops/tahitian-chestnut.md) stock. Record source tree or supplier, local selection, collection date and storage history. Obtain suitable nursery containers and a local plan for drainage, nutrition, moisture assessment and later transfer. This task uses Pauku's seed guidance; it does not supply food handling or a full field-planting method.

Resolve the sowing-depth reference point with the nursery before using the numerical instruction below: the source does not specify whether it measures to the fruit's top, centre or base. No universal dimension has been invented for the containers.

## Sow and provide initial care

1. <a id="whole"></a>Sow the whole fruit, retaining its mesocarp.[^pauku-inocarpus2006] Keep food processing separate from planting-material preparation.
2. <a id="medium"></a>Use a well-drained soil, potting mix or coir.[^pauku-inocarpus2006] These are alternatives, not a prescribed blend. Obtain an appropriate prepared nursery medium; no home heat-treatment method is supplied here.
3. <a id="depth"></a>Pauku specifies a sowing depth of 3–5 cm.[^pauku-inocarpus2006] Preserve the unresolved measurement reference noted above.
4. <a id="shade"></a>Provide 30–50% shade for germinated seeds.[^pauku-inocarpus2006] This is a nursery setting, not a permanent orchard recommendation.
5. <a id="water"></a>Water regularly until first leaves emerge; avoid excessive watering.[^pauku-inocarpus2006] Water volume and moisture threshold need the local nursery plan.

## Follow-up

Record emergence and the first leaves separately for each batch. When a batch fails to progress, compare seed history and actual nursery conditions with its plan; absence of an emerged seedling alone does not identify a cause. Distinguish prolonged wetness or visible deterioration from a batch for which no emergence has yet been observed. Seek nursery assessment before discarding uncertain stock or applying a treatment. These are editorial checks, not a validated viability assay.

Do not transplant solely because a first leaf appears. Obtain hardening and root/shoot readiness criteria, then a field plan with site, layout, planting depth and establishment care. The [source record](../sources/tahitian-chestnut-research.md) names further sections to inspect and unresolved measurements. No local trial or outcome is represented by this procedure.


[^pauku-inocarpus2006]: [Richard L. Pauku — Inocarpus fagifer (Tahitian chestnut), version 2.1, April 2006; in C. R. Elevitch (ed.), Species Profiles for Pacific Island Agroforestry, Permanent Agriculture Resources](https://raskisimani.com/wp-content/uploads/2013/01/inocarpus-tahitian-chestnut.pdf).

Continue with the [nursery-to-field planning guide](../guides/tahitian-chestnut-outplanting.md) for readiness and layout decisions; it does not replace a root-ball-matched planting method.

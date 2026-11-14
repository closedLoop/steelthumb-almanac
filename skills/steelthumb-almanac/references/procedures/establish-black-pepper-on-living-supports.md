---
type: Procedure
title: Establish black pepper on living supports
description: Panniyur 1 field branch with local soil inputs and wilt investigation.
status: draft
sources:
- id: tnau-pepper
  title: TNAU — Pepper
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_pepper.html
- id: iisr-gap
  title: ICAR-IISR — Good Agricultural Practices for Black Pepper, 2026
  resource: https://www.spices.res.in/storage/app/public/media/Good_Agricultural_Practices_for_Black_Pepper__11_.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: layout
    kind: recommendation
    statement: TNAU specifies a 3 × 3 m layout for Panniyur 1.
    applicability:
      conditions: Selected single-crop regional branch, not multitier spacing.
    evidence:
    - source_id: tnau-pepper
      relation: supports
      locator: Planting
    quantity:
      property: support_spacing
      unit: m
      value: 3
      basis: Panniyur 1 square layout.
  - id: planting
    kind: recommendation
    statement: TNAU plants two rooted cuttings per living support in June–July, using a 50 cm cube pit
      amended with compost or farmyard manure.
    applicability:
      conditions: Southern-Indian monsoon route; pit depth is not burial depth.
    evidence:
    - source_id: tnau-pepper
      relation: supports
      locator: Planting
    quantity:
      property: cuttings_per_support
      unit: count
      value: 2
      basis: Rooted cuttings per standard in selected regional route.
  - id: training
    kind: recommendation
    statement: Tie growing shoots to the supports and protect young vines from hot sun.
    applicability:
      conditions: Established living supports, not unsupported bush pepper.
    evidence:
    - source_id: iisr-gap
      relation: supports
      locator: Printed page 16 — Cultural Practices
  - id: decline
    kind: descriptive
    statement: Collar infection with rapid whole-vine wilt, leaf loss and collapse warrants a foot-rot
      investigation.
    applicability:
      conditions: Suggestive pattern, not confirmed pathogen diagnosis.
    evidence:
    - source_id: iisr-gap
      relation: supports
      locator: Printed page 19 — Foot Rot, Symptoms
  - id: drainage
    kind: recommendation
    statement: Prevent water stagnation and avoid root injury.
    applicability:
      conditions: Cultural component of foot-rot management.
    evidence:
    - source_id: iisr-gap
      relation: supports
      locator: Printed page 20 — Cultural Practices
  relations:
  - predicate: applies_to
    target: /crops/black-pepper.md
---

# Establish black pepper on living supports

Use identified climbing stock and healthy established living supports suited to the site. Arrange drainage, water access and local soil testing before planting. Newly planted support trees are not immediately ready to carry a mature vine. Choose this regional branch only where the monsoon and crop environment apply.

<a id="layout"></a>
TNAU specifies a 3 × 3 m layout for Panniyur 1.[^tnau-pepper]

<a id="planting"></a>
TNAU plants two rooted cuttings per living support in June–July, using a 50 cm cube pit amended with compost or farmyard manure.[^tnau-pepper]

<a id="training"></a>
Tie growing shoots to the supports and protect young vines from hot sun.[^iisr-gap]

Editorial implementation: mark support locations, prepare stations beside the supports and place each rooted cutting with its nursery root ball intact. Keep the existing stem/medium level; excavating a deep pit does not mean burying the stem that deeply. Refill, water and secure developing shoots. TNAU specifies an amendment range, while the newer IISR program adds other inputs; obtain a soil-based plan rather than combining packages. Avoid disturbing roots during weed removal.

Maintain water access through dry periods and inspect canopy shade, attachment and drainage after storms. The precise irrigation volume and soil-specific nutrient amounts are unresolved here. Do not copy the selected cultivar layout to every intercropping system or bush plant.

## Investigate declining vines

<a id="decline"></a>
Collar infection with rapid whole-vine wilt, leaf loss and collapse warrants a foot-rot investigation.[^iisr-gap]

<a id="drainage"></a>
Prevent water stagnation and avoid root injury.[^iisr-gap]

Record whether symptoms began with leaf lesions, collar damage, root-zone drying or waterlogging. Keep suspect material out of propagation, document spread and seek local plant-health diagnosis. Correct drainage where water stagnates; diagnosis determines removal or other treatment. This draft supplies no pesticide recipe. Record subsequent condition of neighboring vines separately from the intervention and refer continued losses.

[Harvest](harvest-black-pepper-spikes.md) · [Crop](../crops/black-pepper.md). Protected growing and soilless settings are not derived from this field route.


[^tnau-pepper]: [TNAU — Pepper](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_pepper.html).
[^iisr-gap]: [ICAR-IISR — Good Agricultural Practices for Black Pepper, 2026](https://www.spices.res.in/storage/app/public/media/Good_Agricultural_Practices_for_Black_Pepper__11_.pdf).

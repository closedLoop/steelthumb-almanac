---
type: Guide
title: Gomenzer in Swedish supplier guidance
description: A distinct dense-greens branch and unheated-greenhouse lead, with care controls unresolved.
status: draft
sources:
- id: runaberg-gomenzer
  title: Runåbergs Fröer — Gomenzer, product 1370
  resource: https://en.runabergsfroer.se/?p=1026
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Runåbergs lists March–September sowing, 1 cm depth and sun to partial shade for Gomenzer.
    applicability:
      conditions: Runåbergs Gomenzer product 1370; Swedish supplier instructions for dense young-leaf
        production, not a trial across Sweden.
    evidence:
    - source_id: runaberg-gomenzer
      relation: supports
      locator: 'Product facts: sowing time, depth and location'
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Supplier product instruction; not the African nursery depth.
  - id: layout
    kind: recommendation
    statement: Its young-greens layout is 2–5 cm between plants and 25 cm between rows.
    applicability:
      conditions: Runåbergs Gomenzer product 1370; Swedish supplier instructions for dense young-leaf
        production, not a trial across Sweden.
    evidence:
    - source_id: runaberg-gomenzer
      relation: supports
      locator: Cultivation advice — Spacing
    quantity:
      property: plant_spacing
      unit: cm
      min: 2
      max: 5
      basis: Dense supplier young-greens route; rows 25 cm.
  - id: stage
    kind: descriptive
    statement: The supplier’s prose harvests Gomenzer at 20–25 cm height and reports quicker bolting during
      bright summer months.
    applicability:
      conditions: Runåbergs Gomenzer product 1370; Swedish supplier instructions for dense young-leaf
        production, not a trial across Sweden.
    evidence:
    - source_id: runaberg-gomenzer
      relation: supports
      locator: Information
    quantity:
      property: harvest_plant_height
      unit: cm
      min: 20
      max: 25
      basis: Prose harvest cue; separate product table height is 15–20 cm.
  - id: protected
    kind: descriptive
    statement: Runåbergs suggests unheated greenhouse sowing before spring tomatoes or after other crops
      are harvested.
    applicability:
      conditions: Runåbergs Gomenzer product 1370; Swedish supplier instructions for dense young-leaf
        production, not a trial across Sweden.
    evidence:
    - source_id: runaberg-gomenzer
      relation: supports
      locator: Information, greenhouse paragraph
---

# Gomenzer in Swedish supplier guidance

<a id="sow"></a>
Runåbergs lists March–September sowing, 1 cm depth and sun to partial shade for Gomenzer.[^runaberg-gomenzer]

<a id="layout"></a>
Its young-greens layout is 2–5 cm between plants and 25 cm between rows.[^runaberg-gomenzer]

<a id="stage"></a>
The supplier’s prose harvests Gomenzer at 20–25 cm height and reports quicker bolting during bright summer months.[^runaberg-gomenzer]

<a id="protected"></a>
Runåbergs suggests unheated greenhouse sowing before spring tomatoes or after other crops are harvested.[^runaberg-gomenzer]

These are directions for Runåbergs product 1370, not a trial establishing suitability throughout Sweden. Its table lists plant height differently from the prose harvest cue; the latter is retained as the actual harvest-stage description. The table’s maturity number is not adopted because its starting event is unestablished here.

The supplier does not give a full physical cutting method, feeding/watering protocol or greenhouse temperature/light controls on this page. Resolve those inputs before claiming an executable protected crop. The [African leaf-harvest methods](../procedures/harvest-ethiopian-kale.md) are alternatives from another context, not demonstrated steps for this dense product. For another supplier, the [Carina container branch](../procedures/grow-carina-potted-greens.md) supplies a nominal pot/count and picking method. It does not validate those settings for Runåbergs stock; medium and full geometry remain unresolved.

[Crop hub](../crops/ethiopian-kale.md) · [Sources](../sources/ethiopian-kale-research.md).


[^runaberg-gomenzer]: [Runåbergs Fröer — Gomenzer, product 1370](https://en.runabergsfroer.se/?p=1026).

---
type: Procedure
title: Sow mizuna or mibuna for repeated leaf picking
description: Direct sowing with a UK small-leaf layout and separately attributed germination context.
status: draft
sources:
- id: rhs-mizuna
  title: RHS Advice Team — How to grow mizuna and mibuna
  resource: https://www.rhs.org.uk/vegetables/mizuna-mibuna/grow-your-own
- id: takii-mizuna
  title: Takii — ミズナ・ミブナ栽培マニュアル (Mizuna and mibuna growing manual)
  resource: https://www.takii.co.jp/tsk/manual/mizunamibuna.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: In the UK, sow outdoors March–August; choose sun or light shade in summer.
    applicability:
      conditions: RHS UK outdoor mizuna and mibuna guidance; soil-grown plants for repeated small-leaf
        harvest.
    evidence:
    - source_id: rhs-mizuna
      relation: supports
      locator: Sowing outdoors; Getting Started
  - id: soil
    kind: recommendation
    statement: Prepare weed-free soil with garden compost or well-rotted manure to retain moisture.
    applicability:
      conditions: RHS UK outdoor mizuna and mibuna guidance; soil-grown plants for repeated small-leaf
        harvest.
    evidence:
    - source_id: rhs-mizuna
      relation: supports
      locator: Preparing The Ground
  - id: sow
    kind: recommendation
    statement: Water a 1 cm-deep drill, sow thinly, cover lightly and space rows 23 cm apart.
    applicability:
      conditions: RHS UK outdoor mizuna and mibuna guidance; soil-grown plants for repeated small-leaf
        harvest.
    evidence:
    - source_id: rhs-mizuna
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Drill depth; row spacing 23 cm. Metric wording retained.
  - id: thin
    kind: recommendation
    statement: Thin plants to 10–15 cm apart for repeated small-leaf picking.
    applicability:
      conditions: RHS UK outdoor mizuna and mibuna guidance; soil-grown plants for repeated small-leaf
        harvest.
    evidence:
    - source_id: rhs-mizuna
      relation: supports
      locator: Thinning out seedlings
    quantity:
      property: plant_spacing
      unit: cm
      min: 10
      max: 15
      basis: Small-leaf route, not full-sized rosettes.
  - id: germination
    kind: descriptive
    statement: Takii reports germination in 3–5 days at 20–25°C.
    applicability:
      conditions: Takii Japanese mizuna/mibuna manual; generic source guidance, not a named cultivar trial.
    evidence:
    - source_id: takii-mizuna
      relation: supports
      locator: 発芽と抽苔 — 発芽適温
    quantity:
      property: germination_duration
      unit: day
      min: 3
      max: 5
      basis: At 20–25°C; source does not explicitly distinguish air from medium temperature.
  - id: container
    kind: recommendation
    statement: RHS specifies containers at least 30 cm wide, filled with peat-free multipurpose compost.
    applicability:
      conditions: RHS UK container salad crop; numeric depth unestablished.
    evidence:
    - source_id: rhs-mizuna
      relation: supports
      locator: Sowing in containers
    quantity:
      property: minimum_container_width
      unit: cm
      value: 30
      basis: Width, not depth or volume.
  relations:
  - predicate: applies_to
    target: /crops/mizuna.md
  - predicate: applies_to
    target: /crops/mibuna.md
---

# Sow mizuna or mibuna for repeated leaf picking

Use labeled mizuna or mibuna seed, prepared soil and water. Select the local season before sowing; the calendar below is UK guidance. Choose small-leaf picking for this layout rather than a large Japanese rosette harvest.

<a id="season"></a>
In the UK, sow outdoors March–August; choose sun or light shade in summer.[^rhs-mizuna]

<a id="soil"></a>
Prepare weed-free soil with garden compost or well-rotted manure to retain moisture.[^rhs-mizuna]

<a id="sow"></a>
Water a 1 cm-deep drill, sow thinly, cover lightly and space rows 23 cm apart.[^rhs-mizuna]

<a id="thin"></a>
Thin plants to 10–15 cm apart for repeated small-leaf picking.[^rhs-mizuna]

## Germination context

<a id="germination"></a>
Takii reports germination in 3–5 days at 20–25°C.[^takii-mizuna]

This is a separate Japanese supplier estimate, not a tested UK emergence schedule or greenhouse thermostat setting. Record sowing, moisture and actual emergence. If emergence is poor, check depth, moisture and seed lot before assuming the crop has failed; exact local timing remains a packet/site input.

## Container boundary

<a id="container"></a>
RHS specifies containers at least 30 cm wide, filled with peat-free multipurpose compost.[^rhs-mizuna]

Numeric depth and usable plant count require container/cultivar evidence. Do not treat width as depth. The ground layout is not automatically an optimized pot arrangement; inspect the mix's fertilizer provision and actual product instructions before choosing a feeding schedule. These unresolved setup inputs prevent a complete bag route claim.

Continue [care](care-for-mizuna.md) and [harvest](harvest-mizuna.md). [Crop hub](../crops/mizuna.md) · [Sources](../sources/mizuna-research.md).


[^rhs-mizuna]: [RHS Advice Team — How to grow mizuna and mibuna](https://www.rhs.org.uk/vegetables/mizuna-mibuna/grow-your-own).
[^takii-mizuna]: [Takii — ミズナ・ミブナ栽培マニュアル (Mizuna and mibuna growing manual)](https://www.takii.co.jp/tsk/manual/mizunamibuna.html).


Shared RHS instructions apply to [mibuna](../crops/mibuna.md) as well as mizuna. Any Takii or Kyomizore context on this page remains under its separately recorded mizuna scope.

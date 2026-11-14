---
type: Procedure
title: Care for mizuna or mibuna and investigate decline
description: Moisture, flowering, pest exclusion and a preliminary basal-rot check.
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
  - id: water
    kind: recommendation
    statement: Keep soil moist and water during dry weather, especially while plants are young; weed regularly.
    applicability:
      conditions: RHS UK outdoor mizuna and mibuna guidance; soil-grown plants for repeated small-leaf
        harvest.
    evidence:
    - source_id: rhs-mizuna
      relation: supports
      locator: Watering; Weeding
  - id: flowering
    kind: recommendation
    statement: Moist soil, regular picking and shade in heat can delay flowering; remove developing flower
      stems.
    applicability:
      conditions: RHS UK outdoor mizuna and mibuna guidance; soil-grown plants for repeated small-leaf
        harvest.
    evidence:
    - source_id: rhs-mizuna
      relation: supports
      locator: Flowering
  - id: net
    kind: recommendation
    statement: Cover with insect netting immediately after sowing and secure the edges with soil to exclude
      pests.
    applicability:
      conditions: Takii Japanese mizuna/mibuna manual; generic source guidance, not a named cultivar trial.
    evidence:
    - source_id: takii-mizuna
      relation: supports
      locator: 防虫ネットの利用
  - id: soft-rot
    kind: descriptive
    statement: Takii describes soft rot as water-soaked basal spots that turn brown, soften and develop
      an unpleasant odor.
    applicability:
      conditions: Takii Japanese mizuna/mibuna manual; generic source guidance, not a named cultivar trial.
    evidence:
    - source_id: takii-mizuna
      relation: supports
      locator: 病害虫 — 軟腐病
  relations:
  - predicate: applies_to
    target: /crops/mizuna.md
  - predicate: applies_to
    target: /crops/mibuna.md
---

# Care for mizuna or mibuna and investigate decline

Use this after [sowing](sow-mizuna.md). Record cultivar, planting date and moisture conditions. Japanese exclusion and soft-rot guidance below retains its mizuna scope. The RHS moisture and flowering claims apply to both crops.

<a id="water"></a>
Keep soil moist and water during dry weather, especially while plants are young; weed regularly.[^rhs-mizuna]

<a id="flowering"></a>
Moist soil, regular picking and shade in heat can delay flowering; remove developing flower stems.[^rhs-mizuna]

<a id="net"></a>
Cover with insect netting immediately after sowing and secure the edges with soil to exclude pests.[^takii-mizuna]

<a id="soft-rot"></a>
Takii describes soft rot as water-soaked basal spots that turn brown, soften and develop an unpleasant odor.[^takii-mizuna]

## Distinguish before responding

Editorial check: a developing flower stem differs from collapsing tissue at the soil line. For early flowering, review heat/dryness and the sowing season and use the supported moisture/shade actions; do not promise reversal. Record whether subsequent leaves remain useful. For basal collapse, inspect discoloration, softness and moisture rather than diagnosing from wilting alone. The listed signs are a candidate pattern, not laboratory confirmation; persistent or spreading damage needs local plant-health diagnosis. No pesticide or rescue recipe is supplied.

Inspect net edges after thinning and maintenance. Record new damage separately from existing holes. Fertility depends on the actual soil/mix and product: source-specific Japanese fertilizer amounts are not silently converted into a generic pot dose. When flowering prevents worthwhile leaf picking, use a locally appropriate replacement sowing rather than assuming indefinite harvest.

[Harvest](harvest-mizuna.md) · [Crop hub](../crops/mizuna.md) · [Sources](../sources/mizuna-research.md).


[^rhs-mizuna]: [RHS Advice Team — How to grow mizuna and mibuna](https://www.rhs.org.uk/vegetables/mizuna-mibuna/grow-your-own).
[^takii-mizuna]: [Takii — ミズナ・ミブナ栽培マニュアル (Mizuna and mibuna growing manual)](https://www.takii.co.jp/tsk/manual/mizunamibuna.html).


Shared RHS instructions apply to [mibuna](../crops/mibuna.md) as well as mizuna. Any Takii or Kyomizore context on this page remains under its separately recorded mizuna scope.

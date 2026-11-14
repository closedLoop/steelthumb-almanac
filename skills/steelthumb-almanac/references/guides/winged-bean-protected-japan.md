---
type: Guide
title: 'Protected winged bean: Japanese trial evidence'
description: Ogasawara protected production and an unsuccessful shade treatment, with replication limits.
status: draft
sources:
- id: ogasawara-2002
  title: Tokyo Ogasawara Branch — Fiscal 2002 research results, Winged bean ecological characteristics
  resource: https://www.soumu.metro.tokyo.lg.jp/07ogasawara/farm/result/result_h14
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: spring-design
    kind: descriptive
    statement: The Ogasawara spring trial used Urizun, 1.2 m beds, 1 m plant spacing and single-row vertical
      cucumber netting.
    applicability:
      conditions: Fiscal 2002 research summary; pipe house with screened sides.
    evidence:
    - source_id: ogasawara-2002
      relation: supports
      locator: 2)(2)1 Spring protected cultivation, methods
    quantity:
      property: trial_bed_width
      unit: m
      value: 1.2
      basis: Bed width; plant spacing and single-row arrangement retained in statement.
  - id: spring-outcome
    kind: descriptive
    statement: Protected overwintered plants yielded about 80% of the outdoor comparison, with less typhoon-protection
      labour.
    applicability:
      conditions: Reported local comparison; replication and uncertainty not provided in summary.
    evidence:
    - source_id: ogasawara-2002
      relation: supports
      locator: 2)(2)1, result [1]
    quantity:
      property: relative_trial_yield
      unit: percent
      value: 80
      basis: Approximate protected overwintered-plant yield relative to outdoor comparison.
  - id: shade-failure
    kind: descriptive
    statement: In Ogasawara, 45% shading scarcely cooled the crop and substantially reduced growth and
      yield.
    applicability:
      conditions: Local trial against no shading; not all shade systems.
    evidence:
    - source_id: ogasawara-2002
      relation: supports
      locator: 2)(2)3 Shading and flower-removal treatments, results [1]–[2]
    quantity:
      property: trial_shading
      unit: percent
      value: 45
      basis: Treatment shading level.
---

# Protected winged bean: Japanese trial evidence

<a id="spring-design"></a>
The Ogasawara spring trial used Urizun, 1.2 m beds, 1 m plant spacing and single-row vertical cucumber netting.[^ogasawara-2002]

<a id="spring-outcome"></a>
Protected overwintered plants yielded about 80% of the outdoor comparison, with less typhoon-protection labour.[^ogasawara-2002]

<a id="shade-failure"></a>
In Ogasawara, 45% shading scarcely cooled the crop and substantially reduced growth and yield.[^ogasawara-2002]

The source reports experiments, not a turnkey greenhouse protocol. The spring comparison and the year-round sowing trial are distinct designs; do not merge their row counts. It does not specify enough about rooting medium, fertilization, irrigation, ventilation, pest exclusion or climate control to reproduce the complete system.

Use these findings to frame decisions: protection can have labour and yield tradeoffs, and adding shade is not established as a successful solution to production variability. The failed treatment is retained rather than removed from the evidence. No greenhouse temperature setpoint is inferred from the weather explanation.

Before implementation, obtain the full experimental report or a locally applicable production protocol, retain cultivar identity and define actual success measurements. There is no evidence here for hydroponic, aquaponic or aeroponic roots. [Japanese outdoor guidance](winged-bean-japan.md) · [Sources](../sources/winged-bean-japan-research.md) · [Crop](../crops/winged-bean.md).


[^ogasawara-2002]: [Tokyo Ogasawara Branch — Fiscal 2002 research results, Winged bean ecological characteristics](https://www.soumu.metro.tokyo.lg.jp/07ogasawara/farm/result/result_h14).

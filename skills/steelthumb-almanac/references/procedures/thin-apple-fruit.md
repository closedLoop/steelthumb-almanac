---
type: Procedure
title: Thin young apple fruit
description: Choose a regional fruitlet-thinning branch and remove excess apples for fruit size and quality.
status: draft
sources:
- id: rhs-apple-thinning
  title: RHS Advice Team — Fruit thinning
  resource: https://www.rhs.org.uk/fruit/fruit-trees/thinning
- id: umn-apple
  title: Marissa Schuh, Emily E. Hoover, Emily S. Tepe, Annie Klodd and Doug Foulk — Growing apples in
    the home garden; reviewed 2026
  resource: https://extension.umn.edu/fruit/growing-apples
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: uk-stage
    kind: recommendation
    statement: For inexperienced growers, RHS advises waiting until natural early-summer drop, except
      for malformed fruit; finish by mid-July.
    applicability:
      conditions: UK home-garden apple fruit thinning; not a global calendar.
    evidence:
    - source_id: rhs-apple-thinning
      relation: supports
      locator: When to thin fruit
  - id: cooking-spacing
    kind: recommendation
    statement: For cooking apples, retain one fruit every 15–23 cm.
    applicability:
      conditions: UK cooking apples; target larger individual fruit.
    evidence:
    - source_id: rhs-apple-thinning
      relation: supports
      locator: How to thin fruit — Apples
    quantity:
      property: retained_fruit_spacing
      unit: cm
      min: 15
      max: 23
      basis: Distance along fruit-bearing wood; one retained cooking apple per interval.
  - id: remove
    kind: recommendation
    statement: Remove selected excess apples with secateurs or long scissors, retaining strong, well-shaped
      fruit.
    applicability:
      conditions: Apple fruitlet removal; used as a disclosed tool-method adaptation for Minnesota branch.
    evidence:
    - source_id: rhs-apple-thinning
      relation: supports
      locator: How to thin fruit — Apples
  - id: minnesota-stage
    kind: recommendation
    statement: In Minnesota, thin at marble size after natural drop, typically late June or early July.
    applicability:
      conditions: Minnesota outdoor apple guidance.
    evidence:
    - source_id: umn-apple
      relation: supports
      locator: Thinning fruit
  - id: minnesota-spacing
    kind: recommendation
    statement: For best fruit quality, Minnesota guidance gives about 4–6 inches between retained apples.
    applicability:
      conditions: Minnesota home-garden apple trees.
    evidence:
    - source_id: umn-apple
      relation: supports
      locator: Thinning fruit
    quantity:
      property: retained_fruit_spacing
      unit: in
      min: 4
      max: 6
      basis: Approximate separation of apples on a branch; alternative to source cluster-count rule.
  relations:
  - predicate: applies_to
    target: ../crops/apple.md
---

# Thin young apple fruit

## Purpose and prerequisites

Manage an excessive set of young fruit on an identified, accessible [apple tree](../crops/apple.md). Record cultivar, fruit use, location and current fruit stage. Have secateurs or long scissors and a way to check distances. The UK cooking-apple branch and Minnesota branch below are alternatives; do not average their spacings. A dessert apple outside the Minnesota context needs a locally supported target before using this procedure.

## Choose timing and retention target

### UK cooking apples

<a id="uk-stage"></a>
For inexperienced growers, RHS advises waiting until natural early-summer drop, except for malformed fruit; finish by mid-July.[^rhs-apple-thinning]

<a id="cooking-spacing"></a>
For cooking apples, retain one fruit every 15–23 cm.[^rhs-apple-thinning]

### Minnesota apples

<a id="minnesota-stage"></a>
In Minnesota, thin at marble size after natural drop, typically late June or early July.[^umn-apple]

<a id="minnesota-spacing"></a>
For best fruit quality, Minnesota guidance gives about 4–6 inches between retained apples.[^umn-apple]

## Remove excess fruit

Work through the accessible fruit-bearing branches, choosing which fruit will remain under the selected branch's spacing target before cutting away extras.

<a id="remove"></a>
Remove selected excess apples with secateurs or long scissors, retaining strong, well-shaped fruit.[^rhs-apple-thinning]

The tool action is directly described by RHS for apples. Its use with Minnesota timing and spacing is an editorial combination, not a tested combined treatment. Neither numerical branch is a yield guarantee or a universal count for every tree size.

## Check and follow up

Editorial check: reassess the remaining set after each branch rather than removing fruit from memory. Record date, fruit stage, chosen branch, retained spacing and any accidental damage. If most fruit has already dropped, determine what remains before deciding that excess removal is needed. If fruit is diseased, broken branches threaten access or identity is uncertain, obtain the relevant diagnosis or support advice rather than treating spacing as the remedy.

At harvest, record fruit size and usable count; compare subsequent flowering and crop load separately. A single season does not establish that alternate-year cropping has been corrected. Use the [irregular-cropping guide](../guides/apple-irregular-cropping.md) and [source audit](../sources/apple-thinning-research.md). Flower-bud thinning, chemical thinning and commercial crop-load calibration are not supplied here.


[^rhs-apple-thinning]: [RHS Advice Team — Fruit thinning](https://www.rhs.org.uk/fruit/fruit-trees/thinning).
[^umn-apple]: [Marissa Schuh, Emily E. Hoover, Emily S. Tepe, Annie Klodd and Doug Foulk — Growing apples in the home garden; reviewed 2026](https://extension.umn.edu/fruit/growing-apples).

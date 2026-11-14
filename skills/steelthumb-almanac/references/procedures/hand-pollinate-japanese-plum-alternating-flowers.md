---
type: Procedure
title: Hand-pollinate Japanese plum by alternating flowers
description: A disclosed adaptation of Gunma college practice for overlapping donor and recipient bloom.
status: draft
sources:
- id: gunma-pollination
  title: Gunma Prefectural Agriculture and Forestry College — Japanese plum pollination, 2 April 2025
  resource: https://www.pref.gunma.jp/site/nourindai/701829.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: transfer
    kind: descriptive
    statement: Gunma agricultural college alternates gentle feather-duster strokes between donor flowers
      and recipient plum flowers.
    applicability:
      conditions: Reported institutional practice for Kiyo, Taiyo, Oishi Wase and other plums; use below
        is an editorial adaptation with separately verified donor compatibility.
    evidence:
    - source_id: gunma-pollination
      relation: supports
      locator: Orchard practice paragraph beginning 農林大では
  - id: repetition
    kind: descriptive
    statement: Gunma reports about six artificial-pollination sessions per season for Kiyo.
    applicability:
      conditions: Local institutional practice, not an experimentally optimized frequency or a prescription
        for every plum.
    evidence:
    - source_id: gunma-pollination
      relation: supports
      locator: Kiyo paragraph
    quantity:
      property: reported_sessions_per_season
      unit: session/season
      value: 6
      basis: Approximate reported Kiyo work frequency; no universal interval inferred.
  relations:
  - predicate: applies_to
    target: /crops/japanese-plum.md
---

# Hand-pollinate Japanese plum by alternating flowers

## Prerequisites

Identify the [Japanese plum](../crops/japanese-plum.md) recipient and a compatible donor; use [directed matches and local-overlap checks](../guides/japanese-plum-pollination-japan.md). Both must have accessible open flowers, with donor pollen available. Obtain a local demonstration if you cannot distinguish pollen-bearing donor flowers. A compatibility label alone does not establish viable pollen today.

Bring a clean, soft feather duster and work within safe reach. Use the [regional calm-weather guidance](../guides/japanese-plum-pollination-japan.md#weather); combining it with Gunma's method is editorial, not a tested multi-source protocol.

## Transfer

<a id="transfer"></a>
Gunma agricultural college alternates gentle feather-duster strokes between donor flowers and recipient plum flowers.[^gunma-pollination]

<a id="repetition"></a>
Gunma reports about six artificial-pollination sessions per season for Kiyo.[^gunma-pollination]

Editorial execution: gently brush open donor flowers, then open recipient flowers, returning repeatedly to the donor as you work. Keep the selected donor/recipient identities recorded. Stop if contact damages flowers or if donor flowers supply no observable pollen; resolve material and technique before continuing. No extender or stored-pollen dose is inferred for this direct method.

Repeat attention as more recipient flowers open, following locally supported cultivar guidance. The Kiyo session count is context, not a schedule for Honey Beat or Shiro and not an assurance of set.

## Follow-up

Record date, cultivar pair, flower stage, weather and handled branches. Observe initial set and later retained fruit separately. If set is poor, review frost, overlap, pollen condition and flower damage with a local advisor; do not conclude incompatibility from one attempt. This task covers direct transfer only. Quantitative viability testing, ideal flower age and optimized repetition remain open. [Source review](../sources/japanese-plum-pollination-methods.md).


[^gunma-pollination]: [Gunma Prefectural Agriculture and Forestry College — Japanese plum pollination, 2 April 2025](https://www.pref.gunma.jp/site/nourindai/701829.html).

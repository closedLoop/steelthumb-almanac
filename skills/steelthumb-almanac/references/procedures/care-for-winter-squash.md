---
type: Procedure
title: Care for winter squash
description: Bed moisture, fertility and investigation of fruit-set failure.
status: draft
sources:
- id: umd-winter-squash
  title: University of Maryland Extension — Growing Winter Squash in a Home Garden, updated April 5, 2023
  resource: https://extension.umd.edu/resource/growing-winter-squash-home-garden
- id: umd-vegetable-fertilizing
  title: Jon Traunfeld — Fertilizing Vegetable Gardens, Maryland Extension, revised April 2026
  resource: https://extension.umd.edu/resource/fertilizing-vegetable-gardens
- id: umd-squash-pollination
  title: University of Maryland Extension — Pollination Problems of Vegetables, updated February 20, 2023
  resource: https://extension.umd.edu/resource/pollination-problems-vegetables
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Water deeply at the plant base, especially during hot dry periods and fruit formation.
    applicability:
      conditions: Outdoor beds; no fixed liters or interval.
    evidence:
    - source_id: umd-winter-squash
      relation: supports
      locator: Growing and care — Watering
  - id: feed-stage
    kind: recommendation
    statement: Incorporate compost before planting; consider side-dressing as fruit forms.
    applicability:
      conditions: Combine with soil-test and product guidance below, not an automatic dose.
    evidence:
    - source_id: umd-winter-squash
      relation: supports
      locator: Planting winter squash facts — Fertilizer needs
  - id: fertility
    kind: recommendation
    statement: Base fertilizer selection on soil tests and crop needs; follow the product label for application
      amount.
    applicability:
      conditions: Soil-grown vegetables; no nutrient-solution recipe.
    evidence:
    - source_id: umd-vegetable-fertilizing
      relation: supports
      locator: Key points; Avoid fertilizer over-application
  - id: support
    kind: recommendation
    statement: Small-fruited winter squash can use a trellis if the growing fruit is supported.
    applicability:
      conditions: No trellis load rating or sling construction supplied.
    evidence:
    - source_id: umd-winter-squash
      relation: supports
      locator: Growing and care of winter squash
  - id: pollination
    kind: descriptive
    statement: Insufficient pollination can produce misshapen squash or loss of undeveloped fruit; cool
      wet weather can reduce bee activity.
    applicability:
      conditions: Candidate explanation, not diagnosis of every aborted or rotting fruit.
    evidence:
    - source_id: umd-squash-pollination
      relation: supports
      locator: Pollination problems can be the cause of deformed vegetables
  relations:
  - predicate: applies_to
    target: /crops/winter-squash.md
---

# Care for winter squash

Begin with established [winter squash](../crops/winter-squash.md), a record of amendments and access to the root zone. Keep competing weeds under control and inspect plants as fruit develops.

<a id="water"></a>
Water deeply at the plant base, especially during hot dry periods and fruit formation.[^umd-winter-squash]

<a id="feed-stage"></a>
Incorporate compost before planting; consider side-dressing as fruit forms.[^umd-winter-squash]

<a id="fertility"></a>
Base fertilizer selection on soil tests and crop needs; follow the product label for application amount.[^umd-vegetable-fertilizing]

<a id="support"></a>
Small-fruited winter squash can use a trellis if the growing fruit is supported.[^umd-winter-squash]

<a id="pollination"></a>
Insufficient pollination can produce misshapen squash or loss of undeveloped fruit; cool wet weather can reduce bee activity.[^umd-squash-pollination]

<a id="investigate"></a>
## Investigate fruit failure

Editorial observation sequence: distinguish absent flowers, fallen flowers, small fruit that stop enlarging and fruit that enlarge unevenly. Observe open flowers and visiting insects, and compare recent weather with the pollination explanation. Check water supply and visible injury separately. If decline continues despite suitable moisture and insect activity, seek local plant-health diagnosis before choosing a treatment. Record whether subsequent fruit develops normally after an identified constraint changes; an already lost fruit is not an expected recovery measure.

The source explains male and female flowers, with a small ovary beneath the female flower.[^umd-squash-pollination] No hand-pollination or protected-crop insect-management protocol has yet been adopted. Use [harvest](harvest-winter-squash.md) when fruit matures. [Source boundaries](../sources/winter-squash-research.md).


[^umd-winter-squash]: [University of Maryland Extension — Growing Winter Squash in a Home Garden, updated April 5, 2023](https://extension.umd.edu/resource/growing-winter-squash-home-garden).
[^umd-vegetable-fertilizing]: [Jon Traunfeld — Fertilizing Vegetable Gardens, Maryland Extension, revised April 2026](https://extension.umd.edu/resource/fertilizing-vegetable-gardens).
[^umd-squash-pollination]: [University of Maryland Extension — Pollination Problems of Vegetables, updated February 20, 2023](https://extension.umd.edu/resource/pollination-problems-vegetables).

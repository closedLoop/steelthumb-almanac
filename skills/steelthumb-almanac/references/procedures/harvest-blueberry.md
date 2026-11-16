---
type: Procedure
title: Prune, diagnose chlorosis, and harvest blueberries
description: Renew aging canes by climate group, distinguish high-pH iron chlorosis from waterlogged root rot, and pick at full dusky-blue ripeness.
status: draft
sources:
- id: rhs-blueberry
  title: RHS — How to grow blueberries
  resource: https://www.rhs.org.uk/fruit/blueberries/grow-your-own
- id: umn-blueberry
  title: UMN Extension — Growing blueberries in the home garden
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-blueberries-in-the-home-garden
- id: uf-blueberry
  title: UF/IFAS Gardening Solutions — Blueberries
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/blueberries/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: dormant-cane-balance
    kind: recommendation
    statement: On established temperate bushes from about year three onward, prune during dormancy (ideally late winter once plump fruit buds can be told apart from flat leaf buds) to maintain roughly equal thirds of young, mid-aged, and fruiting canes by cutting up to a quarter of the oldest woody stems low.
    applicability:
      conditions: Established northern or UK highbush shrubs; Florida warm-winter shrubs also receive summer post-harvest topping.
    evidence:
    - source_id: rhs-blueberry
      relation: supports
      locator: Pruning and training
    - source_id: umn-blueberry
      relation: supports
      locator: Pruning
  - id: summer-postharvest-topping
    kind: recommendation
    statement: In mild-winter Florida gardens, shorten tall canes by one-quarter to one-third shortly after summer harvest so new flower-bud wood develops before autumn, then thin old unproductive canes from years four to five onward during dormancy.
    applicability:
      conditions: Southern highbush and rabbiteye bushes in warm mild-winter climates; do not apply late summer cuts in freeze-prone northern zones.
    evidence:
    - source_id: uf-blueberry
      relation: supports
      locator: Pruning
  - id: investigate
    kind: recommendation
    statement: When leaves yellow between veins (chlorosis), turn light green or prematurely red, and shoot growth stalls, test soil and irrigation-water pH first (looking for pH above 5.5 blocking iron uptake) and inspect root drainage for Phytophthora saturation before adding nitrogen fertilizer.
    applicability:
      conditions: Distinguishing alkaline-pH nutrient lockup from poorly drained root rot or nitrogen starvation.
    evidence:
    - source_id: umn-blueberry
      relation: supports
      locator: Soil preparation / Common problems
    - source_id: uf-blueberry
      relation: supports
      locator: Diseases / Watering and Fertilizing
  - id: pick-ripe
    kind: recommendation
    statement: Harvest berries individually over several weeks once fruit turns uniformly dusky blue from stem scar to calyx and gives slightly when gently squeezed, tasting one berry before stripping the cluster.
    applicability:
      conditions: Fresh table maturity; blueberries do not sweeten noticeably once picked early.
    evidence:
    - source_id: umn-blueberry
      relation: supports
      locator: Harvesting and storage
    - source_id: rhs-blueberry
      relation: supports
      locator: Harvesting
  - id: cold-unwashed-storage
    kind: recommendation
    statement: Refrigerate harvested berries unwashed in a shallow layer for up to about one week and rinse only immediately before eating to slow mold growth.
    applicability:
      conditions: Short fresh cold storage of undamaged hand-picked berries.
    evidence:
    - source_id: umn-blueberry
      relation: supports
      locator: Harvesting and storage
  relations:
  - predicate: applies_to
    target: /crops/blueberry.md
---

# Prune, diagnose chlorosis, and harvest blueberries

Manage fruiting wood and inspect foliage health on established [blueberry](../crops/blueberry.md) plantings before collecting multi-pass harvests.

## Pruning by climate branch

<a id="dormant-cane-balance"></a>
On established temperate bushes from about year three onward, prune during dormancy (ideally late winter once plump fruit buds can be told apart from flat leaf buds) to maintain roughly equal thirds of young, mid-aged, and fruiting canes by cutting up to a quarter of the oldest woody stems low.[^rhs-blueberry][^umn-blueberry]

<a id="summer-postharvest-topping"></a>
In mild-winter Florida gardens, shorten tall canes by one-quarter to one-third shortly after summer harvest so new flower-bud wood develops before autumn, then thin old unproductive canes from years four to five onward during dormancy.[^uf-blueberry]

## Diagnosing leaf yellowing vs. root decline

<a id="investigate"></a>
When leaves yellow between veins (chlorosis), turn light green or prematurely red, and shoot growth stalls, test soil and irrigation-water pH first (looking for pH above 5.5 blocking iron uptake)[^umn-blueberry] and inspect root drainage for *Phytophthora* saturation before adding nitrogen fertilizer.[^uf-blueberry]

## Picking and postharvest handling

<a id="pick-ripe"></a>
Harvest berries individually over several weeks once fruit turns uniformly dusky blue from stem scar to calyx and gives slightly when gently squeezed, tasting one berry before stripping the cluster.[^umn-blueberry][^rhs-blueberry]

<a id="cold-unwashed-storage"></a>
Refrigerate harvested berries unwashed in a shallow layer for up to about one week and rinse only immediately before eating to slow mold growth.[^umn-blueberry]

[^rhs-blueberry]: [RHS — How to grow blueberries](https://www.rhs.org.uk/fruit/blueberries/grow-your-own).
[^umn-blueberry]: [UMN Extension — Growing blueberries in the home garden](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-blueberries-in-the-home-garden).
[^uf-blueberry]: [UF/IFAS Gardening Solutions — Blueberries](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/blueberries/).

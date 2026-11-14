---
type: Guide
title: Fig cold-storage decisions
description: Distinguishing a reported cooler setting from household shelter and cultivar tolerances.
status: draft
sources:
- id: unh-cold-fig
  title: Becky Sideman, UNH — Growing Figs in Cold New England Climates
  resource: https://colsa.unh.edu/resource/growing-figs-cold-new-england-climates
- id: psu-winter-fig
  title: Patricia A. Morgan, Penn State Master Gardener — Winterizing Your Fig Tree
  resource: https://extension.psu.edu/winterizing-your-fig-tree
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: study-storage
    kind: descriptive
    statement: UNH researchers held dormant fig stock at 40°F during winter before subsequent propagation
      and field experiments.
    applicability:
      conditions: Reported New Hampshire research handling; not an independently tested optimum or universal
        tolerance limit.
    evidence:
    - source_id: unh-cold-fig
      relation: supports
      locator: Growing figs at UNH — fall 2017 and November 2018 storage
    quantity:
      property: reported_storage_temperature
      unit: degF
      value: 40
      basis: Research storage cooler setting; not an outdoor hardiness threshold.
  - id: dark-storage
    kind: recommendation
    statement: Penn State advises insulated, unheated, preferably dark storage for dormant container figs.
    applicability:
      conditions: Pennsylvania Master Gardener advice; building performance must be checked.
    evidence:
    - source_id: psu-winter-fig
      relation: supports
      locator: 'Containered Figs: Bring Indoors'
---

# Fig cold-storage decisions

Use with [fig](../crops/fig.md) and the [New England winter task](../procedures/overwinter-fig-container-new-england.md). A building label such as garage or greenhouse does not specify the conditions experienced by a pot.

<a id="study-storage"></a>
UNH researchers held dormant fig stock at 40°F during winter before subsequent propagation and field experiments.[^unh-cold-fig]

<a id="dark-storage"></a>
Penn State advises insulated, unheated, preferably dark storage for dormant container figs.[^psu-winter-fig]

Editorial planning: measure the proposed space during cold weather and sunny daytime warming, record extremes near the plants and arrange a response if it cannot maintain the intended conditions. The research setting is an evidence-backed example to discuss with a local grower or adviser, not a validated control range. No thermostat deadband, heating design or humidity setpoint is inferred from it.

The UNH research article separately discusses in-ground protection and yields. Those comparisons do not test household pot storage against other temperatures. Do not treat overwintering survival as proof that the desired crop will ripen in a short summer. No comparative yield or treatment superiority claim is imported here.

The [UK routine](fig-container-care.md) and UNH container article also differ in medium and feed choices. Preserve the actual medium/product context when applying a water check. Neither a greenhouse storage space nor the research cooler is a hydroponic or year-round protected-fruiting system.

[Source limits and next work](../sources/fig-winter-research.md): cultivar-specific temperature bounds, budbreak response, repotting and locally demonstrated cold-climate production remain open.


[^unh-cold-fig]: [Becky Sideman, UNH — Growing Figs in Cold New England Climates](https://colsa.unh.edu/resource/growing-figs-cold-new-england-climates).
[^psu-winter-fig]: [Patricia A. Morgan, Penn State Master Gardener — Winterizing Your Fig Tree](https://extension.psu.edu/winterizing-your-fig-tree).

For the distinct in-ground experiments, see the [protected-fig evidence guide](fig-new-england-trial-evidence.md). Its table review does not change the limits of the dormant-pot storage example.

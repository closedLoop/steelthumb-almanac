---
type: Guide
title: Fig container care and fruiting checks
description: Feeding, seasonal shelter and investigation of dropped or unripe fruit.
status: draft
sources:
- id: rhs-fig
  title: RHS Advice Team — How to grow figs
  resource: https://www.rhs.org.uk/fruit/figs/grow-your-own
- id: uga-fig
  title: Bob Westerfield — Home Garden Figs, UGA Circular 945; reviewed April 19, 2023
  resource: https://fieldreport.caes.uga.edu/publications/C945/home-garden-figs/
- id: uc-sonoma-fig
  title: UC Master Gardener Program of Sonoma County — Figs
  resource: https://ucanr.edu/site/mg-sonoma/figs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: feed
    kind: recommendation
    statement: Apply an organic high-potassium liquid feed fortnightly during growth, stopping when fruit
      begins ripening.
    applicability:
      conditions: RHS UK home-garden figs; young container-grown tree, with local cultivar and frost planning
        required.
    evidence:
    - source_id: rhs-fig
      relation: supports
      locator: Feeding
    quantity:
      property: feed_interval
      unit: day
      value: 14
      basis: UK active season to ripening; concentration and application volume require product instructions.
  - id: winter
    kind: recommendation
    statement: In colder UK sites, move container trees to an unheated greenhouse, shed or porch from
      autumn until after the last spring frost.
    applicability:
      conditions: RHS UK home-garden figs; young container-grown tree, with local cultivar and frost planning
        required.
    evidence:
    - source_id: rhs-fig
      relation: supports
      locator: Winter protection
  - id: vigour
    kind: descriptive
    statement: Young or over-fertilized, vigorous figs can drop fruit before maturity.
    applicability:
      conditions: Georgia advisory differential, not a diagnosis of every fruit drop.
    evidence:
    - source_id: uga-fig
      relation: supports
      locator: Fruiting or a Lack of Fruiting — item 1
  - id: dry-spell
    kind: recommendation
    statement: Dry, hot conditions before ripening can impair fruit quality; supplemental water and mulch
      may help.
    applicability:
      conditions: Georgia ground-grown figs; investigate container moisture separately.
    evidence:
    - source_id: uga-fig
      relation: supports
      locator: Fruiting or a Lack of Fruiting — item 2
  - id: ripen-on-tree
    kind: descriptive
    statement: Figs ripen on the tree, not after picking.
    applicability:
      conditions: Sonoma advisory description of fig harvest physiology.
    evidence:
    - source_id: uc-sonoma-fig
      relation: supports
      locator: Fruiting
---

# Fig container care and fruiting checks

Use after [container planting](../procedures/plant-fig-container.md), with a named [fig](../crops/fig.md). This is an initial care guide. [UK established-bush pruning](../procedures/prune-fig-container-bush-uk.md) is now documented separately; indoor climate control remains incomplete.

<a id="feed"></a>
Apply an organic high-potassium liquid feed fortnightly during growth, stopping when fruit begins ripening.[^rhs-fig]

<a id="winter"></a>
In colder UK sites, move container trees to an unheated greenhouse, shed or porch from autumn until after the last spring frost.[^rhs-fig]

<a id="vigour"></a>
Young or over-fertilized, vigorous figs can drop fruit before maturity.[^uga-fig]

<a id="dry-spell"></a>
Dry, hot conditions before ripening can impair fruit quality; supplemental water and mulch may help.[^uga-fig]

<a id="ripen-on-tree"></a>
Figs ripen on the tree, not after picking.[^uc-sonoma-fig]

## Investigate before changing care

Editorial sequence: distinguish absent fruit, early fruit drop, hard fruit still attached and ripe fruit damaged before picking. Confirm cultivar/type and expected crop with the supplier; a pollen-dependent main crop is a different problem from a common-type fig. Check actual root-zone moisture and standing water using the planting task. Record recent feeding, vigorous shoot growth, heat, cold exposure and fruit stage. Review excess feeding when growth is unusually vigorous; obtain local diagnosis if decline persists after correcting an identified moisture problem.

A sheltered overwintering location is not a guarantee of survival in an Ontario or Swedish winter. The [New England winter task](../procedures/overwinter-fig-container-new-england.md) adds dormant watering and spring acclimation; temperature limits, ventilation and safe movement still need a local plan. Likewise, an unheated winter shelter is not a complete year-round greenhouse production system.

Use the chosen fertilizer's container-crop directions for concentration and volume; no grade-specific dose has been researched here. Record what was applied and subsequent growth/fruit retention. Repotting, root pruning and fan training remain unfinished tasks; follow the [scoped UK bush routine](../procedures/prune-fig-container-bush-uk.md) only where applicable, and do not remove potential fruiting wood to compensate for an unexplained failure to ripen.

[Harvest task](../procedures/harvest-figs.md) · [Source scope and disagreements](../sources/fig-research.md). Suggested monitoring is not recorded evidence of efficacy.


[^rhs-fig]: [RHS Advice Team — How to grow figs](https://www.rhs.org.uk/fruit/figs/grow-your-own).
[^uga-fig]: [Bob Westerfield — Home Garden Figs, UGA Circular 945; reviewed April 19, 2023](https://fieldreport.caes.uga.edu/publications/C945/home-garden-figs/).
[^uc-sonoma-fig]: [UC Master Gardener Program of Sonoma County — Figs](https://ucanr.edu/site/mg-sonoma/figs).

The RHS pruning FAQ gives an earlier feeding stop-point than the general growing guide used above. This is an unresolved source difference; see the [pruning source record](../sources/fig-pruning-research.md) before treating either as a cultivar-specific schedule.

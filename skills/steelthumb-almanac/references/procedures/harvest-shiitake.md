---
type: Procedure
title: Harvest shiitake
description: Identify and pick cultivated shiitake with an explicit cooking requirement.
status: draft
sources:
- id: cornell-harvest
  title: Cornell/UVM shiitake BMP (2013), Harvesting Shiitake
  resource: https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/6-harvesting-shiitake/
- id: anses-shiitake
  title: 'Boels and Bloch — Poisoning from shiitake mushrooms: what’s new since 2017? Vigil’Anses 13 (2021),
    pp. 7–10'
  resource: https://vigilanses.anses.fr/sites/default/files/VigilAnsesN13_March2021.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identify
    kind: recommendation
    statement: Positively identify every harvested mushroom as shiitake, even on inoculated logs; consult
      a mycologist or mushroom expert if uncertain.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-harvest
      relation: supports
      locator: Shiitake Look-a-Likes
  - id: stage
    kind: recommendation
    statement: Pick when gills are visible but the cap edge remains slightly turned under; size alone
      is not the harvest cue.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-harvest
      relation: supports
      locator: When to Harvest
  - id: pick
    kind: recommendation
    statement: Twist gently at the stem base, or cut the stem with a knife or curved scissors, minimizing
      bark damage.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-harvest
      relation: supports
      locator: Removing and Cleaning Shiitake Mushrooms
  - id: clean
    kind: recommendation
    statement: Brush away debris without washing for collection; use an open basket, paper sack or another
      ventilated container.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-harvest
      relation: supports
      locator: Removing and Cleaning Shiitake Mushrooms
  - id: cook
    kind: recommendation
    statement: Cook shiitake thoroughly before eating; raw or insufficiently cooked mushrooms can cause
      flagellate dermatitis, and brief stir-frying may be insufficient.
    applicability:
      conditions: Shiitake food preparation; not a validated cooking time-temperature recipe.
    evidence:
    - source_id: anses-shiitake
      relation: supports
      locator: pp. 7–9, skin reaction and Informing producers, restaurant professionals and consumers
  relations:
  - predicate: applies_to
    target: /crops/shiitake.md
---

# Harvest shiitake


## Starting point

Natural or [forced](force-shiitake-logs.md) fruiting on labeled [shiitake](../crops/shiitake.md) logs. Have a clean ventilated collecting container and, if needed, a cutting tool. This page is not a visual identification key.

## Steps

<a id="identify"></a>
Positively identify every harvested mushroom as shiitake, even on inoculated logs; consult a mycologist or mushroom expert if uncertain.[^cornell-harvest]

<a id="stage"></a>
Pick when gills are visible but the cap edge remains slightly turned under; size alone is not the harvest cue.[^cornell-harvest]

<a id="pick"></a>
Twist gently at the stem base, or cut the stem with a knife or curved scissors, minimizing bark damage.[^cornell-harvest]

<a id="clean"></a>
Brush away debris without washing for collection; use an open basket, paper sack or another ventilated container.[^cornell-harvest]

<a id="cook"></a>
Cook shiitake thoroughly before eating; raw or insufficiently cooked mushrooms can cause flagellate dermatitis, and brief stir-frying may be insufficient.[^anses-shiitake]

## Follow-up and limits

Record harvest date, log/strain and condition. For flattened caps, compare picking frequency with the stage cue on the next flush. For damaged mushrooms, document whether tissue was eaten or pins dried before selecting a response; the grower anecdotes in the source do not establish a universal pest remedy. Rest logs under the [fruiting procedure](force-shiitake-logs.md#rest).

No shelf life, refrigeration duration, dehydration/canning method or validated cooking schedule has been authored here. Obtain an appropriate food-preparation protocol before serving; brief warming is not established as sufficient. Uncertain mushroom identity is a stop condition for eating or selling it.


[^cornell-harvest]: [Cornell/UVM shiitake BMP (2013), Harvesting Shiitake](https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/6-harvesting-shiitake/).
[^anses-shiitake]: [Boels and Bloch — Poisoning from shiitake mushrooms: what’s new since 2017? Vigil’Anses 13 (2021), pp. 7–10](https://vigilanses.anses.fr/sites/default/files/VigilAnsesN13_March2021.pdf).

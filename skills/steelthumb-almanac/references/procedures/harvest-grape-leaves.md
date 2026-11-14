---
type: Procedure
title: Collect grape leaves for culinary preparation
description: Tender-leaf picking and initial cleaning, with vine and preservation limits.
status: draft
sources:
- id: usask-grape-leaves2021
  title: 'University of Saskatchewan — Grape leaves: harvesting and freezing for later use, 12 March 2021'
  resource: https://gardening.usask.ca/articles-and-lists/articles-recipes/grape-leaves.php
- id: oehler-grape-leaves2019
  title: 'Nellie Oehler — Preserving Grape Leaves, Ask Extension #555954, 26 April 2019'
  resource: https://ask.extension.org/kb/faq.php?id=555954
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: recommendation
    statement: Harvest early in the day from vines not treated with pesticides, choosing young, tender
      leaves about 10–12 cm wide.
    applicability:
      conditions: USask 2021 culinary grape-leaf collection from established identified vines; cultivar
        unspecified and no quantified vine-recovery trial.
    evidence:
    - source_id: usask-grape-leaves2021
      relation: supports
      locator: First harvest bullet
    quantity:
      property: culinary_leaf_width
      unit: cm
      min: 10
      max: 12
      basis: Suggested wrapper size, not plant-age readiness or a harvest-weight target.
  - id: pick
    kind: recommendation
    statement: Start two or three leaves back from the vine tip and remove only a few leaves before moving
      to another vine.
    applicability:
      conditions: USask 2021 culinary grape-leaf collection from established identified vines; cultivar
        unspecified and no quantified vine-recovery trial.
    evidence:
    - source_id: usask-grape-leaves2021
      relation: supports
      locator: Second harvest bullet
  - id: clean
    kind: recommendation
    statement: Rinse collected leaves in cool water, pat dry and snip off their stems.
    applicability:
      conditions: USask 2021 culinary grape-leaf collection from established identified vines; cultivar
        unspecified and no quantified vine-recovery trial.
    evidence:
    - source_id: usask-grape-leaves2021
      relation: supports
      locator: Third harvest bullet
  - id: storage
    kind: descriptive
    statement: USask identifies grape leaves as low-acid food and prefers freezing over canning.
    applicability:
      conditions: USask 2021 culinary grape-leaf collection from established identified vines; cultivar
        unspecified and no quantified vine-recovery trial.
    evidence:
    - source_id: usask-grape-leaves2021
      relation: supports
      locator: Final paragraph
  - id: canning-gap
    kind: descriptive
    statement: In her 2019 response, Oehler reported having no research-based grape-leaf canning recipe
      and recommended freezing.
    applicability:
      conditions: Historical Oregon extension response; not a current worldwide inventory of tested recipes.
    evidence:
    - source_id: oehler-grape-leaves2019
      relation: supports
      locator: Expert response
  relations:
  - predicate: applies_to
    target: /crops/grape.md
---

# Collect grape leaves for culinary preparation

## Purpose and prerequisites

Collect wrappers from an established, correctly identified culinary [grapevine](../crops/grape.md). Confirm stock identity and treatment history before picking; if these are unknown, resolve them first. Have clean snips and a clean collection container. The source does not establish a first-bearing-year harvest age or a yield-neutral removal percentage.

## Pick and clean

<a id="selection"></a>
Harvest early in the day from vines not treated with pesticides, choosing young, tender leaves about 10–12 cm wide.[^usask-grape-leaves2021]

<a id="pick"></a>
Start two or three leaves back from the vine tip and remove only a few leaves before moving to another vine.[^usask-grape-leaves2021]

<a id="clean"></a>
Rinse collected leaves in cool water, pat dry and snip off their stems.[^usask-grape-leaves2021]

Physical adaptation: use clean snips to detach the selected leaf by its stalk without cutting the growing shoot. This implements the source’s picking instruction; the tool choice is editorial, not a tested harvest treatment. Do not turn “a few” into a fixed whole-canopy allowance or repeatedly revisit the same vine without recovery evidence.

## Follow-up

Record the vine, collection date, leaves removed and subsequent growth. If leaves are tough or torn, compare age and handling with the selection cue before another harvest. Visible disease or uncertain contamination needs assessment, not an automatic declaration of suitability after rinsing. Stop picking from a declining vine and seek local crop-health advice. Effects on fruit crop and repeated leaf production remain unresolved.

## Preparation and storage handoff

<a id="storage"></a>
USask identifies grape leaves as low-acid food and prefers freezing over canning.[^usask-grape-leaves2021]

<a id="canning-gap"></a>
In her 2019 response, Oehler reported having no research-based grape-leaf canning recipe and recommended freezing.[^oehler-grape-leaves2019]

The source describes blanching and freezer packing, but this task ends after fresh collection and initial cleaning. Its brine ratio does not state a mass/volume basis; a separately reviewed preparation task must resolve that before reproducing numerical directions. No shelf-stable jar, fermentation or home-canning method is supplied here. Use a suitable complete recipe for subsequent cooking; rinsing is not that cooking step. [Source notes](../sources/grape-research.md).


[^usask-grape-leaves2021]: [University of Saskatchewan — Grape leaves: harvesting and freezing for later use, 12 March 2021](https://gardening.usask.ca/articles-and-lists/articles-recipes/grape-leaves.php).
[^oehler-grape-leaves2019]: [Nellie Oehler — Preserving Grape Leaves, Ask Extension #555954, 26 April 2019](https://ask.extension.org/kb/faq.php?id=555954).

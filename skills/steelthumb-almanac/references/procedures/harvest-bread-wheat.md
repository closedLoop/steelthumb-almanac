---
type: Procedure
title: Harvest and separate bread wheat
description: Spring-grain readiness and cutting, with an attributed small-plot threshing example.
status: draft
sources:
- id: johnny-grains
  title: 'Spring Grains: Key Growing Information — Johnny’s Selected Seeds, undated'
  resource: https://www.johnnyseeds.com/growers-library/farm-seed-cover-crops/grasses-millets-and-sorghums/grains-key-growing-information.html
- id: csu-home-wheat
  title: Growing Wheat in Your Home Garden — Deric Stowell, CSU Pueblo, Summer 2020
  resource: https://pueblo.extension.colostate.edu/growing-wheat-in-your-home-garden/
- id: tnau-wheat-care
  title: 'Wheat: After Cultivation — TNAU, undated'
  resource: https://agritech.tnau.ac.in/agriculture/agri_cropproduction_wheat_aftercultivation.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: For spring grain harvest, check for browning, drying plants and grain that is hardening
      rather than milky.
    applicability:
      conditions: Johnny’s US spring-grain guidance applied to spring bread wheat for mature grain; not
        an autumn cover-crop termination route.
    evidence:
    - source_id: johnny-grains
      relation: supports
      locator: Harvest
  - id: cut-dry
    kind: recommendation
    statement: Cut and bundle the grain crop for further drying; thresh and winnow once fully dried.
    applicability:
      conditions: Johnny’s US spring-grain guidance applied to spring bread wheat for mature grain; not
        an autumn cover-crop termination route.
    evidence:
    - source_id: johnny-grains
      relation: supports
      locator: Harvest
  - id: head-cutting
    kind: descriptive
    statement: Stowell reports cutting wheat heads with garden scissors and finishing their drying in
      a paper bag.
    applicability:
      conditions: Deric Stowell’s Pueblo Turkey Red garden account, Summer 2020; descriptive attempt,
        not a calibrated drying protocol.
    evidence:
    - source_id: csu-home-wheat
      relation: supports
      locator: Harvest paragraph beginning I used a pair of garden scissors
  - id: hand-thresh
    kind: descriptive
    statement: Stowell rubbed heads with gloved hands, but incomplete threshing caused grain loss during
      winnowing and required repeated threshing.
    applicability:
      conditions: Pueblo Turkey Red account; retain the failure with the method.
    evidence:
    - source_id: csu-home-wheat
      relation: supports
      locator: Threshing paragraph beginning I didn’t find a very satisfactory way
  - id: winnow
    kind: descriptive
    statement: He used a small fan and a box below it to separate chaff and catch kernels, then did further
      cleaning before milling.
    applicability:
      conditions: Pueblo Turkey Red account; no fan-speed or cleaning-efficiency result.
    evidence:
    - source_id: csu-home-wheat
      relation: supports
      locator: Winnowing and extra cleaning paragraphs
  - id: tnau-ready
    kind: descriptive
    statement: TNAU’s harvest cues are hard grain and dry, brittle straw.
    applicability:
      conditions: TNAU Tamil Nadu wheat field guidance; identified locally suited bread-wheat material
        and irrigation access. Not all India or a container recipe.
    evidence:
    - source_id: tnau-wheat-care
      relation: supports
      locator: Harvesting
  - id: tnau-separate
    kind: recommendation
    statement: Thresh and winnow the harvested grain.
    applicability:
      conditions: TNAU Tamil Nadu wheat field guidance; identified locally suited bread-wheat material
        and irrigation access. Not all India or a container recipe.
    evidence:
    - source_id: tnau-wheat-care
      relation: supports
      locator: Harvesting
  relations:
  - predicate: applies_to
    target: /crops/bread-wheat.md
---

# Harvest and separate bread wheat

Prepare cutting tools, clean collection surfaces, a dry working area and labeled containers for [bread wheat](../crops/bread-wheat.md). Arrange a grain processor or an appropriate small-lot cleaning method before cutting. Keep cultivar and harvest lots identifiable.

## Readiness and cutting

<a id="ready"></a>
For spring grain harvest, check for browning, drying plants and grain that is hardening rather than milky.[^johnny-grains]

<a id="cut-dry"></a>
Cut and bundle the grain crop for further drying; thresh and winnow once fully dried.[^johnny-grains]

These supplier cues concern spring grain. Check several heads across the planting; injury-related browning alone does not establish maturity. Confirm winter-cultivar readiness with its local guide rather than assuming an identical calendar.

## A documented hand method and its limitation

<a id="head-cutting"></a>
Stowell reports cutting wheat heads with garden scissors and finishing their drying in a paper bag.[^csu-home-wheat]

<a id="hand-thresh"></a>
Stowell rubbed heads with gloved hands, but incomplete threshing caused grain loss during winnowing and required repeated threshing.[^csu-home-wheat]

<a id="winnow"></a>
He used a small fan and a box below it to separate chaff and catch kernels, then did further cleaning before milling.[^csu-home-wheat]

Editorial adaptation for a small lot: first try separation on a small sample over a clean catching surface. Inspect the supposedly empty heads and discarded chaff for retained kernels before processing the full lot. If release is incomplete, revisit drying and threshing with an experienced grower rather than increasing airflow and discarding grain. Record lost or damaged grain and check whether a handling change improves separation. The account supports feasibility of hand handling, not efficiency or food quality.

## Tamil Nadu harvest branch

<a id="tnau-ready"></a>
TNAU’s harvest cues are hard grain and dry, brittle straw.[^tnau-wheat-care]

<a id="tnau-separate"></a>
Thresh and winnow the harvested grain.[^tnau-wheat-care]

The TNAU passage does not specify a hand cutting tool or height. Using the documented scissors method above would be an editorial adaptation, not a Tamil Nadu trial result. Arrange a suitable thresher or trial a small hand-separated lot; retain the loss checks above. The regional cue does not resolve measured drying, storage or grain-quality assessment.

## Stop before unmeasured storage or food processing

Dry appearance is not a measured storage endpoint. Obtain wheat-specific moisture measurement, instrument calibration, storage conditions and food-quality assessment before storing or milling. This collection supplies no storage approval, shelf life, mill setting, toxin-screening method or baking recipe. The source's paper-bag action is not evidence that bagging damp heads is a complete drying process. [Source notes](../sources/bread-wheat-research.md) retain those gaps and the original grower’s incomplete-threshing result.


[^johnny-grains]: [Spring Grains: Key Growing Information — Johnny’s Selected Seeds, undated](https://www.johnnyseeds.com/growers-library/farm-seed-cover-crops/grasses-millets-and-sorghums/grains-key-growing-information.html).
[^csu-home-wheat]: [Growing Wheat in Your Home Garden — Deric Stowell, CSU Pueblo, Summer 2020](https://pueblo.extension.colostate.edu/growing-wheat-in-your-home-garden/).

[^tnau-wheat-care]: [Wheat: After Cultivation — TNAU, undated](https://agritech.tnau.ac.in/agriculture/agri_cropproduction_wheat_aftercultivation.html).

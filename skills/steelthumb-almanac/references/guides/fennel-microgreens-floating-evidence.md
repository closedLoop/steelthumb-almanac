---
type: Guide
title: Fennel microgreens in floating hydroponics
description: Interpret a Zagreb experiment without transferring its settings to mature bulb production.
status: draft
sources:
- id: fabek-uher-microgreens-2023
  title: Fabek Uher et al. (2023) — Alfalfa, Cabbage, Beet and Fennel Microgreens in Floating Hydroponics—Perspective
    Nutritious Food? Plants 12, 2098
  resource: https://doi.org/10.3390/plants12112098
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: descriptive
    statement: The study grew Foeniculum vulgare cultivar Aganarpo as microgreens in a heated Zagreb greenhouse.
    applicability:
      conditions: Spring 2021 heated-greenhouse experiment at University of Zagreb, Croatia; fennel microgreens,
        not mature bulb yield or a validated home protocol.
    evidence:
    - source_id: fabek-uher-microgreens-2023
      relation: supports
      locator: Section 4.1, printed p. 7
  - id: substrate
    kind: descriptive
    statement: Seeds were sown in perlite-filled polystyrene trays, then moved to a floating nutrient
      basin after germination.
    applicability:
      conditions: Spring 2021 heated-greenhouse experiment at University of Zagreb, Croatia; fennel microgreens,
        not mature bulb yield or a validated home protocol.
    evidence:
    - source_id: fabek-uher-microgreens-2023
      relation: supports
      locator: Section 4.1, printed p. 7
  - id: density
    kind: descriptive
    statement: The fennel sowing rate was 333 g/m².
    applicability:
      conditions: Spring 2021 heated-greenhouse experiment at University of Zagreb, Croatia; fennel microgreens,
        not mature bulb yield or a validated home protocol.
    evidence:
    - source_id: fabek-uher-microgreens-2023
      relation: supports
      locator: Section 4.1, printed p. 7
    quantity:
      property: experimental_seed_mass_per_area
      unit: g/m2
      value: 333
      basis: Study seed mass per growing area, not a recommended optimum.
  - id: initial-ph
    kind: descriptive
    statement: The methods specify nutrient-solution pH 5.5–5.8 at preparation.
    applicability:
      conditions: Spring 2021 heated-greenhouse experiment at University of Zagreb, Croatia; fennel microgreens,
        not mature bulb yield or a validated home protocol.
    evidence:
    - source_id: fabek-uher-microgreens-2023
      relation: supports
      locator: Section 4.1, printed p. 7
    quantity:
      property: initial_solution_ph
      unit: pH
      min: 5.5
      max: 5.8
      basis: Prepared solution description, distinct from measured values.
  - id: measured-ph
    kind: descriptive
    statement: Measured solution pH averaged 6.43, ranging from 6.05 to 6.97.
    applicability:
      conditions: Spring 2021 heated-greenhouse experiment at University of Zagreb, Croatia; fennel microgreens,
        not mature bulb yield or a validated home protocol.
    evidence:
    - source_id: fabek-uher-microgreens-2023
      relation: supports
      locator: Section 4.2, printed p. 7
    quantity:
      property: mean_measured_solution_ph
      unit: pH
      value: 6.43
      basis: Reported cultivation measurements; range 6.05–6.97.
  - id: methods-harvest
    kind: descriptive
    statement: Methods report scissors harvest of fennel on 25 May, 25 days after sowing.
    applicability:
      conditions: Spring 2021 heated-greenhouse experiment at University of Zagreb, Croatia; fennel microgreens,
        not mature bulb yield or a validated home protocol.
    evidence:
    - source_id: fabek-uher-microgreens-2023
      relation: supports
      locator: Section 4.1, printed p. 7
    quantity:
      property: reported_harvest_age
      unit: day
      value: 25
      basis: Methods value; sowing on 30 April 2021.
  - id: discussion-timing
    kind: descriptive
    statement: The discussion compares its fennel growing period with a cited 21-day parsley crop.
    applicability:
      conditions: Spring 2021 heated-greenhouse experiment at University of Zagreb, Croatia; fennel microgreens,
        not mature bulb yield or a validated home protocol.
    evidence:
    - source_id: fabek-uher-microgreens-2023
      relation: supports
      locator: Section 3, printed p. 4, paragraph citing El-Nakhel et al. [30]
    quantity:
      property: comparison_crop_age
      unit: day
      value: 21
      basis: Cited parsley comparison; do not silently replace the fennel methods value.
---

# Fennel microgreens in floating hydroponics

This study is a starting point for fennel microgreen research. It does not close the [bulb-fennel](../crops/bulb-fennel.md) hydroponic gap: harvested stage and material differ from the [Orazio bulb selection](../cultivars/bulb-fennel-orazio.md). The study is evidence that the described crop was cultivated, not that its settings are optimal across climates or equipment.

## Material and arrangement

<a id="material"></a>
The study grew Foeniculum vulgare cultivar Aganarpo as microgreens in a heated Zagreb greenhouse.[^fabek-uher-microgreens-2023]

<a id="substrate"></a>
Seeds were sown in perlite-filled polystyrene trays, then moved to a floating nutrient basin after germination.[^fabek-uher-microgreens-2023]

<a id="density"></a>
The fennel sowing rate was 333 g/m².[^fabek-uher-microgreens-2023]

No tray-mass conversion or seed-density optimum is inferred. The nutrient formula in the paper is not republished here as a mixing recipe. Before attempting a route, obtain a complete equipment plan: tray drainage/contact, basin volume, aeration, renewal, nutrient preparation, lighting and seed-lot suitability. The study description alone does not establish each operational decision.

## Prepared versus measured conditions

<a id="initial-ph"></a>
The methods specify nutrient-solution pH 5.5–5.8 at preparation.[^fabek-uher-microgreens-2023]

<a id="measured-ph"></a>
Measured solution pH averaged 6.43, ranging from 6.05 to 6.97.[^fabek-uher-microgreens-2023]

The reported measurements do not demonstrate that the prepared pH range was maintained. Do not turn either a starting value or an observed average into an optimal controller target. Inspect measurement timing and adjustment records, or seek author clarification, before reproducing a control regime. This guide adopts no yield advantage, chemical-composition comparison or human-health benefit from the experiment.

## Harvest timing needs clarification

<a id="methods-harvest"></a>
Methods report scissors harvest of fennel on 25 May, 25 days after sowing.[^fabek-uher-microgreens-2023]

<a id="discussion-timing"></a>
The discussion compares its fennel growing period with a cited 21-day parsley crop.[^fabek-uher-microgreens-2023]

Keep the methods value and discussion comparison visible. Their apparent timing inconsistency is unresolved; neither provides a guaranteed household harvest date. The cited parsley study was not inspected here. A practical procedure still needs stage-based readiness, cut height, handling, discard criteria and storage decisions. The shared [microgreen water and handling guide](microgreen-water-and-handling.md) identifies general production decisions, but is not a validation of this fennel experiment’s food safety.

Next work: inspect the named seed supplier’s current instructions, clarify harvest timing and basin management, then assemble and review a complete microgreen procedure. Aquaponics and aeroponics are separate evidence gaps. [Source inspection](../sources/fennel-microgreens-research.md).


[^fabek-uher-microgreens-2023]: [Fabek Uher et al. (2023) — Alfalfa, Cabbage, Beet and Fennel Microgreens in Floating Hydroponics—Perspective Nutritious Food? Plants 12, 2098](https://doi.org/10.3390/plants12112098).


The separate [Bronze substrate-tray route](../procedures/grow-fennel-microgreens.md) now offers an initial growing task. It does not reproduce this Aganarpo experiment. [Microgreen crop hub](../crops/fennel-microgreens.md).

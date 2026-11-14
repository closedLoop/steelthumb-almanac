---
type: Procedure
title: Establish food einkorn
description: Initial field layout and seed-delivery decisions; local care remains incomplete.
status: draft
sources:
- id: ltz-einkorn
  title: LTZ Augustenberg — Einkorn
  resource: https://ltz.landwirtschaft-bw.de/,Lde/Startseite/Kulturpflanzen/Einkorn
- id: ltz-einkorn2019
  title: 'Martina Reinsch — Einkorn, Hinweise zum Pflanzenbau: Ökologischer Landbau, LTZ, September 2019'
  resource: https://ltz.landwirtschaft-bw.de/site/pbs-bw-new/get/documents/MLR.LEL/PB5Documents/ltz_ka/Service/Schriftenreihen/Hinweise%20zum%20Pflanzenbau/%C3%96kolandbau/HinweisePflanzenbau_Einkorn_DL/Pflanzenbau%20Einkorn.pdf?attachment=true
- id: lk-kaernten-hulled2021
  title: Dominik Sima — Die Produktionstechnik, Landwirtschaftskammer Kärnten, 12 September 2021
  resource: https://ktn.lko.at/die-produktionstechnik%2B2400%2B3491449
- id: cultivari-einkorn
  title: 'Cultivari / Getreidezüchtungsforschung Darzau — Einkorn: ein Korn vom Feinsten'
  resource: https://www.cultivari.de/projekte/einkorn/einkornzuechtung
- id: rmsa-heritage2022
  title: 'Lee-Ann Hill and colleagues — Rocky Mountain Heritage Grain Trials: Heritage Grain Guidebook,
    September 2022'
  resource: https://projects.sare.org/media/pdf/g/r/a/grainGUIDEbook-webfinal.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rate
    kind: recommendation
    statement: LTZ gives a sowing rate of 80–120 kg/ha of hulled einkorn material.
    applicability:
      conditions: LTZ Augustenberg field guidance, Baden-Württemberg, undated page inspected 2026-09-28;
        named cultivar and local season need confirmation. Not a home-container or soilless trial.
    evidence:
    - source_id: ltz-einkorn
      relation: supports
      locator: Aussaat
    quantity:
      property: seeding_mass_rate
      unit: kg/ha
      min: 80
      max: 120
      basis: 'Vesen: hulled sowing material, not naked kernels or live-seed density.'
  - id: rows
    kind: recommendation
    statement: LTZ specifies 16–25 cm rows according to hoeing equipment.
    applicability:
      conditions: LTZ Augustenberg field guidance, Baden-Württemberg, undated page inspected 2026-09-28;
        named cultivar and local season need confirmation. Not a home-container or soilless trial.
    evidence:
    - source_id: ltz-einkorn
      relation: supports
      locator: Aussaat
    quantity:
      property: row_spacing
      unit: cm
      min: 16
      max: 25
      basis: Field rows matched to hoeing equipment; not within-row plant spacing.
  - id: seedbed
    kind: recommendation
    statement: Prepare a fine seedbed.
    applicability:
      conditions: LTZ Augustenberg field guidance, Baden-Württemberg, undated page inspected 2026-09-28;
        named cultivar and local season need confirmation. Not a home-container or soilless trial.
    evidence:
    - source_id: ltz-einkorn
      relation: supports
      locator: Bodenbearbeitung
  - id: delivery
    kind: recommendation
    statement: Adjust drill travel speed to prevent seed-tube blockage when sowing hulled material.
    applicability:
      conditions: LTZ Augustenberg field guidance, Baden-Württemberg, undated page inspected 2026-09-28;
        named cultivar and local season need confirmation. Not a home-container or soilless trial.
    evidence:
    - source_id: ltz-einkorn
      relation: supports
      locator: Aussaat
  - id: water
    kind: recommendation
    statement: Maintain an even water supply through flowering.
    applicability:
      conditions: LTZ Augustenberg field guidance, Baden-Württemberg, undated page inspected 2026-09-28;
        named cultivar and local season need confirmation. Not a home-container or soilless trial.
    evidence:
    - source_id: ltz-einkorn
      relation: supports
      locator: Standortansprüche
  - id: seasonal-habit
    kind: descriptive
    statement: The guide describes most einkorn genotypes as suitable for autumn or spring sowing, while
      cautioning that winter hardiness varies.
    applicability:
      conditions: LTZ September 2019 organic einkorn guide, Germany; field cultivation with locally suitable
        cultivar. Related LTZ guidance, not an independent trial or home/soilless protocol.
    evidence:
    - source_id: ltz-einkorn2019
      relation: supports
      locator: Printed page 3, Anbau
  - id: rate-scope
    kind: descriptive
    statement: The mass-rate range is an orientation for average conditions at the optimal sowing time,
      with possible adjustments for different timing.
    applicability:
      conditions: LTZ September 2019 organic einkorn guide, Germany; field cultivation with locally suitable
        cultivar. Related LTZ guidance, not an independent trial or home/soilless protocol.
    evidence:
    - source_id: ltz-einkorn2019
      relation: supports
      locator: Printed page 4, Saatdichte / Saatmenge
  - id: weed-risk
    kind: descriptive
    statement: Late row closure leaves einkorn fields vulnerable to weeds.
    applicability:
      conditions: LTZ September 2019 organic einkorn guide, Germany; field cultivation with locally suitable
        cultivar. Related LTZ guidance, not an independent trial or home/soilless protocol.
    evidence:
    - source_id: ltz-einkorn2019
      relation: supports
      locator: Printed page 4, Unkrautregulierung
  - id: harrow-stage
    kind: recommendation
    statement: The guide allows weed-harrowing from the three-leaf stage.
    applicability:
      conditions: LTZ September 2019 organic einkorn guide, Germany; field cultivation with locally suitable
        cultivar. Related LTZ guidance, not an independent trial or home/soilless protocol.
    evidence:
    - source_id: ltz-einkorn2019
      relation: supports
      locator: Printed page 4, Unkrautregulierung
    quantity:
      property: weed_harrow_start_stage
      unit: leaf
      value: 3
      basis: Crop leaf stage, not days since sowing; equipment speed/depth and soil-condition limits remain
        unspecified.
  - id: austrian-depth
    kind: recommendation
    statement: The Carinthian article gives einkorn a sowing depth of 2–4 cm.
    applicability:
      conditions: Carinthian organic field guidance, Austria, September 2021; autumn-sown einkorn branch.
        Regional guidance, not a controlled rate experiment or a global calendar.
    evidence:
    - source_id: lk-kaernten-hulled2021
      relation: supports
      locator: Anbau und Kulturführung, second paragraph
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 4
      basis: Regional field guidance for hulled cereals; adjust suitability with local soil and seed instructions.
  - id: austrian-rate
    kind: recommendation
    statement: Its autumn einkorn branch uses 100–150 kg/ha of hulled material, sown from late September
      to early October.
    applicability:
      conditions: Carinthian organic field guidance, Austria, September 2021; autumn-sown einkorn branch.
        Regional guidance, not a controlled rate experiment or a global calendar.
    evidence:
    - source_id: lk-kaernten-hulled2021
      relation: supports
      locator: Anbau und Kulturführung, first paragraph
    quantity:
      property: seeding_mass_rate
      unit: kg/ha
      min: 100
      max: 150
      basis: 'Vesen: hulled sowing material in the article’s autumn branch, not naked kernels or live-seed
        count.'
  - id: austrian-weeds
    kind: recommendation
    statement: The article prioritizes a pre-sowing weed-control period to support establishment.
    applicability:
      conditions: Carinthian organic field guidance, Austria, September 2021; autumn-sown einkorn branch.
        Regional guidance, not a controlled rate experiment or a global calendar.
    evidence:
    - source_id: lk-kaernten-hulled2021
      relation: supports
      locator: Anbau und Kulturführung, third paragraph
  - id: cold-requirement
    kind: descriptive
    statement: Cultivari reports that the cold stimulus required for flowering varies among einkorn cultivars.
    applicability:
      conditions: Cultivari/Darzau breeder account, Germany, undated page inspected 2026-09-28. Describes
        einkorn diversity and regional organic field experience; not a guarantee for an unidentified seed
        lot.
    evidence:
    - source_id: cultivari-einkorn
      relation: supports
      locator: Anbauhinweise zum Einkorn, opening paragraph
  - id: colorado-spring
    kind: descriptive
    statement: The spring variety trial including Einkorn and Black Einkorn was planted on April 20, 2021,
      with a six-row plot planter.
    applicability:
      conditions: Southwestern Colorado Research Center, Yellow Jacket, spring variety trial, 2021; included
        entries labeled Einkorn and Black Einkorn. Certified-organic field, randomized complete block
        design. Documented trial practice, not an optimized planting recommendation.
    evidence:
    - source_id: rmsa-heritage2022
      relation: supports
      locator: Printed page 42, Spring 2021 prose and Spring varieties planted list
  - id: colorado-weeding
    kind: descriptive
    statement: Weeds in the spring trial were managed by hand hoeing.
    applicability:
      conditions: Southwestern Colorado Research Center, Yellow Jacket, spring variety trial, 2021; included
        entries labeled Einkorn and Black Einkorn. Certified-organic field, randomized complete block
        design. Documented trial practice, not an optimized planting recommendation.
    evidence:
    - source_id: rmsa-heritage2022
      relation: supports
      locator: Printed page 42, Spring 2021
  - id: mountain-west-failures
    kind: descriptive
    statement: The report records einkorn plots overtaken by weeds in some trials, with slow early growth
      contributing to the problem.
    applicability:
      conditions: Rocky Mountain Heritage Grain Trials, 2021 season; report-wide observation, not a claim
        that every einkorn plot failed or that hand hoeing caused failure.
    evidence:
    - source_id: rmsa-heritage2022
      relation: supports
      locator: Printed page 44, Weed Competition prose
  relations:
  - predicate: applies_to
    target: /crops/einkorn.md
---

# Establish food einkorn

## Purpose and prerequisites

Establish a named einkorn crop for grain. Before sowing, resolve local cultivar suitability, applicable sowing date/depth, seed-lot germination and soil conditions. Obtain a locally interpreted soil assessment and arrange harvest/dehulling equipment. The references below do not by themselves supply a complete planting protocol.

## Supported field decisions

<a id="rate"></a>
LTZ gives a sowing rate of 80–120 kg/ha of hulled einkorn material.[^ltz-einkorn]

<a id="rows"></a>
LTZ specifies 16–25 cm rows according to hoeing equipment.[^ltz-einkorn]

<a id="seedbed"></a>
Prepare a fine seedbed.[^ltz-einkorn]

<a id="delivery"></a>
Adjust drill travel speed to prevent seed-tube blockage when sowing hulled material.[^ltz-einkorn]

<a id="water"></a>
Maintain an even water supply through flowering.[^ltz-einkorn]

## Organic-guide qualifications and weed timing

<a id="seasonal-habit"></a>
The guide describes most einkorn genotypes as suitable for autumn or spring sowing, while cautioning that winter hardiness varies.[^ltz-einkorn2019]

<a id="rate-scope"></a>
The mass-rate range is an orientation for average conditions at the optimal sowing time, with possible adjustments for different timing.[^ltz-einkorn2019]

<a id="weed-risk"></a>
Late row closure leaves einkorn fields vulnerable to weeds.[^ltz-einkorn2019]

<a id="harrow-stage"></a>
The guide allows weed-harrowing from the three-leaf stage.[^ltz-einkorn2019]

Apply the timing qualification to the [hulled-mass reference](#rate), not as a formula for changing it. Confirm the actual cultivar’s winter suitability before choosing a season. The harrowing stage does not supply machine settings or establish that every soil and crop condition is suitable; obtain local operating instructions and inspect for crop injury after any operation.

## Carinthian autumn branch

<a id="austrian-depth"></a>
The Carinthian article gives einkorn a sowing depth of 2–4 cm.[^lk-kaernten-hulled2021]

<a id="austrian-rate"></a>
Its autumn einkorn branch uses 100–150 kg/ha of hulled material, sown from late September to early October.[^lk-kaernten-hulled2021]

<a id="austrian-weeds"></a>
The article prioritizes a pre-sowing weed-control period to support establishment.[^lk-kaernten-hulled2021]

This adds a regional depth reference. The Austrian mass-rate range overlaps but differs from LTZ’s; do not average them or automatically combine the Austrian rate with the German hoe-dependent layout. Select locally applicable cultivar, timing and machinery instructions. The pre-sowing weed-control advice lacks duration, tool depth and a weed-stage threshold; those remain to be resolved.

## Cultivar cold requirement

<a id="cold-requirement"></a>
Cultivari reports that the cold stimulus required for flowering varies among einkorn cultivars.[^cultivari-einkorn]

Winter survival and cold requirement for flowering are separate selection questions. Ask for both when choosing autumn versus spring planting; the source supplies no universal chilling duration or temperature. A general ability of some einkorn to mature from spring sowing does not establish suitability of every seed lot.

## Mountain West trial context

<a id="colorado-spring"></a>
The spring variety trial including Einkorn and Black Einkorn was planted on April 20, 2021, with a six-row plot planter.[^rmsa-heritage2022]

<a id="colorado-weeding"></a>
Weeds in the spring trial were managed by hand hoeing.[^rmsa-heritage2022]

<a id="mountain-west-failures"></a>
The report records einkorn plots overtaken by weeds in some trials, with slow early growth contributing to the problem.[^rmsa-heritage2022]

The sowing date is a recorded Colorado event, not a transferable calendar. No einkorn-specific seeding rate is established from the adjacent seeding-rate experiment, which tested other named entries. Depth, irrigation and nutrient management still need local evidence. Retain the documented failures when assessing whether labor and weed control are adequate for a new attempt.

## Inspect and follow up

Editorial delivery check: examine gaps in emergence alongside the drill’s seed path and compare with normally established rows. Resolve an obstruction before treating every gap as a disease problem or increasing the nominal seed rate. Record seed form and calibration; mass alone does not determine a final plant population.

No irrigation volume, soil-moisture trigger, nutrient rate or complete weed/disease plan is established here. Obtain these for the site and growth stage. Inspect weeds and crop condition and keep observations separate from a proposed treatment. A complete home-bed route needs further research.

[Crop](../crops/einkorn.md) · [Harvest planning](harvest-and-dehull-einkorn.md) · [Sources](../sources/einkorn-research.md).


[^ltz-einkorn]: [LTZ Augustenberg — Einkorn](https://ltz.landwirtschaft-bw.de/,Lde/Startseite/Kulturpflanzen/Einkorn).

[^ltz-einkorn2019]: [Martina Reinsch — Einkorn, Hinweise zum Pflanzenbau: Ökologischer Landbau, LTZ, September 2019](https://ltz.landwirtschaft-bw.de/site/pbs-bw-new/get/documents/MLR.LEL/PB5Documents/ltz_ka/Service/Schriftenreihen/Hinweise%20zum%20Pflanzenbau/%C3%96kolandbau/HinweisePflanzenbau_Einkorn_DL/Pflanzenbau%20Einkorn.pdf?attachment=true).

[^lk-kaernten-hulled2021]: [Dominik Sima — Die Produktionstechnik, Landwirtschaftskammer Kärnten, 12 September 2021](https://ktn.lko.at/die-produktionstechnik%2B2400%2B3491449).

[^cultivari-einkorn]: [Cultivari / Getreidezüchtungsforschung Darzau — Einkorn: ein Korn vom Feinsten](https://www.cultivari.de/projekte/einkorn/einkornzuechtung).

[^rmsa-heritage2022]: [Lee-Ann Hill and colleagues — Rocky Mountain Heritage Grain Trials: Heritage Grain Guidebook, September 2022](https://projects.sare.org/media/pdf/g/r/a/grainGUIDEbook-webfinal.pdf).

---
type: Guide
title: Choose Kenyan pigeon-pea sowing evidence
description: Farmer-training depth and stand alongside purpose-specific performance-trial
  settings.
status: draft
sources:
- id: kefri-2006
  title: Ndeti Jane N. (compiler) — Output of Training of Trainers Courses on Farmer
    Field School Methodology for Farmer Facilitators, ISFP (2006)
  resource: https://www.kefri.org/JICA/PDF/Reports/SCHOOL%20METHODOLOGY%20FOR%20FARMER%20FACILITATORS%202005%20%26%202006_002.pdf
- id: kephis-npt
  title: KEPHIS — National Performance Trials Technical Operations Manual, printed
    version 16-10-2024; January 2025 filename
  resource: https://www.kephis.go.ke/sites/default/files/2025-05/NPT%20MANUAL%20-%20ALL%20CROPS%20with%20photos-January%202025%20Edition.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: training-depth
    kind: descriptive
    statement: The 2006 training material places pigeon-pea seed 4–5 cm deep and covers
      it with soil.
    applicability:
      conditions: Attributed Kenyan document setting; retain publication, cultivar/duration
        class, grain versus vegetable purpose and sole-crop/trial arrangement.
    evidence:
    - source_id: kefri-2006
      relation: supports
      locator: Printed p. 26 / PDF p. 36, Crop Management — Depth of planting
    quantity:
      property: sowing_depth
      unit: cm
      min: 4
      max: 5
      basis: Dated semi-arid Kenya farmer-training guidance; not a container specification.
  - id: kat-layout
    kind: descriptive
    statement: Its KAT 60/8 sole-crop layout is 75 cm between rows and 50 cm between
      plants.
    applicability:
      conditions: Attributed Kenyan document setting; retain publication, cultivar/duration
        class, grain versus vegetable purpose and sole-crop/trial arrangement.
    evidence:
    - source_id: kefri-2006
      relation: supports
      locator: Printed p. 26 / PDF p. 36, Sole cropping/pure stand
    quantity:
      property: row_spacing
      unit: cm
      value: 75
      basis: KAT 60/8 sole crop; separate within-row distance 50 cm.
  - id: thin
    kind: descriptive
    statement: It thins to two seedlings per hole two weeks after emergence.
    applicability:
      conditions: Attributed Kenyan document setting; retain publication, cultivar/duration
        class, grain versus vegetable purpose and sole-crop/trial arrangement.
    evidence:
    - source_id: kefri-2006
      relation: supports
      locator: Printed p. 26 / PDF p. 36, Thinning
    quantity:
      property: thinning_time_after_emergence
      unit: week
      value: 2
      basis: Time after emergence, not sowing; endpoint two seedlings per hole.
  - id: trial-depth
    kind: descriptive
    statement: KEPHIS specifies 3–5 cm planting depth in both pigeon-pea trial sections.
    applicability:
      conditions: Attributed Kenyan document setting; retain publication, cultivar/duration
        class, grain versus vegetable purpose and sole-crop/trial arrangement.
    evidence:
    - source_id: kephis-npt
      relation: supports
      locator: Printed/PDF pp. 35 and 123, sections 15.1 and 57.1, item 7
    quantity:
      property: trial_sowing_depth
      unit: cm
      min: 3
      max: 5
      basis: National performance trial protocol; not evidence of an optimum or a
        home-garden recommendation.
  - id: trial-purpose
    kind: descriptive
    statement: KEPHIS gives late-duration grain trials 150 cm row spacing, but vegetable
      trials 120 cm; both use 50 cm within rows.
    applicability:
      conditions: Attributed Kenyan document setting; retain publication, cultivar/duration
        class, grain versus vegetable purpose and sole-crop/trial arrangement.
    evidence:
    - source_id: kephis-npt
      relation: supports
      locator: Printed/PDF pp. 35 and 123, sections 15.1 and 57.1, Spacing
    quantity:
      property: grain_trial_late_row_spacing
      unit: cm
      value: 150
      basis: Late-duration grain trials only; vegetable trial row spacing is separately
        120 cm.
---

# Choose Kenyan pigeon-pea sowing evidence

For [pigeon pea](../crops/pigeon-pea.md), choose named seed, intended food harvest and a local season before borrowing a planting setting. This guide adds inspected evidence to the [Kenyan planning route](../procedures/plant-pigeon-pea-kenya.md); it does not silently replace its unresolved alternatives.

## Dated farmer-training branch

<a id="training-depth"></a>
The 2006 training material places pigeon-pea seed 4–5 cm deep and covers it with soil.[^kefri-2006]

<a id="kat-layout"></a>
Its KAT 60/8 sole-crop layout is 75 cm between rows and 50 cm between plants.[^kefri-2006]

<a id="thin"></a>
It thins to two seedlings per hole two weeks after emergence.[^kefri-2006]

This is a recorded regional method, not a current packet for every seed lot. The source’s sowing-count sentence has a confusing parenthetical comment; do not derive a guaranteed germination rate or an exact initial seed count from it. Its planting timing precedes rain onset, whereas the existing ELRP branch uses rain onset. Resolve timing and initial seeds per position with local extension before executing this branch. Do not combine its final stand with a different source’s spacing and call the result the published method.

## Performance-trial branch

<a id="trial-depth"></a>
KEPHIS specifies 3–5 cm planting depth in both pigeon-pea trial sections.[^kephis-npt]

<a id="trial-purpose"></a>
KEPHIS gives late-duration grain trials 150 cm row spacing, but vegetable trials 120 cm; both use 50 cm within rows.[^kephis-npt]

Protocol settings describe how trials are organized, not measured comparisons proving those settings optimal. Do not collapse the grain and vegetable layouts into one late-duration recommendation. Trial guard rows, sampling areas and stand-count arithmetic are not household planting-density evidence.

## Resolve the actual planting decision

Editorial workflow: take the chosen seed label, food purpose, soil condition, expected rainfall and these source-specific alternatives to a local adviser. Obtain an explicit depth, row/within-row layout, initial seed count and final stand for that combination. Keep each confirmed value and its source together. The old isolated deep-sowing statement is now accompanied by shallower documentary evidence; it is not silently declared false or averaged with the alternatives.

Record sowing and emergence dates separately. If emergence is poor, check seed condition, actual burial depth, crusting and wetness before attributing the result to a cultivar or changing the entire layout. Seek local diagnosis if those checks are inconclusive; record the later stand after any correction. These checks are editorial observation prompts, not findings from an Almanac trial.

Continue [care](../procedures/care-for-pigeon-pea.md) and choose [green-seed](../procedures/harvest-green-pigeon-peas.md) or [dry-grain](../procedures/harvest-dry-pigeon-peas.md) harvest. Current seed-lot/local-depth confirmation, nutrition, Nairobi-specific season fit, containers and protected/water-based systems remain unresolved. [Source inspection](../sources/pigeon-pea-kenyan-sowing-research.md).

[^kefri-2006]: [Ndeti Jane N. (compiler) — Output of Training of Trainers Courses on Farmer Field School Methodology for Farmer Facilitators, ISFP (2006)](https://www.kefri.org/JICA/PDF/Reports/SCHOOL%20METHODOLOGY%20FOR%20FARMER%20FACILITATORS%202005%20%26%202006_002.pdf).

[^kephis-npt]: [KEPHIS — National Performance Trials Technical Operations Manual, printed version 16-10-2024; January 2025 filename](https://www.kephis.go.ke/sites/default/files/2025-05/NPT%20MANUAL%20-%20ALL%20CROPS%20with%20photos-January%202025%20Edition.pdf).


---
type: Guide
title: 'Moringa stenopetala: Kobo irrigation experiment'
description: Research design and transfer limits for a species-specific supplemental-irrigation study.
status: draft
sources:
- id: redae-stenopetala2025
  title: Tigabu Redae et al. — Enhancing Moringa stenopetala leaf yield and nutritional composition under
    supplemental irrigation in arid regions of Eastern Ethiopia (2025)
  resource: https://www.nature.com/articles/s41598-025-33216-y
- id: redae-stenopetala2025-table2
  title: Redae et al. 2025 — Table 2, mean dry leaf yield
  resource: https://www.nature.com/articles/s41598-025-33216-y/tables/2
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: design
    kind: descriptive
    statement: The trial used three randomized blocks, comparing no supplemental irrigation with intervals
      of 10, 15 and 30 days.
    applicability:
      conditions: Redae et al. 2025, Sirinka Agricultural Research Center Kobo sub-station trial, Ethiopia;
        reported experimental methods only.
    evidence:
    - source_id: redae-stenopetala2025
      relation: supports
      locator: Experimental design and data collection
    quantity:
      property: experimental_replications
      unit: block
      value: 3
      basis: Four treatments; each irrigation interval is an experimental level, not a recommendation.
  - id: layout
    kind: descriptive
    statement: Each plot contained 16 seedlings spaced 2 m apart.
    applicability:
      conditions: Redae et al. 2025, Sirinka Agricultural Research Center Kobo sub-station trial, Ethiopia;
        reported experimental methods only.
    evidence:
    - source_id: redae-stenopetala2025
      relation: supports
      locator: Experimental design and data collection
    quantity:
      property: experimental_plant_spacing
      unit: m
      value: 2
      basis: 16 seedlings per plot; not an established optimum.
  - id: delivery
    kind: descriptive
    statement: Water was delivered to individual half-moon structures over 30 minutes; trenches separated
      plots to limit cross-treatment flow.
    applicability:
      conditions: Redae et al. 2025, Sirinka Agricultural Research Center Kobo sub-station trial, Ethiopia;
        reported experimental methods only.
    evidence:
    - source_id: redae-stenopetala2025
      relation: supports
      locator: Field management and data collection
    quantity:
      property: experimental_irrigation_duration
      unit: minute
      value: 30
      basis: Duration per reported filling session; flow rate and applied volume not specified.
  - id: sampling
    kind: descriptive
    statement: Leaf harvests occurred at 21 and 26 months after planting.
    applicability:
      conditions: Redae et al. 2025, Sirinka Agricultural Research Center Kobo sub-station trial, Ethiopia;
        reported experimental methods only.
    evidence:
    - source_id: redae-stenopetala2025
      relation: supports
      locator: Results — Growth performance and leaf biomass production
    quantity:
      property: first_study_harvest_age
      unit: month
      value: 21
      basis: Second study harvest at 26 months; not minimum edible maturity.
  - id: outcome-conflict
    kind: descriptive
    statement: Table 2 and the results prose disagree on first-harvest control yield; the table also shows
      overlapping significance letters for control and frequent irrigation.
    applicability:
      conditions: Editorial comparison of Redae et al. 2025 original Table 2 and Results; unresolved publication
        inconsistency.
    evidence:
    - source_id: redae-stenopetala2025-table2
      relation: supports
      locator: 21 month column; control and 10-/15-day rows
    - source_id: redae-stenopetala2025
      relation: supports
      locator: Results — Growth performance and leaf biomass production, first-harvest yield paragraph
---

# Moringa stenopetala: Kobo irrigation experiment

This guide supports the [M. stenopetala crop](../crops/moringa-stenopetala.md). It records experimental context to guide further inquiry; it is not an irrigation procedure.

## What the experiment actually compared

<a id="design"></a>
The trial used three randomized blocks, comparing no supplemental irrigation with intervals of 10, 15 and 30 days.[^redae-stenopetala2025]

<a id="layout"></a>
Each plot contained 16 seedlings spaced 2 m apart.[^redae-stenopetala2025]

<a id="delivery"></a>
Water was delivered to individual half-moon structures over 30 minutes; trenches separated plots to limit cross-treatment flow.[^redae-stenopetala2025]

<a id="sampling"></a>
Leaf harvests occurred at 21 and 26 months after planting.[^redae-stenopetala2025]

## What cannot yet be transferred

The treatment interval cannot define a home-garden dose without applied volume, basin geometry, soil water status, rainfall and plant-size context. Do not translate a filling duration into liters or millimeters. The study’s sampling ages are not a first-harvest recommendation, and plot spacing was not itself the experimental treatment in this trial.

## Outcome conflict discovered on table inspection

<a id="outcome-conflict"></a>
Table 2 and the results prose disagree on first-harvest control yield; the table also shows overlapping significance letters for control and frequent irrigation.[^redae-stenopetala2025-table2][^redae-stenopetala2025]

The table does not state a yield unit. Its test label also differs from the method named in the article. These unresolved reporting issues prevent a dependable quantitative yield recommendation. The paper’s interval recommendation is therefore not adopted as a growing instruction. Neither a correct-looking summary nor a maximum table entry resolves the conflict.


Editorial next review: seek a correction or author clarification of the table/prose disagreement, units, denominators and statistical test; obtain water-volume and weather records if available, and compare independent sites. Keep nutrient-composition interpretation separate from cultivation efficacy. The article’s geographical coordinates and broad nutrition-safety language are not imported.

A future local attempt would need stock, establishment and nutrient instructions plus a measured irrigation plan and harvest/recovery task. Record soil moisture and actual delivered water; distinguish wilt with dry soil from decline while wet before changing irrigation. This is a proposed observation framework, not an observed result. [Source record](../sources/moringa-stenopetala-research.md).


[^redae-stenopetala2025]: [Tigabu Redae et al. — Enhancing Moringa stenopetala leaf yield and nutritional composition under supplemental irrigation in arid regions of Eastern Ethiopia (2025)](https://www.nature.com/articles/s41598-025-33216-y).

[^redae-stenopetala2025-table2]: [Original publisher Table 2](https://www.nature.com/articles/s41598-025-33216-y/tables/2). Inspected directly as HTML on 2026-09-28.

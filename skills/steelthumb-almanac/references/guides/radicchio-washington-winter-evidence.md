---
type: Guide
title: 'Radicchio: Washington winter trial evidence'
description: Historical outdoor trial context and cultivar harvestability, with limits on transfer.
status: draft
sources:
- id: osa-winter-2009
  title: Navazio, Zyskowski and Colley — OSA Olympic Peninsula Vegetable Variety Trials, 2009
  resource: https://varietytrials.eorganic.info/sites/eorg-variety7/files/OSA2009WinterTrialwithData1.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: descriptive
    statement: OSA tested radicchio at Frog Hill Farm, Port Townsend, Washington, in its 2009 winter-crop
      trial.
    applicability:
      conditions: OSA 2009–2010 outdoor trial at Frog Hill Farm, Port Townsend, Washington; historical
        seed sources and one winter, not universal cultivar performance.
    evidence:
    - source_id: osa-winter-2009
      relation: supports
      locator: PDF page 2 — Materials and Methods
  - id: dates
    kind: descriptive
    statement: Radicchio was flat-sown on 29 July and transplanted on 19 August 2009.
    applicability:
      conditions: OSA 2009–2010 outdoor trial at Frog Hill Farm, Port Townsend, Washington; historical
        seed sources and one winter, not universal cultivar performance.
    evidence:
    - source_id: osa-winter-2009
      relation: supports
      locator: PDF page 7 — Radicchio narrative
  - id: cover
    kind: descriptive
    statement: Beds had row cover for two weeks after planting, then no protective covering.
    applicability:
      conditions: OSA 2009–2010 outdoor trial at Frog Hill Farm, Port Townsend, Washington; historical
        seed sources and one winter, not universal cultivar performance.
    evidence:
    - source_id: osa-winter-2009
      relation: supports
      locator: PDF page 2 — Introduction; Materials and Methods
    quantity:
      property: initial_cover_duration
      unit: week
      value: 2
      basis: Trial establishment treatment; not a universal protection prescription.
  - id: cold
    kind: descriptive
    statement: The report describes early-December nights reaching 14°F for almost a week.
    applicability:
      conditions: OSA 2009–2010 outdoor trial at Frog Hill Farm, Port Townsend, Washington; historical
        seed sources and one winter, not universal cultivar performance.
    evidence:
    - source_id: osa-winter-2009
      relation: supports
      locator: PDF page 2 — Introduction
    quantity:
      property: reported_cold_event_temperature
      unit: degF
      value: 14
      basis: Narrative weather context, not a cultivar survival threshold or instrument record.
  - id: leonardo
    kind: descriptive
    statement: On 15 January 2010, the Leonardo entry from Osbourne had harvestability scores of 2 and
      1 on the trial’s 1–9 scale.
    applicability:
      conditions: OSA 2009–2010 outdoor trial at Frog Hill Farm, Port Townsend, Washington; historical
        seed sources and one winter, not universal cultivar performance.
    evidence:
    - source_id: osa-winter-2009
      relation: supports
      locator: PDF page 14 — Radicchio table, Leonardo row and key
    quantity:
      property: first_replicate_harvestability_score
      unit: score
      value: 2
      basis: 15 January 2010; 1–9 ordinal scale; second replicate 1; not a percentage or mean.
  - id: verona
    kind: descriptive
    statement: Rossa di Verona from Seeds from Italy scored 5 and 4 for harvestability on the same assessment.
    applicability:
      conditions: OSA 2009–2010 outdoor trial at Frog Hill Farm, Port Townsend, Washington; historical
        seed sources and one winter, not universal cultivar performance.
    evidence:
    - source_id: osa-winter-2009
      relation: supports
      locator: PDF page 14 — Radicchio table, Rossa di Verona row and key
    quantity:
      property: first_replicate_harvestability_score
      unit: score
      value: 5
      basis: 15 January 2010; 1–9 ordinal scale; second replicate 4; not a percentage or mean.
  - id: losses
    kind: descriptive
    statement: The narrative reports cold losses in both Rossa di Verona selections despite harvestable
      surviving plants.
    applicability:
      conditions: OSA 2009–2010 outdoor trial at Frog Hill Farm, Port Townsend, Washington; historical
        seed sources and one winter, not universal cultivar performance.
    evidence:
    - source_id: osa-winter-2009
      relation: supports
      locator: PDF page 7 — Radicchio recommendations, Rossa di Verona and sel Arca paragraph
---

# Radicchio: Washington winter trial evidence

<a id="site"></a>
OSA tested radicchio at Frog Hill Farm, Port Townsend, Washington, in its 2009 winter-crop trial.[^osa-winter-2009]

<a id="dates"></a>
Radicchio was flat-sown on 29 July and transplanted on 19 August 2009.[^osa-winter-2009]

<a id="cover"></a>
Beds had row cover for two weeks after planting, then no protective covering.[^osa-winter-2009]

<a id="cold"></a>
The report describes early-December nights reaching 14°F for almost a week.[^osa-winter-2009]

<a id="leonardo"></a>
On 15 January 2010, the Leonardo entry from Osbourne had harvestability scores of 2 and 1 on the trial’s 1–9 scale.[^osa-winter-2009]

<a id="verona"></a>
Rossa di Verona from Seeds from Italy scored 5 and 4 for harvestability on the same assessment.[^osa-winter-2009]

<a id="losses"></a>
The narrative reports cold losses in both Rossa di Verona selections despite harvestable surviving plants.[^osa-winter-2009]

## Interpret the assessment

The score pairs above are the table’s first and second replicates, not a survival percentage, yield, or confidence interval. The table key labels 1 poor, 5 average and 9 good. Its displayed averages are rounded; this guide preserves the replicate values rather than calculating a new performance estimate.[^osa-winter-2009]

Editorial implication: do not select [Leonardo](../cultivars/radicchio-leonardo.md) for an exposed winter crop solely from its supplier maturity description. The historical trial entry and current Johnny’s product have different suppliers and unestablished lot equivalence. An old trial supports a reason to seek local winter evidence, not a claim that every current Leonardo planting will fail. It also does not identify a universal cold-tolerant replacement: keep the recorded losses visible alongside survivor performance.

Before adapting the [outdoor radicchio route](../crops/radicchio.md), establish the local planting window, winter exposure, protection system and intended market endpoint. A survival observation and a marketable head are different outcomes. Greenhouse, tunnel, container, hydroponic, aquaponic and aeroponic performance cannot be inferred from this outdoor comparison. Current seed-lot trials and complete protection/management methods remain needed; do not reuse the historical dates as a global schedule.

## Source scope

Read the introduction/methods, radicchio narrative and visually inspected the radicchio table and key. The table spells the seed source “Osbourne”; the narrative uses “Osborne.” Retain that source distinction without inferring a different supplier. This is a documentary evidence guide, not a new Almanac field report or a completed winter-growing procedure. [Source catalog](../sources/radicchio-research.md).


[^osa-winter-2009]: [Navazio, Zyskowski and Colley — OSA Olympic Peninsula Vegetable Variety Trials, 2009](https://varietytrials.eorganic.info/sites/eorg-variety7/files/OSA2009WinterTrialwithData1.pdf).

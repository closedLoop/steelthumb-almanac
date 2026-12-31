---
type: Procedure
title: Assess an aquaponic media bed before planting
description: Readiness gate for adding lettuce to an operating fish–plant system.
status: draft
sources:
- id: fao-aquaponics-2014
  title: 'Small-scale aquaponic food production: Integrated fish and plant farming — Somerville, Cohen,
    Pantanella, Stankus and Lovatelli, FAO Technical Paper 589 (2014)'
  resource: https://gofarmhawaii.org/wp-content/uploads/2020/11/FAO-Small-Scale-Aquaponics.pdf
- id: nmsu-water-quality-2026
  title: Important Water Quality Parameters in Aquaponics Systems — Rossana Sallenave, NMSU Circular 680
    (revised June 2026)
  resource: https://pubs.nmsu.edu/_circulars/CR680/index.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: establishment
    kind: descriptive
    statement: Judge biofilter establishment from ammonia, nitrite and nitrate trends rather than elapsed
      time alone; cool water can substantially lengthen cycling.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §5.4, pp. 79–81
  - id: nitrogen-check
    kind: recommendation
    statement: In a functioning balanced unit, ammonia and nitrite should remain close to zero; rising
      concentrations call for checking biofilter capacity, loading and water conditions.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §3.2.4, pp. 25–26; §5.1.6, p. 77
  - id: ammonia-context
    kind: descriptive
    statement: Ammonia toxicity depends on pH and temperature as well as concentration; total ammonia
      includes ionized and unionized forms.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §3.2.4, p. 26
  - id: monitoring
    kind: recommendation
    statement: FAO’s routine includes daily checks of water movement, pump operation, water level and
      fish/plant condition, with weekly pH, ammonia, nitrite and nitrate tests before feeding.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §8.5.1–8.5.2, p. 136
    quantity:
      property: routine_water_test_interval
      unit: week
      value: 1
      basis: FAO established-system routine; abnormal conditions require immediate investigation, and
        startup needs a different schedule.
  - id: distress
    kind: recommendation
    statement: Fish gasping or loss of appetite can indicate oxygen or water-quality problems; inspect
      aeration and test the water instead of treating those signs as a plant nutrient deficiency.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: Table 8.4, p. 138
  - id: roots-flow
    kind: recommendation
    statement: Check that plant roots do not obstruct pipes or water flow.
    applicability:
      conditions: FAO 2014 small-scale aquaponics; established media-bed system with compatible fish,
        plants and nitrifying bacteria.
    evidence:
    - source_id: fao-aquaponics-2014
      relation: supports
      locator: §8.5.2, p. 136
  - id: source-water
    kind: recommendation
    statement: Test source water for compatibility with the intended fish and plants.
    applicability:
      conditions: NMSU aquaponic water-quality guidance; source-water selection or startup monitoring,
        not fish-stocking authorization.
    evidence:
    - source_id: nmsu-water-quality-2026
      relation: supports
      locator: Source Water
  - id: municipal-water
    kind: recommendation
    statement: Remove chlorine and chloramines from municipal water before use.
    applicability:
      conditions: NMSU aquaponic water-quality guidance; source-water selection or startup monitoring,
        not fish-stocking authorization.
    evidence:
    - source_id: nmsu-water-quality-2026
      relation: supports
      locator: Source Water
  - id: startup-tests
    kind: recommendation
    statement: Test startup systems daily; keep measurement records to identify trends.
    applicability:
      conditions: NMSU aquaponic water-quality guidance; source-water selection or startup monitoring,
        not fish-stocking authorization.
    evidence:
    - source_id: nmsu-water-quality-2026
      relation: supports
      locator: Testing Frequency
    quantity:
      property: startup_water_testing_interval
      value: 1
      unit: day
      basis: General startup schedule; parameter-specific needs and abnormal conditions require separate
        assessment.
  relations:
  - predicate: applies_to
    target: /systems/aquaponic-media-beds.md
---

# Assess an aquaponic media bed before planting

This task decides whether the linked [media-bed system](../systems/aquaponic-media-beds.md) is ready for the [lettuce route](grow-lettuce-aquaponic-media-bed.md). It is not a fish-stocking authorization or a cycling recipe. Have the system design, fish identity/life stage, feeding record, recent water results, test-kit instructions and an outage-response plan available.

## 1. Confirm the operating system

Identify the existing fish species, biomass/feeding regime and its documented temperature, oxygen, pH and nitrogen tolerances. Confirm working circulation, aeration, solids handling and overflow protection. Check actual water movement and bed flooding/draining; the existence of a pump alone is insufficient. Missing fish requirements or an uncommissioned unit means resolve those inputs before introducing this crop route.

## Source-water and startup records

<a id="source-water"></a>
Test source water for compatibility with the intended fish and plants.[^nmsu-water-quality-2026]

<a id="municipal-water"></a>
Remove chlorine and chloramines from municipal water before use.[^nmsu-water-quality-2026]

<a id="startup-tests"></a>
Test startup systems daily; keep measurement records to identify trends.[^nmsu-water-quality-2026]

For this checklist, attach the water analysis, treatment method and test results to the existing fish plan. Select treatment and acceptance criteria from documented compatibility with that system; this task supplies neither a treatment dose nor a universal waiting time. Record sampling time, analyte, units, method, and relevant feeding or equipment changes. Missing treatment evidence or startup measurements leaves readiness unresolved. Daily testing alone does not establish biological readiness: continue with the nitrogen-trend assessment below. These record fields are editorial implementation guidance, not a tested commissioning protocol.

## 2. Check biological readiness and current water

<a id="establishment"></a>
Judge biofilter establishment from ammonia, nitrite and nitrate trends rather than elapsed time alone; cool water can substantially lengthen cycling.[^fao-aquaponics-2014]

<a id="nitrogen-check"></a>
In a functioning balanced unit, ammonia and nitrite should remain close to zero; rising concentrations call for checking biofilter capacity, loading and water conditions.[^fao-aquaponics-2014]

<a id="ammonia-context"></a>
Ammonia toxicity depends on pH and temperature as well as concentration; total ammonia includes ionized and unionized forms.[^fao-aquaponics-2014]

Review a series of readings, including changes after feeding or stocking. Record exactly what each kit reports, its units and its detection limit; distinguish total ammonia from unionized ammonia and nitrogen-basis readings from ion-basis readings. Do not compare unlike units or treat a generic table limit as a safe exposure limit for every fish species. FAO’s own generic ammonia/nitrite summaries differ from its more cautious toxicity discussion. This route therefore requires the actual fish plan and stable established-system results, not an invented universal threshold.

## 3. Match crop load and environmental conditions

Compare planned lettuce area with the established feed/nutrient budget in the [system guide](../systems/aquaponic-media-beds.md#crop-load). Obtain a nutrient-balance assessment if the planned planting changes that load substantially. Match lettuce conditions to the actual fish requirements; if cooling for lettuce would harm the fish, select a different crop/season or a separately designed system.

## 4. Establish monitoring and stop conditions

<a id="monitoring"></a>
FAO’s routine includes daily checks of water movement, pump operation, water level and fish/plant condition, with weekly pH, ammonia, nitrite and nitrate tests before feeding.[^fao-aquaponics-2014]

<a id="distress"></a>
Fish gasping or loss of appetite can indicate oxygen or water-quality problems; inspect aeration and test the water instead of treating those signs as a plant nutrient deficiency.[^fao-aquaponics-2014]

<a id="roots-flow"></a>
Check that plant roots do not obstruct pipes or water flow.[^fao-aquaponics-2014]

Editorial operating rule: inspect immediately after an outage, unusual behavior, loss of flow or unexpected water reading; a weekly routine is not permission to wait through distress. If readiness fails, restore circulation/aeration with the system’s verified backup plan, obtain fish-system help for unresolved water-quality problems and defer crop expansion. This checklist supplies no medication, chemical dosing or emergency fish-transfer recipe.

## Result and follow-up

Record **ready for the scoped crop addition**, **not ready**, or **unresolved**, with the evidence and missing input. Ready requires known compatible fish/crop conditions, documented established biofiltration, stable current readings, functioning water/air movement, capacity for the proposed plants and a practical monitoring/backup plan. Then follow the lettuce planting procedure and compare water trends and fish/plant condition after planting. This is a gardener’s local assessment, not a published verification event.


[^fao-aquaponics-2014]: [Small-scale aquaponic food production: Integrated fish and plant farming — Somerville, Cohen, Pantanella, Stankus and Lovatelli, FAO Technical Paper 589 (2014)](https://gofarmhawaii.org/wp-content/uploads/2020/11/FAO-Small-Scale-Aquaponics.pdf).

[^nmsu-water-quality-2026]: [Important Water Quality Parameters in Aquaponics Systems — Rossana Sallenave, NMSU Circular 680 (revised June 2026)](https://pubs.nmsu.edu/_circulars/CR680/index.html).

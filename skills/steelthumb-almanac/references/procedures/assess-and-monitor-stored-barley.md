---
type: Procedure
title: Assess and monitor stored barley
description: Cleaning, moisture assessment and monitoring with separately scoped Minnesota storage guidance.
status: draft
sources:
- id: umn-barley-storage
  title: William F. Wilcke and Kenneth J. Hellevang — Storing wheat and barley (reviewed 2018)
  resource: https://extension.umn.edu/agriculture/crop-production/small-grains/storing-wheat-and-barley
- id: helle-vang2024
  title: Hellevang — Proper Spring Grain Drying and Storage Critical (Minnesota Crop News, March 25, 2024)
  resource: https://blog-crop-news.extension.umn.edu/2024/03/proper-spring-grain-drying-and-storage.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: clean-equipment
    kind: recommendation
    statement: Remove old grain and fines from storage and handling equipment before bringing in the new
      crop.
    applicability:
      conditions: University of Minnesota farm-bin wheat/barley storage guidance, reviewed 2018; barley-specific
        derived values explicitly identified.
    evidence:
    - source_id: umn-barley-storage
      relation: supports
      locator: Get started before harvest
  - id: remove-fines
    kind: recommendation
    statement: Clean grain to remove fines before storage; concentrated fines restrict airflow and are
      vulnerable to mold and insects.
    applicability:
      conditions: University of Minnesota farm-bin wheat/barley storage guidance, reviewed 2018; barley-specific
        derived values explicitly identified.
    evidence:
    - source_id: umn-barley-storage
      relation: supports
      locator: Manage fines
  - id: short-storage
    kind: descriptive
    statement: 'The Minnesota guidance implies about 13.5% barley moisture or less for storage under six
      months: its wheat limit is 14%, with barley about 0.5 percentage points drier.'
    applicability:
      conditions: University of Minnesota farm-bin wheat/barley storage guidance, reviewed 2018; barley-specific
        derived values explicitly identified.
    evidence:
    - source_id: umn-barley-storage
      relation: supports
      locator: Make sure grain is dry enough
    quantity:
      property: short_storage_moisture
      unit: '%'
      value: 13.5
      basis: Editorial subtraction 14−0.5; storage under six months. Source moisture basis unspecified;
        not a guarantee.
  - id: long-storage
    kind: descriptive
    statement: For storage beyond nine months, the same guidance implies about 12.5% barley moisture or
      less from its 13% wheat limit minus 0.5 percentage points.
    applicability:
      conditions: University of Minnesota farm-bin wheat/barley storage guidance, reviewed 2018; barley-specific
        derived values explicitly identified.
    evidence:
    - source_id: umn-barley-storage
      relation: supports
      locator: Make sure grain is dry enough
    quantity:
      property: long_storage_moisture
      unit: '%'
      value: 12.5
      basis: Editorial subtraction 13−0.5; more than nine months. Source moisture basis unspecified.
  - id: monitor
    kind: recommendation
    statement: Check stored grain for mold, insects and temperature changes at multiple locations.
    applicability:
      conditions: University of Minnesota farm-bin wheat/barley storage guidance, reviewed 2018; barley-specific
        derived values explicitly identified.
    evidence:
    - source_id: umn-barley-storage
      relation: supports
      locator: Frequently check stored grain — How to check stored grain
  - id: summer-moisture
    kind: descriptive
    statement: Hellevang’s March 2024 guidance specifies 12% moisture for barley kept through summer.
    applicability:
      conditions: Northern US spring/summer grain-storage guidance; hull type unspecified.
    evidence:
    - source_id: helle-vang2024
      relation: supports
      locator: Safe moisture contents for storage
    quantity:
      property: summer_storage_moisture
      unit: '%'
      value: 12
      basis: Source percentage; wet/dry basis and hull type unspecified. Not a shelf-life or food-safety
        guarantee.
  - id: meter-temperature
    kind: recommendation
    statement: Verify that grain-moisture meter readings have been adjusted for grain temperature.
    applicability:
      conditions: Stored grain measurement; follow the actual meter instructions.
    evidence:
    - source_id: helle-vang2024
      relation: supports
      locator: Monitor temperature and moisture
  - id: cold-sample
    kind: recommendation
    statement: For cold grain, verify moisture by warming a sample to room temperature inside a sealed
      plastic bag before measuring.
    applicability:
      conditions: Hellevang cold-sample verification advice; no universal room-temperature value or meter
        calibration supplied.
    evidence:
    - source_id: helle-vang2024
      relation: supports
      locator: Monitor temperature and moisture
  relations:
  - predicate: applies_to
    target: /crops/barley.md
---

# Assess and monitor stored barley

## Purpose and prerequisites

Assess an already harvested barley batch for planned storage. This is farm-bin guidance, not a validated household-jar preservation recipe. Record hull type, cultivar, lot, harvest date, intended food use, planned duration, storage arrangement and grain temperature. Arrange a grain cleaner, representative sampling access and a barley-appropriate moisture method. Obtain equipment instructions and the applicable calibration before interpreting a percentage.

## Clean and assess

<a id="clean-equipment"></a>
Remove old grain and fines from storage and handling equipment before bringing in the new crop.[^umn-barley-storage]

<a id="remove-fines"></a>
Clean grain to remove fines before storage; concentrated fines restrict airflow and are vulnerable to mold and insects.[^umn-barley-storage]

<a id="short-storage"></a>
The Minnesota guidance implies about 13.5% barley moisture or less for storage under six months: its wheat limit is 14%, with barley about 0.5 percentage points drier.[^umn-barley-storage]

<a id="long-storage"></a>
For storage beyond nine months, the same guidance implies about 12.5% barley moisture or less from its 13% wheat limit minus 0.5 percentage points.[^umn-barley-storage]

## Monitor the batch

<a id="monitor"></a>
Check stored grain for mold, insects and temperature changes at multiple locations.[^umn-barley-storage]

<a id="summer-moisture"></a>
Hellevang’s March 2024 guidance specifies 12% moisture for barley kept through summer.[^helle-vang2024]

<a id="meter-temperature"></a>
Verify that grain-moisture meter readings have been adjusted for grain temperature.[^helle-vang2024]

<a id="cold-sample"></a>
For cold grain, verify moisture by warming a sample to room temperature inside a sealed plastic bag before measuring.[^helle-vang2024]

## Keep thresholds in context

The duration-based estimates and the summer target are different source recommendations. Do not average them or interpolate a value for the unaddressed six-to-nine-month interval. Neither source specifies a hulless-only food-storage experiment. The [Manitoba combining ceiling](harvest-hulless-barley.md#manitoba-moisture) concerns hull removal at harvest, not storage readiness. These numbers require confirmed moisture basis and instrument calibration; they do not certify a lot as fit to eat.

Editorial assessment workflow: retain sample location, grain temperature, meter/model/settings and readings with the batch record. Compare follow-up samples with the same method. If heating, mold or insects appear, seek a grain-storage and food-quality assessment before using the grain. Identify whether the problem is local to one part of storage; visual appearance alone cannot resolve food quality. Do not infer that cooling or cleaning reverses contamination.

## Decisions still open

The inspected sources do not establish this collection's representative sample size, hulless meter correction, home drying method, airtight-container process or universal storage life. Resolve those before calling this a complete storage protocol. No fumigation or pesticide instructions are imported. Monitor from safe sampling access; this procedure does not instruct entry into grain bins.

[Barley crop](../crops/barley.md) · [Harvest](harvest-hulless-barley.md) · [Sources](../sources/barley-research.md).


[^umn-barley-storage]: [William F. Wilcke and Kenneth J. Hellevang — Storing wheat and barley (reviewed 2018)](https://extension.umn.edu/agriculture/crop-production/small-grains/storing-wheat-and-barley).
[^helle-vang2024]: [Hellevang — Proper Spring Grain Drying and Storage Critical (Minnesota Crop News, March 25, 2024)](https://blog-crop-news.extension.umn.edu/2024/03/proper-spring-grain-drying-and-storage.html).

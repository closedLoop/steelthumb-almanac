---
type: Guide
title: Celeriac harvest and storage evidence
description: Polish storage conditions with commercial and household applicability kept distinct.
status: draft
sources:
- id: inhort-celeriac-2023
  title: InHort / GIORiN — Integrowana produkcja selera korzeniowego (January 2023)
  resource: https://www.gov.pl/attachment/36182ca1-8eca-49e1-9dc3-5d1d3bdf3034
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: harvest-season
    kind: descriptive
    statement: Harvest well-grown, not overmature celeriac, usually mid-October in Poland; advance harvest
      if early freezing threatens.
    applicability:
      conditions: Polish 2023 celeriac storage guidance; commercial refrigeration where specified. Not
        a guaranteed household shelf life.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 50, section 9.1
  - id: handle
    kind: descriptive
    statement: Harvest in rain-free weather, avoiding cuts and bruising.
    applicability:
      conditions: Polish 2023 celeriac storage guidance; commercial refrigeration where specified. Not
        a guaranteed household shelf life.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 50, section 9.1
  - id: cool
    kind: descriptive
    statement: Cool harvested celeriac promptly and protect it from wilting.
    applicability:
      conditions: Polish 2023 celeriac storage guidance; commercial refrigeration where specified. Not
        a guaranteed household shelf life.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 50, section 9.1
  - id: cold-temperature
    kind: descriptive
    statement: The recommended storage temperature is 0–1°C.
    applicability:
      conditions: Polish 2023 celeriac storage guidance; commercial refrigeration where specified. Not
        a guaranteed household shelf life.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 50, section 9.1
    quantity:
      property: storage_temperature
      unit: degC
      min: 0
      max: 1
      basis: Paired with the 97–99% RH branch.
  - id: cold-humidity
    kind: descriptive
    statement: At 0–1°C, the recommended relative humidity is 97–99%.
    applicability:
      conditions: Polish 2023 celeriac storage guidance; commercial refrigeration where specified. Not
        a guaranteed household shelf life.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 50, section 9.1
    quantity:
      property: storage_relative_humidity
      unit: '%'
      min: 97
      max: 99
      basis: Air relative humidity, not soil moisture.
  - id: warmer-branch
    kind: descriptive
    statement: At 2–4°C, the manual lowers the relative-humidity target to about 95% to limit decay.
    applicability:
      conditions: Polish 2023 celeriac storage guidance; commercial refrigeration where specified. Not
        a guaranteed household shelf life.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 50, section 9.1
    quantity:
      property: storage_relative_humidity
      unit: '%'
      value: 95
      basis: Approximate target paired specifically with 2–4°C.
  - id: separate-fruit
    kind: descriptive
    statement: The manual advises against storing celeriac with apples or pears.
    applicability:
      conditions: Polish 2023 celeriac storage guidance; commercial refrigeration where specified. Not
        a guaranteed household shelf life.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 50, section 9.1
  - id: commercial-duration
    kind: descriptive
    statement: Under optimal temperature and humidity, refrigerated commercial storage may last 6–8 months.
    applicability:
      conditions: Polish 2023 celeriac storage guidance; commercial refrigeration where specified. Not
        a guaranteed household shelf life.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 51, section 9.2.3
    quantity:
      property: storage_duration
      unit: month
      min: 6
      max: 8
      basis: Commercial refrigerated rooms with appropriate air circulation; not household assurance.
---

# Celeriac harvest and storage evidence

Use this evidence alongside the [celeriac crop](../crops/celeriac.md), [Polish field guide](celeriac-poland.md) and [physical lifting procedure](../procedures/harvest-celeriac.md). This is a storage-planning reference, not a complete cold-room design or household preservation procedure. Identify the cultivar, harvest condition and actual available storage equipment first.

## Harvest for holding

<a id="harvest-season"></a>
Harvest well-grown, not overmature celeriac, usually mid-October in Poland; advance harvest if early freezing threatens.[^inhort-celeriac-2023]

<a id="handle"></a>
Harvest in rain-free weather, avoiding cuts and bruising.[^inhort-celeriac-2023]

<a id="cool"></a>
Cool harvested celeriac promptly and protect it from wilting.[^inhort-celeriac-2023]

The local calendar is a planning reference. The maintained fork-lifting action comes from RHS and remains a regional transfer when used with this Polish harvest guidance. Record harvest date, weather, observed injury and initial quality.

## Pair temperature with humidity

<a id="cold-temperature"></a>
The recommended storage temperature is 0–1°C.[^inhort-celeriac-2023]

<a id="cold-humidity"></a>
At 0–1°C, the recommended relative humidity is 97–99%.[^inhort-celeriac-2023]

<a id="warmer-branch"></a>
At 2–4°C, the manual lowers the relative-humidity target to about 95% to limit decay.[^inhort-celeriac-2023]

<a id="separate-fruit"></a>
The manual advises against storing celeriac with apples or pears.[^inhort-celeriac-2023]

Keep each temperature/humidity pair together. A humidity target alone is not an instruction to wet the crop or seal it in an airtight bag. Before selecting a branch, establish whether the available space can actually maintain and measure both conditions. This guide supplies no ventilation design, sensor calibration method or condensation-management procedure.

## Duration and scale

<a id="commercial-duration"></a>
Under optimal temperature and humidity, refrigerated commercial storage may last 6–8 months.[^inhort-celeriac-2023]

Do not assign that duration to a domestic refrigerator, unmonitored cellar or garden clamp. The inspected manual describes these as separate storage systems; this guide has not converted their construction and operation into home-scale procedures. Equipment-specific airflow, loading, sanitation, trimming, packaging and inspection decisions remain required inputs. No atmosphere-modification recipe is provided.

Editorial follow-up: log measured conditions and inspect the held crop for quality changes; document wilting, visible decay and discarded material separately from usable harvest. Duration is a source estimate, not a declaration that a particular specimen remains edible. Local storage performance, cultivar comparisons and losses need real observations. No observed storage outcome or guaranteed shelf life is claimed.

[Source inspection and limitations](../sources/celeriac-research.md).


[^inhort-celeriac-2023]: [InHort / GIORiN — Integrowana produkcja selera korzeniowego (January 2023)](https://www.gov.pl/attachment/36182ca1-8eca-49e1-9dc3-5d1d3bdf3034).

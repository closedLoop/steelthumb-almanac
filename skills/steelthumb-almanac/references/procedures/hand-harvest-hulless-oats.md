---
type: Procedure
title: Hand harvest hulless oats
description: Small-scale cutting, curing, hand threshing and winnowing from a documented grower method.
status: draft
sources:
- id: bbgp-oat
  title: Hulless Oats growing sheet — BBGP research, hosted by Resilient Seeds
  resource: https://www.resilientseeds.com/uploads/7/1/8/6/7186781/oats.pdf
- id: mb-oat
  title: Manitoba Agriculture — Oat Production and Management
  resource: https://www.gov.mb.ca/agriculture/crops/crop-management/oats.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: Harvest when kernels rub free from the head and resist a fingernail.
    applicability:
      conditions: Hulless-oat sheet from BBGP, whose project describes trials near Bellingham, Washington,
        and Pacific Northwest guides; exact trial site, year and sheet publication date remain unspecified.
    evidence:
    - source_id: bbgp-oat
      relation: supports
      locator: Page 1 — Harvest
  - id: cut
    kind: recommendation
    statement: Cut with a sickle; bring the crop inside or cure it in windrows during several dry days,
      turning it periodically.
    applicability:
      conditions: Hulless-oat sheet from BBGP, whose project describes trials near Bellingham, Washington,
        and Pacific Northwest guides; exact trial site, year and sheet publication date remain unspecified.
    evidence:
    - source_id: bbgp-oat
      relation: supports
      locator: Page 1 — Harvest
  - id: thresh
    kind: recommendation
    statement: Rub heads between gloved hands to help release kernels, then winnow with a steady fan to
      remove chaff.
    applicability:
      conditions: Hulless-oat sheet from BBGP, whose project describes trials near Bellingham, Washington,
        and Pacific Northwest guides; exact trial site, year and sheet publication date remain unspecified.
    evidence:
    - source_id: bbgp-oat
      relation: supports
      locator: Page 1 — Threshing
  - id: difficulty
    kind: descriptive
    statement: The sheet reports that none of its trialled hulless oat varieties were very easy to thresh.
    applicability:
      conditions: Hulless-oat sheet from BBGP, whose project describes trials near Bellingham, Washington,
        and Pacific Northwest guides; exact trial site, year and sheet publication date remain unspecified.
    evidence:
    - source_id: bbgp-oat
      relation: supports
      locator: Page 1 — Varieties
  - id: storage-moisture
    kind: descriptive
    statement: Manitoba gives 12% moisture or less as its oat storage target.
    applicability:
      conditions: Manitoba field-oat guidance; source date unspecified. Storage passage does not specify
        hull type, moisture basis, duration or instrument.
    evidence:
    - source_id: mb-oat
      relation: supports
      locator: Storage
    quantity:
      property: storage_moisture_target
      unit: '%'
      value: 12
      basis: Source target; wet/dry basis, storage duration and hull type unspecified. Not a food-quality
        guarantee.
  - id: wet-grain
    kind: recommendation
    statement: Above that moisture target, Manitoba calls for drying and/or bin aeration to prevent heating
      and mold development.
    applicability:
      conditions: Manitoba field-oat guidance; source date unspecified. Storage passage does not specify
        hull type, moisture basis, duration or instrument.
    evidence:
    - source_id: mb-oat
      relation: supports
      locator: Storage
  relations:
  - predicate: applies_to
    target: /crops/oat.md
---

# Hand harvest hulless oats

The [source catalog](../sources/oat-research.md) identifies the grower project’s Pacific Northwest context and Krista Rome’s role. That attribution does not validate transferring every instruction to another climate.

## Purpose and prerequisites

Collect mature grain from identified hulless oats. Have a sickle, dry sheltered working area, clean grain-catching surface, gloves, containers and a controllable fan. This is an externally published grower method, not an Almanac field report or a guaranteed result for every hulless cultivar.

## Collect and separate

<a id="ready"></a>
Harvest when kernels rub free from the head and resist a fingernail.[^bbgp-oat]

<a id="cut"></a>
Cut with a sickle; bring the crop inside or cure it in windrows during several dry days, turning it periodically.[^bbgp-oat]

<a id="thresh"></a>
Rub heads between gloved hands to help release kernels, then winnow with a steady fan to remove chaff.[^bbgp-oat]

<a id="difficulty"></a>
The sheet reports that none of its trialled hulless oat varieties were very easy to thresh.[^bbgp-oat]

Editorial check: try a small batch first. Distinguish kernels still attached to heads from kernels released with coverings attached. Record maturity and processing effort, then seek cultivar-specific guidance if rubbing does not release clean grain. Inspect the chaff stream for lost grain and adjust the fan/distance before processing more. The source supplies no fan speed, threshing force or standardized labor estimate.

## Manitoba storage assessment

<a id="storage-moisture"></a>
Manitoba gives 12% moisture or less as its oat storage target.[^mb-oat]

<a id="wet-grain"></a>
Above that moisture target, Manitoba calls for drying and/or bin aeration to prevent heating and mold development.[^mb-oat]

This field-storage guidance adds a measured target, not an automatic approval of home-harvested hulless grain. Confirm moisture basis, a hulless-oat calibration and representative sampling with the instrument supplier or grain laboratory. Record moisture and grain temperature with the batch; arrange an appropriate drying/storage system before relying on the target. The source does not provide household tray depth, dryer temperature, airflow or shelf life here. Its bin-aeration statement is not an instruction to seal damp grain in a household container.

Editorial follow-up: compare repeat samples taken with the same method and investigate heating, odor, mold or insect activity with a grain specialist. Physical cleaning and meeting a moisture target do not resolve contamination or establish food suitability.

## Follow up

Record cultivar, harvest weather, readiness observations and separated grain condition. Several dry days is a curing description, not a measured storage endpoint. Use the conditional Manitoba target above as a reference while obtaining calibrated oat moisture measurement, final drying and food-quality assessment before keeping or eating the crop. No household storage duration, cooking recipe or complete dehulling procedure is established here. The sheet's seed-saving storage practice is not adopted as food-preservation validation.

[Oat crop](../crops/oat.md) · [Sowing and care](sow-and-maintain-food-oats.md) · [Source scope](../sources/oat-research.md).


[^bbgp-oat]: [Hulless Oats growing sheet — BBGP research, hosted by Resilient Seeds](https://www.resilientseeds.com/uploads/7/1/8/6/7186781/oats.pdf).

[^mb-oat]: [Manitoba Agriculture — Oat Production and Management](https://www.gov.mb.ca/agriculture/crops/crop-management/oats.html).

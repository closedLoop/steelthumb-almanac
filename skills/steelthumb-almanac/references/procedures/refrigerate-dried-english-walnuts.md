---
type: Procedure
title: Refrigerate dried English walnuts
description: Packaging and refrigerated quality storage after the drying endpoint.
status: draft
sources:
- id: uc8407
  title: 'Perry, Harris, Giovanni, Metz and Bruhn — Nuts: Safe Methods for Home Gardeners to Harvest,
    Store, and Enjoy; UC ANR 8407, 2010'
  resource: https://escholarship.org/content/qt6jg0d368/qt6jg0d368.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: package
    kind: recommendation
    statement: Package dried walnut kernels in clean, moisture-free, odor-tight containers.
    applicability:
      conditions: Sound, adequately dried walnuts; clean handling is not sterilization.
    evidence:
    - source_id: uc8407
      relation: supports
      locator: Printed page 2, safe handling; page 12, Storage
  - id: cold
    kind: recommendation
    statement: Properly dried walnuts retain quality for about one year under refrigeration at 40°F or
      colder.
    applicability:
      conditions: Shelled or in-shell walnuts; typical quality guidance, not a guaranteed safety period.
    evidence:
    - source_id: uc8407
      relation: supports
      locator: Printed pages 12–13, Storage and Walnuts
    quantity:
      property: refrigeration_temperature_maximum
      unit: degF
      value: 40
      basis: Dried walnuts, approximately one year quality storage.
  - id: limits
    kind: descriptive
    statement: Cold storage does not destroy Salmonella, and appearance or texture cannot establish bacterial
      safety.
    applicability:
      conditions: No pathogen-kill step provided.
    evidence:
    - source_id: uc8407
      relation: supports
      locator: Printed page 2, Safe Handling of Nuts
  relations:
  - predicate: applies_to
    target: /crops/english-walnut.md
---

# Refrigerate dried English walnuts

## Prerequisites

Use identified [English walnuts](../crops/english-walnut.md) that have reached the [drying endpoint](harvest-and-dry-english-walnuts.md#dryness). Shell only in a clean workspace with clean equipment and washed hands. This procedure does not salvage moldy, contaminated or otherwise questionable nuts.

## Package and chill

<a id="package"></a>
Package dried walnut kernels in clean, moisture-free, odor-tight containers.[^uc8407]

<a id="cold"></a>
Properly dried walnuts retain quality for about one year under refrigeration at 40°F or colder.[^uc8407]

<a id="limits"></a>
Cold storage does not destroy Salmonella, and appearance or texture cannot establish bacterial safety.[^uc8407]

Editorial follow-up: label cultivar/batch and harvest, drying and storage dates. Check refrigerator temperature with a thermometer; inspect packages for moisture, damage or unexpected changes. Hold a suspect batch out of use and seek food-preservation advice rather than assuming rechilling repairs it. No room-temperature holding interval, fumigation, roasting or home pasteurization method is supplied. [Evidence scope](../sources/walnut-oregon-postharvest-research.md).


[^uc8407]: [Perry, Harris, Giovanni, Metz and Bruhn — Nuts: Safe Methods for Home Gardeners to Harvest, Store, and Enjoy; UC ANR 8407, 2010](https://escholarship.org/content/qt6jg0d368/qt6jg0d368.pdf).

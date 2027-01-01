---
type: Procedure
title: Collect and dry home-orchard hazelnuts
description: Oregon home-orchard collection and drying with a kernel-based endpoint.
status: draft
sources:
- id: osu-handling
  title: J. Olsen and C. Raab — Harvesting, Handling, and Storing Nuts from the Home Orchard, FS 146,
    revised October 2013
  resource: https://extension.oregonstate.edu/sites/extd8/files/documents/12281/harvesting-handling-storing-nuts.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: collect
    kind: recommendation
    statement: Gather naturally fallen hazelnuts, preferably before autumn rains.
    applicability:
      conditions: Home orchard hazelnuts in Oregon; no mechanical shaking instruction.
    evidence:
    - source_id: osu-handling
      relation: supports
      locator: PDF page 1 — Harvesting
  - id: start
    kind: recommendation
    statement: Begin drying within 24 hours of collection.
    applicability:
      conditions: Hazelnuts intended for drying.
    evidence:
    - source_id: osu-handling
      relation: supports
      locator: PDF page 1 — Handling after harvest
    quantity:
      property: maximum_delay_before_drying
      unit: h
      value: 24
      basis: Harvest to starting drying, not completion.
  - id: dry
    kind: recommendation
    statement: Use freely ventilated trays at 95–105°F air temperature.
    applicability:
      conditions: Small-batch nut drying, not roasting.
    evidence:
    - source_id: osu-handling
      relation: supports
      locator: PDF page 1 — Handling after harvest
    quantity:
      property: drying_air_temperature
      unit: degF
      min: 95
      max: 105
      basis: Air around nuts during drying; not kernel temperature.
  - id: endpoint
    kind: recommendation
    statement: Check for kernels becoming firm again and creamy-colored through the center.
    applicability:
      conditions: Texture and internal-color checks together; not a pathogen assay.
    evidence:
    - source_id: osu-handling
      relation: supports
      locator: PDF pages 1–2 — Hazelnut kernel drying endpoint
  - id: store
    kind: recommendation
    statement: Refrigerate or freeze dried nuts; pack shelled kernels in freezer bags or jars.
    applicability:
      conditions: Quality-storage direction; no exact temperature or shelf-life claim adopted.
    evidence:
    - source_id: osu-handling
      relation: supports
      locator: PDF page 2 — Storing, Refrigeration or freezing
  relations:
  - predicate: applies_to
    target: /crops/european-hazelnut.md
---

# Collect and dry home-orchard hazelnuts

Use nuts from identified cultivated stock, clean collection containers, ventilated trays and equipment able to hold the stated drying-air range. Confirm equipment operation before collecting a batch. Conventional high-temperature oven settings are not this process. Have a nutcracker for inspecting samples.

<a id="collect"></a>
Gather naturally fallen hazelnuts, preferably before autumn rains.[^osu-handling]

<a id="start"></a>
Begin drying within 24 hours of collection.[^osu-handling]

<a id="dry"></a>
Use freely ventilated trays at 95–105°F air temperature.[^osu-handling]

<a id="endpoint"></a>
Check for kernels becoming firm again and creamy-colored through the center.[^osu-handling]

<a id="store"></a>
Refrigerate or freeze dried nuts; pack shelled kernels in freezer bags or jars.[^osu-handling]

## Follow-up

Editorial sampling: crack nuts from different parts of the drying batch and inspect their centers, not just the outer surface. If samples remain spongy or white-centered, continue drying and reassess. No fixed elapsed time alone establishes readiness. If equipment cannot maintain airflow and temperature, arrange an appropriate drying service or obtain local handling advice before storing damp nuts.

This is a quality-handling procedure, not a validated pathogen-kill step or a means of salvaging contaminated nuts. No sensory check proves food safety. Pest damage, unexpected discoloration or uncertain contamination requires separate handling advice. Keep collection and drying records; a shell without a kernel leads to the [blank-nut guide](../guides/hazelnut-pollination-and-empty-nuts.md).

The source's optional light branch shaking is not required by this natural-fall route. [UK fresh-cobnut handling](store-fresh-green-cobnuts.md) has a different endpoint and is not substituted here. Exact cold-storage duration, roasting and quantitative moisture testing need further research. [Crop hub](../crops/european-hazelnut.md) · [Sources](../sources/european-hazelnut-research.md).


[^osu-handling]: [J. Olsen and C. Raab — Harvesting, Handling, and Storing Nuts from the Home Orchard, FS 146, revised October 2013](https://extension.oregonstate.edu/sites/extd8/files/documents/12281/harvesting-handling-storing-nuts.pdf).

---
type: Guide
title: 'Dry pea storage: evidence and unresolved endpoints'
description: Distinguish harvest moisture, drying and storage monitoring without inventing shelf life.
status: draft
sources:
- id: spg-harvest
  title: Saskatchewan Pulse Growers — Pea Harvest Management, May 2023, adapted from Donna Fleury
  resource: https://saskpulse.com/resources/pea-harvest-management/
- id: spg-store
  title: Bruce Barker — Post-Harvest and Long-Term Storage of Pulses, August 2025 web edition
  resource: https://saskpulse.com/resources/post-harvest-and-long-term-storage-of-pulses/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: combine
    kind: descriptive
    statement: SPG recommends mechanical harvest around 18–20% seed moisture to limit damage.
    applicability:
      conditions: Canadian commercial harvest setting; not storage moisture.
    evidence:
    - source_id: spg-harvest
      relation: supports
      locator: Combining
    quantity:
      property: seed_moisture_at_combining
      unit: percent
      min: 18
      max: 20
      basis: Source seed-moisture percentage; analytical basis not explicitly stated.
  - id: conditions
    kind: descriptive
    statement: Storage duration decreases as seed moisture or temperature rises.
    applicability:
      conditions: Stored pulses; not a batch-specific shelf-life prediction.
    evidence:
    - source_id: spg-store
      relation: supports
      locator: Safe Storage Moisture and Temperatures
  - id: monitor
    kind: recommendation
    statement: Monitor stored pulses for moisture changes, heating and insects.
    applicability:
      conditions: Commercial bulk-storage evidence; home-batch monitoring is an adaptation.
    evidence:
    - source_id: spg-store
      relation: supports
      locator: Monitoring; Stored Grain Insects
---

# Dry pea storage: evidence and unresolved endpoints

<a id="combine"></a>
SPG recommends mechanical harvest around 18–20% seed moisture to limit damage.[^spg-harvest]

<a id="conditions"></a>
Storage duration decreases as seed moisture or temperature rises.[^spg-store]

<a id="monitor"></a>
Monitor stored pulses for moisture changes, heating and insects.[^spg-store]

Use this guide to plan the evidence needed after [garden harvest](../procedures/harvest-dry-peas.md), not as a complete home-storage prescription. Commercial threshing moisture does not authorize sealing a hand-harvested crop at that value.

For a home batch, obtain a pea-appropriate moisture measurement method and storage advice that specifies temperature, duration, packaging and acceptable seed condition. Record the method, actual readings and date; check representative portions rather than treating surface feel as a measurement. These are editorial recordkeeping steps, not a validated sampling protocol.

The storage article's HTML table contains a suspicious non-monotonic duration entry in its 10°C pea row. The underlying 1995 reference has not been inspected, so no duration table or interpolated shelf life is adopted. General grain-grade wording also does not settle home food-storage safety. Obtain a verified endpoint before claiming long-term sealed storage.

Monitor the actual batch and investigate warming, condensation or deterioration rather than relying on a calendar alone. No dryer temperature program, insect treatment or salvage method is established here. [Crop](../crops/dry-pea.md) · [Sources](../sources/dry-pea-research.md).


[^spg-harvest]: [Saskatchewan Pulse Growers — Pea Harvest Management, May 2023, adapted from Donna Fleury](https://saskpulse.com/resources/pea-harvest-management/).
[^spg-store]: [Bruce Barker — Post-Harvest and Long-Term Storage of Pulses, August 2025 web edition](https://saskpulse.com/resources/post-harvest-and-long-term-storage-of-pulses/).

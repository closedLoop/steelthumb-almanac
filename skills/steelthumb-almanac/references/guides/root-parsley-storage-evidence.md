---
type: Guide
title: Root parsley storage evidence
description: Polish cold-storage conditions and limits of transfer to home equipment.
status: draft
sources:
- id: poland-parsley-2025
  title: Skubij-led author team, IO-PIB / PIORiN — Metodyka integrowanej produkcji pietruszki korzeniowej
    i naciowej (September 2025)
  resource: https://www.gov.pl/attachment/a418d107-96f6-45a0-a043-c9457d06eab3
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cold-store
    kind: recommendation
    statement: The Polish guide pairs 0–1°C with 97–99% relative humidity for root storage.
    applicability:
      conditions: Polish root-parsley storage guidance, September 2025; not leaf parsley or a validated
        household storage trial.
    evidence:
    - source_id: poland-parsley-2025
      relation: supports
      locator: Section 7.1, printed page 52, storage conditions
    quantity:
      property: storage_temperature
      unit: °C
      min: 0
      max: 1
      basis: Paired with 97–99% relative humidity; root storage, not leaf storage.
  - id: warmer-store
    kind: recommendation
    statement: At 2–4°C, the guide lowers relative humidity to about 95% to limit root decay.
    applicability:
      conditions: Polish root-parsley storage guidance, September 2025; not leaf parsley or a validated
        household storage trial.
    evidence:
    - source_id: poland-parsley-2025
      relation: supports
      locator: Section 7.1, printed pages 52–53, alternative temperature
    quantity:
      property: storage_temperature
      unit: °C
      min: 2
      max: 4
      basis: Alternative paired with approximately 95% relative humidity; not a combined 0–4°C range.
  - id: separate-fruit
    kind: recommendation
    statement: Keep stored roots separate from apples and pears because their ethylene accelerates root
      ageing.
    applicability:
      conditions: Polish root-parsley storage guidance, September 2025; not leaf parsley or a validated
        household storage trial.
    evidence:
    - source_id: poland-parsley-2025
      relation: supports
      locator: Section 7.1, printed page 53, ethylene paragraph
---

# Root parsley storage evidence

Start with the [harvest selection procedure](../procedures/harvest-root-parsley.md#storage-selection). The following conditions are alternatives from a Polish production methodology, not interchangeable endpoints of one range.

<a id="cold-store"></a>
The Polish guide pairs 0–1°C with 97–99% relative humidity for root storage.[^poland-parsley-2025]

<a id="warmer-store"></a>
At 2–4°C, the guide lowers relative humidity to about 95% to limit root decay.[^poland-parsley-2025]

<a id="separate-fruit"></a>
Keep stored roots separate from apples and pears because their ethylene accelerates root ageing.[^poland-parsley-2025]

## Applying the evidence

This is an evidence guide, not a complete home-storage procedure. Before using a particular room or refrigerator, obtain equipment-specific evidence for temperature and humidity at the roots, air movement, packaging, washing and trimming. A thermostat setting alone does not demonstrate that the paired conditions are maintained. Record measured conditions and actual deterioration separately from the source recommendation.

The publication's commercial cold-room discussion does not validate a domestic refrigerator or guarantee a household storage duration. Outdoor clamps and overwintering involve separate climate, drainage and protection decisions; their mention in the source is not an authored route here. Food preservation, canning and microbial safety are outside this guide.

[Crop hub](../crops/root-parsley.md) · [Inspected source and remaining gaps](../sources/root-parsley-research.md).

[^poland-parsley-2025]: [Skubij-led author team, IO-PIB / PIORiN — Metodyka integrowanej produkcji pietruszki korzeniowej i naciowej (September 2025)](https://www.gov.pl/attachment/a418d107-96f6-45a0-a043-c9457d06eab3), chapter VII by Maria Grzegorzewska.

---
type: Procedure
title: Collect and clean nakati seed
description: Mature-fruit seed collection and initial drying, with storage and purity limits.
status: draft
sources:
- id: naro-nakati-seed-guide
  title: 'National Agricultural Research Organisation — Nakati (Solanum aethiopicum): Seed Production
    Guide; repository dated 2017'
  resource: https://naroinfohub.naro.go.ug/LoadPDF/repPDF.ashx?Id=1698&download=1
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ripe
    kind: recommendation
    statement: Choose fully mature brick-red fruits for seed; exclude diseased, damaged or rotten fruits.
    applicability:
      conditions: NARO Uganda nakati seed-production leaflet, repository dated 2017. Established identified
        plants retained for seed; not edible-leaf harvest or proof of genetic purity.
    evidence:
    - source_id: naro-nakati-seed-guide
      relation: supports
      locator: PDF p. 2 right column, Harvesting Nakati Seed
  - id: shade
    kind: recommendation
    statement: Hand-pick mature fruits and hold them in shade on a clean surface away from soil.
    applicability:
      conditions: NARO Uganda nakati seed-production leaflet, repository dated 2017. Established identified
        plants retained for seed; not edible-leaf harvest or proof of genetic purity.
    evidence:
    - source_id: naro-nakati-seed-guide
      relation: supports
      locator: PDF p. 2 right column continuing onto p. 1 left column
  - id: extract
    kind: recommendation
    statement: Gently crush the fruits, add water, remove floating pulp and rinse repeatedly until the
      seeds are clean.
    applicability:
      conditions: NARO Uganda nakati seed-production leaflet, repository dated 2017. Established identified
        plants retained for seed; not edible-leaf harvest or proof of genetic purity.
    evidence:
    - source_id: naro-nakati-seed-guide
      relation: supports
      locator: PDF p. 1 left column, Nakati seed processing and storage, i–iv
  - id: drain
    kind: recommendation
    statement: Drain washed seeds in a net in shade for about 24 hours.
    applicability:
      conditions: NARO Uganda nakati seed-production leaflet, repository dated 2017. Established identified
        plants retained for seed; not edible-leaf harvest or proof of genetic purity.
    evidence:
    - source_id: naro-nakati-seed-guide
      relation: supports
      locator: PDF p. 1 left column, processing step v
    quantity:
      property: initial_drain_time
      unit: hour
      value: 24
      basis: Approximate shaded drain stage before further drying.
  - id: dry
    kind: recommendation
    statement: Spread seeds on a clean surface outside direct sun, break clumps and stir 2–3 times daily
      while drying.
    applicability:
      conditions: NARO Uganda nakati seed-production leaflet, repository dated 2017. Established identified
        plants retained for seed; not edible-leaf harvest or proof of genetic purity.
    evidence:
    - source_id: naro-nakati-seed-guide
      relation: supports
      locator: PDF p. 1 left column, processing step vi
    quantity:
      property: drying_stir_frequency
      unit: session/day
      min: 2
      max: 3
      basis: Stirring during drying, not a moisture-content endpoint.
  relations:
  - predicate: applies_to
    target: /crops/shum-eggplant-leaves.md
---

# Collect and clean nakati seed

Use identified cultivated [Shum/nakati](../crops/shum-eggplant-leaves.md) plants deliberately retained for seed. Keep the seed lot and parent identity recorded. This procedure begins with mature fruit; it does not establish parent selection, isolation, plant health certification or a complete seed-growing protocol. Have a clean harvest surface, mortar/pestle, water, container, drainage net and drying surface.

<a id="ripe"></a>
Choose fully mature brick-red fruits for seed; exclude diseased, damaged or rotten fruits.[^naro-nakati-seed-guide]

<a id="shade"></a>
Hand-pick mature fruits and hold them in shade on a clean surface away from soil.[^naro-nakati-seed-guide]

<a id="extract"></a>
Gently crush the fruits, add water, remove floating pulp and rinse repeatedly until the seeds are clean.[^naro-nakati-seed-guide]

<a id="drain"></a>
Drain washed seeds in a net in shade for about 24 hours.[^naro-nakati-seed-guide]

<a id="dry"></a>
Spread seeds on a clean surface outside direct sun, break clumps and stir 2–3 times daily while drying.[^naro-nakati-seed-guide]

Editorial handling: keep each parent lot separate and label it through washing and drying. Collect wash waste without mixing it into another seed lot. The settling/washing process separates material; it does not prove that every retained seed is viable. Record losses rather than assuming all floating seed is dead.

Stop this task at cleaned, initially dried seed. Storage-ready moisture, drying environment, packaging and storage temperature remain unresolved. A fixed elapsed time is not proof of dryness; obtain a suitable seed-moisture endpoint before sealing for storage. Germination testing and seed-health assessment are separate tasks. No commercial certification or distribution authorization is implied.

For mold, unexpected odor or retained fruit pulp, isolate the lot and seek seed-health advice before storage or sowing. Record collection date, maturity cue and drying conditions. These checks are an editorial failure-handling plan, not a treatment for contaminated seed. [Source notes](../sources/shum-research.md).


[^naro-nakati-seed-guide]: [National Agricultural Research Organisation — Nakati (Solanum aethiopicum): Seed Production Guide; repository dated 2017](https://naroinfohub.naro.go.ug/LoadPDF/repPDF.ashx?Id=1698&download=1).

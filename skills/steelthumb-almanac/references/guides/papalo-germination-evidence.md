---
type: Guide
title: 'Pápalo: interpreting germination evidence'
description: Mexican accession evidence for investigating variable seed establishment.
status: draft
sources:
- id: vazquez-papalo1991
  title: María del Carmen Vázquez Rojas (1991) — Tendencias en el proceso de domesticación del papaloquelite
    (Porophyllum ruderale subsp. macrocephalum), MSc Biology thesis, UNAM
  resource: https://tesiunamdocumentos.dgb.unam.mx/pmig2017/0147551/0147551.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: method
    kind: descriptive
    statement: The thesis tested 13 accessions at 15, 20, 25 and 30°C, using a 12-hour photoperiod and
      three replicates of 25 seeds per accession in Petri dishes.
    applicability:
      conditions: UNAM 1991 laboratory comparison of 13 pápalo accessions; radicle emergence at approximately
        five days, not field establishment.
    evidence:
    - source_id: vazquez-papalo1991
      relation: supports
      locator: Printed pp. 48–49, Germinación methods
    quantity:
      property: experimental_photoperiod
      unit: hours
      value: 12
      basis: Daily light period in chamber experiment; not an outdoor photoperiod prescription.
  - id: cool-response
    kind: descriptive
    statement: At 15°C, the two commercial round-leaved collections exceeded 40% germination, while the
      other collections remained below 10% at the five-day assessment.
    applicability:
      conditions: UNAM 1991 laboratory comparison of 13 pápalo accessions; radicle emergence at approximately
        five days, not field establishment.
    evidence:
    - source_id: vazquez-papalo1991
      relation: supports
      locator: Printed p. 115, Germinación results; Figure 18 p. 117
    quantity:
      property: cool_test_temperature
      unit: °C
      value: 15
      basis: Experimental treatment; percentages are accession-specific five-day results, not seed-lot
        guarantees.
---

# Pápalo: interpreting germination evidence

<a id="method"></a>
The thesis tested 13 accessions at 15, 20, 25 and 30°C, using a 12-hour photoperiod and three replicates of 25 seeds per accession in Petri dishes.[^vazquez-papalo1991]

<a id="cool-response"></a>
At 15°C, the two commercial round-leaved collections exceeded 40% germination, while the other collections remained below 10% at the five-day assessment.[^vazquez-papalo1991]

This concerns [pápalo](../crops/papalo.md), with the thesis retaining its historical subspecies name. The current supplier lot has not been matched to any of these accessions. Round leaves alone cannot identify a commercial seed lot as one of the tested collections.

## What this changes in a garden decision

The [supplier sowing route](../procedures/sow-papalo.md) remains the maintained planting procedure. The laboratory results support keeping seed provenance and test conditions when investigating poor emergence; they do not identify a universal minimum or optimum temperature. A short observation window can also leave delayed germination unresolved.

Editorial investigation: record seed lot, sowing date, actual temperature, depth and moisture. If a separate germination comparison is made, keep replicates and label each condition; count emerged radicles separately from established seedlings and record the observation window. Do not report laboratory germination as survival after transplanting or as harvest yield.

The chamber method does not supply a complete nursery medium, watering or transplant protocol. Nor does it establish that the source's commercial populations are available today. Obtain a current lot-specific germination report or a matched nursery trial before changing a production schedule. Root emergence is not food-safety evidence for eating sprouts.

[Care and leaf harvest](../procedures/tend-and-harvest-papalo.md) · [Source limitations](../sources/papalo-research.md).


[^vazquez-papalo1991]: [María del Carmen Vázquez Rojas (1991) — Tendencias en el proceso de domesticación del papaloquelite (Porophyllum ruderale subsp. macrocephalum), MSc Biology thesis, UNAM](https://tesiunamdocumentos.dgb.unam.mx/pmig2017/0147551/0147551.pdf).

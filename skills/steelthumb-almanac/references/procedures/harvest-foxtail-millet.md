---
type: Procedure
title: Harvest foxtail millet grain
description: Dry-head cutting and documented mechanical separation, with household processing still incomplete.
status: draft
sources:
- id: iimr-gap
  title: Good Agricultural Practices Manual for Sustainable Millets Production in India — B. Gangaiah
    and C. Tara Satyavathi, ICAR-IIMR, December 2025
  resource: https://www.millets.res.in/pub/2026/GAP-English.pdf
- id: adaptive-hells
  title: Millet, Hells Canyon — Adaptive Seeds
  resource: https://www.adaptiveseeds.com/product/grains/millet-hell-s-canyon-organic/
- id: iimr-foxtail-leaflet
  title: Foxtail millet — ICAR-IIMR Millets Chalisa leaflet, undated
  resource: https://www.millets.res.in/farmer/2025/Millets_chalisa/English/7Millets_chalisa_foxtail_millet.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cut
    kind: recommendation
    statement: When earheads are dry, cut whole plants with a sickle or cut heads separately.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain-production guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 5, Harvesting, printed p. 79
  - id: thresh
    kind: descriptive
    statement: The manual uses an all-crop thresher to separate grain from panicles.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain-production guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 5, Harvesting, printed p. 79
  - id: hells-ripe
    kind: recommendation
    statement: For Hells Canyon, harvest when seeds are dry and plants are no longer green.
    applicability:
      conditions: Adaptive Seeds Hells Canyon selection; supplier directions, not a comparative trial.
    evidence:
    - source_id: adaptive-hells
      relation: supports
      locator: Harvest and Seed Saving
  - id: hells-separate
    kind: recommendation
    statement: Rub or flail seeds from the heads, then winnow.
    applicability:
      conditions: Adaptive Seeds Hells Canyon selection; supplier directions, not a comparative trial.
    evidence:
    - source_id: adaptive-hells
      relation: supports
      locator: Harvest and Seed Saving
  - id: dehull
    kind: descriptive
    statement: Foxtail millet grain has thin hulls that require removal.
    applicability:
      conditions: ICAR-IIMR Indian field guidance; leaflet publication date unspecified.
    evidence:
    - source_id: iimr-foxtail-leaflet
      relation: supports
      locator: PDF page 2, introductory paragraph
  relations:
  - predicate: applies_to
    target: /crops/foxtail-millet.md
---

# Harvest foxtail millet grain

## Prepare and assess

Use the confirmed grain cultivar of [foxtail millet](../crops/foxtail-millet.md), suitable cutting tools and clean collection containers. Inspect the actual earheads rather than assuming a calendar date means maturity. Record uneven ripening and any discolored or damaged heads separately for advice.

<a id="cut"></a>
When earheads are dry, cut whole plants with a sickle or cut heads separately.[^iimr-gap]

<a id="thresh"></a>
The manual uses an all-crop thresher to separate grain from panicles.[^iimr-gap]

Collect cut material and retain lot identity. Before threshing, obtain machine-specific settings appropriate to foxtail millet and check whether it separates grain without unacceptable loss or damage. The named supplier alternative below adds hand-separation actions. For other seed selections, confirm a small-batch method with the seed supplier or local grain processor.

## Hand separation for Hells Canyon

<a id="hells-ripe"></a>
For Hells Canyon, harvest when seeds are dry and plants are no longer green.[^adaptive-hells]

<a id="hells-separate"></a>
Rub or flail seeds from the heads, then winnow.[^adaptive-hells]

<a id="dehull"></a>
Foxtail millet grain has thin hulls that require removal.[^iimr-foxtail-leaflet]

Use the supplier readiness cue for this selection; generic dry-head wording alone does not replace it. Work over clean collection material as a handling adaptation. Winnowing uses airflow to separate lighter chaff from grain; test a small batch and check the discarded fraction for grain losses before continuing. Air speed and equipment settings are not specified by the supplier. Rubbing/flailing and winnowing separate grain from heads and loose debris; they do not establish dehulling performance. Arrange an appropriate millet dehuller or obtain a demonstrated household method before planning food preparation.

This task ends at collection and the documented separation options. Dry earheads do not prove a safe seed-moisture endpoint. Cleaning, dehulling for the chosen food use, moisture sampling/calibration, drying, storage and cooking require their own instructions. Do not infer them from hay handling or treat an uncalibrated moisture percentage as storage approval. Record collected and cleaned quantities separately if measured; none are predicted here. [Source notes](../sources/foxtail-millet-research.md).


[^iimr-gap]: [Good Agricultural Practices Manual for Sustainable Millets Production in India — B. Gangaiah and C. Tara Satyavathi, ICAR-IIMR, December 2025](https://www.millets.res.in/pub/2026/GAP-English.pdf).

[^adaptive-hells]: [Millet, Hells Canyon — Adaptive Seeds](https://www.adaptiveseeds.com/product/grains/millet-hell-s-canyon-organic/).

[^iimr-foxtail-leaflet]: [Foxtail millet — ICAR-IIMR Millets Chalisa leaflet, undated](https://www.millets.res.in/farmer/2025/Millets_chalisa/English/7Millets_chalisa_foxtail_millet.pdf).

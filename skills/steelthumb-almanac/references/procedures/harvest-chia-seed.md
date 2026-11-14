---
type: Procedure
title: Harvest and clean chia seed
description: Hand-scale seedhead collection with distinct capsule and seed maturity observations.
status: draft
sources:
- id: uc-chia
  title: UC Master Gardeners of Santa Clara County — Chia
  resource: https://www.ucanr.edu/site/uc-master-gardeners-santa-clara-county/chia
- id: sms-blog
  title: 'Richo’s Blog, Strictly Medicinal Seeds — Chia Seed: Nutritional Value and Health Benefits'
  resource: https://blog.strictlymedicinalseeds.com/chia-seed-nutritional-value-and-health-benefits/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: UC advises collecting chia seedheads as their capsules begin browning, drying them with
      ventilation, then crushing and removing chaff.
    applicability:
      conditions: Santa Clara County account; brown capsules are not the same observation as brown immature
        seed.
    evidence:
    - source_id: uc-chia
      relation: supports
      locator: Harvesting
  - id: cut
    kind: recommendation
    statement: The supplier’s growing article cuts mature chia seedheads and dries them on paper before
      threshing and screening.
    applicability:
      conditions: Mexican chia hand-harvest practice; not an exact drying endpoint.
    evidence:
    - source_id: sms-blog
      relation: supports
      locator: Mexican White Chia Seed, final growing paragraphs
  relations:
  - predicate: applies_to
    target: /crops/chia.md
---

# Harvest and clean chia seed

<a id="stage"></a>
UC advises collecting chia seedheads as their capsules begin browning, drying them with ventilation, then crushing and removing chaff.[^uc-chia]

<a id="cut"></a>
The supplier’s growing article cuts mature chia seedheads and dries them on paper before threshing and screening.[^sms-blog]

Have clean paper, labeled collecting containers, scissors and a screen suited to retaining the actual seed. Editorial sequence: inspect several seedheads, collect those at the supported stage, cut over a container to retain loose seed, and keep lots labeled. Dry in the source-described ventilated arrangement before gently releasing seed and separating debris. No exact screen aperture, drying duration or measured final moisture has been established.

Distinguish browning capsules from the seed within them. Inspect the seed against the actual selection's expected appearance and seek supplier advice if ripeness is unclear. The supplier blog describes tightly formed white or black seed as mature and brown seed as unripe; this is a qualitative aid, not proof of food suitability or an identity test.[^sms-blog] Frost-injured or immature lots need separate assessment.

Obtain measured food-seed drying, packaging and storage guidance before sealing a batch. No shelf-life guarantee, preservation process, sprouting protocol or medical benefit is established. [Delayed-flowering investigation](care-for-chia.md) · [Crop hub](../crops/chia.md).


[^uc-chia]: [UC Master Gardeners of Santa Clara County — Chia](https://www.ucanr.edu/site/uc-master-gardeners-santa-clara-county/chia).
[^sms-blog]: [Richo’s Blog, Strictly Medicinal Seeds — Chia Seed: Nutritional Value and Health Benefits](https://blog.strictlymedicinalseeds.com/chia-seed-nutritional-value-and-health-benefits/).

---
type: Cultivar
title: Fordhook Giant Swiss chard
description: Named leaf/stalk selection with separately scoped South African supplier guidance.
status: draft
sources:
- id: starke-fordhook-2022
  title: Starke Ayres — Fordhook Giant fact sheet, June 2022
  resource: https://www.starkeayres.com/uploads/files/Fordhook-Giant-2022.pdf
- id: seedsplants-fordhook
  title: Seeds and Plants — Fordhook Giant, undated product and growing instructions
  resource: https://seedsandplants.co.za/online-store/vegetable-seeds/swiss-chard-seeds/fordhook-giant-swiss-chard-seeds/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: descriptive
    statement: Starke Ayres describes Fordhook Giant as Swiss chard with dark green leaves and white stems,
      intended for bunching.
    applicability:
      conditions: Starke Ayres South African Fordhook Giant; June 2022 description.
    evidence:
    - source_id: starke-fordhook-2022
      relation: supports
      locator: Page 1, heading bullets, Type and Features & Benefits
  - id: supplier-timing
    kind: descriptive
    statement: Starke Ayres gives 40–60 days after sowing to maturity, depending on weather.
    applicability:
      conditions: Supplier estimate for its Fordhook Giant offering; no leaf-size endpoint or trial conditions
        supplied.
    evidence:
    - source_id: starke-fordhook-2022
      relation: supports
      locator: Page 1, Maturity
  - id: exposure
    kind: recommendation
    statement: For its Fordhook Giant offering, Seeds and Plants advises direct sowing in full sun or
      partial shade.
    applicability:
      conditions: South African retailer guidance; local season and prepared-bed inputs must be resolved.
    evidence:
    - source_id: seedsplants-fordhook
      relation: supports
      locator: Growing Fordhook Giant Swiss Chard, first bullet
  - id: placement
    kind: recommendation
    statement: Sow individual seeds about 15 cm apart and cover with fine soil.
    applicability:
      conditions: Seeds and Plants offering; row distance, covering thickness and later thinning stage
        are unspecified.
    evidence:
    - source_id: seedsplants-fordhook
      relation: supports
      locator: Growing Fordhook Giant Swiss Chard, second bullet
  - id: settle-moisture
    kind: recommendation
    statement: Firm the soil lightly after sowing and keep it evenly moist.
    applicability:
      conditions: Seeds and Plants Fordhook Giant sowing; no irrigation volume or frequency supplied.
    evidence:
    - source_id: seedsplants-fordhook
      relation: supports
      locator: Growing Fordhook Giant Swiss Chard, third bullet
  relations:
  - predicate: cultivar_of
    target: /crops/swiss-chard.md
---

# Fordhook Giant Swiss chard

A named selection of [Swiss chard](../crops/swiss-chard.md). Match the seed label and supplier before transferring these descriptions or instructions to a purchased lot.

## Material and timing

<a id="material"></a>
Starke Ayres describes Fordhook Giant as Swiss chard with dark green leaves and white stems, intended for bunching.[^starke-fordhook-2022]

<a id="supplier-timing"></a>
Starke Ayres gives 40–60 days after sowing to maturity, depending on weather.[^starke-fordhook-2022]

Treat the timing as a supplier estimate, not guaranteed readiness. Check intended leaf size and condition. It is measured from sowing; do not substitute a transplant-based number from another supplier or add the nursery duration twice. No nationwide year-round suitability is established here.

## Retailer sowing details

Before using this guidance, resolve a local season, row layout, covering depth, seed-lot thinning instructions, prepared-bed fertility and water supply. The retailer page is not an inspected physical seed packet.

<a id="exposure"></a>
For its Fordhook Giant offering, Seeds and Plants advises direct sowing in full sun or partial shade.[^seedsplants-fordhook]

<a id="placement"></a>
Sow individual seeds about 15 cm apart and cover with fine soil.[^seedsplants-fordhook]

<a id="settle-moisture"></a>
Firm the soil lightly after sowing and keep it evenly moist.[^seedsplants-fordhook]

Inspect emergence and record lot, sowing date, placement and moisture. Resolve multiple seedlings or uneven establishment with the lot’s instructions; this source supplies no thinning stage. The retailer’s seed interval is not the WRC final plant spacing and must not silently replace it.

## Research context

[Roodeplaat gravel-film research](../guides/swiss-chard-roodeplaat-harvest.md) used Hygrotech-supplied Ford Hook Giant. It does not establish equivalence to the supplier lots described above.

## Tasks and open decisions

[WRC bed sowing](../procedures/sow-swiss-chard-south-africa.md) and [outer-leaf harvest](../procedures/harvest-swiss-chard-south-africa.md) are generic chard references, not a tested Fordhook Giant package. No cultivar-specific container, nursery, protected or soilless route is established. Local nutrient and water programs, full harvest readiness and postharvest handling remain open.

[Source inspection, supplier differences and rejected bulletin content](../sources/swiss-chard-fordhook-research.md).

[^starke-fordhook-2022]: [Starke Ayres — Fordhook Giant fact sheet, June 2022](https://www.starkeayres.com/uploads/files/Fordhook-Giant-2022.pdf).

[^seedsplants-fordhook]: [Seeds and Plants — Fordhook Giant, undated product and growing instructions](https://seedsandplants.co.za/online-store/vegetable-seeds/swiss-chard-seeds/fordhook-giant-swiss-chard-seeds/).

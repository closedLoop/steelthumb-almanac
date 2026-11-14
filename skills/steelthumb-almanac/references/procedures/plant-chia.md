---
type: Procedure
title: Plant chia for a seed crop
description: Named supplier establishment with a separate frost-relative regional branch.
status: draft
sources:
- id: uc-chia
  title: UC Master Gardeners of Santa Clara County — Chia
  resource: https://www.ucanr.edu/site/uc-master-gardeners-santa-clara-county/chia
- id: sms-white
  title: Strictly Medicinal Seeds — Mexican White chia, SKU SEEDCHIAW
  resource: https://strictlymedicinalseeds.com/product/chia-white-mexican-salvia-hispanica-seeds-organic/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: UC’s Santa Clara County guidance direct-sows chia after the last spring frost and transplants
      after frost danger passes.
    applicability:
      conditions: Regional calendar guidance; pairing it with a named supplier selection is an adaptation.
    evidence:
    - source_id: uc-chia
      relation: supports
      locator: When to plant/propagate
  - id: site
    kind: recommendation
    statement: The Mexican White supplier specifies full sun and moderately fertile, mesic soil.
    applicability:
      conditions: Supplier selection; mesic does not mean saturated.
    evidence:
    - source_id: sms-white
      relation: supports
      locator: Product description, planting preferences
  - id: sow
    kind: recommendation
    statement: Sow Mexican White just below the surface, firm the seedbed and keep it moist through germination.
    applicability:
      conditions: Supplier selection SEEDCHIAW; no numeric depth supplied.
    evidence:
    - source_id: sms-white
      relation: supports
      locator: Product description, sowing instruction
  - id: spacing
    kind: recommendation
    statement: Thin or transplant the supplier’s Mexican White plants to 2 feet apart.
    applicability:
      conditions: Plant-to-plant distance; not a microgreen density.
    evidence:
    - source_id: sms-white
      relation: supports
      locator: Product description, final sentence
    quantity:
      property: plant_spacing
      unit: ft
      value: 2
      basis: Final spacing for the named supplier selection.
  relations:
  - predicate: applies_to
    target: /crops/chia.md
---

# Plant chia for a seed crop

Have correctly labeled seed, a prepared seedbed, water access, a spacing measure and labels. Before sowing, confirm local flowering/ripening suitability of the actual selection and resolve soil-test nutrition and establishment watering. A long season alone does not identify the lot's flowering response.

<a id="season"></a>
UC’s Santa Clara County guidance direct-sows chia after the last spring frost and transplants after frost danger passes.[^uc-chia]

<a id="site"></a>
The Mexican White supplier specifies full sun and moderately fertile, mesic soil.[^sms-white]

<a id="sow"></a>
Sow Mexican White just below the surface, firm the seedbed and keep it moist through germination.[^sms-white]

<a id="spacing"></a>
Thin or transplant the supplier’s Mexican White plants to 2 feet apart.[^sms-white]

Editorial execution: label the selected material and sowing date, apply the supplier's shallow placement and moisture directions, and inspect emergence before thinning to its final spacing. Lay out accessible rows using that plant distance; row/access geometry is an editorial garden layout rather than a tested yield optimum. Record any soil crusting, drying or seed decay before resowing missing stations.

The California season and supplier instructions are not a tested combined package. Indoors, tray conditions and hardening require their own guidance; no numeric indoor protocol is supplied here. Keep a local frost and flowering record. The supplier's general blog uses surface sowing and a different spacing; this procedure follows the exact product's instructions and does not average them. [Care](care-for-chia.md) · [Harvest](harvest-chia-seed.md) · [Crop](../crops/chia.md).


[^uc-chia]: [UC Master Gardeners of Santa Clara County — Chia](https://www.ucanr.edu/site/uc-master-gardeners-santa-clara-county/chia).
[^sms-white]: [Strictly Medicinal Seeds — Mexican White chia, SKU SEEDCHIAW](https://strictlymedicinalseeds.com/product/chia-white-mexican-salvia-hispanica-seeds-organic/).

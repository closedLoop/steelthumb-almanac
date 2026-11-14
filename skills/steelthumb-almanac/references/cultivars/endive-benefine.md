---
type: Cultivar
title: Endive Benefine
description: Named frisée selection with conflicting supplier maturity estimates.
status: draft
sources:
- id: johnny-benefine
  title: Johnny’s Selected Seeds — Benefine Endive, 3421G
  resource: https://www.johnnyseeds.com/vegetables/chicory/endive/benefine-organic-endive-seed-3421G.html
- id: osborne-benefine
  title: Osborne Seed — Benefine Organic, NOP-Compliant Pellet Endive Seeds
  resource: https://www.osborneseed.com/products/benefine-organic-nop-compiant-pellet-endive-seeds
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: type
    kind: descriptive
    statement: Johnny’s describes Benefine as an open-pollinated frisée with deeply cut, ruffled leaves.
    applicability:
      conditions: Named supplier description and planning estimate; no local comparative trial or guaranteed
        maturity.
    evidence:
    - source_id: johnny-benefine
      relation: supports
      locator: Quick Facts — Hybrid Status; product description
  - id: self-blanch
    kind: descriptive
    statement: Its product description says the heart blanches as the head matures.
    applicability:
      conditions: Named supplier description and planning estimate; no local comparative trial or guaranteed
        maturity.
    evidence:
    - source_id: johnny-benefine
      relation: supports
      locator: Product description
  - id: johnny-maturity
    kind: descriptive
    statement: Johnny’s lists Benefine at 48 days from transplanting.
    applicability:
      conditions: Named supplier description and planning estimate; no local comparative trial or guaranteed
        maturity.
    evidence:
    - source_id: johnny-benefine
      relation: supports
      locator: Quick Facts; Growing Information — DAYS TO MATURITY
    quantity:
      property: supplier_maturity
      unit: day
      value: 48
      basis: Johnny’s full-head estimate from transplanting, not the generic tooltip.
  - id: direct-adjustment
    kind: descriptive
    statement: The Benefine product page adds about 10 days for direct-sown full heads.
    applicability:
      conditions: Named supplier description and planning estimate; no local comparative trial or guaranteed
        maturity.
    evidence:
    - source_id: johnny-benefine
      relation: supports
      locator: Growing Information — DAYS TO MATURITY
    quantity:
      property: direct_sown_maturity_adjustment
      unit: day
      value: 10
      basis: Approximate Benefine-page adjustment; differs from the general guide.
  - id: osborne-maturity
    kind: descriptive
    statement: Osborne lists its pelleted Benefine seed at 80 days from transplanting.
    applicability:
      conditions: Named supplier description and planning estimate; no local comparative trial or guaranteed
        maturity.
    evidence:
    - source_id: osborne-benefine
      relation: supports
      locator: Attributes — Other — Days To Maturity
    quantity:
      property: supplier_maturity
      unit: day
      value: 80
      basis: Osborne pelleted product estimate; discrepancy with Johnny’s unresolved.
  relations:
  - predicate: cultivar_of
    target: /crops/endive.md
---

# Endive Benefine

<a id="type"></a>
Johnny’s describes Benefine as an open-pollinated frisée with deeply cut, ruffled leaves.[^johnny-benefine]

<a id="self-blanch"></a>
Its product description says the heart blanches as the head matures.[^johnny-benefine]

<a id="johnny-maturity"></a>
Johnny’s lists Benefine at 48 days from transplanting.[^johnny-benefine]

<a id="direct-adjustment"></a>
The Benefine product page adds about 10 days for direct-sown full heads.[^johnny-benefine]

<a id="osborne-maturity"></a>
Osborne lists its pelleted Benefine seed at 80 days from transplanting.[^osborne-benefine]

A selection within [endive and escarole](../crops/endive.md). Retain supplier, seed form, lot and target head size. The maturity discrepancy is unresolved: neither source establishes that pelleting, climate or harvest size explains it. Do not average the values or use the lower estimate as a guarantee. Confirm the current packet and supplier’s expected endpoint before scheduling a market harvest.

The named page’s direct-sowing adjustment takes precedence when representing that page; the [general endive adjustment](../procedures/harvest-endive.md#maturity-basis) is not silently substituted. Baby-leaf timing has a separate basis and is not the full-head figure.

The [UK direct-sown route](../procedures/sow-endive.md), [care](../procedures/care-for-endive.md), [optional blanching](../procedures/blanch-endive.md) and [harvest](../procedures/harvest-endive.md) provide maintained tasks. Applying the UK layout/calendar to this supplier selection is a disclosed transfer, not a Benefine trial. Inspect actual development and heart quality. Self-blanching is not a promise of a completely white head under every condition.

Heat/bolting and tipburn superiority claims were not independently reviewed and are not adopted here. Local seasonal suitability, transplant establishment, container dimensions and controlled systems remain unfinished. [Source review](../sources/endive-research.md).


[^johnny-benefine]: [Johnny’s Selected Seeds — Benefine Endive, 3421G](https://www.johnnyseeds.com/vegetables/chicory/endive/benefine-organic-endive-seed-3421G.html).
[^osborne-benefine]: [Osborne Seed — Benefine Organic, NOP-Compliant Pellet Endive Seeds](https://www.osborneseed.com/products/benefine-organic-nop-compiant-pellet-endive-seeds).

Generic [flat-sown nursery guidance](../procedures/raise-endive-transplants.md) is now available. Retain the cultivar packet’s instructions where they differ; field planting depth and layout remain open for this seed-raised route.

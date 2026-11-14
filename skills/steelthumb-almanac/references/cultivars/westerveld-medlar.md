---
type: Cultivar
title: Westerveld medlar
description: Named supplier material with Quince A labeling and an explicit scion-rooting planting intent.
status: draft
sources:
- id: whiffletree-westerveld
  title: Whiffletree Farm & Nursery — Westerveld Medlar
  resource: https://www.whiffletreefarmandnursery.ca/product/medlar-westerveld/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: supplied-rootstock
    kind: descriptive
    statement: Whiffletree lists Westerveld on Quince A rootstock.
    applicability:
      conditions: Supplier product as inspected 2026-09-29; verify actual delivered stock.
    evidence:
    - source_id: whiffletree-westerveld
      relation: supports
      locator: Rootstock selector and product attributes
  - id: harvest-context
    kind: recommendation
    statement: Whiffletree advises waiting until after several frosts to pick its Westerveld medlar.
    applicability:
      conditions: Canadian supplier guidance; no measured frost threshold or universal climate transfer.
    evidence:
    - source_id: whiffletree-westerveld
      relation: supports
      locator: Product description
  relations:
  - predicate: cultivar_of
    target: /crops/medlar.md
---

# Westerveld medlar

<a id="supplied-rootstock"></a>
Whiffletree lists Westerveld on Quince A rootstock.[^whiffletree-westerveld]

<a id="harvest-context"></a>
Whiffletree advises waiting until after several frosts to pick its Westerveld medlar.[^whiffletree-westerveld]

A selection of [common medlar](../crops/medlar.md). Record supplier, scion label and actual rootstock; this page does not treat a catalog choice as verification of a delivered tree.

Before planting, read the [supplier graft-depth comparison](../guides/medlar-regional-decisions.md#whiffletree-own-roots). Whiffletree’s direction aims to establish scion roots, which is a different intent from retaining the original rootstock relationship. Do not assume its catalog dwarfing label predicts the eventual size of a tree managed for scion rooting. The source provides no measured size or time-to-root outcome for that transition.

Use the [harvest/bletting procedure](../procedures/harvest-and-blet-medlars.md) only within its stated regional and fruit-condition boundaries. Local maturity and frost exposure remain unresolved; no current price, availability, disease resistance, comparative yield, storage guarantee or container layout is asserted. [Supplier inspection](../sources/medlar-nursery-research.md).


[^whiffletree-westerveld]: [Whiffletree Farm & Nursery — Westerveld Medlar](https://www.whiffletreefarmandnursery.ca/product/medlar-westerveld/).

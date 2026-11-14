---
type: Cultivar
title: Eşme quince
description: A named Turkish quince selection with regional label ambiguity and scoped harvest timing.
status: draft
sources:
- id: akcay-quince
  title: Mehmet Emin Akçay — Ayva Yetiştiriciliği, Atatürk Horticultural Central Research Institute, Yalova
  resource: https://arastirma.tarimorman.gov.tr/yalovabahce/Belgeler/brosurler/Ayva.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: regional-name
    kind: descriptive
    statement: The brochure says Eşme is also called Limon quince in some regions.
    applicability:
      conditions: Turkish orchard guidance from Yalova research institute; cultivar, soil and training
        system determine applicability; date unspecified.
    evidence:
    - source_id: akcay-quince
      relation: supports
      locator: PDF page 2, ÇEŞİTLER — Eşme
  - id: harvest-season
    kind: descriptive
    statement: Its Eşme description places harvest in late September to early October.
    applicability:
      conditions: Turkish orchard guidance from Yalova research institute; cultivar, soil and training
        system determine applicability; date unspecified.
    evidence:
    - source_id: akcay-quince
      relation: supports
      locator: PDF page 2, ÇEŞİTLER — Eşme
  relations:
  - predicate: cultivar_of
    target: /crops/quince.md
---

# Eşme quince

<a id="regional-name"></a>
The brochure says Eşme is also called Limon quince in some regions.[^akcay-quince]

<a id="harvest-season"></a>
Its Eşme description places harvest in late September to early October.[^akcay-quince]

This selection belongs to [common quince](../crops/quince.md). The same brochure separately describes a cultivar headed Limon. Therefore, the regional alias above does not establish that every Limon-labeled plant is Eşme. Request scion provenance and rootstock from the supplying nursery; retain the original spelling and label.

The stated harvest season is Turkish advisory context, not a universal maturity date or a number of days from planting. Use local maturity assessment and frost conditions before following the [physical harvest procedure](../procedures/harvest-quince.md); that procedure’s UK timing is not automatically transferred here. Cultivar-specific yield, disease resistance, pollination partners, rootstock comparisons and container suitability remain unestablished.

[Turkish orchard planning](../guides/quince-turkey-orchard-planning.md) · [Source and naming limits](../sources/quince-turkey-research.md).


[^akcay-quince]: [Mehmet Emin Akçay — Ayva Yetiştiriciliği, Atatürk Horticultural Central Research Institute, Yalova](https://arastirma.tarimorman.gov.tr/yalovabahce/Belgeler/brosurler/Ayva.pdf).

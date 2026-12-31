---
type: Procedure
title: Hand-pick ripe hazelnut clusters in the Turkish system
description: Collect accessible mature clusters without stripping bearing shoots.
status: draft
sources:
- id: tr-harvest
  title: Türkiye Hazelnut Research Institute — Fındık Hasat Teknolojisi
  resource: https://arastirma.tarimorman.gov.tr/findik/Sayfalar/Detay.aspx?SayfaId=32
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: recommendation
    statement: Use husk loosening and nuts moving within their husks as maturity checks alongside cultivar-specific
      harvest assessment.
    applicability:
      conditions: Turkish hazelnut harvest; qualitative checks are not a complete maturity test.
    evidence:
    - source_id: tr-harvest
      relation: supports
      locator: 2.1 Fındıkta uygun hasat kriterleri
  - id: pick
    kind: recommendation
    statement: Detach ripe clusters individually where they join the branch; do not strip along the shoot.
    applicability:
      conditions: Hand harvest of reachable ripe hazelnut clusters.
    evidence:
    - source_id: tr-harvest
      relation: supports
      locator: 3.1 Daldan fındık hasadı
  - id: protect
    kind: recommendation
    statement: Avoid rubbing branches together and return handled branches carefully to protect shoots
      and buds.
    applicability:
      conditions: Preserving bearing wood during hand picking.
    evidence:
    - source_id: tr-harvest
      relation: supports
      locator: 3.1 Daldan fındık hasadı
  - id: handoff
    kind: recommendation
    statement: Collect clusters into baskets and transfer the harvest to the threshing and drying area.
    applicability:
      conditions: Harvest handoff, not completed drying or storage.
    evidence:
    - source_id: tr-harvest
      relation: supports
      locator: 3.1 Daldan fındık hasadı
  relations:
  - predicate: applies_to
    target: /crops/european-hazelnut.md
  - predicate: applies_to
    target: /systems/hazelnut-ocak-planting.md
---

# Hand-pick ripe hazelnut clusters in the Turkish system

Before starting, identify the cultivar and confirm local maturity with a grower or adviser. Have baskets and an arranged dehusking/drying destination. This route addresses accessible hand picking where ground recovery is unsuitable; safe access must already exist. It does not supply ladders, steep-slope work methods or a mechanized harvest protocol.

<a id="readiness"></a>
Use husk loosening and nuts moving within their husks as maturity checks alongside cultivar-specific harvest assessment.[^tr-harvest]

<a id="pick"></a>
Detach ripe clusters individually where they join the branch; do not strip along the shoot.[^tr-harvest]

<a id="protect"></a>
Avoid rubbing branches together and return handled branches carefully to protect shoots and buds.[^tr-harvest]

<a id="handoff"></a>
Collect clusters into baskets and transfer the harvest to the threshing and drying area.[^tr-harvest]

## Follow-up and incomplete handling

Editorial check: if clusters resist easy individual removal or the readiness cues are absent, reassess maturity rather than pulling harder. Inspect shoots for accidental damage and record the picking stage for subsequent harvests. Keep cultivar batches identifiable.

The [Turkish postharvest guide](../guides/hazelnut-harman-handling-turkey.md) supplies wet-weather handling principles. Dehusking operation and a measured drying endpoint remain unresolved prerequisites to extending this route through storage. Arrange that process before harvest. The [Oregon drying reference](collect-and-dry-hazelnuts.md) is a separate regional small-batch method; it does not validate a Turkish sun-drying or piled-husk process. No food-safety clearance is inferred from appearance.

[Ocak system](../systems/hazelnut-ocak-planting.md) · [European hazelnut hub](../crops/european-hazelnut.md) · [Source inspection](../sources/hazelnut-turkey-research.md).


[^tr-harvest]: [Türkiye Hazelnut Research Institute — Fındık Hasat Teknolojisi](https://arastirma.tarimorman.gov.tr/findik/Sayfalar/Detay.aspx?SayfaId=32).

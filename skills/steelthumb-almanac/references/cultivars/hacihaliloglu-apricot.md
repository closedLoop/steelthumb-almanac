---
type: Cultivar
title: Hacıhaliloğlu apricot
description: Malatya drying-purpose cultivar, distinguished from its documented seed-rootstock role.
status: draft
sources:
- id: malatya-apricot
  title: Malatya Provincial Directorate of Agriculture and Forestry — Malatya Kayısısı
  resource: https://malatya.tarimorman.gov.tr/Menu/17/Malatya-Kayisisi
- id: haci-rootstock-2022
  title: Remzi Kokargül, Mehmet Kabakçı, İsa Erdem and Oğuz Şahin — Hacıhaliloğlu seed-rootstock leaflet,
    Apricot Research Institute 2022/1
  resource: https://arastirma.tarimorman.gov.tr/kayisi/Belgeler/TescilliCesitler/TohumAnaci/Hacihaliloglu.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: purpose
    kind: descriptive
    statement: Malatya guidance identifies Hacıhaliloğlu as a cultivar suited to drying.
    applicability:
      conditions: Malatya fruit-cultivar use; does not supply a preservation method.
    evidence:
    - source_id: malatya-apricot
      relation: supports
      locator: Malatya da En Çok Yetiştirilen Bazı Kayısı Çeşitleri ve Özellikleri
  - id: stock-role
    kind: descriptive
    statement: The institute also documents Hacıhaliloğlu for apricot seed-rootstock use.
    applicability:
      conditions: Apricot Research Institute 2022/1; rootstock role distinct from fruiting scion identity.
    evidence:
    - source_id: haci-rootstock-2022
      relation: supports
      locator: PDF p. 2 — Değerlendirme; KAYISI İÇİN TOHUM ANACI OLARAK KULLANILIR
  relations:
  - predicate: cultivar_of
    target: /crops/apricot.md
---

# Hacıhaliloğlu apricot

<a id="purpose"></a>
Malatya guidance identifies Hacıhaliloğlu as a cultivar suited to drying.[^malatya-apricot]

<a id="stock-role"></a>
The institute also documents Hacıhaliloğlu for apricot seed-rootstock use.[^haci-rootstock-2022]

This is an [apricot](../crops/apricot.md) selection. Keep the Turkish spelling, nursery label, scion and rootstock as separate fields in the planting record. A nursery reference to Hacıhaliloğlu as the seed source below a graft does not identify the fruiting cultivar above it.

Use [Turkish site and stock decisions](../guides/apricot-turkey-site-and-stock.md) for regional context. The institute leaflet explicitly scopes its observations to central Malatya ecology with year-to-year variation; no rootstock trait is silently transferred to fruit quality or dwarf container performance.[^haci-rootstock-2022]

Drying suitability is a purpose distinction, not a validated home drying or sulfuring process. Fresh [harvest handling](../procedures/harvest-apricots.md) is a crop-level transfer; drying-harvest maturity, fruit chemistry, compatible pollen donors, local bloom dates, nursery propagation and preservation methods require their own evidence. No current market share, kernel use or health claim is adopted. [Source review](../sources/apricot-turkey-research.md).


[^malatya-apricot]: [Malatya Provincial Directorate of Agriculture and Forestry — Malatya Kayısısı](https://malatya.tarimorman.gov.tr/Menu/17/Malatya-Kayisisi).
[^haci-rootstock-2022]: [Remzi Kokargül, Mehmet Kabakçı, İsa Erdem and Oğuz Şahin — Hacıhaliloğlu seed-rootstock leaflet, Apricot Research Institute 2022/1](https://arastirma.tarimorman.gov.tr/kayisi/Belgeler/TescilliCesitler/TohumAnaci/Hacihaliloglu.pdf).

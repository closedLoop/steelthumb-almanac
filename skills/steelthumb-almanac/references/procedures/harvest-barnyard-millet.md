---
type: Procedure
title: Harvest barnyard millet and plan dehulling
description: Field maturity cues and cutting with small-batch food processing still partial.
status: draft
sources:
- id: iimr-gap2019
  title: Manual on Good Agricultural Practices in Millets — ICAR-IIMR, 2019
  resource: https://www.millets.res.in/pub/2019/GAP_manual.pdf
- id: iimr-barnyard-leaflet
  title: Barnyard Millet, Millets Chalisa leaflet — ICAR-IIMR, undated
  resource: https://www.millets.res.in/farmer/2025/Millets_chalisa/English/11Millets_chalisa_Barnyard.pdf
- id: iimr-gap
  title: Good Agricultural Practices Manual for Sustainable Millets Production in India — Gangaiah and
    Tara Satyavathi, December 2025
  resource: https://www.millets.res.in/pub/2026/GAP-English.pdf
- id: iwate-hie2002
  title: ひえの乾燥・調製技術 — Iwate Prefecture Northern Agricultural Research Institute, fiscal 2002
  resource: https://www.pref.iwate.jp/agri/_res/projects/project_agri/_page_/002/004/813/h14fukyu_11.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ripe
    kind: descriptive
    statement: The 2019 manual uses brown panicles and hard grains as harvest cues.
    applicability:
      conditions: Indian barnyard-millet field manual; species/cultivar not specified in this table.
    evidence:
    - source_id: iimr-gap2019
      relation: supports
      locator: Printed p. 28 / PDF p. 36, Barnyard millet table
  - id: cut
    kind: recommendation
    statement: Cut mature plants near ground level with a sickle.
    applicability:
      conditions: Indian barnyard-millet field manual, 2019.
    evidence:
    - source_id: iimr-gap2019
      relation: supports
      locator: Printed p. 28 / PDF p. 36, Barnyard millet table
  - id: ash
    kind: descriptive
    statement: The leaflet describes seed coats changing from green to ash color at physiological maturity.
    applicability:
      conditions: ICAR-IIMR undated Millets Chalisa barnyard leaflet; regional cultivar guidance includes
        Japanese-derived material.
    evidence:
    - source_id: iimr-barnyard-leaflet
      relation: supports
      locator: PDF p. 3, Harvesting and threshing
  - id: hull
    kind: descriptive
    statement: Barnyard grain needs dehulling; the manual describes repeated mortar pounding.
    applicability:
      conditions: ICAR-IIMR 2025 Indian barnyard-millet field synthesis; cultivar and species applicability
        must be confirmed for the seed lot.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 9, Processing, printed p. 107
  - id: iwate-sequence
    kind: descriptive
    statement: The Daruma sequence dries grain, removes coarse debris, dehulls with an impeller machine,
      separates hulled from unhulled grain, then polishes.
    applicability:
      conditions: Iwate fiscal-2002 Daruma hie processing report; centralized machinery sequence, not
        a household storage validation or other-cultivar performance guarantee.
    evidence:
    - source_id: iwate-hie2002
      relation: supports
      locator: PDF p. 1, section 2(1), overview
  - id: iwate-repass
    kind: descriptive
    statement: Grain separated as unhulled is sent through dehulling again.
    applicability:
      conditions: Iwate fiscal-2002 Daruma hie processing report; centralized machinery sequence, not
        a household storage validation or other-cultivar performance guarantee.
    evidence:
    - source_id: iwate-hie2002
      relation: supports
      locator: PDF p. 1, section 2(1), エ
  - id: iwate-moisture
    kind: descriptive
    statement: The report sets finished grain moisture at 12–13% for its dehulling process.
    applicability:
      conditions: Iwate fiscal-2002 Daruma hie processing report; centralized machinery sequence, not
        a household storage validation or other-cultivar performance guarantee.
    evidence:
    - source_id: iwate-hie2002
      relation: supports
      locator: PDF p. 1, section 2(1), ア
    quantity:
      property: reported_processing_moisture
      unit: '%'
      min: 12
      max: 13
      basis: Daruma machine-dehulling context; moisture basis, instrument and sampling not specified in
        inspected prose. Not a storage approval.
  relations:
  - predicate: applies_to
    target: /crops/barnyard-millet.md
---

# Harvest barnyard millet and plan dehulling

Before cutting, confirm [species and cultivar](../crops/barnyard-millet.md), arrange a sickle and clean collection material, and identify protected drying space and a processor. Match seed maturity to local cultivar advice; a generic number of growing days does not establish readiness.

## Observe and cut

<a id="ripe"></a>
The 2019 manual uses brown panicles and hard grains as harvest cues.[^iimr-gap2019]

<a id="cut"></a>
Cut mature plants near ground level with a sickle.[^iimr-gap2019]

<a id="ash"></a>
The leaflet describes seed coats changing from green to ash color at physiological maturity.[^iimr-barnyard-leaflet]

These observations concern different plant parts. Ask the seed producer whether both apply to the supplied cultivar and inspect grain firmness as well as head color. Do not substitute natural senescence for a grain check, or regard discolored, damaged heads as ordinary maturity without investigation. Check [grain-smut signs](sow-and-maintain-barnyard-millet.md#smut) and keep suspect material separate.

Collect cut plants on a clean surface and label lots as an editorial handling adaptation. Record maturity observations, cutting date and rain exposure. The historical field-stacking interval is not adopted as a drying endpoint for an unspecified home site.

## Separate and process

<a id="hull"></a>
Barnyard grain needs dehulling; the manual describes repeated mortar pounding.[^iimr-gap]

Threshing separates grain from heads; dehulling removes its covering. The source identifies a method but supplies neither small-batch force/equipment settings nor a finished-grain test. Arrange a demonstration with the actual lot and inspect grain left in heads, losses with chaff, broken kernels and remaining hulls. This is a proposed observation checklist, not evidence of processing performance.

## Separate Iwate machine-processing evidence

<a id="iwate-sequence"></a>
The Daruma sequence dries grain, removes coarse debris, dehulls with an impeller machine, separates hulled from unhulled grain, then polishes.[^iwate-hie2002]

<a id="iwate-repass"></a>
Grain separated as unhulled is sent through dehulling again.[^iwate-hie2002]

<a id="iwate-moisture"></a>
The report sets finished grain moisture at 12–13% for its dehulling process.[^iwate-hie2002]

This supplies a concrete sequence to discuss with a processor: ask how their equipment removes debris, distinguishes unhulled grain and handles repeat passes. It does not specify a household mortar technique. The report limits direct applicability to Daruma and says other lines and grain conditions require machine adjustments.[^iwate-hie2002] Keep the Indian route and this historical Japanese process separate; no production rate or recovery guarantee is transferred. The moisture percentage lacks a complete measurement method here and must not be used as proof that grain is safe to store. Obtain calibration, sampling and the current machine’s instructions before adopting the numerical setting.

Drying/storage requires a representative sample, stated moisture basis and barnyard-grain calibration before a numerical endpoint can be used. Obtain these from the processor or regional grain service. Protect collected material from rewetting, keep abnormal lots apart pending advice, and do not infer food suitability from head color alone. No shelf life, storage approval, cooking recipe or salvage method is established. [Source notes](../sources/barnyard-millet-research.md) retain the remaining evidence needs.


[^iimr-gap2019]: [Manual on Good Agricultural Practices in Millets — ICAR-IIMR, 2019](https://www.millets.res.in/pub/2019/GAP_manual.pdf).
[^iimr-barnyard-leaflet]: [Barnyard Millet, Millets Chalisa leaflet — ICAR-IIMR, undated](https://www.millets.res.in/farmer/2025/Millets_chalisa/English/11Millets_chalisa_Barnyard.pdf).
[^iimr-gap]: [Good Agricultural Practices Manual for Sustainable Millets Production in India — Gangaiah and Tara Satyavathi, December 2025](https://www.millets.res.in/pub/2026/GAP-English.pdf).

[^iwate-hie2002]: [ひえの乾燥・調製技術 — Iwate Prefecture Northern Agricultural Research Institute, fiscal 2002](https://www.pref.iwate.jp/agri/_res/projects/project_agri/_page_/002/004/813/h14fukyu_11.pdf).

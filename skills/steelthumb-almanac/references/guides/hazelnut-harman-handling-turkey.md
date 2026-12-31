---
type: Guide
title: Turkish hazelnut postharvest handling
description: Handling protections and unresolved measurement requirements between cluster picking and
  storage.
status: draft
sources:
- id: tr-harman
  title: Türkiye Hazelnut Research Institute — Fındıkta Harman Teknolojisi
  resource: https://arastirma.tarimorman.gov.tr/findik/Sayfalar/Detay.aspx?SayfaId=33
- id: tr-september
  title: Elif Taştekin and Hüseyin Doku — Eylül, Hazelnut Research Institute seasonal guidance
  resource: https://arastirma.tarimorman.gov.tr/findik/Sayfalar/Detay.aspx?SayfaId=44
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: spread
    kind: recommendation
    statement: Transport clusters still in their husks in jute sacks and spread them promptly rather than
      leaving them bagged or piled.
    applicability:
      conditions: Turkish hazelnut postharvest handling; not a validated food-safety process.
    evidence:
    - source_id: tr-harman
      relation: supports
      locator: 5. Değerlendirme, items 1–2
  - id: soil
    kind: recommendation
    statement: Use a jute ground covering where the drying surface is not concrete, keeping nuts off soil.
    applicability:
      conditions: Turkish hazelnut postharvest handling; not a validated food-safety process.
    evidence:
    - source_id: tr-harman
      relation: supports
      locator: 5. Değerlendirme, item 4
  - id: rain
    kind: recommendation
    statement: Keep rain covers above the nuts with an air gap; do not lay plastic directly against the
      crop.
    applicability:
      conditions: Turkish hazelnut postharvest handling; not a validated food-safety process.
    evidence:
    - source_id: tr-harman
      relation: supports
      locator: 5. Değerlendirme, item 5
  - id: inshell
    kind: descriptive
    statement: The seasonal guide specifies a maximum moisture content of 12% for in-shell hazelnuts.
    applicability:
      conditions: Turkish hazelnut postharvest handling; not a validated food-safety process.
    evidence:
    - source_id: tr-september
      relation: supports
      locator: Kültürel İşlemler — drying paragraph
    quantity:
      property: reported_maximum_inshell_moisture
      unit: '%'
      value: 12
      basis: In-shell hazelnuts; source does not specify wet/dry basis or measurement method.
  - id: kernel
    kind: descriptive
    statement: The seasonal guide specifies a maximum moisture content of 6% for hazelnut kernels.
    applicability:
      conditions: Turkish hazelnut postharvest handling; not a validated food-safety process.
    evidence:
    - source_id: tr-september
      relation: supports
      locator: Kültürel İşlemler — drying paragraph
    quantity:
      property: reported_maximum_kernel_moisture
      unit: '%'
      value: 6
      basis: Kernels; source does not specify wet/dry basis or measurement method.
---

# Turkish hazelnut postharvest handling

This guide supports planning the handoff from [cluster picking](../procedures/pick-hazelnut-clusters-turkey.md). *Zuruf* means the enclosing husk; removing it leaves an in-shell nut. It is different from cracking the hard shell to obtain a kernel.

<a id="spread"></a>
Transport clusters still in their husks in jute sacks and spread them promptly rather than leaving them bagged or piled.[^tr-harman]

<a id="soil"></a>
Use a jute ground covering where the drying surface is not concrete, keeping nuts off soil.[^tr-harman]

<a id="rain"></a>
Keep rain covers above the nuts with an air gap; do not lay plastic directly against the crop.[^tr-harman]

<a id="inshell"></a>
The seasonal guide specifies a maximum moisture content of 12% for in-shell hazelnuts.[^tr-september]

<a id="kernel"></a>
The seasonal guide specifies a maximum moisture content of 6% for hazelnut kernels.[^tr-september]

## Arrange processing before harvest

Confirm the receiving site's capacity, dehusking process, weather protection and drying equipment before picking. The handling protections above do not supply machine operating instructions, a safe holding interval, drying temperature or a complete batch-release decision. Use a trained operator's instructions for the actual dehusker and dryer.

The two reported moisture limits apply to different materials. Before using either for acceptance, ask the receiving processor or laboratory to specify sampling, instrument calibration, measurement basis and the material being tested. Do not compare a kernel measurement with an in-shell limit. A drying duration or surface appearance cannot substitute for that missing method. No numerical water-activity limit is established here.

Editorial follow-up: identify each cultivar/batch and record arrival condition, spreading, rain exposure and processing handoff. If covers contact wet nuts, restore the air gap and obtain advice on the affected batch; this does not prove the crop remains suitable. Unexpected heat, mold or contamination warrants segregation and qualified handling advice, not a claim that further drying repairs it.

The [Oregon home-drying reference](../procedures/collect-and-dry-hazelnuts.md) remains a separate route, not validation of Turkish yard drying. Complete dehusking, calibrated endpoint assessment and storage conditions remain open. [Crop hub](../crops/european-hazelnut.md) · [Inspected sources](../sources/hazelnut-harman-research.md).


[^tr-harman]: [Türkiye Hazelnut Research Institute — Fındıkta Harman Teknolojisi](https://arastirma.tarimorman.gov.tr/findik/Sayfalar/Detay.aspx?SayfaId=33).
[^tr-september]: [Elif Taştekin and Hüseyin Doku — Eylül, Hazelnut Research Institute seasonal guidance](https://arastirma.tarimorman.gov.tr/findik/Sayfalar/Detay.aspx?SayfaId=44).

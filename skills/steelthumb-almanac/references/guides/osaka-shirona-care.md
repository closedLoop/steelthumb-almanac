---
type: Guide
title: Care decisions for Osaka shirona
description: Home-soil light and watering cues, with separate greenhouse ventilation and sanitation
  guidance.
status: draft
sources:
- id: hanahiroba-shirona
  title: 高井尽 / Hanahiroba Online — しろ菜の特徴と育て方
  resource: https://naegibu.com/qrc/tanez181/
- id: marutane-shirona
  title: Marutane — シロナ栽培マニュアル
  resource: https://gigaplus.makeshop.jp/marutane/pdf/green/shirona_howto.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Hanahiroba recommends a sunny, well-ventilated position for shirona.
    applicability:
      conditions: Retailer guidance for non-heading Osaka shirona; no measured light requirement.
    evidence:
    - source_id: hanahiroba-shirona
      relation: supports
      locator: 植え方・用土
  - id: water
    kind: recommendation
    statement: Hanahiroba advises watering thoroughly when the soil dries.
    applicability:
      conditions: Home-soil shirona; no fixed interval, depth threshold or container volume
        provided.
    evidence:
    - source_id: hanahiroba-shirona
      relation: supports
      locator: 水やり
  - id: ventilate
    kind: recommendation
    statement: Marutane advises greenhouse ventilation against excessive humidity, including
      on warm winter mornings.
    applicability:
      conditions: Supplier manual for Japanese protected soil-grown shirona; not a hydroponic
        climate setpoint.
    evidence:
    - source_id: marutane-shirona
      relation: supports
      locator: PDF page 1, ④管理 final paragraph
  - id: sanitation
    kind: recommendation
    statement: Marutane recommends promptly removing previous-crop residues and weeds from the
      greenhouse as disease and pest prevention.
    applicability:
      conditions: Protected soil production; not a diagnosis or a specified disposal treatment.
    evidence:
    - source_id: marutane-shirona
      relation: supports
      locator: PDF page 2, ⑤病害虫防除
---

# Care decisions for Osaka shirona

Use this guide with identified [Osaka shirona](../crops/osaka-shirona.md), the [autumn sowing task](../procedures/sow-osaka-shirona-autumn.md) and the [thinning/harvest task](../procedures/thin-harvest-osaka-shirona.md). First distinguish an outdoor soil bed from a greenhouse bed: their irrigation programs are not interchangeable. The guidance below is partial care, not a complete greenhouse installation or feeding program.

<a id="site"></a>
## Outdoor soil observations

Hanahiroba recommends sun and good air movement.[^hanahiroba-shirona] Assess the actual growing position; the source supplies no minimum daily light integral or hours of direct sun.

<a id="water"></a>
Its watering cue is dry soil, followed by thorough watering.[^hanahiroba-shirona] Inspect the soil before deciding to water; do not substitute a calendar interval. The source does not specify a numerical moisture threshold, inspection depth or water volume. Those details need local soil and drainage assessment. This cue does not supersede the separate sowing task's emergence requirements.

If plants wilt while soil is still wet, the dry-soil cue does not justify more irrigation. As an editorial triage step, record soil condition, drainage, affected-plant distribution and recent weather, then seek diagnosis; wet-soil wilting alone does not identify a disease. Recheck plant condition after the advised response. Continued feeding likewise needs a product, dose and soil-fertility basis before becoming an executable recommendation.

<a id="ventilate"></a>
## Protected soil crops

Marutane advises ventilation to avoid excessive greenhouse humidity, including on warm winter mornings.[^marutane-shirona] This is not a prescribed vent opening, humidity target or temperature controller setting. Ask the supplier or local adviser to fit ventilation to the structure and weather before automating it.

<a id="sanitation"></a>
The manual also recommends early removal of previous-crop residues and weeds inside the greenhouse for pest and disease prevention.[^marutane-shirona] Inspect these areas when preparing the next crop. This is preventive housekeeping, not evidence that a particular symptom is caused by a particular organism. Disposal and any disinfection method need separate support.

## Choosing the next action

For outdoor crops, use observed soil conditions and the linked stage-based tasks. For protected production, obtain a locally fitted irrigation and nutrition plan. Marutane's manual describes a distinct commercial soil-production program; its numerical schedule is not adopted here. Do not attach it to the home-bed amendment as extra feeding or transfer it to pots or recirculating systems.

A complete container, hydroponic, aquaponic or aeroponic route remains unassessed. The [striped flea beetle guide](osaka-shirona-flea-beetle.md) adds a candidate check and links a prevention task. Other pest identification, treatment selection and measured moisture/light thresholds need further evidence. See [source applicability and follow-up](../sources/osaka-shirona-research.md#care-harvest).

[^hanahiroba-shirona]: [高井尽 / Hanahiroba Online — しろ菜の特徴と育て方](https://naegibu.com/qrc/tanez181/).

[^marutane-shirona]: [Marutane — シロナ栽培マニュアル](https://gigaplus.makeshop.jp/marutane/pdf/green/shirona_howto.pdf), pages 1–2.

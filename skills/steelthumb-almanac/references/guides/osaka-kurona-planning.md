---
type: Guide
title: Plan Osaka kurona stock and growing scope
description: Seed provenance and local calendar evidence, with explicit missing establishment
  and handling decisions.
status: draft
sources:
- id: kurona-society-seed
  title: Osaka Kurona Preservation Society — 種子と活動
  resource: https://ovc.osakas.jp/?page_id=35
- id: seimeigaoka-kurona
  title: Seimeigaoka Elementary School Regional Gardening Club — local vegetables
  resource: https://seimeigaoka.com/yasai.html
- id: oshima-kurona-interview
  title: Kansai Food Culture Study Group — Teppei Oshima, Osaka kurona (2025-01-20)
  resource: https://food-culture.jp/kenkyu/348/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed
    kind: descriptive
    statement: The Osaka Kurona Preservation Society says it entrusts seed conservation
      to Osaka City farmers and offers limited seed sales.
    applicability:
      conditions: Society webpage inspected 2026-12-31; its relative-year sales wording
        does not establish current stock.
    evidence:
    - source_id: kurona-society-seed
      relation: supports
      locator: 大阪黒菜の種子について
  - id: calendar
    kind: descriptive
    statement: The Seimeigaoka school garden lists September sowing and December harvest
      for Osaka kurona, with seed from the preservation society.
    applicability:
      conditions: Osaka school-garden calendar; no dated attempt, maturity stage or
        complete cultivation method supplied.
    evidence:
    - source_id: seimeigaoka-kurona
      relation: supports
      locator: 自然観察学習園で栽培しているなにわ伝統野菜, 大阪黒菜 row
  - id: quality
    kind: descriptive
    statement: In a published interview, Teppei Oshima reports the impression that
      Osaka kurona leaves yellow quickly during distribution.
    applicability:
      conditions: Hirakata Doppo Farm interview on 2024-11-28, published 2025-01-20;
        qualitative grower report, not measured storage life.
    evidence:
    - source_id: oshima-kurona-interview
      relation: supports
      locator: 伝統野菜ならではの弱点も面白さのひとつ
---

# Plan Osaka kurona stock and growing scope

Begin with the [Osaka kurona crop hub](../crops/osaka-kurona.md). This guide helps assemble a supported growing plan; it does not replace missing establishment instructions. Have the intended growing location, bed or container dimensions and food purpose ready before choosing seed.

<a id="seed"></a>
## Establish the seed route

The preservation society describes farmer-maintained seed in Osaka City and limited sales.[^kurona-society-seed] Its sales announcement uses a relative year without a verified posting date. Check current availability directly rather than treating the page footer as a current offer. No purchase, contact or seed authentication was performed for this collection.

Request the lot's maintained name, harvest year, treatment status, germination information and instructions for your growing arrangement. Keep those details with the packet. An intended leaf crop and a seed-conservation planting may require different management; neither should silently inherit the other's layout.

<a id="calendar"></a>
## Use local timing as context

Seimeigaoka's school garden lists **September sowing and December harvest**, crediting the preservation society for seed.[^seimeigaoka-kurona] Treat this as a local planning example. It does not provide sowing depth, emergence temperature, spacing, irrigation or harvest stage.

Before sowing, obtain those missing inputs and a nutrient plan for the actual soil or medium. If only a calendar is available, retain the unresolved decisions rather than substituting shirona or komatsuna numbers. For a container, also establish capacity, drainage and plants per container. A mention that a crop grows in planters is not a complete setup.

<a id="quality"></a>
## Plan a food-use handoff

Grower Teppei Oshima described an impression of rapid leaf yellowing during distribution.[^oshima-kurona-interview] This is an attributed qualitative report, not a measured keeping period or a diagnosis for yellow leaves still growing in soil.

As an editorial observation plan, distinguish yellowing before harvest from yellowing afterward; record harvest date, holding conditions and changes in leaf appearance. Obtain crop-specific handling guidance before relying on a storage duration. Compare condition after any advised change, and retain failures. No storage treatment or food-safety acceptance rule is inferred from this report.

## What the plan still needs

The reader can identify a seed inquiry route and a local seasonal example, but planting, maintenance, readiness, physical harvest and food preparation remain incomplete. Next obtain current maintainer instructions and a complete local growing account. Container, protected and water-based systems each need their own route. [Research scope and source lineage](../sources/osaka-kurona-research.md).

[^kurona-society-seed]: [Osaka Kurona Preservation Society — seeds and activities](https://ovc.osakas.jp/?page_id=35).

[^seimeigaoka-kurona]: [Seimeigaoka Elementary School Regional Gardening Club — vegetables](https://seimeigaoka.com/yasai.html).

[^oshima-kurona-interview]: [Kansai Food Culture Study Group — Osaka kurona, Teppei Oshima](https://food-culture.jp/kenkyu/348/), 2025-01-20; interview 2024-11-28.

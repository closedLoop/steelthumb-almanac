---
type: Cultivar
title: Kawachi Issun fava bean
description: Osaka heritage-name context and separately scoped Utane seed-packet settings.
status: draft
sources:
- id: osaka-kawachi-2026
  title: Osaka Prefecture — 河内一寸空豆 traditional-vegetable announcement, 13 May 2026
  resource: https://www.pref.osaka.lg.jp/hodo/fumin/o120090/prs_50629.html
- id: utane-kawachi
  title: Utane — 河内一寸そら豆, JAN 4962484383429
  resource: https://utane.co.jp/lineup/2133/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: recognition
    kind: descriptive
    statement: Osaka Prefecture recognized Kawachi Issun soramame as a Naniwa traditional vegetable on
      13 May 2026.
    applicability:
      conditions: Osaka regional selection; equivalence to Utane retail stock is unverified.
    evidence:
    - source_id: osaka-kawachi-2026
      relation: supports
      locator: Announcement date and recognition paragraph
  - id: germination
    kind: descriptive
    statement: Utane’s packet lists optimal germination at 15–20 °C and about 10 days to germinate.
    applicability:
      conditions: Supplier packet; temperature measurement location and germination endpoint unspecified;
        not a field emergence guarantee.
    evidence:
    - source_id: utane-kawachi
      relation: supports
      locator: Packet reverse, 発芽日数 and 発芽適温 boxes
  - id: sowing
    kind: descriptive
    statement: Utane describes pre-moistened pot soil, black hilum downward and approximately two-thirds
      of the seed buried.
    applicability:
      conditions: Utane retail material, nursery pots; pot dimensions and medium formulation unresolved.
    evidence:
    - source_id: utane-kawachi
      relation: supports
      locator: 栽培の要点, pot-sowing sentence; packet reverse たねまき
  - id: transplant
    kind: descriptive
    statement: Utane specifies transplanting at about two true leaves, with rows 45–50 cm apart and plants
      30–40 cm apart.
    applicability:
      conditions: Utane retail material, transplant to ground; not spacing within a nursery tray or evidence
        of Osaka lineage.
    evidence:
    - source_id: utane-kawachi
      relation: supports
      locator: 栽培の要点, transplant sentence; packet reverse 管理
  relations:
  - predicate: cultivar_of
    target: /crops/fava-bean.md
---

# Kawachi Issun fava bean

This entry distinguishes the regional name 河内一寸空豆 from retail seed labeled 河内一寸そら豆. Confirm the actual lot and provenance before representing seed as certified Osaka material.

<a id="recognition"></a>
Osaka Prefecture recognized Kawachi Issun soramame as a Naniwa traditional vegetable on 13 May 2026.[^osaka-kawachi-2026]

<a id="germination"></a>
Utane’s packet lists optimal germination at 15–20 °C and about 10 days to germinate.[^utane-kawachi]

<a id="sowing"></a>
Utane describes pre-moistened pot soil, black hilum downward and approximately two-thirds of the seed buried.[^utane-kawachi]

<a id="transplant"></a>
Utane specifies transplanting at about two true leaves, with rows 45–50 cm apart and plants 30–40 cm apart.[^utane-kawachi]

The settings above describe one supplier option, not a complete nursery procedure. Obtain the actual packet and resolve pot dimensions, growing medium, moisture management and local sowing season before starting. Do not convert a fraction of seed depth into centimetres or combine this nursery method with the [Windsor direct-sowing layout](../procedures/plant-fava-bean.md#layout).

Record lot, sowing date, temperature measurement location, emergence and true-leaf stage separately. If emergence is poor, inspect failed positions for absent or rotted seeds and record moisture history before repeating the attempt; this is a proposed investigation, not a disease diagnosis. Seek local nursery advice for repeated loss.

Use the [crop hub](../crops/fava-bean.md) to find separately scoped care, fresh harvest and food-use constraints. Those routes have not been validated for this retail selection. A complete Osaka cultivation calendar, certified seed lineage, container production, controlled systems and cooking/storage remain unresolved. No yield or disease-resistance promise is adopted.

[Source inspection and limits](../sources/fava-kawachi-research.md).

[^osaka-kawachi-2026]: [Osaka Prefecture — 河内一寸空豆 traditional-vegetable announcement, 13 May 2026](https://www.pref.osaka.lg.jp/hodo/fumin/o120090/prs_50629.html).
[^utane-kawachi]: [Utane — 河内一寸そら豆, JAN 4962484383429](https://utane.co.jp/lineup/2133/).

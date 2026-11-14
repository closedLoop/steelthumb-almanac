---
type: Cultivar
title: Adzuki Tamba Dainagon — Takii
description: Supplier-specific seed character and grouped-plant layout.
status: draft
sources:
- id: takii-tamba-adzuki
  title: Takii — 丹波大納言小豆 (Tamba Dainagon adzuki), supplier catalog
  resource: https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000414
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: character
    kind: descriptive
    statement: Takii describes Tamba Dainagon as late-maturing, with large elongated red-purple seeds.
    applicability:
      conditions: Takii catalog selection 丹波大納言小豆; not every regional Dainagon seed lot.
    evidence:
    - source_id: takii-tamba-adzuki
      relation: supports
      locator: 特長 (Characteristics)
  - id: layout
    kind: recommendation
    statement: Takii suggests six to seven planting stations per square metre, retaining two plants per
      station.
    applicability:
      conditions: Named supplier field layout; station count is not individual plant count.
    evidence:
    - source_id: takii-tamba-adzuki
      relation: supports
      locator: 栽培の要点 (Growing points)
    quantity:
      property: planting_station_density
      unit: station/m2
      min: 6
      max: 7
      basis: Two retained plants at each station.
  relations:
  - predicate: cultivar_of
    target: /crops/adzuki-bean.md
---

# Adzuki Tamba Dainagon — Takii

<a id="character"></a>
Takii describes Tamba Dainagon as late-maturing, with large elongated red-purple seeds.[^takii-tamba-adzuki]

<a id="layout"></a>
Takii suggests six to seven planting stations per square metre, retaining two plants per station.[^takii-tamba-adzuki]

Retain the supplier label. This profile does not equate all seed sold under regional Dainagon names. The catalog's calendar is an image and has not been used to author dates. Obtain the applicable local packet season before following [sowing](../procedures/sow-adzuki-bean.md). Its flowering-stage feeding direction differs from the generic home guide; [care](../procedures/care-for-adzuki-bean.md) records the limit. [Crop hub](../crops/adzuki-bean.md).


[^takii-tamba-adzuki]: [Takii — 丹波大納言小豆 (Tamba Dainagon adzuki), supplier catalog](https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000414).

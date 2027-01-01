---
type: Cultivar
title: Usui shelling pea
description: Regional fresh-seed purpose with a separately scoped supplier establishment route.
status: draft
sources:
- id: osaka-usui
  title: Osaka Museum — 碓井豌豆, city bulletin attribution October 2008
  resource: https://www.osaka-museum.com/spot/search/?act=detail&id=522
- id: wakayama-usui
  title: Wakayama Prefecture — ウスイエンドウ
  resource: https://www.pref.wakayama.lg.jp/prefg/130500/shokuzaikorekushon/usuiendou.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: regional-name
    kind: descriptive
    statement: Osaka Museum associates Usui pea with the Usui district of Habikino and records traditional-vegetable
      recognition in 2008.
    applicability:
      conditions: Regional heritage name; retail lot equivalence unverified.
    evidence:
    - source_id: osaka-usui
      relation: supports
      locator: Description and recognition paragraph; remarks attribute October 2008 city bulletin
  - id: food-purpose
    kind: descriptive
    statement: Wakayama describes Usui peas as eaten for immature seeds, traditionally in pea rice and
      egg dishes.
    applicability:
      conditions: Wakayama food context; dish names do not establish preparation instructions.
    evidence:
    - source_id: wakayama-usui
      relation: supports
      locator: 特徴 and 食べ方
  relations:
  - predicate: cultivar_of
    target: /crops/shelling-pea.md
---

# Usui shelling pea

<a id="regional-name"></a>
Osaka Museum associates Usui pea with the Usui district of Habikino and records traditional-vegetable recognition in 2008.[^osaka-usui]

<a id="food-purpose"></a>
Wakayama describes Usui peas as eaten for immature seeds, traditionally in pea rice and egg dishes.[^wakayama-usui]

Usui (うすいえんどう / 碓井豌豆) is treated here as a named selection group, not proof that all commercial lots are identical. Obtain the actual cultivar/lot and supplier instructions; heritage recognition does not certify an arbitrary retail packet.

[Nichinou sowing and thinning](../procedures/sow-usui-peas.md) supplies one ground-establishment option. Use the [winter and support decision guide](../guides/usui-pea-winter-support.md) to resolve local season and support; prepared-soil inputs still need local guidance. [General shelling-pea care](../procedures/care-for-shelling-peas.md) and [harvest](../procedures/harvest-shelling-peas.md) retain their original geographic scope; combining them with this supplier route is an editorial transfer, not an Osaka trial.

No universal maturity, yield, frost limit or container geometry is established. Wakayama's named regional selections require separate lot-specific research. [Pea-rice cooking](../procedures/cook-usui-pea-rice.md) supplies a measured appliance-dependent route; other preparations and recipe-specific storage remain open. [Crop hub](../crops/shelling-pea.md) · [Evidence limits](../sources/usui-pea-research.md).

[^osaka-usui]: [Osaka Museum — 碓井豌豆, city bulletin attribution October 2008](https://www.osaka-museum.com/spot/search/?act=detail&id=522).

[^wakayama-usui]: [Wakayama Prefecture — ウスイエンドウ](https://www.pref.wakayama.lg.jp/prefg/130500/shokuzaikorekushon/usuiendou.html).

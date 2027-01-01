---
type: Crop
title: Sakai Takanotsume pepper
description: Regional hot-pepper stock, distinct from clustered commercial products
  sharing the name.
status: draft
sources:
- id: osaka-sakai-pepper
  title: Osaka Prefecture — なにわの伝統野菜 (2026-06-26)
  resource: https://www.pref.osaka.lg.jp/o120090/nosei/naniwanonousanbutu/dentou.html
- id: sakai-tsujita-2021
  title: Sakai City — Hiroyuki Tsujita interview (2021-10-22)
  resource: https://www.city.sakai.lg.jp/naka/miryoku/zukan/takanotsume_tsujitahiroyuki.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Osaka Prefecture describes Sakai Takanotsume as a regional hot pepper
      with fruit about 3 cm long, borne upright singly at each node rather than in
      clusters.
    applicability:
      conditions: Regional selection; descriptive size is not a picking threshold
        or seed-lot authentication.
    evidence:
    - source_id: osaka-sakai-pepper
      relation: supports
      locator: 堺 鷹の爪 entry
  - id: prefectural-season
    kind: descriptive
    statement: Osaka Prefecture lists August–October as its harvest season.
    applicability:
      conditions: Osaka regional summary, not days to maturity.
    evidence:
    - source_id: osaka-sakai-pepper
      relation: supports
      locator: 堺 鷹の爪 / 収穫時期
  - id: city-season
    kind: descriptive
    statement: Sakai City’s 2021 maintainer feature gives August–November as the harvest
      season.
    applicability:
      conditions: Reported local account; retain its different endpoint.
    evidence:
    - source_id: sakai-tsujita-2021
      relation: supports
      locator: 鷹の爪の収穫
---

# Sakai Takanotsume pepper

<a id="identity"></a>
**堺鷹の爪** is the named regional hot pepper described by Osaka Prefecture: fruit about **3 cm long**, pointing upward, **one per node rather than clustered**.[^osaka-sakai-pepper] Preserve the Sakai name and seed provenance. This profile is a regional crop hub, not a claim that every product labeled Takanotsume is equivalent. Botanical species and authenticated accession linkage still require documentation for the actual stock; the [sequenced university line](../guides/sakai-takanotsume-stock.md#study-stock) is not automatically the regional stock.

## Quick reference

| Decision | Supported scope or next input |
| --- | --- |
| Starting material | [Maintainer lineage and stock checks](../guides/sakai-takanotsume-stock.md#stock); current seed access unresolved. |
| Sowing / transplant | Obtain stock-specific depth, temperature, emergence, spacing and stage instructions before planting. |
| Soil, light, water, feed | Complete local plan unresolved; no supplier recipe has been transferred merely by common name. |
| Habit / support | Upright individual fruit above; mature height, branching and support method require stock-specific guidance. |
| Harvest season | August–October prefectural summary; August–November city feature. See separate claims below. |
| Picking | [Reported individual hand-harvest method](../guides/sakai-takanotsume-stock.md#picking); readiness and handling protocol remain incomplete. |
| Food / drying | [General hot-pepper pieces](../procedures/dry-hot-pepper-pieces.md): 140 °F (60 °C), crisp endpoint, cool before packaging; explicitly general evidence, not a Sakai trial. |
| Ground / pot / bag | Complete routes unresolved; container volume and plant count unassessed. |
| Greenhouse / hydroponic / aquaponic / aeroponic | Separate establishment and care evidence needed for each system. |
| Microgreens / other climates | Unassessed; fruit use does not establish edible-seedling use. |

<a id="prefectural-season"></a>
The prefecture gives **August–October**.[^osaka-sakai-pepper]

<a id="city-season"></a>
The city’s 2021 feature gives **August–November**.[^sakai-tsujita-2021] Keep these as source-specific local calendars; neither establishes a sowing date, maturity interval or harvest cutoff elsewhere.

For apparently mismatched planting material, use the [stock comparison and referral](../guides/sakai-takanotsume-stock.md#check). The collection supports identity and planning but does not yet complete establishment, maintenance or harvesting. [Source scope](../sources/sakai-takanotsume-research.md).

[^osaka-sakai-pepper]: [Osaka Prefecture — なにわの伝統野菜 (2026-06-26)](https://www.pref.osaka.lg.jp/o120090/nosei/naniwanonousanbutu/dentou.html).

[^sakai-tsujita-2021]: [Sakai City — Hiroyuki Tsujita interview (2021-10-22)](https://www.city.sakai.lg.jp/naka/miryoku/zukan/takanotsume_tsujitahiroyuki.html).

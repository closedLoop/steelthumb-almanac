---
type: Crop
title: Komatsuna — 小松菜
description: Japanese leafy Brassica crop, with a named Wakami soil-bed route and separate container research.
status: draft
sources:
- id: mext-komatsuna
  title: Komatsuna, raw leaves — MEXT Japanese food composition database, food 06086 (2023 supplement)
  resource: https://fooddb.mext.go.jp/details/details.pl?ITEM_NO=6_06086_7
- id: ja-sakai-komatsuna
  title: コマツナ — JA Sakai City
  resource: https://www.ja-sakai.or.jp/agri-post/komatsuna/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Japan’s MEXT food database identifies komatsuna (小松菜／コマツナ) as Brassica rapa Perviridis
      Group.
    applicability:
      conditions: Japanese komatsuna leaf-and-petiole crop; source-specific soil production, not a worldwide
        calendar.
    evidence:
    - source_id: mext-komatsuna
      relation: supports
      locator: Food 06086 — food name and scientific name
  - id: regional-use
    kind: descriptive
    statement: JA Sakai describes komatsuna in Osaka production and identifies ohitashi, soups, pickles
      and stir-fries among its uses.
    applicability:
      conditions: Japanese komatsuna leaf-and-petiole crop; source-specific soil production, not a worldwide
        calendar.
    evidence:
    - source_id: ja-sakai-komatsuna
      relation: supports
      locator: Opening Osaka production description; 濃厚な葉っぱで、おひたしや汁物にぴったり！
---

# Komatsuna — 小松菜

<a id="identity"></a>
Japan’s MEXT food database identifies komatsuna (小松菜／コマツナ) as Brassica rapa Perviridis Group.[^mext-komatsuna]

<a id="regional-use"></a>
JA Sakai describes komatsuna in Osaka production and identifies ohitashi, soups, pickles and stir-fries among its uses.[^ja-sakai-komatsuna]

This profile concerns cultivated leafy plants from labeled komatsuna seed. “Spinach mustard” is a food-database common name, not permission to substitute the [spinach crop’s](spinach.md) establishment settings. Regional food uses do not establish a complete recipe, preservation process or nutrient profile.

## Quick reference

| Decision | Guidance and owner |
| --- | --- |
| Material | [Sakata Wakami / わかみ](../cultivars/komatsuna-wakami.md) is the named ground-route example; other cultivars need their own seasonal instructions. |
| Season / site | [Check local temperatures and choose heat/cold protection accordingly](../procedures/plant-komatsuna.md#season); [prepare soil and assess nutrients](../procedures/plant-komatsuna.md#soil). Osaka production evidence is not a global season. |
| Named sowing layout | [Wakami: about 1 cm deep, seed 1 cm apart, rows 15 cm apart](../procedures/plant-komatsuna.md#wakami-sow). |
| Named thinning | [Wakami: 5 cm plant spacing at two to three true leaves](../procedures/plant-komatsuna.md#wakami-thin). |
| Germination | [Takii: 2–3 days at its stated 20–25 °C germination range](../procedures/plant-komatsuna.md#germination); no independent Wakami trial or sensor-placement definition. |
| Water and feeding | [Stage- and soil-aware bed care](../procedures/care-for-komatsuna.md#water); [additional feeding only as needed](../procedures/care-for-komatsuna.md#feed). |
| Harvest | [Wakami 15–30 cm readiness](../procedures/harvest-komatsuna.md#wakami-size); [pull whole plants](../procedures/harvest-komatsuna.md#pull). Other source sizes remain alternatives. |
| Planter | [Earth’s ≥20 cm depth, ≥65 cm length example](../procedures/plant-komatsuna.md#planter); feeding and establishment inconsistencies remain unresolved. |
| Investigate | [Netting does not eliminate all pest entry](../procedures/care-for-komatsuna.md#net-limits); [inspect insects or leaf lesions before choosing a response](../procedures/care-for-komatsuna.md#inspect). |

## Tasks and boundaries

[Plant](../procedures/plant-komatsuna.md) · [Care and investigate](../procedures/care-for-komatsuna.md) · [Harvest](../procedures/harvest-komatsuna.md) · [Sources and alternatives](../sources/komatsuna-japan-research.md).

The named seed supplier’s spacing/harvest branch and Osaka’s soil-care advice are an editorial combination; no trial of that exact combination is asserted. Container guidance is partial, fabric-bag transfer untested, and greenhouse climate operation, microgreen harvest, hydroponics, aquaponics and aeroponics require separate protocols. The existing lettuce DWC route is not evidence of komatsuna-specific nutrient or light settings. Taxonomic cultivar-group usage is retained from MEXT, without asserting that all seed sold under related names has identical genetics.


[^mext-komatsuna]: [Komatsuna, raw leaves — MEXT Japanese food composition database, food 06086 (2023 supplement)](https://fooddb.mext.go.jp/details/details.pl?ITEM_NO=6_06086_7).
[^ja-sakai-komatsuna]: [コマツナ — JA Sakai City](https://www.ja-sakai.or.jp/agri-post/komatsuna/).

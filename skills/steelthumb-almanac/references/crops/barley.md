---
type: Crop
title: Barley for food grain
description: Cultivated barley with an initial southern Idaho spring hulless route and Mid-Atlantic harvest
  considerations.
status: draft
sources:
- id: rhs-barley
  title: RHS — Hordeum vulgare
  resource: https://www.rhs.org.uk/plants/277900/hordeum-vulgare/details
- id: idaho-barley2025
  title: Spackman et al., University of Idaho — BUL 1089, Spring Hulless Food Barley Production Quick
    Facts (January 2025)
  resource: https://content-hub.uidaho.edu/api/public/content/17c122acefe641e4aa2862967d572b13?v=f0a7f6b5
- id: vt-hulless2024
  title: Thomason et al., Virginia Cooperative Extension — Growing Hulless Barley in the Mid-Atlantic
    (reviewed June 2024)
  resource: https://www.pubs.ext.vt.edu/424/424-022/424-022.html
- id: wada-barley2022
  title: Wada et al. (2022) — Farmers’ knowledge on cultivation, utilization and conservation practices
    of barley in three selected districts in Ethiopia
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9441066/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Barley, Hordeum vulgare, is an annual grass.
    applicability:
      conditions: Cultivated barley identity.
    evidence:
    - source_id: rhs-barley
      relation: supports
      locator: Plant description and Botanical Details
  - id: food-purpose
    kind: descriptive
    statement: Hulless barley is used as a whole grain for human food.
    applicability:
      conditions: Hulless food barley; not a cooking or food-safety protocol.
    evidence:
    - source_id: idaho-barley2025
      relation: supports
      locator: PDF page 1 — Introduction
  - id: hull-release
    kind: descriptive
    statement: In hulless barley, the coverings loosen near maturity and separate during combining.
    applicability:
      conditions: Mid-Atlantic hulless barley description.
    evidence:
    - source_id: vt-hulless2024
      relation: supports
      locator: Introduction
  - id: ethiopian-selection
    kind: descriptive
    statement: Interviewed Ethiopian farmers valued food quality, flavor and ease of dehulling alongside
      agronomic traits when describing preferred barley.
    applicability:
      conditions: Reported farmer knowledge in Misha (Hadiya), Gumer (Gurage) and Hetosa (Arsi), Ethiopia;
        purposive interviews July–December 2021, published 2022. Not a controlled cultivar or food-safety
        trial.
    evidence:
    - source_id: wada-barley2022
      relation: supports
      locator: Results — Local names, their meanings and farmers’ preferred features of barley; paragraph
        following Table 2
  - id: ethiopian-kolo
    kind: descriptive
    statement: The survey records Kolo as roasted barley eaten as a snack; Hetosa entries also call it
      Akayi.
    applicability:
      conditions: Reported farmer knowledge in Misha (Hadiya), Gumer (Gurage) and Hetosa (Arsi), Ethiopia;
        purposive interviews July–December 2021, published 2022. Not a controlled cultivar or food-safety
        trial.
    evidence:
    - source_id: wada-barley2022
      relation: supports
      locator: 'Results — End use: local foods and drinks prepared from varieties; Table 6, Misha Awodo
        and Hetosa entries'
  - id: ethiopian-genfo
    kind: descriptive
    statement: The survey describes Genfo as a thick porridge made with slightly roasted barley flour;
      Hetosa entries also use the name Marka.
    applicability:
      conditions: Reported farmer knowledge in Misha (Hadiya), Gumer (Gurage) and Hetosa (Arsi), Ethiopia;
        purposive interviews July–December 2021, published 2022. Not a controlled cultivar or food-safety
        trial.
    evidence:
    - source_id: wada-barley2022
      relation: supports
      locator: 'Results — End use: local foods and drinks prepared from varieties; Table 6, Misha Awodo
        and Hetosa entries'
---

# Barley for food grain

<a id="identity"></a>
Barley, Hordeum vulgare, is an annual grass.[^rhs-barley]

<a id="food-purpose"></a>
Hulless barley is used as a whole grain for human food.[^idaho-barley2025]

<a id="hull-release"></a>
In hulless barley, the coverings loosen near maturity and separate during combining.[^vt-hulless2024]

Choose labeled food-grain planting material, recording cultivar, spring/winter habit and hull type. This initial collection addresses mature hulless grain. Malting, forage, sprouts and culinary barleygrass need separate methods; a grain profile does not validate those harvest stages. Hulled grain processing remains a separate research task.

## Quick reference

| Decision | Supported setting or next input |
| --- | --- |
| Light / soil | [Full sun and drainage](../procedures/sow-and-maintain-food-barley.md#site) |
| Rotation | [Prefer a preceding crop other than cereals or maize where possible](../procedures/sow-and-maintain-food-barley.md#rotation) |
| Establish | [Depth 1–1.5 in; rows 6–8 in](../procedures/sow-and-maintain-food-barley.md#layout), southern Idaho spring branch |
| Seed rate | [Irrigated 1–1.2 million seeds/ac](../procedures/sow-and-maintain-food-barley.md#rate); seed-lot adjustment required; not plant stand |
| Timing | Obtain local spring cultivar sowing window; no worldwide calendar or maturity day count established |
| Nutrients / water | [Soil-test planning and stage-sensitive moisture management](../procedures/sow-and-maintain-food-barley.md#nutrition) |
| Harvest | [Combine adjustment and mature hull release](../procedures/harvest-hulless-barley.md); [Manitoba moisture ceiling](../procedures/harvest-hulless-barley.md#manitoba-moisture); home method unresolved |
| Storage | [Clean, measure and monitor](../procedures/assess-and-monitor-stored-barley.md); season/duration thresholds remain conditional |
| Pot / bag / protected systems | No validated dimensions, root-zone recipe or environmental settings in this collection |

[Sowing and care](../procedures/sow-and-maintain-food-barley.md) · [Harvest considerations](../procedures/harvest-hulless-barley.md) · [Source scope and differences](../sources/barley-research.md).

## Ethiopian food-use context

<a id="ethiopian-selection"></a>
Interviewed Ethiopian farmers valued food quality, flavor and ease of dehulling alongside agronomic traits when describing preferred barley.[^wada-barley2022]

<a id="ethiopian-kolo"></a>
The survey records Kolo as roasted barley eaten as a snack; Hetosa entries also call it Akayi.[^wada-barley2022]

<a id="ethiopian-genfo"></a>
The survey describes Genfo as a thick porridge made with slightly roasted barley flour; Hetosa entries also use the name Marka.[^wada-barley2022]

These are reported uses, not complete recipes or nutrient measurements. Record the community name, planting-stock origin and intended dish when researching a local selection. Similar names alone do not establish genetic equivalence; North American hulless settings have not been validated for these materials.

## Ethiopian production evidence

An [HB-1307 field-trial branch](../procedures/sow-and-maintain-food-barley.md#ethiopian-trial-rows) records experimental row spacing and seed mass rate. It is separate from the farmer-knowledge survey and the North American hulless route; a complete regional cultivation protocol remains open.

## Coverage still needed

Home-bed hand harvesting and drying; complete calibrated storage methods; named food cultivars and culinary preparation; winter and tropical-highland food routes; region-specific cultural uses; greenhouse, hydroponic, aquaponic and aeroponic grain production. These are research queues, not demonstrated suitability. This page is a partial draft, not a complete global barley manual.


[^rhs-barley]: [RHS — Hordeum vulgare](https://www.rhs.org.uk/plants/277900/hordeum-vulgare/details).
[^idaho-barley2025]: [Spackman et al., University of Idaho — BUL 1089, Spring Hulless Food Barley Production Quick Facts (January 2025)](https://content-hub.uidaho.edu/api/public/content/17c122acefe641e4aa2862967d572b13?v=f0a7f6b5).
[^vt-hulless2024]: [Thomason et al., Virginia Cooperative Extension — Growing Hulless Barley in the Mid-Atlantic (reviewed June 2024)](https://www.pubs.ext.vt.edu/424/424-022/424-022.html).

[^wada-barley2022]: [Wada et al. (2022) — Farmers’ knowledge on cultivation, utilization and conservation practices of barley in three selected districts in Ethiopia](https://pmc.ncbi.nlm.nih.gov/articles/PMC9441066/).

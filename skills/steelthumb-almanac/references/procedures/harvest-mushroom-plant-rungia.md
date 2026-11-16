---
title: 'Harvest, diagnose & prepare mushroom plant (Rungia klossii)'
type: Procedure
status: draft
description: Ongoing shoot-tip plucking, bush regeneration, symptom-based crop diagnostics (waterlogging rot vs slugs vs sun scorch), short-life cooling, and kitchen preparation for Rungia klossii.
sources:
- id: prosea_rungia
  title: 'Rungia klossii (PROSEA)'
  author: Pl@ntUse / PROSEA
  year: 2016
  type: reference-compendium
  resource: 'https://plantuse.plantnet-project.org/en/Rungia_klossii_(PROSEA)'
- id: nparks_rungia
  title: 'Rungia klossii S.Moore (Mushroom Plant)'
  author: Singapore National Parks Board (NParks)
  year: 2024
  type: government-botanical-database
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/8/0/8069'
- id: pfaf_rungia
  title: Rungia klossii Mushroom Plant Database Profile
  author: Plants For A Future (PFAF)
  year: 2024
  type: horticultural-database
  resource: 'https://pfaf.org/user/Plant.aspx?LatinName=Rungia+klossii'
- id: green_harvest
  title: Mushroom Plant Growing Information
  author: Green Harvest Organic Gardening Supplies
  year: 2024
  type: nursery-guide
  resource: 'https://greenharvest.com.au/blogs/growing-information/mushroom-plant-growing-information'
- id: pmc_ehg
  title: An ethnobotanical survey of medicinal plants used in the eastern highlands of Papua New Guinea
  author: R. Y. Jorim et al.
  year: 2012
  type: peer-reviewed-paper
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3549922/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/mushroom-plant-rungia.md
  claims:
  - id: claim-rungia-harvest-window
    kind: recommendation
    statement: 'Begin harvesting shoot tips with 2 to 3 expanded leaves (~0.8 g per tip) at 2 to 4 months after planting cuttings, then pluck or pinch every 1 to 2 months for up to 2 years to maintain dense productive branching.'
    quantity:
      property: first_harvest_delay
      min: 2
      max: 4
      unit: months
    evidence:
    - source_id: prosea_rungia
      relation: supports
      locator: 'Agronomy: harvest 2-4 mo after planting, then every 1-2 mo for 2 yr'
    - source_id: pfaf_rungia
      relation: supports
      locator: 'Cultivation details: tips with 2-3 leaves (~0.8 g)'
    - source_id: green_harvest
      relation: supports
      locator: 'Maintenance / Uses: pinch tips for dense habit'
  - id: claim-rungia-shelf-life-culinary
    kind: descriptive
    statement: 'Freshly picked Rungia klossii leaves deteriorate rapidly after harvest, lasting roughly 2 to 3 days; raw foliage keeps its crisp texture in salads, whereas light cooking intensifies the mushroom aroma and should occur late in cooking to limit vitamin C loss.'
    quantity:
      property: fresh_shelf_life
      min: 2
      max: 3
      unit: days
    evidence:
    - source_id: pfaf_rungia
      relation: supports
      locator: 'Edible Uses: leaves keep 2-3 days; flavor increases with cooking'
    - source_id: green_harvest
      relation: supports
      locator: 'Uses: raw in salads or added at end of cooking'
    - source_id: pmc_ehg
      relation: qualifies
      locator: 'Eastern Highlands PNG culinary additive use'
  - id: claim-rungia-diagnostics-waterlog-vs-sun
    kind: recommendation
    statement: 'Distinguish field problems by tissue symptoms: dark, soft, collapsing stem bases in wet beds point to waterlogging rot requiring improved drainage and clean tip propagation, whereas harsh sun exposure produces compact stiff foliage rather than fungal infection; no serious specific pathogens are recorded in PNG crops.'
    evidence:
    - source_id: prosea_rungia
      relation: supports
      locator: 'Agronomy: no serious diseases or pests recorded in PNG'
    - source_id: green_harvest
      relation: supports
      locator: 'Plant Description: dislikes waterlogging; prefers shaded cool leaf growth'
    - source_id: nparks_rungia
      relation: qualifies
      locator: 'Rootzone Tolerance: requires well-drained moist soil'
---

# Harvest, diagnose & prepare mushroom plant (*Rungia klossii*)

This procedure applies to [Mushroom plant (Rungia klossii)](../crops/mushroom-plant-rungia.md). Consistent shoot-tip pinching transforms a slow-starting cutting patch into a productive `2-year` perennial green bed, while proper drainage and cold handling offset the short fresh storage window.

## 1. Harvest timing, pinching technique & yield expectation

<a id="claim-rungia-harvest-window"></a>
- **First cut**: Allow newly rooted cuttings **`2–4 months`** to establish root volume and lateral stems before the initial harvest[^prosea_rungia][^pfaf_rungia].
- **What to pick**: Snap or snip soft **shoot tips carrying `2–3` young opposite leaves** (averaging `~0.8 g` per tip) just above a lower leaf-node pair[^pfaf_rungia][^prosea_rungia]. Leaving two basal node pairs triggers twin axillary shoots, preventing woody legginess[^green_harvest].
- **Cycle & lifespan**: Re-harvest at **`1–2 month` intervals** for `~2 years` (or longer with mulch top-ups before stems lignify)[^prosea_rungia][^pfaf_rungia]. Well-spaced beds (`50 × 50 cm`) yield `1–2 kg/plant/yr` (`20–40 t/ha/yr`)[^prosea_rungia].

## 2. Crop diagnostics & investigate matrix

<a id="claim-rungia-diagnostics-waterlog-vs-sun"></a>
Although PNG field surveys record **no major disease or arthropod pest complexes specific to *Rungia klossii***[^prosea_rungia], out-of-range garden management creates clear, separable symptom patterns:

| Observed Symptom | Likely Cause | Action / Verification |
| --- | --- | --- |
| **Lower stems blacken/soften near mulch; sudden midday wilt in wet soil** | Root/collar **waterlogging** (chronic saturation, low oxygen)[^green_harvest][^nparks_rungia]. | Stop irrigation; inspect subsoil drainage/clear clogged bed edging; salvage healthy upper `15–20 cm` shoot tips and re-root in porous raised loam[^green_harvest]. |
| **Clean crescent/irregular leaf notches on lower tiers in damp shade (no stem rot)** | Opportunistic snails or slugs feeding under moist low-growing foliage (garden hygiene observation alongside low formal PNG pest incidence)[^prosea_rungia]. | Thin overcrowded lower stems, pull coarse mulch `3 cm` away from collars, inspect at dusk, and discard slime-contacted leaves before kitchen use. |
| **Stunted, thicker, smaller crisp leaves or pale scorching on west-facing edges** | Excess afternoon sun/heat (`>29 °C`) vs moderate shade preference[^pfaf_rungia][^green_harvest]. | Add `30–50%` shade cloth or companion canopy to restore larger, succulent lamina[^nparks_rungia][^green_harvest]. |
| **Long weak internodes with sparse leaves and flowering spikes** | Under-harvesting / overly deep shade[^pfaf_rungia][^green_harvest]. | Hard-pinch stems back by one-third to healthy lower nodes and verify dappled light reaches the crown[^pfaf_rungia]. |

## 3. Postharvest handling, washing hygiene & culinary use

<a id="claim-rungia-shelf-life-culinary"></a>
- **Very short fresh life (`2–3 days`)**: Harvest crisp shoot tips during cool morning hours; unlike woody herbs or dried mushrooms, detached leaves wilt within **`2–3 days`**[^pfaf_rungia]. Rinse soil splash promptly, spin or pat gently dry, and store perforated in refrigerator crispers only for immediate short-term use.
- **Potable rinse before raw service**: Because *Rungia klossii* forms a low ground cover over organic mulch and is frequently eaten uncooked, wash picked shoots thoroughly under running potable water (plus gentle agitation) to remove soil particles and potential mollusk/insect residue before raw salad plating[^green_harvest][^nparks_rungia].
- **Raw vs cooked flavor trade-off**: Eaten raw in salads and sandwiches, leaves supply crunchy freshness, bright chlorophyll, and mild mushroom flavor; light steaming or adding shoots during the **last `1–2` minutes** of soups, stir-fries, stews, or PNG traditional mixed greens (*Setaria palmifolia*, herbs, and broths) intensifies the savory mushroom aroma while preserving delicate heat-sensitive vitamin C[^green_harvest][^pfaf_rungia][^prosea_rungia][^pmc_ehg].

[^prosea_rungia]: Pl@ntUse / PROSEA (2016), *Rungia klossii (PROSEA)*, https://plantuse.plantnet-project.org/en/Rungia_klossii_(PROSEA)
[^nparks_rungia]: Singapore National Parks Board (NParks) Flora&FaunaWeb (2024), *Rungia klossii S.Moore*, https://www.nparks.gov.sg/florafaunaweb/flora/8/0/8069
[^pfaf_rungia]: Plants For A Future (PFAF) (2024), *Rungia klossii — Mushroom Plant*, https://pfaf.org/user/Plant.aspx?LatinName=Rungia+klossii
[^green_harvest]: Green Harvest (2024), *Mushroom Plant Growing Information*, https://greenharvest.com.au/blogs/growing-information/mushroom-plant-growing-information
[^pmc_ehg]: Jorim, R. Y. et al. (2012), *An ethnobotanical survey of medicinal plants used in the eastern highlands of Papua New Guinea*, J. Ethnobiol. Ethnomed., https://pmc.ncbi.nlm.nih.gov/articles/PMC3549922/

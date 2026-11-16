---
type: Crop
title: Sea buckthorn
description: 'Strictly dioecious wind-pollinated Hippophae rhamnoides L. with Frankia actinorhizal nitrogen fixation, second-year fruiting wood, suckering/dieback diagnostics, and thorny cut-freeze-shake harvest tradeoffs.'
status: draft
sources:
- id: grin-seabuckthorn
  title: 'USDA-ARS GRIN-Global — Hippophae rhamnoides L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=19177
- id: omafra-seabuckthorn
  title: 'OMAFRA — Introduction to sea buckthorn'
  resource: https://www.ontario.ca/page/introduction-sea-buckthorn
- id: uw-cias-seaberry
  title: 'UW-Madison CIAS Uncommon Fruit — Seaberry (Sea Buckthorn)'
  resource: https://uncommonfruit.cias.wisc.edu/seaberry-sea-buckthorn/
- id: unr-seaberry
  title: 'University of Nevada Cooperative Extension — Testing Seaberry as an Alternative Crop in Nevada'
  resource: https://extension.unr.edu/publication.aspx?PubID=2406
- id: aafc-propagation
  title: 'Agriculture and Agri-Food Canada (Schroeder, 2017) — Sea Buckthorn Propagation Manual'
  resource: https://www.agrireseau.net/documents/Document_97710.pdf
- id: liu-frankia
  title: 'Liu et al. (2024) — Frankia dominance and nodulation stability in sea buckthorn root nodules'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10915256/
- id: nybom-breeding
  title: 'Nybom et al. (2023) — Systematics, Reproductive Biology, Biochemistry, and Breeding of Sea Buckthorn'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10743242/
- id: ndsu-seaberry
  title: 'NDSU Carrington Research Extension Center — Seaberry Update (2012)'
  resource: https://www.ag.ndsu.edu/carringtonrec/archive/documents/northernhardyfruitevaluationprojectrd/docs2012/seaberry-update
- id: botsoc-scotland
  title: 'Botanical Society of Scotland — Hippophae rhamnoides (Sea buckthorn)'
  resource: https://botsoc.scot/2020/12/13/plant-of-the-week-hippophae-rhamnoides-l-sea-buckthorn-14th-december-2020/
- id: popp-dieback
  title: 'Popp et al. (2025) — Fungal community and vascular dieback symptoms in sea buckthorn'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12619318/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: dioecious-identity
    kind: descriptive
    statement: 'Sea buckthorn (Hippophae rhamnoides L., Elaeagnaceae; also sold as seaberry) is a winter-hardy (to -40 degC / -40 degF) deciduous thorny shrub with diploid (2n = 24) X/Y chromosome dioecy, where male and female plants are separate individuals and only females bear fruit.'
    applicability:
      conditions: 'Named clonal cultivars across subspecies; seedlings segregate ~50:50 male-to-female and require 3 to 5 years before flowering reveals sex.'
    evidence:
    - source_id: grin-seabuckthorn
      relation: supports
      locator: 'Taxon Hippophae rhamnoides L. — Genetics (diploid 2n = 24, dioecious)'
    - source_id: omafra-seabuckthorn
      relation: supports
      locator: 'Plant Characteristics (-40 degC / Zone 3 hardiness)'
    - source_id: aafc-propagation
      relation: supports
      locator: '50:50 seedling sex ratio and up to 5-year flowering wait'
    - source_id: nybom-breeding
      relation: supports
      locator: 'Sex determination, 3-5 year juvenile phase, and subspecies diversity'
  - id: wind-pollination-ratio
    kind: recommendation
    statement: 'Plant vegetatively propagated female and compatible male cultivars at a field ratio of roughly 1 male per 6 to 8 females (1:7 in OMAFRA guidance, ~10% males in commercial orchards), dispersing males evenly and positioning males upwind of prevailing spring winds because flowers lack nectar and depend entirely on wind and gravity for pollination.'
    quantity:
      property: females_per_male_plant
      min: 6
      max: 8
      unit: count
    applicability:
      conditions: 'Small garden blocks may reduce to 1 male paired with 2 to 4 females; unsexed seedlings risk near-barren or male-heavy rows.'
    evidence:
    - source_id: uw-cias-seaberry
      relation: supports
      locator: 'Discussion and Observations (1 male per 6-8 females dispersed uniformly)'
    - source_id: unr-seaberry
      relation: supports
      locator: 'Seaberry cultivation (<= 8 females per male, males planted upwind)'
    - source_id: omafra-seabuckthorn
      relation: supports
      locator: 'Harvest Considerations (1 male per 7 females)'
    - source_id: nybom-breeding
      relation: supports
      locator: 'Commercial orchard ~10% male ratio'
  - id: frankia-nitrogen-caution
    kind: recommendation
    statement: 'Omit or minimize mineral nitrogen fertilizer because sea buckthorn forms host-selected root nodules with the actinobacterium Frankia (dominated by Frankia sp. EAN1pec), and added nitrogen suppresses nodulation and fixation; supplement phosphorus only where soil tests are low, and avoid deep tillage across shallow nodulated roots.'
    applicability:
      conditions: 'Mineral soils and pioneer sandy loams; check soil-test P rather than routine NPK applications.'
    evidence:
    - source_id: liu-frankia
      relation: supports
      locator: 'Results — Host selection of Frankia sp. EAN1pec in root nodules'
    - source_id: uw-cias-seaberry
      relation: supports
      locator: 'Discussion — Nitrogen fertilizer suppresses nodulation; P response in low-P soil'
    - source_id: unr-seaberry
      relation: supports
      locator: 'Desired growing conditions (excess N reduces atmospheric fixation)'
    - source_id: aafc-propagation
      relation: supports
      locator: 'Avoid deep tillage near shallow root system'
    - source_id: botsoc-scotland
      relation: supports
      locator: 'Frankia + AM fungi phosphorus uptake and nitrophile weed shift'
  - id: sun-soil-invasive-spread
    kind: recommendation
    statement: 'Site sea buckthorn strictly in all-day full sun on well-drained sandy or gravelly loam (tolerant from pH 5.5 to 8.0 and salt spray, never waterlogged soils), and assess regional suckering and bird-dispersal risk: sandy riparian/dune soils and cultivars such as Harvest Moon can spread aggressively via root suckers and seedlings 40 to 50 ft away, whereas silt loam plantings without suckering cultivars remained localized.'
    quantity:
      property: tolerable_soil_ph
      min: 5.5
      max: 8.0
      unit: pH
    applicability:
      conditions: 'Regional site and cultivar differences in suckering and escaped-seedling risk.'
    evidence:
    - source_id: omafra-seabuckthorn
      relation: supports
      locator: 'Plant Characteristics (full sun, pH 6-7, >= 400 mm precipitation, salt tolerance)'
    - source_id: aafc-propagation
      relation: supports
      locator: 'Site tolerance (pH 6.0-8.0, well-drained)'
    - source_id: uw-cias-seaberry
      relation: qualifies
      locator: 'Carandale observations (half-day shade mortality; low silt-loam suckering vs. Harvest Moon and Alberta risk)'
    - source_id: ndsu-seaberry
      relation: supports
      locator: 'Root suckering, 40-50 ft bird-spread seedlings, and site removal'
  - id: no-abscission-second-year-wood
    kind: recommendation
    statement: 'Because sea buckthorn flowers and fruits on 2-year-old and older woody stems and berries lack an abscission layer—bursting when pulled off brittle thorny twigs—either hand-pick thick-gloved on larger lower-thorn selections (1 to 1.5 kg/h) or prune-harvest fruiting branches on a multi-year rotation, freeze the branches, and shake frozen berries loose while preserving unpruned young wood for next year''s crop.'
    quantity:
      property: hand_harvest_rate
      min: 1.0
      max: 1.5
      unit: kg/h
    applicability:
      conditions: 'Never clear-cut an entire female bush at harvest; leave 1-year shoots and alternate fruiting branches for continuous cropping.'
    evidence:
    - source_id: omafra-seabuckthorn
      relation: supports
      locator: 'Plant Characteristics (2nd-yr wood) and Harvest (1-1.5 kg/h, 1500 h/ha, vibratory shaker)'
    - source_id: ndsu-seaberry
      relation: supports
      locator: 'Lack of abscission layer -> cut branches, freeze, shake off fruit'
    - source_id: uw-cias-seaberry
      relation: supports
      locator: 'Titan hand pick vs. Hergo cut-freeze-shake biennial rotation and 6 ft height cap'
    - source_id: unr-seaberry
      relation: supports
      locator: 'Fruits on >= 2-year-old stems and needle-like 3/4 in thorns'
    - source_id: popp-dieback
      relation: supports
      locator: 'Dieback flagging, reddish bark cankers, and brown shoot cross-section diagnostics'
---

# Sea buckthorn

<a id="dioecious-identity"></a>
Sea buckthorn (*Hippophae rhamnoides* L., Elaeagnaceae; also sold as seaberry) is a winter-hardy (to -40 °C / -40 °F) deciduous thorny shrub[^omafra-seabuckthorn] with diploid (`2n = 24`) X/Y chromosome dioecy, where male and female plants are separate individuals and only females bear fruit.[^grin-seabuckthorn][^aafc-propagation][^nybom-breeding]

<a id="wind-pollination-ratio"></a>
Plant vegetatively propagated female and compatible male cultivars at a field ratio of roughly 1 male per 6 to 8 females (1:7 in OMAFRA guidance, ~10% males in commercial orchards),[^omafra-seabuckthorn][^nybom-breeding] dispersing males evenly and positioning males upwind of prevailing spring winds because flowers lack nectar and depend entirely on wind and gravity for pollination.[^uw-cias-seaberry][^unr-seaberry]

<a id="frankia-nitrogen-caution"></a>
Omit or minimize mineral nitrogen fertilizer because sea buckthorn forms host-selected root nodules with the actinobacterium *Frankia* (dominated by *Frankia* sp. `EAN1pec`),[^liu-frankia] and added nitrogen suppresses nodulation and fixation;[^uw-cias-seaberry][^unr-seaberry] supplement phosphorus only where soil tests are low,[^uw-cias-seaberry][^botsoc-scotland] and avoid deep tillage across shallow nodulated roots.[^aafc-propagation]

<a id="sun-soil-invasive-spread"></a>
Site sea buckthorn strictly in all-day full sun on well-drained sandy or gravelly loam (tolerant from pH 5.5 to 8.0 and salt spray, never waterlogged soils),[^omafra-seabuckthorn][^aafc-propagation] and assess regional suckering and bird-dispersal risk: sandy riparian/dune soils and cultivars such as `Harvest Moon` can spread aggressively via root suckers and seedlings 40 to 50 ft away,[^ndsu-seaberry] whereas silt loam plantings without suckering cultivars remained localized.[^uw-cias-seaberry]

<a id="no-abscission-second-year-wood"></a>
Because sea buckthorn flowers and fruits on 2-year-old and older woody stems and berries lack an abscission layer—bursting when pulled off brittle thorny twigs—either hand-pick thick-gloved on larger lower-thorn selections (1 to 1.5 kg/h) or prune-harvest fruiting branches on a multi-year rotation, freeze the branches, and shake frozen berries loose while preserving unpruned young wood for next year's crop.[^omafra-seabuckthorn][^ndsu-seaberry][^uw-cias-seaberry][^unr-seaberry]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Clonal sexed cultivars—never unsexed seed (`50:50` ratio, `3–5 yr` to sex); pair females (e.g., fresh `Titan` / `Star of Altai` or processing `Hergo` / `Leikora`) with synchronized males (`Pollmix` or regional males) at 1 male per 6–8 females upwind; see [Establish sea buckthorn rows](../procedures/establish-sea-buckthorn.md) |
| Site / Soil / pH | Full all-day sun (half-day shade kills bushes within ~2 yrs); well-drained light/sandy loam (never waterlogged clay); pH 5.5–8.0 (OMAFRA 6–7, UW 5.5–7.5, AAFC 6–8); >= 400 mm/yr moisture or dry-period drip; avoid deep tillage near shallow *Frankia* roots |
| Planting / Spacing | Commercial orchards 600–1,000 plants/ac or shelterbelts `3 ft` in-row x `12–15 ft` north-south rows; isolate female cutting beds >= 300 m from males; check local invasive lists and mow alleys or install root barriers against suckering |
| Fertility / Pruning | Skip nitrogen fertilizer (*Frankia* fixes atmospheric N); apply P only if soil-test low; cap height ~6 ft and thin shaded/crossing lower branches in dormancy without removing all >= 2-year fruiting wood at once |
| Diagnostics / Investigate | (1) June sudden wilt ("flagging") + clinging dried berries + reddish bark cankers + grey-brown inner shoot staining -> vascular dieback (*Verticillium dahliae*, *Diaporthe*, *Hymenopleella*, *Fusarium*) requiring infected-bush removal/burning (zero registered Canadian crop pesticides);[^omafra-seabuckthorn][^popp-dieback] (2) Shoot-tip leaf yellowing, midvein curling, and leaf drop -> aphids; (3) Summer skeletonized leaves -> Japanese beetle; (4) Flowerless or barren bushes -> missing male, wrong wind placement, excessive shade, or immature seedling phase |
| Harvest & Postharvest | Because fruit lacks an abscission layer, hand-pick wearing gloves (`1–1.5 kg/h`) or cut fruiting branches in partial-bush ~2-year rotation, freeze overnight, and shake off cleanly; chill `4–6 degC` (<= 2 wks) or flash-freeze; cold-press juice without steam heat in [Harvest, prune, and process sea buckthorn](../procedures/harvest-sea-buckthorn.md) |
| Safety / Invasion / Thorns | Branches carry needle-like spines up to 3/4 in (eye/hand protection mandatory); aggressive root suckers + bird-dispersed seed can colonize dunes and riparian sands (`40–50 ft` escape noted in ND); N enrichment promotes nettle/thistle weeds |
| Sources & Gaps | [Source inspection](../sources/sea-buckthorn-research.md) records cultivar sexing, *Frankia EAN1pec* symbiosis, *Verticillium*/dieback fungi, and unassessed US cultivar-by-cultivar male-bloom windows |

Verified cultivar-by-cultivar bloom-synchrony pairing tables outside German `Leikora`/`Pollmix` combinations, cold-press oil separation yields by subspecies, and registered organic/biocontrol protocols against aphids and *Verticillium* remain outside this initial scope. No supplied field report is attached.

[^grin-seabuckthorn]: [USDA-ARS GRIN-Global — Hippophae rhamnoides L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=19177).
[^omafra-seabuckthorn]: [OMAFRA — Introduction to sea buckthorn](https://www.ontario.ca/page/introduction-sea-buckthorn).
[^uw-cias-seaberry]: [UW-Madison CIAS Uncommon Fruit — Seaberry (Sea Buckthorn)](https://uncommonfruit.cias.wisc.edu/seaberry-sea-buckthorn/).
[^unr-seaberry]: [University of Nevada Cooperative Extension — Testing Seaberry as an Alternative Crop in Nevada](https://extension.unr.edu/publication.aspx?PubID=2406).
[^aafc-propagation]: [Agriculture and Agri-Food Canada (Schroeder, 2017) — Sea Buckthorn Propagation Manual](https://www.agrireseau.net/documents/Document_97710.pdf).
[^liu-frankia]: [Liu et al. (2024) — Frankia dominance and nodulation stability in sea buckthorn root nodules](https://pmc.ncbi.nlm.nih.gov/articles/PMC10915256/).
[^nybom-breeding]: [Nybom et al. (2023) — Systematics, Reproductive Biology, Biochemistry, and Breeding of Sea Buckthorn](https://pmc.ncbi.nlm.nih.gov/articles/PMC10743242/).
[^ndsu-seaberry]: [NDSU Carrington Research Extension Center — Seaberry Update (2012)](https://www.ag.ndsu.edu/carringtonrec/archive/documents/northernhardyfruitevaluationprojectrd/docs2012/seaberry-update).
[^botsoc-scotland]: [Botanical Society of Scotland — Hippophae rhamnoides (Sea buckthorn)](https://botsoc.scot/2020/12/13/plant-of-the-week-hippophae-rhamnoides-l-sea-buckthorn-14th-december-2020/).
[^popp-dieback]: [Popp et al. (2025) — Fungal community and vascular dieback symptoms in sea buckthorn](https://pmc.ncbi.nlm.nih.gov/articles/PMC12619318/).

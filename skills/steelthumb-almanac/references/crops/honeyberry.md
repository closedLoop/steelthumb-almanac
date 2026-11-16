---
type: Crop
title: Honeyberry
description: 'Cold-hardy edible Lonicera caerulea (haskap / blue honeysuckle) requiring genetically compatible cross-pollinators, overlapping bloom windows, and post-blue ripening checks.'
status: draft
sources:
- id: grin-haskap
  title: 'USDA-ARS GRIN-Global — Lonicera caerulea L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=22559
- id: zhu-cold
  title: 'Zhu et al. (2023) — Complete chloroplast genome and phylogenetic analysis of Lonicera caerulea var. edulis'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9970238/
- id: usask-haskap
  title: 'University of Saskatchewan Gardening — Haskaps'
  resource: https://gardening.usask.ca/gardening-advice/gardenline-nested-pages/food-plant-pages/fruit/haskap.php
- id: usask-pollination
  title: 'University of Saskatchewan Fruit Program — Haskap Pollination Strategy'
  resource: https://research-groups.usask.ca/fruit/documents/haskap/pollinationstrategy.pdf
- id: usask-varieties
  title: 'University of Saskatchewan Fruit Program — Haskap Varieties'
  resource: https://research-groups.usask.ca/fruit/our-varieties/haskap-varieties.php
- id: usask-blizzard
  title: 'University of Saskatchewan Fruit Program — Boreal Blizzard'
  resource: https://research-groups.usask.ca/fruit/documents/haskap/Boreal-Blizzard-May-2016.pdf
- id: usask-beast
  title: 'University of Saskatchewan Fruit Program — Boreal Beast'
  resource: https://research-groups.usask.ca/fruit/documents/haskap/Boreal-Beast-May-2016.pdf
- id: usask-beauty
  title: 'University of Saskatchewan Fruit Program — Boreal Beauty'
  resource: https://research-groups.usask.ca/fruit/documents/haskap/Boreal-Beauty-May-2016.pdf
- id: uw-honeyberry
  title: 'UW-Madison Division of Extension — Honeyberries'
  resource: https://cropsandsoils.extension.wisc.edu/honeyberries/
- id: usu-haskap
  title: 'Utah State University Extension — Haskap in the Garden'
  resource: https://extension.usu.edu/yardandgarden/research/haskap-in-the-garden
- id: cornell-haskap
  title: 'Cornell Cooperative Extension Oswego County — Haskap Berries'
  resource: https://thatscooperativeextension.org/agriculture/haskap-berries-a-new-fruit-worth-considering
- id: uaf-haskap
  title: 'University of Alaska Fairbanks Cooperative Extension — Growing Honeyberries (Haskaps) in Alaska'
  resource: https://itgrowsinalaska.community.uaf.edu/2025/04/14/growing-honeyberries-haskaps-in-alaska/
- id: ucanr-lonicera
  title: 'UC Master Gardener Program of Sonoma County — Lonicera (Honeysuckle)'
  resource: https://ucanr.edu/site/mg-sonoma/lonicera-honeysuckle
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: 'Honeyberry (also called haskap or blue honeysuckle) is the circumpolar deciduous shrub Lonicera caerulea L. in Caprifoliaceae, distinct in edible blue fruit from ornamental red- or orange-berried honeysuckles.'
    applicability:
      conditions: 'Cultivated edible Lonicera caerulea across Russian, Japanese, Kuril, and Boreal selections.'
    evidence:
    - source_id: grin-haskap
      relation: supports
      locator: 'Taxon Lonicera caerulea L. — Nomenclature and Common Names'
    - source_id: usu-haskap
      relation: supports
      locator: 'How to Grow Haskap (Blue Honeysuckle) in Your Garden'
  - id: cold-hardiness
    kind: descriptive
    statement: 'Dormant Lonicera caerulea wood withstands winter temperatures down to -50 degC (-58 degF), and open early-spring yellow blossoms survive down to -7 degC (19 to 20 degF).'
    quantity:
      property: minimum_open_flower_freeze_tolerance
      value: -7
      unit: degC
    applicability:
      conditions: 'Dormant hardy northern cultivars and open spring flowers during early-season freezes.'
    evidence:
    - source_id: zhu-cold
      relation: supports
      locator: 'Introduction (citing Plekhanova 2000; Hummer et al. 2012)'
    - source_id: uw-honeyberry
      relation: supports
      locator: 'Plant profile and bloom hardiness'
    - source_id: usu-haskap
      relation: supports
      locator: 'Haskap Plants'
  - id: breeding-climate-split
    kind: descriptive
    statement: 'Oregon State breeding emphasized Japanese germplasm (L. caerulea subsp. emphyllocalyx) for milder zones 6 to 8 where Russian types experience leaf scorch, mildew, and premature leaf drop, whereas USask cold-prairie lines blend Russian, Japanese, and Kuril parents.'
    applicability:
      conditions: 'Warmer summer sites above USDA Zone 6 versus cold continental Zone 1 to 5 plantings.'
    evidence:
    - source_id: uw-honeyberry
      relation: supports
      locator: 'Varieties and breeding origins'
    - source_id: usu-haskap
      relation: supports
      locator: 'Introduction — Japanese vs. Russian adaptation'
    - source_id: cornell-haskap
      relation: supports
      locator: 'Historical Background'
  - id: dual-pollination-compatibility
    kind: recommendation
    statement: 'Pair at least two cultivars with both distinct self-incompatibility genetics and synchronized bloom: first-generation USask siblings (Borealis, Tundra, Indigo series) fail to pollinate each other, Aurora x Boreal Blizzard has poor set, and early Russian lines finish blooming weeks before late Boreal Beauty, which pairs with Boreal Beast.'
    applicability:
      conditions: 'All honeyberry plantings; Japanese/Kuril types generally bloom 2 to 3 weeks later than early Russian selections.'
    evidence:
    - source_id: usask-pollination
      relation: supports
      locator: 'Genetic compatibility and bloom-window pairing'
    - source_id: usask-varieties
      relation: supports
      locator: 'Haskap Compatibility Chart'
    - source_id: usask-blizzard
      relation: supports
      locator: 'Page 4 — Compatibility with Aurora, BTI, Honey Bee, and Boreal Beast'
    - source_id: usask-beast
      relation: supports
      locator: 'Page 2 — Bloom overlap between Boreal Blizzard and Boreal Beauty'
    - source_id: usask-beauty
      relation: supports
      locator: 'Pages 2-3 — Late bloom synchronization'
  - id: soil-ph-drainage
    kind: recommendation
    statement: 'Unlike acidic Vaccinium blueberries, honeyberry tolerates wide soil pH—5.0 to 7.0 (nearly 8.0) in Alaska and New York guidance, 5.5 to 8.0 in Wisconsin, and 7.7+ calcareous soils in Utah—performing best in moist, well-drained loam with full sun (light afternoon shade at hot high-elevation sites).'
    quantity:
      property: tolerable_soil_ph
      min: 5.0
      max: 8.0
      unit: pH
    applicability:
      conditions: 'Mineral garden soils across humid cool regions versus calcareous Intermountain West soils.'
    evidence:
    - source_id: uw-honeyberry
      relation: supports
      locator: 'Site and soil pH (5.5-8)'
    - source_id: uaf-haskap
      relation: supports
      locator: 'Soil pH (5-7 ideal, tolerates nearly 8)'
    - source_id: cornell-haskap
      relation: supports
      locator: 'Site Selection (pH 5-7)'
    - source_id: usu-haskap
      relation: qualifies
      locator: 'Soil (calcareous pH 7.7+) and Problems (high-elevation sunscald)'
  - id: non-edible-honeysuckle-caution
    kind: recommendation
    statement: 'Verify true Lonicera caerulea nursery stock before eating fruit, because many ornamental vining or invasive bush Lonicera species bear red, orange, green, or black berries that are poisonous to humans.'
    applicability:
      conditions: 'Distinguishing cultivated blue-fruited L. caerulea from ornamental honeysuckles.'
    evidence:
    - source_id: ucanr-lonicera
      relation: supports
      locator: 'Vining Honeysuckles — Berry toxicity note'
    - source_id: grin-haskap
      relation: supports
      locator: 'Taxon identity Lonicera caerulea L.'
---

# Honeyberry

<a id="identity"></a>
Honeyberry (also called haskap or blue honeysuckle) is the circumpolar deciduous shrub *Lonicera caerulea* L. in Caprifoliaceae, distinct in edible blue fruit from ornamental red- or orange-berried honeysuckles.[^grin-haskap][^usu-haskap]

<a id="cold-hardiness"></a>
Dormant *Lonicera caerulea* wood withstands winter temperatures down to -50 °C (-58 °F), and open early-spring yellow blossoms survive down to -7 °C (19 to 20 °F).[^zhu-cold][^uw-honeyberry][^usu-haskap]

<a id="breeding-climate-split"></a>
Oregon State breeding emphasized Japanese germplasm (*L. caerulea* subsp. *emphyllocalyx*) for milder zones 6 to 8 where Russian types experience leaf scorch, mildew, and premature leaf drop, whereas USask cold-prairie lines blend Russian, Japanese, and Kuril parents.[^uw-honeyberry][^usu-haskap][^cornell-haskap]

<a id="dual-pollination-compatibility"></a>
Pair at least two cultivars with both distinct self-incompatibility genetics and synchronized bloom: first-generation USask siblings (`Borealis`, `Tundra`, `Indigo` series) fail to pollinate each other, `Aurora` x `Boreal Blizzard` has poor set, and early Russian lines finish blooming weeks before late `Boreal Beauty`, which pairs with `Boreal Beast`.[^usask-pollination][^usask-varieties][^usask-blizzard][^usask-beast][^usask-beauty]

<a id="soil-ph-drainage"></a>
Unlike acidic *Vaccinium* blueberries, honeyberry tolerates wide soil pH—5.0 to 7.0 (nearly 8.0) in Alaska[^uaf-haskap] and New York[^cornell-haskap] guidance, 5.5 to 8.0 in Wisconsin,[^uw-honeyberry] and 7.7+ calcareous soils in Utah—performing best in moist, well-drained loam with full sun (light afternoon shade at hot high-elevation sites).[^usu-haskap]

<a id="non-edible-honeysuckle-caution"></a>
Verify true *Lonicera caerulea* nursery stock before eating fruit, because many ornamental vining or invasive bush *Lonicera* species bear red, orange, green, or black berries that are poisonous to humans.[^ucanr-lonicera][^grin-haskap]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Select compatible pairs across Russian/early-USask (`Aurora` + `Honey Bee` or `Tundra`/`Borealis`/`Indigo`) or late Boreal groups (`Boreal Beast` bridging `Boreal Blizzard` and `Boreal Beauty`); avoid `Aurora` + `Boreal Blizzard` alone or sibling-only `BTI` blocks; see [Establish honeyberry bushes](../procedures/establish-honeyberry.md) |
| Site / Soil / pH | Full sun (afternoon wind/sun shelter against high-elevation sunscald); moist well-drained loam preferred; wide pH 5.0–8.0 (tolerates calcareous 7.7+ soils in Utah unlike *Vaccinium*) |
| Planting / Spacing | Plant dormant spring or fall stock 2.5–5 cm (1–2 in) deeper than pot level; space 3–4.5 ft (>= 1 m) in-row (3 ft hedge) by 6–10 ft rows, mixing compatible pollinizers in the same row; omit chemical fertilizer at planting |
| Care / Pruning / Fertility | Keep a 1 m grass-free organic mulch ring leaving a clear crown well; irrigate ~2.5 cm (1 in)/wk; feed N in early spring only (after year 1); prune dormant after year 3, thinning crossing shoots and up to ~25% oldest canes in [Harvest and prune honeyberry](../procedures/harvest-honeyberry.md) |
| Diagnostics / Investigate | (1) Blue skin but sour grassy taste -> green interior flesh unripe; wait 5–10 days past color change; (2) Heavy bloom with poor fruit set -> sibling genetic incompatibility or Russian vs. late-Japanese bloom mismatch; (3) Mid-summer white leaf patches turning brown -> powdery mildew (*Sphaerotheca*) and Russian-line heat stress vs. *Ypsolopha dentella* silk-tied shoot tips |
| Harvest & Postharvest | Net (< 1/2 in / <= 1.25 cm mesh) before color change against cedar waxwings; taste-check for dark purple-red flesh 5–10 days past exterior blue; handle delicate bleeders (`Borealis`) by hand vs. dry-scar/firm `Tundra` and `Boreal Beauty`; chill fast 3–5 days fresh or freeze in [Harvest and prune honeyberry](../procedures/harvest-honeyberry.md) |
| Safety / Toxins / Lookalikes | Fruit is edible only from verified blue-fruited *Lonicera caerulea* (seeds tiny and kiwi-like); ornamental *Lonicera* vines and red/orange-berried bush honeysuckles cause GI toxicity |
| Sources & Gaps | [Source inspection](../sources/honeyberry-research.md) records cultivar compatibility matrices, regional pH bounds, and unassessed southern-limit chill thresholds |

Southern low-chill threshold limits, named Maxine Thompson OSU cultivar compatibility cross-tables with USask releases, and commercial mechanical-harvester recovery benchmarks remain outside this initial scope. No supplied field report is attached.

[^grin-haskap]: [USDA-ARS GRIN-Global — Lonicera caerulea L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=22559).
[^zhu-cold]: [Zhu et al. (2023) — Complete chloroplast genome and phylogenetic analysis of Lonicera caerulea var. edulis](https://pmc.ncbi.nlm.nih.gov/articles/PMC9970238/).
[^usask-haskap]: [University of Saskatchewan Gardening — Haskaps](https://gardening.usask.ca/gardening-advice/gardenline-nested-pages/food-plant-pages/fruit/haskap.php).
[^usask-pollination]: [University of Saskatchewan Fruit Program — Haskap Pollination Strategy](https://research-groups.usask.ca/fruit/documents/haskap/pollinationstrategy.pdf).
[^usask-varieties]: [University of Saskatchewan Fruit Program — Haskap Varieties](https://research-groups.usask.ca/fruit/our-varieties/haskap-varieties.php).
[^usask-blizzard]: [University of Saskatchewan Fruit Program — Boreal Blizzard](https://research-groups.usask.ca/fruit/documents/haskap/Boreal-Blizzard-May-2016.pdf).
[^usask-beast]: [University of Saskatchewan Fruit Program — Boreal Beast](https://research-groups.usask.ca/fruit/documents/haskap/Boreal-Beast-May-2016.pdf).
[^usask-beauty]: [University of Saskatchewan Fruit Program — Boreal Beauty](https://research-groups.usask.ca/fruit/documents/haskap/Boreal-Beauty-May-2016.pdf).
[^uw-honeyberry]: [UW-Madison Division of Extension — Honeyberries](https://cropsandsoils.extension.wisc.edu/honeyberries/).
[^usu-haskap]: [Utah State University Extension — Haskap in the Garden](https://extension.usu.edu/yardandgarden/research/haskap-in-the-garden).
[^cornell-haskap]: [Cornell Cooperative Extension Oswego County — Haskap Berries](https://thatscooperativeextension.org/agriculture/haskap-berries-a-new-fruit-worth-considering).
[^uaf-haskap]: [University of Alaska Fairbanks Cooperative Extension — Growing Honeyberries (Haskaps) in Alaska](https://itgrowsinalaska.community.uaf.edu/2025/04/14/growing-honeyberries-haskaps-in-alaska/).
[^ucanr-lonicera]: [UC Master Gardener Program of Sonoma County — Lonicera (Honeysuckle)](https://ucanr.edu/site/mg-sonoma/lonicera-honeysuckle).

---
type: Crop
title: Elderberry
description: 'American (Sambucus canadensis) and European black (S. nigra) elderberry cultivation, 1st/2nd-year vs. primocane coppice pruning, stem/unripe-berry cyanogenic hazards, and thermal/low-acid processing safety.'
status: draft
sources:
- id: grin-canadensis
  title: 'USDA-ARS GRIN-Global — Sambucus canadensis L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32983
- id: grin-nigra
  title: 'USDA-ARS GRIN-Global — Sambucus nigra L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32994
- id: mu-elderberry
  title: 'University of Missouri Center for Agroforestry — Growing and Marketing Elderberries in Missouri (AF1016)'
  resource: https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1017.pdf
- id: rutgers-elderberry
  title: 'Rutgers Cooperative Extension — Elderberry: A Potential Niche Crop for New Jersey Growers (FS1372)'
  resource: https://extension.rutgers.edu/fs1372
- id: psu-elderberry
  title: 'Penn State Extension — Elderberry in the Garden and the Kitchen'
  resource: https://extension.psu.edu/elderberry-in-the-garden-and-the-kitchen
- id: wvu-elderberry
  title: 'West Virginia University Extension — Elderberry'
  resource: https://extension.wvu.edu/agriculture/horticulture/elderberry
- id: rhs-elderberry
  title: 'RHS — How to grow Sambucus'
  resource: https://www.rhs.org.uk/plants/sambucus/growing-guide
- id: appenteng-cng
  title: 'Appenteng et al. (2021) — Cyanogenic Glycoside Analysis in American Elderberry'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7961730/
- id: umn-foodsafety
  title: 'UMN Extension — Elderberries the safe way'
  resource: https://extension.umn.edu/about/our-stories/news/cottage-food-connection/elderberries-the-safe-way
- id: umaine-syrup
  title: 'University of Maine Cooperative Extension — How to Make and Preserve Elderberry Syrup Safely'
  resource: https://extension.umaine.edu/food-health/2025/02/20/how-to-make-and-preserve-elderberry-syrup-safely/
- id: dominguez-bioactives
  title: 'Dominguez et al. (2021) — Potential Use of Elderberry (Sambucus nigra L.) as Natural Colorant and Antioxidant'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8621476/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: species-distinction
    kind: descriptive
    statement: 'Cultivated fruit elderberries center on American elderberry (Sambucus canadensis L., also treated as S. nigra subsp. canadensis), a multi-stemmed North American shrub (6-12 ft), and European black elderberry (Sambucus nigra L.), a taller small-tree form (up to 20 ft) bearing larger musky cymes and differing in cold hardiness and fruiting wood.'
    applicability:
      conditions: 'Excludes red-berried Sambucus racemosa and ornamental non-edible cultivars, which carry higher fruit toxicity.'
    evidence:
    - source_id: grin-canadensis
      relation: supports
      locator: 'Taxon Sambucus canadensis L. (= S. nigra subsp. canadensis)'
    - source_id: grin-nigra
      relation: supports
      locator: 'Taxon Sambucus nigra L.'
    - source_id: rutgers-elderberry
      relation: supports
      locator: 'Introduction — S. nigra vs. S. canadensis adaptation and toxicity notes'
    - source_id: wvu-elderberry
      relation: supports
      locator: 'Elderberry Basic Facts and Suggested Cultivars'
  - id: pollination-distance
    kind: recommendation
    statement: 'Plant at least two genetically distinct elderberry cultivars within 60 feet of each other because flowers are wind-pollinated and cross-pollination boosts fruit set and yield even when cultivars show partial self-fruitfulness.'
    quantity:
      property: maximum_pollinizer_distance
      value: 60
      unit: ft
    applicability:
      conditions: 'Open garden and commercial elderberry blocks (e.g., matching Adams/York/Nova or Wyldewood + Bob Gordon/Ranch).'
    evidence:
    - source_id: rutgers-elderberry
      relation: supports
      locator: 'Plant Material Selection'
    - source_id: psu-elderberry
      relation: supports
      locator: 'Elderberry in the Garden'
    - source_id: mu-elderberry
      relation: supports
      locator: 'Page 6 — Pollination and prevailing wind'
  - id: soil-ph-drainage
    kind: recommendation
    statement: 'Target moist, well-drained fertile soil with most North American extension guides recommending pH 5.5 to 6.5 (Penn State cites 6.8 to 7.2, and RHS notes adaptability on non-waterlogged garden soils); form raised ridges or berms on heavy clay soils and avoid sites recently cropped to Verticillium-susceptible Solanaceae, strawberries, mint, or alfalfa.'
    quantity:
      property: target_soil_ph_north_america
      min: 5.5
      max: 6.5
      unit: pH
    applicability:
      conditions: 'Regional soil-pH target disagreement between MU/Rutgers/WVU (5.5-6.5) and Penn State (6.8-7.2).'
    evidence:
    - source_id: mu-elderberry
      relation: supports
      locator: 'Page 2 — Site Selection, berms, and pH 5.5-6.5'
    - source_id: rutgers-elderberry
      relation: supports
      locator: 'Site Selection and Fertility Management (Verticillium avoidance)'
    - source_id: wvu-elderberry
      relation: supports
      locator: 'Site Selection and Preparation (pH 5.5-6.5 and clay berms)'
    - source_id: psu-elderberry
      relation: contradicts
      locator: 'Elderberry in the Garden (ideal pH 6.8 to 7.2)'
    - source_id: rhs-elderberry
      relation: qualifies
      locator: 'Where to plant and Problems (Verticillium wilt)'
  - id: pruning-split-canes-vs-coppice
    kind: recommendation
    statement: 'Prune European S. nigra and non-primocane cultivars selectively in late winter to retain a balance of 1- and 2-year-old fruiting canes (removing dead/damaged wood and stems older than 3 years), whereas annual winter coppicing to the ground works reliably only on primocane-fruiting S. canadensis types such as Bob Gordon—trading slightly lower yield for uniform, fewer, larger cymes and sanitation against overwintering pests.'
    applicability:
      conditions: 'Do not clear-cut S. nigra or multi-year-wood American cultivars to the ground unless aiming strictly for ornamental foliage rather than a fruit crop.'
    evidence:
    - source_id: mu-elderberry
      relation: supports
      locator: 'Pages 4-5 — Horticultural selective pruning vs. annual ground coppicing'
    - source_id: rutgers-elderberry
      relation: supports
      locator: 'Pruning (1-, 2-, and 3-year canes, 6-10 canes per plant)'
    - source_id: wvu-elderberry
      relation: supports
      locator: 'Cultivars — Bob Gordon primocane coppice vs. Wyldewood/European cultivars'
    - source_id: rhs-elderberry
      relation: supports
      locator: 'Pruning and Training (hard pruning for vigorous growth/foliage)'
  - id: cyanogenic-raw-hazard-cooking
    kind: recommendation
    statement: 'Never consume raw elderberry stems, leaves, bark, roots, unripe green berries, or raw European elderberry fruit—or large raw quantities of any elderberry—because they contain cyanogenic glycosides (such as sambunigrin and prunasin) highest in stems and green berries; strip all stems and unripe fruit and cook thoroughly (boiling at least 10 minutes per UMN food safety guidance) before eating.'
    quantity:
      property: minimum_boiling_duration
      value: 10
      unit: min
    applicability:
      conditions: 'Mandatory pre-consumption processing for home fruit, syrups, juices, and rehydrated dried berries.'
    evidence:
    - source_id: appenteng-cng
      relation: supports
      locator: 'Total cyanogenic potential highest in stems and green berries vs. ripe juice/seeds'
    - source_id: umn-foodsafety
      relation: supports
      locator: 'Preparation and Cooking (>= 10 min boil)'
    - source_id: psu-elderberry
      relation: supports
      locator: 'Elderberry in the Kitchen and S. racemosa exclusion'
    - source_id: umaine-syrup
      relation: supports
      locator: 'How to Make Your Own Elderberry Syrup'
    - source_id: dominguez-bioactives
      relation: supports
      locator: 'Section 1 — Cyanogenic glycosides in leaves/flowers vs. fruit and thermal inactivation'
  - id: low-acid-canning-hazard
    kind: recommendation
    statement: 'Treat elderberries as a low-acid food (pH often at or above 4.6) when preserving: never water-bath can or room-temperature bottle homemade unacidified elderberry juice, syrup, or elderflower infusion, and never pressure-can untested recipes; freeze juice/syrup (6 to 8 months) or use validated acidified jelly recipes.'
    quantity:
      property: low_acid_canning_ph_cutoff
      value: 4.6
      unit: pH
    applicability:
      conditions: 'Home preservation of elderberry syrup, juice, elderflower cordial, and preserves.'
    evidence:
    - source_id: umn-foodsafety
      relation: supports
      locator: 'Canning — pH > 4.6 low-acid warning and Ball acidified jelly'
    - source_id: umaine-syrup
      relation: supports
      locator: 'Can I Can My Elderberry Syrup? (refrigerate <= 2 wk, freeze 6-8 mo)'
    - source_id: psu-elderberry
      relation: supports
      locator: 'Kitchen — No water-bath or pressure-canning research for unacidified fruit/syrup'
---

# Elderberry

<a id="species-distinction"></a>
Cultivated fruit elderberries center on American elderberry (*Sambucus canadensis* L., also treated as *S. nigra* subsp. *canadensis*),[^grin-canadensis] a multi-stemmed North American shrub (6–12 ft), and European black elderberry (*Sambucus nigra* L.), a taller small-tree form (up to 20 ft) bearing larger musky cymes and differing in cold hardiness and fruiting wood.[^grin-nigra][^rutgers-elderberry][^wvu-elderberry]

<a id="pollination-distance"></a>
Plant at least two genetically distinct elderberry cultivars within 60 feet of each other because flowers are wind-pollinated and cross-pollination boosts fruit set and yield even when cultivars show partial self-fruitfulness.[^rutgers-elderberry][^psu-elderberry][^mu-elderberry]

<a id="soil-ph-drainage"></a>
Target moist, well-drained fertile soil with most North American extension guides recommending pH 5.5 to 6.5[^mu-elderberry][^wvu-elderberry] (Penn State cites 6.8 to 7.2,[^psu-elderberry] and RHS notes adaptability on non-waterlogged garden soils); form raised ridges or berms on heavy clay soils and avoid sites recently cropped to *Verticillium*-susceptible Solanaceae, strawberries, mint, or alfalfa.[^rutgers-elderberry][^rhs-elderberry]

<a id="pruning-split-canes-vs-coppice"></a>
Prune European *S. nigra* and non-primocane cultivars selectively in late winter to retain a balance of 1- and 2-year-old fruiting canes (removing dead/damaged wood and stems older than 3 years),[^rutgers-elderberry] whereas annual winter coppicing to the ground works reliably only on primocane-fruiting *S. canadensis* types such as `Bob Gordon`—trading slightly lower yield for uniform, fewer, larger cymes and sanitation against overwintering pests.[^mu-elderberry][^wvu-elderberry][^rhs-elderberry]

<a id="cyanogenic-raw-hazard-cooking"></a>
Never consume raw elderberry stems, leaves, bark, roots, unripe green berries, or raw European elderberry fruit—or large raw quantities of any elderberry—because they contain cyanogenic glycosides (such as sambunigrin and prunasin) highest in stems and green berries; strip all stems and unripe fruit and cook thoroughly (boiling at least 10 minutes per UMN food safety guidance) before eating.[^appenteng-cng][^umn-foodsafety][^psu-elderberry][^umaine-syrup][^dominguez-bioactives]

<a id="low-acid-canning-hazard"></a>
Treat elderberries as a low-acid food (pH often at or above 4.6) when preserving: never water-bath can or room-temperature bottle homemade unacidified elderberry juice, syrup, or elderflower infusion, and never pressure-can untested recipes; freeze juice/syrup (6 to 8 months) or use validated acidified jelly recipes.[^umn-foodsafety][^umaine-syrup][^psu-elderberry]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Select two or more cultivars matching hardiness and pruning type (`Adams II`, `York`, `Johns`, `Nova`, `Wyldewood`, `Ranch`, primocane-capable `Bob Gordon`, or European `Samyl`/`Korsor`); place cultivars <= 60 ft apart; exclude toxic red-berried *S. racemosa*; see [Establish elderberry plantings](../procedures/establish-elderberry.md) |
| Site / Soil / pH | Full sun, elevated frost-draining site, moist well-drained soil (build raised berms on wet clay); pH 5.5–6.5 (MU/Rutgers/WVU; PSU 6.8–7.2); avoid previous tomato, potato, strawberry, mint, or alfalfa beds (*Verticillium*) |
| Planting / Spacing | Plant bare-root in spring in cold Appalachian/northern winters (soak overnight, trim 1/3 top, lowest branch at/just below soil); space 4 ft in-row (`4–9 ft` by cultivar vigor) x 10–12 ft alleys (1.5x mature height); mulch 3–4 in off the stem base |
| Care / Pruning / Fertility | Remove Year-1 flowers to establish roots; irrigate 1–2 in/wk via drip; <= 10 lb/ac N 4–8 wks post-plant, 60–80 lb/ac N/yr at maturity (early spring); keep 1-, 2-, and 3-yr canes (6–10 canes/bush) OR winter-coppice primocane cultivars (`Bob Gordon`) in [Prune, strip, and safely process elderberry](../procedures/harvest-elderberry.md) |
| Diagnostics / Investigate | (1) Cupped, crinkled leaves + destroyed florets -> eriophyid mites (*Phyllocoptes* spp.) overwintering under bud scales (burn/remove prunings); (2) Wilting young shoots with entry hole -> shoot borer moth (*Achatodes zeae*) vs. crown/root tunneling with large adults on flowers -> elder borer beetle (*Desmocerus palliatus*); (3) Soft/dropping early fruit -> SWD salt-float check (`1 tbsp salt / 1 cup warm water`); (4) Drought leaf scorch vs. *Verticillium* |
| Harvest & Postharvest | Clip whole fully deep-purple cymes in cool morning air, chill <= 4 h, freeze clusters intact within 5 days, and strip frozen berries cleanly from pedicels; boil berries >= 10 min before consuming; dehydrate clean fruit at 135 °F (6–8 h) and label "rehydrate and cook before eating"; freeze syrup/juice instead of canning |
| Safety / Toxins / Lookalikes | Raw leaves, stems, roots, bark, unripe green berries, and seeds harbor cyanogenic glycosides (stems ~37 ug CN- eq/g, green fruit ~26 ug/g in *S. canadensis*); strain seeds/stems and cook thoroughly; never use *S. racemosa* (red berries); never water-bath can low-acid (`pH >= 4.6`) syrup or elderflower infusions |
| Sources & Gaps | [Source inspection](../sources/elderberry-research.md) tracks *S. canadensis* vs. *S. nigra* splits, pH disagreement, primocane coppicing trials, and unassessed botanical/pressurized-canning validation |

Verified thermal time-temperature pasteurization curves across *S. canadensis* vs. *S. nigra* lectins/RIPs, validated pressure-canning schedules for elderberry fruit, and multi-year *S. nigra* coppice recovery data outside ornamentals remain outside this initial scope. No supplied field report is attached.

[^grin-canadensis]: [USDA-ARS GRIN-Global — Sambucus canadensis L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32983).
[^grin-nigra]: [USDA-ARS GRIN-Global — Sambucus nigra L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32994).
[^mu-elderberry]: [University of Missouri Center for Agroforestry — Growing and Marketing Elderberries in Missouri (AF1016)](https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1017.pdf).
[^rutgers-elderberry]: [Rutgers Cooperative Extension — Elderberry: A Potential Niche Crop for New Jersey Growers (FS1372)](https://extension.rutgers.edu/fs1372).
[^psu-elderberry]: [Penn State Extension — Elderberry in the Garden and the Kitchen](https://extension.psu.edu/elderberry-in-the-garden-and-the-kitchen).
[^wvu-elderberry]: [West Virginia University Extension — Elderberry](https://extension.wvu.edu/agriculture/horticulture/elderberry).
[^rhs-elderberry]: [RHS — How to grow Sambucus](https://www.rhs.org.uk/plants/sambucus/growing-guide).
[^appenteng-cng]: [Appenteng et al. (2021) — Cyanogenic Glycoside Analysis in American Elderberry](https://pmc.ncbi.nlm.nih.gov/articles/PMC7961730/).
[^umn-foodsafety]: [UMN Extension — Elderberries the safe way](https://extension.umn.edu/about/our-stories/news/cottage-food-connection/elderberries-the-safe-way).
[^umaine-syrup]: [University of Maine Cooperative Extension — How to Make and Preserve Elderberry Syrup Safely](https://extension.umaine.edu/food-health/2025/02/20/how-to-make-and-preserve-elderberry-syrup-safely/).
[^dominguez-bioactives]: [Dominguez et al. (2021) — Potential Use of Elderberry (Sambucus nigra L.) as Natural Colorant and Antioxidant](https://pmc.ncbi.nlm.nih.gov/articles/PMC8621476/).

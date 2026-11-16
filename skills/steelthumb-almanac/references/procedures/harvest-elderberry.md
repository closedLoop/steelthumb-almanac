---
type: Procedure
title: 'Prune, strip, and safely process elderberry'
description: 'Choose between 1st/2nd-year selective cane thinning (including S. nigra) and primocane ground coppicing, separate mite vs. borer/SWD injury, freeze cymes to destem cleanly, boil >= 10 minutes, and prevent unsafe low-acid home canning.'
status: draft
sources:
- id: mu-elderberry
  title: 'University of Missouri Center for Agroforestry — Growing and Marketing Elderberries in Missouri (AF1016)'
  resource: https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1017.pdf
- id: rutgers-elderberry
  title: 'Rutgers Cooperative Extension — Elderberry: A Potential Niche Crop for New Jersey Growers (FS1372)'
  resource: https://extension.rutgers.edu/fs1372
- id: wvu-elderberry
  title: 'West Virginia University Extension — Elderberry'
  resource: https://extension.wvu.edu/agriculture/horticulture/elderberry
- id: rhs-elderberry
  title: 'RHS — How to grow Sambucus'
  resource: https://www.rhs.org.uk/plants/sambucus/growing-guide
- id: appenteng-cng
  title: 'Appenteng et al. (2021) — Cyanogenic Glycoside Analysis in American Elderberry'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7961730/
- id: psu-elderberry
  title: 'Penn State Extension — Elderberry in the Garden and the Kitchen'
  resource: https://extension.psu.edu/elderberry-in-the-garden-and-the-kitchen
- id: umn-foodsafety
  title: 'UMN Extension — Elderberries the safe way'
  resource: https://extension.umn.edu/about/our-stories/news/cottage-food-connection/elderberries-the-safe-way
- id: umaine-syrup
  title: 'University of Maine Cooperative Extension — How to Make and Preserve Elderberry Syrup Safely'
  resource: https://extension.umaine.edu/food-health/2025/02/20/how-to-make-and-preserve-elderberry-syrup-safely/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: prune-selective-vs-coppice
    kind: recommendation
    statement: 'Prune in January or early February before budbreak using selective thinning—removing dead/damaged canes and 3-year+ old wood to leave roughly 6 to 10 balanced 1-, 2-, and 3-year canes per bush (highest-quality fruit forms on 2nd-year wood, required for European S. nigra)—or cut proven primocane-fruiting American cultivars such as Bob Gordon completely to the ground each winter to concentrate uniform ripening on current-season shoots and remove overwintering pests.'
    quantity:
      property: target_canes_per_selective_bush
      min: 6
      max: 10
      unit: count
    applicability:
      conditions: 'Match selective 1st/2nd-year renewal to S. nigra and Wyldewood-type shrubs; reserve winter ground coppicing for proven primocane S. canadensis blocks.'
    evidence:
    - source_id: rutgers-elderberry
      relation: supports
      locator: 'Pruning (2nd-year wood quality and 6-10 canes per plant)'
    - source_id: mu-elderberry
      relation: supports
      locator: 'Pages 4-5 — Selective vs. winter ground coppicing trade-offs and S. nigra exclusion'
    - source_id: wvu-elderberry
      relation: supports
      locator: 'Cultivars — Bob Gordon primocane coppicing'
    - source_id: rhs-elderberry
      relation: supports
      locator: 'Pruning and Training (hard pruning ornamental/foliage response)'
  - id: investigate
    kind: recommendation
    statement: 'Distinguish key elderberry pests by symptom before acting: cupped, crinkled foliage with blasted florets points to microscopic eriophyid mites (Phyllocoptes spp.) overwintering under bud scales (collect and burn winter prunings); wilted spring lateral shoots with entry holes point to elder shoot borer moth (Achatodes zeae), whereas base tunneling by plump multi-year grubs and beetles feeding on flowers marks the elder borer beetle (Desmocerus palliatus); soft prematurely dropping berries require a warm salt-water check (1 tbsp salt in 1 cup warm water) for Spotted Wing Drosophila (Drosophila suzukii) larvae; drought causes shriveled brown-edged leaf drop versus vascular Verticillium wilt.'
    applicability:
      conditions: 'Field scouting from spring budbreak through August-September cyme harvest.'
    evidence:
    - source_id: mu-elderberry
      relation: supports
      locator: 'Pages 5-7 — Eriophyid mites (Phyllocoptes), SWD, and sanitation burning'
    - source_id: rutgers-elderberry
      relation: supports
      locator: 'Pests — SWD salt test, Desmocerus palliatus, and Achatodes zeae'
    - source_id: wvu-elderberry
      relation: supports
      locator: 'Insect Management — Mites, cane borer hole, and borer beetle'
    - source_id: rhs-elderberry
      relation: supports
      locator: 'Ongoing Care (water stress) and Problems (Verticillium wilt)'
  - id: cyme-harvest-freeze-destem
    kind: recommendation
    statement: 'Clip entire fully colored, deep-purple cymes in cool morning weather (after dew dries), chill within 4 hours, and freeze clusters within 5 days so ripe berries can be stripped cleanly from stems without tearing skins—while sorting out and discarding all pedicels, leaves, and green/unripe berries that hold the highest cyanogenic glycoside levels.'
    quantity:
      property: maximum_pre_cooling_delay
      value: 4
      unit: h
    applicability:
      conditions: 'Harvesting berries for culinary/processing safety (elderflowers harvested separately as fully open, unbrowned creamy-white cymes without rinsing).'
    evidence:
    - source_id: rutgers-elderberry
      relation: supports
      locator: 'Harvest (clip cymes, freeze to strip cleanly, chill <= 4 h, freeze <= 5 d)'
    - source_id: appenteng-cng
      relation: supports
      locator: 'Stems and green berries carry highest cyanogenic potential; exclude cleanly'
    - source_id: psu-elderberry
      relation: supports
      locator: 'Elderberry in the Kitchen (morning flower and fruit harvest)'
  - id: thermal-cook-and-storage
    kind: recommendation
    statement: 'Before consuming, boil clean, stem-free berries for at least 10 minutes (straining seeds whenever feasible, and cooking dehydrated berries after rehydration, as drying at 135 degF for 6 to 8 hours alone does not replace wet thermal cooking), and preserve cooked syrup or juice by refrigeration (up to 2 weeks) or freezing (6 to 8 months) rather than home water-bath or pressure canning.'
    quantity:
      property: dehydration_temperature
      value: 135
      unit: degF
    applicability:
      conditions: 'Kitchen and cottage-food processing of harvested or dried elderberries; never bottle unacidified elderberry syrup or elderflower syrup at room temperature.'
    evidence:
    - source_id: umn-foodsafety
      relation: supports
      locator: 'Preparation, Cooking >= 10 min, Dehydrating 135 degF (6-8 h) + rehydrate-cook warning, Canning > 4.6 pH'
    - source_id: umaine-syrup
      relation: supports
      locator: 'Boil/simmer syrup; store refrigerated <= 2 wk or freeze 6-8 mo; do not can'
    - source_id: psu-elderberry
      relation: supports
      locator: 'No water-bath or pressure canning for low-acid fruit or elderflower syrup'
  relations:
  - predicate: applies_to
    target: /crops/elderberry.md
---

# Prune, strip, and safely process elderberry

Manage [elderberry](../crops/elderberry.md) fruiting wood by species/cultivar group, collect and destroy infested winter prunings, freeze cymes to strip toxic stems and unripe berries cleanly, and heat-treat all fruit before intake without home canning low-acid syrups.

## Dormant selective thinning vs. primocane coppicing

<a id="prune-selective-vs-coppice"></a>
Prune in January or early February before budbreak using selective thinning—removing dead/damaged canes and 3-year+ old wood to leave roughly 6 to 10 balanced 1-, 2-, and 3-year canes per bush (highest-quality fruit forms on 2nd-year wood, required for European *S. nigra*)[^rutgers-elderberry][^mu-elderberry]—or cut proven primocane-fruiting American cultivars such as `Bob Gordon` completely to the ground each winter to concentrate uniform ripening on current-season shoots and remove overwintering pests.[^mu-elderberry][^wvu-elderberry][^rhs-elderberry]

## Scouting and symptom diagnostics

<a id="investigate"></a>
Distinguish key elderberry pests by symptom before acting: cupped, crinkled foliage with blasted florets points to microscopic eriophyid mites (*Phyllocoptes* spp.) overwintering under bud scales (collect and burn winter prunings);[^mu-elderberry][^wvu-elderberry] wilted spring lateral shoots with entry holes point to elder shoot borer moth (*Achatodes zeae*), whereas base tunneling by plump multi-year grubs and beetles feeding on flowers marks the elder borer beetle (*Desmocerus palliatus*);[^rutgers-elderberry][^wvu-elderberry] soft prematurely dropping berries require a warm salt-water check (1 tbsp salt in 1 cup warm water) for Spotted Wing Drosophila (*Drosophila suzukii*) larvae;[^rutgers-elderberry][^mu-elderberry] drought causes shriveled brown-edged leaf drop versus vascular *Verticillium* wilt.[^rhs-elderberry]

## Harvest, freezing-strip destemming, and stem/green-fruit exclusion

<a id="cyme-harvest-freeze-destem"></a>
Clip entire fully colored, deep-purple cymes in cool morning weather (after dew dries),[^psu-elderberry] chill within 4 hours, and freeze clusters within 5 days so ripe berries can be stripped cleanly from stems without tearing skins[^rutgers-elderberry]—while sorting out and discarding all pedicels, leaves, and green/unripe berries that hold the highest cyanogenic glycoside levels.[^appenteng-cng]

## Thermal cooking and low-acid preservation safety

<a id="thermal-cook-and-storage"></a>
Before consuming, boil clean, stem-free berries for at least 10 minutes (straining seeds whenever feasible, and cooking dehydrated berries after rehydration, as drying at 135 °F for 6 to 8 hours alone does not replace wet thermal cooking),[^umn-foodsafety] and preserve cooked syrup or juice by refrigeration (up to 2 weeks) or freezing (6 to 8 months) rather than home water-bath or pressure canning.[^umaine-syrup][^psu-elderberry] (Tested acidified recipes such as validated Ball elderberry jelly are the narrow exception for boiling-water canning.[^umn-foodsafety])

[^mu-elderberry]: [University of Missouri Center for Agroforestry — Growing and Marketing Elderberries in Missouri (AF1016)](https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1017.pdf).
[^rutgers-elderberry]: [Rutgers Cooperative Extension — Elderberry: A Potential Niche Crop for New Jersey Growers (FS1372)](https://extension.rutgers.edu/fs1372).
[^wvu-elderberry]: [West Virginia University Extension — Elderberry](https://extension.wvu.edu/agriculture/horticulture/elderberry).
[^rhs-elderberry]: [RHS — How to grow Sambucus](https://www.rhs.org.uk/plants/sambucus/growing-guide).
[^appenteng-cng]: [Appenteng et al. (2021) — Cyanogenic Glycoside Analysis in American Elderberry](https://pmc.ncbi.nlm.nih.gov/articles/PMC7961730/).
[^psu-elderberry]: [Penn State Extension — Elderberry in the Garden and the Kitchen](https://extension.psu.edu/elderberry-in-the-garden-and-the-kitchen).
[^umn-foodsafety]: [UMN Extension — Elderberries the safe way](https://extension.umn.edu/about/our-stories/news/cottage-food-connection/elderberries-the-safe-way).
[^umaine-syrup]: [University of Maine Cooperative Extension — How to Make and Preserve Elderberry Syrup Safely](https://extension.umaine.edu/food-health/2025/02/20/how-to-make-and-preserve-elderberry-syrup-safely/).

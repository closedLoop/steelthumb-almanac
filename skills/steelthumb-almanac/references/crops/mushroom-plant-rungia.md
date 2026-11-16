---
title: Mushroom plant (Rungia klossii)
type: Crop
status: draft
description: Herbaceous perennial leafy vegetable in Acanthaceae from Papua New Guinea whose crisp glossy leaves taste mildly of button mushrooms; not a fungus.
scientific_name: Rungia klossii
family: Acanthaceae
category: aquatic-and-specialty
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
- id: anu_bourke
  title: 'Food and Agriculture in Papua New Guinea, Chapter 4: Crop altitudes'
  author: R. M. Bourke & T. Harwood (eds.), ANU Press
  year: 2009
  type: academic-book-chapter
  resource: 'https://press-files.anu.edu.au/downloads/press/n2540/html/ch04.xhtml?referer=&page=11'
- id: fao_png
  title: Ten thousand years of gardening in Papua New Guinea
  author: FAO in Papua New Guinea
  year: 2023
  type: extension-feature
  resource: 'https://www.fao.org/papua-new-guinea/resources/feature-stories/detail/ten-thousand-years-of-gardening/en'
- id: rhs_rungia
  title: Rungia klossii plant details
  author: Royal Horticultural Society (RHS)
  year: 2024
  type: horticultural-database
  resource: 'https://www.rhs.org.uk/plants/367605/rungia-klossii/details'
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
  claims:
  - id: claim-rungia-is-acanthaceae-plant
    kind: descriptive
    statement: 'Rungia klossii is a flowering herbaceous perennial dicot in Acanthaceae native to New Guinea, not a mushroom or fungus; its common name comes solely from the mild button-mushroom aroma and taste of its crisp leaves.'
    evidence:
    - source_id: prosea_rungia
      relation: supports
      locator: Taxonomy & Uses
    - source_id: nparks_rungia
      relation: supports
      locator: Classifications & Ethnobotany
    - source_id: green_harvest
      relation: supports
      locator: Plant Description
  - id: claim-rungia-altitude-temp
    kind: descriptive
    statement: 'Rungia klossii is traditionally grown mainly between 950 and 2,000 m in Papua New Guinea highlands (extremes 0 to 2,760 m), performing best near 12 to 17 °C mean daytime temperature (tolerating 12 to 29 °C).'
    quantity:
      property: elevation_main_zone
      min: 950
      max: 2000
      unit: m
    evidence:
    - source_id: anu_bourke
      relation: supports
      locator: 'Ch. 4 altitudinal ranges: 950-2,700 m usual, 0-2,760 m extreme'
    - source_id: prosea_rungia
      relation: supports
      locator: 'Ecology: main 1200-2000 m, extreme 0-2700 m'
    - source_id: pfaf_rungia
      relation: supports
      locator: 'Cultivation details: 12-17 °C preferred, 12-29 °C tolerated'
  - id: claim-rungia-frost-disagreement
    kind: descriptive
    statement: 'Cold-survival guidance diverges regionally: Australian subtropical/temperate growers observe light frost survival with slight foliar damage, whereas UK RHS cultivation classifies it as tender (minimum above 5 °C, under glass).'
    evidence:
    - source_id: green_harvest
      relation: supports
      locator: 'Plant Description: light frost with slight damage'
    - source_id: rhs_rungia
      relation: contradicts
      locator: 'Hardiness / Details: tender above 5 °C'
    - source_id: fao_png
      relation: qualifies
      locator: Highland frost-zone gardens
  - id: claim-rungia-soil-ph-drainage
    kind: recommendation
    statement: 'Grow Rungia klossii in moist, humus-rich, fertile, well-drained loam and avoid waterlogging; aim for mildly acidic to near-neutral pH (5.5 to 6.2 optimum, 5.0 to 7.0 tolerated) in sheltered semi-shade to dappled sun.'
    quantity:
      property: soil_ph_optimal
      min: 5.5
      max: 6.2
      unit: pH
    evidence:
    - source_id: nparks_rungia
      relation: supports
      locator: 'Rootzone Tolerance: acidic moist well-drained loam; semi-shade'
    - source_id: pfaf_rungia
      relation: supports
      locator: 'Cultivation details: pH 5.5-6.2 preferred, 5-7 tolerated'
    - source_id: green_harvest
      relation: supports
      locator: 'Plant Description: dislikes waterlogging'
  - id: claim-rungia-yield-potential
    kind: descriptive
    statement: 'Established pure stands spaced at 50 x 50 cm (20,000 plants/ha) yield 1 to 2 kg of fresh leafy shoots per plant annually (20 to 40 t/ha/yr) over a 2-year productive cycle, with single 100 g fresh portions supplying 2.5 to 5 g protein and 272 mg calcium.'
    quantity:
      property: annual_yield_per_plant
      min: 1.0
      max: 2.0
      unit: kg/plant/year
    evidence:
    - source_id: prosea_rungia
      relation: supports
      locator: 'Properties & Agronomy: 1-2 kg/plant/yr, 20-40 t/ha/yr, 272 mg Ca/100 g'
    - source_id: pfaf_rungia
      relation: supports
      locator: Cultivation details & Edible Uses
---

# Mushroom plant (*Rungia klossii*)

<a id="claim-rungia-is-acanthaceae-plant"></a>
**Mushroom plant (*Rungia klossii* S.Moore) is a flowering herbaceous dicotyledonous plant in the family Acanthaceae — NOT a fungus or true mushroom**[^prosea_rungia][^nparks_rungia]. Domesticated in the highlands of Papua New Guinea and Western New Guinea (where it is known locally as *kenkaba*, *tani*, *moku*, *hefi*, or *shombay*), it earns its English common name solely because crisp raw and cooked dark green leaves carry a mild button-mushroom aroma and umami finish[^prosea_rungia][^green_harvest][^pmc_ehg].

The compact, opposite-leaved evergreen perennial forms a dense branching mound `0.5–0.8 m` tall (`up to ~1.0 m` in sheltered glasshouses) with small two-lipped white, pale purple, or blue flowers in terminal spikes[^prosea_rungia][^nparks_rungia][^rhs_rungia]. It thrives in rich, moist, organic-matter-amended beds rather than fungal spawn blocks or sterile substrate bags.

## Quick reference

| Facet | Verified Guidance & Operational Boundary |
| --- | --- |
| **Material / Biology** | *Rungia klossii* S.Moore (`Acanthaceae`); leafy flowering herbaceous perennial (`0.5–0.8 m`), NOT a mushroom; high-calcium (`272 mg/100 g`), vitamin C, beta-carotene, iron, and `2.5–5 g/100 g` protein green[^prosea_rungia][^nparks_rungia][^green_harvest]. |
| **Site / Soil / pH** | Moist, fertile, well-drained humus loam — **dislikes waterlogging**[^nparks_rungia][^green_harvest]. Light: bright semi-shade produces larger, softer leaves; full sun tolerated in cool/humid summers with smaller, crisper leaves[^nparks_rungia][^green_harvest]. Soil pH: `5.5–6.2` preferred (`5.0–7.0` tolerated)[^pfaf_rungia]; NParks stresses acidic low-pH loams while RHS reports broad acid–alkaline adaptability under free drainage[^nparks_rungia][^rhs_rungia]. |
| **Temperature / Altitude** | PNG main band `950–2,000 m` (`0–2,760 m` extreme)[^anu_bourke][^prosea_rungia]; preferred annual daytime `12–17 °C` (`12–29 °C` tolerated)[^pfaf_rungia]. Frost boundary diverges by climate: Australian gardens report survival of light frost with minor leaf damage (`green_harvest`), whereas UK RHS rates it tender (`>5 °C`, frost-free overwintering)[^rhs_rungia]. |
| **Planting / Propagules** | Vegetative soft to semi-hardwood stem cuttings (`15–20 cm`, stripping lower leaves and burying bottom half of nodes)[^prosea_rungia][^green_harvest] or `~25 cm` node-rooted clumps[^pfaf_rungia]. Space `50 × 50 cm` single stations (`20,000 plants/ha`) or `3–4` cuttings per hole at `60 cm` spacing[^prosea_rungia][^green_harvest]. No formal named cultivars or maintained ex situ breeding lines[^prosea_rungia]. |
| **Care / Mulching / Sanitation** | Clean weeding during the first slow months of establishment; mulch generously (coffee pulp mulch notably boosts yields in PNG trials)[^prosea_rungia]. Pinch growing shoot tips regularly to sustain low, bushy branching[^green_harvest][^pfaf_rungia]. |
| **Diagnostics / Investigate** | **Waterlogged soft basal stem/crown rot** (soggy heavy bed -> halt excess water, raise drainage, take clean upper tip cuttings); **ragged chewing + slime trails** on shaded lower leaves (slugs/snails in damp mulch vs PNG field reports noting few serious crop pests); **scorched/curled compact leaves** vs **sprawling pale shoots** (excess afternoon sun/heat vs unpinched deep shade)[^prosea_rungia][^green_harvest]. |
| **Harvest & Preparation** | First pluck at `2–4 months`, taking young shoot tips (`2–3` leaves, `~0.8 g/tip`) every `1–2 months` for `~2 years` (`1–2 kg/plant/yr`; `20–40 t/ha/yr`)[^prosea_rungia][^pfaf_rungia]. Shelf life is only `2–3 days` fresh[^pfaf_rungia]. Eat raw in salads (wash low-growing leaves thoroughly in potable water) or add at the end of soups/stews/stir-fries (heat intensifies mushroom notes; late addition preserves vitamin C)[^green_harvest][^pfaf_rungia]. |
| **Safety / Lookalikes** | No intrinsic botanical toxins recorded (`pfaf_rungia`); primary kitchen risk is **soil-splash/slug contamination** on low-canopy raw foliage and **nomenclature confusion** with wild fungi (verify leafy opposite Acanthaceae stem morphology, never forage wild fungi under the name "mushroom plant"). |
| **Sources / Gaps** | See [Rungia research dossier](../sources/mushroom-plant-rungia-research.md). Major gaps: named cultivar performance trials, quantitative indoor LED PPFD curves, and greenhouse pest thresholds beyond subsistence PNG gardens. |

## Core biology & ecological bounds

<a id="claim-rungia-altitude-temp"></a>
In Papua New Guinea, *Rungia klossii* is a quintessential highland leafy *kumu* grown in kitchen gardens, sweet-potato (*Ipomoea batatas*) mounds, and highland pitpit (*Setaria palmifolia*) mixed plots primarily between `950 m` and `2,000 m` (extending up to `2,700–2,760 m` though uncommon above `2,300 m`, and increasingly cultivated in lowland coastal pockets down to sea level)[^prosea_rungia][^anu_bourke][^fao_png]. Ecocrop data synthesized in PFAF place its preferred mean daytime window at `12–17 °C` with tolerance across `12–29 °C` and `800–1,200 mm` annual rainfall (`500–2,000 mm` range)[^pfaf_rungia].

<a id="claim-rungia-frost-disagreement"></a>
Cold tolerance must be framed by overwintering conditions rather than blanket hardiness. Traditional PNG highland cultivation spans frost-prone elevations above `2,000 m`[^anu_bourke][^fao_png], and Australian nursery guidance reports survival through **light frosts** with only slight foliar burn[^green_harvest]. By contrast, UK temperate conservatory practice (`rhs_rungia`) classifies *Rungia klossii* as tender (`minimum >5 °C`), requiring heated glasshouse or indoor window protection through sustained freezing winters[^rhs_rungia].

<a id="claim-rungia-soil-ph-drainage"></a>
Across all agronomic reports, free rootzone drainage paired with reliable surface moisture is decisive: *Rungia klossii* favors fertile, humus-rich loams in bright partial shade (larger, softer leaves) or cool sun (smaller, crisper leaves) and tolerates `pH 5.5–6.2` (`5.0–7.0` acceptable), while **stagnant waterlogging rapidly compromises crowns**[^nparks_rungia][^pfaf_rungia][^green_harvest]. Singapore NParks also rates its humid-tropical semi-shade growth rate as "Fast," contrasting with PROSEA's observation of slow initial growth after cutting insertion before rapid post-plucking recovery[^nparks_rungia][^prosea_rungia].

<a id="claim-rungia-yield-potential"></a>
Once established from cuttings, pure stands spaced at `50 × 50 cm` (`20,000 plants/ha`) yield `1–2 kg/plant/yr` (`20–40 t/ha/yr`) of tender shoots across roughly `2 years` before replanting[^prosea_rungia][^pfaf_rungia]. Each `100 g` fresh leaf portion delivers approximately `87.9 g` water, `2.5–5 g` protein (reported higher on a fresh-weight comparison than common culinary button mushrooms), `272 mg` calcium, `138 kJ` energy, plus notable iron, beta-carotene, and vitamin C[^prosea_rungia][^nparks_rungia][^green_harvest][^pfaf_rungia].

## Procedures & supporting documents

- **Propagation & bed establishment**: [Establishing Mushroom plant (Rungia klossii)](../procedures/establish-mushroom-plant-rungia.md) — site shade tuning, soil pH/drainage preparation, stem cutting selection, clustering vs `50 × 50 cm` pure-stand spacing, mulching, and slow-start weed control.
- **Harvest, diagnostics & culinary postharvest**: [Harvesting, diagnosing & preparing Mushroom plant (Rungia klossii)](../procedures/harvest-mushroom-plant-rungia.md) — `2–4 month` first harvest, tip-pinching intervals, raw vs cooked mushroom-flavor retention, `2–3 day` shelf-life handling, and symptom-level troubleshooting.
- **Evidence synthesis & bibliography**: [Rungia klossii source research](../sources/mushroom-plant-rungia-research.md).

[^prosea_rungia]: Pl@ntUse / PROSEA (2016), *Rungia klossii (PROSEA)*, https://plantuse.plantnet-project.org/en/Rungia_klossii_(PROSEA)
[^nparks_rungia]: Singapore National Parks Board (NParks) Flora&FaunaWeb (2024), *Rungia klossii S.Moore*, https://www.nparks.gov.sg/florafaunaweb/flora/8/0/8069
[^anu_bourke]: Bourke, R. M. & Harwood, T. (eds.) (2009), *Food and Agriculture in Papua New Guinea*, Ch. 4, ANU Press, https://press-files.anu.edu.au/downloads/press/n2540/html/ch04.xhtml?referer=&page=11
[^fao_png]: FAO in Papua New Guinea (2023), *Ten thousand years of gardening in Papua New Guinea*, https://www.fao.org/papua-new-guinea/resources/feature-stories/detail/ten-thousand-years-of-gardening/en
[^rhs_rungia]: Royal Horticultural Society (RHS) (2024), *Rungia klossii plant details*, https://www.rhs.org.uk/plants/367605/rungia-klossii/details
[^pfaf_rungia]: Plants For A Future (PFAF) (2024), *Rungia klossii — Mushroom Plant*, https://pfaf.org/user/Plant.aspx?LatinName=Rungia+klossii
[^green_harvest]: Green Harvest (2024), *Mushroom Plant Growing Information*, https://greenharvest.com.au/blogs/growing-information/mushroom-plant-growing-information
[^pmc_ehg]: Jorim, R. Y. et al. (2012), *An ethnobotanical survey of medicinal plants used in the eastern highlands of Papua New Guinea*, J. Ethnobiol. Ethnomed., https://pmc.ncbi.nlm.nih.gov/articles/PMC3549922/

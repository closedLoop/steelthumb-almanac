---
type: Crop
title: 'Monk Fruit'
description: 'Dioecious perennial subtropical mountain Cucurbitaceae vine (Siraitia grosvenorii) grown on humid misty acidic slopes (pH 5.5), requiring manual pollination at full anthesis and 70-85 DAP harvest plus controlled drying for mogroside V retention.'
status: draft
sources:
  - id: grin_siraitia
    title: 'USDA-ARS GRIN-Global: Siraitia grosvenorii (Momordica grosvenorii)'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24526'
  - id: fmr_ma_fang_2024
    title: 'Ma & Fang (2024): Siraitia grosvenorii Agronomy, Climate, and Bioactives (Food Materials Research)'
    resource: 'https://www.maxapress.com/data/article/fmr/preview/pdf/fmr-0024-0019.pdf'
  - id: pmc_shivani_2021
    title: 'Shivani et al. (2021): Phenology, Manual Pollination, Germination, and Mogroside-V Dynamics (PMC7973523)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7973523/'
  - id: pmc_ma_2024_greenhouse
    title: 'Ma et al. (2024): Greenhouse Germination, Climate, and Paintbrush Pollination of Monk Fruit (PMC10986896)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10986896/'
  - id: pmc_li_2026_drying
    title: 'Li et al. (2026): Controlled Drying Temperature and Enzymatic Boundaries in Monk Fruit (PMC12841080)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12841080/'
  - id: pmc_hong_2022_drying
    title: 'Hong et al. (2022): Drying Methods and Mogroside/Color Stability in S. grosvenorii (PMC9108421)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9108421/'
  - id: gbpuat_pandey_2019
    title: 'Pandey & Chauhan (2019): Mogroside Sweetness Benchmarks in Siraitia grosvenorii'
    resource: 'https://www.gbpuat.res.in/uploads/archive/17.3.1.pdf'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  category: herb-spice-flower
  taxon: 'Siraitia grosvenorii (Swingle) C. Jeffrey ex A. M. Lu & Zhi Y. Zhang'
  claims:
    - id: monk-fruit-taxonomy-and-habit
      kind: descriptive
      statement: 'Monk fruit (Siraitia grosvenorii, syn. Momordica grosvenorii, Cucurbitaceae) is a dioecious herbaceous perennial climber stretching 3-5 m (up to 15 m wild) from a 10-20 cm subterranean napiform tuber, grown for triterpene glycoside sweeteners led by mogroside V (~300-425x sucrose sweetness).'
      quantity:
        property: purified_extract_sweetness_vs_sucrose
        unit: x_sucrose
        min: 300
        max: 425
        basis: 'Monk fruit extract ~300x vs 5% sucrose; purified mogroside V ~425x (siamenoside I 563x)'
      applicability:
        conditions: 'Requires separate male and female vines grown together or paired by hand-transferred pollen.'
      evidence:
        - source_id: grin_siraitia
          relation: supports
          locator: 'GRIN taxon 24526 synonymy (Momordica grosvenorii / Siraitia grosvenorii)'
        - source_id: pmc_shivani_2021
          relation: supports
          locator: 'Dioecious 3-5 m vine habit and 10-20 cm storage tuber'
        - source_id: gbpuat_pandey_2019
          relation: supports
          locator: 'Relative sweetness of extract (~300x) and purified mogroside V (425x)'
    - id: monk-fruit-mountain-humidity-and-ph
      kind: recommendation
      statement: 'Site vines in mild misty humid mountain climates (15-30 C, RH >=75%, 1500-2000 mm rainfall, 6-7 h/day filtered or short sunshine, or 18-32 C / ~75% RH greenhouses) on loose humus-rich acidic soil between pH 4.0 and 6.5 (target pH ~5.5, avoiding pH <4.0 which elevates cadmium uptake and oxidative stress).'
      quantity:
        property: soil_ph
        unit: pH
        min: 4.0
        max: 6.5
        basis: 'Acidic mountain soil tolerance (~5.5 optimal); <4.0 triggers Cd accumulation'
      applicability:
        conditions: 'Lowland scorching sun, dry arid air (<60% RH), waterlogged clay, or alkaline soil severely limit set and vigor.'
      evidence:
        - source_id: fmr_ma_fang_2024
          relation: supports
          locator: '50-800 m elevation, 15-30 C, >=75% RH, 6-7 h sun, pH 4.0-6.5 (5.5), and <4.0 Cd alert'
        - source_id: pmc_ma_2024_greenhouse
          relation: supports
          locator: 'Greenhouse 18-32 C and ~75% relative humidity climate maintenance'
    - id: monk-fruit-germination-priming
      kind: recommendation
      statement: 'Break hard-seed dormancy before sowing by hydropriming healthy seeds at 40 C for 24 hours (reaching ~77% emergence in ~12 days, whereas extending soaking to 72 hours drops germination to ~50%) or scarifying/peeling the seed coat and surface-sterilizing with 10% bleach for 2 minutes under controlled greenhouse conditions.'
      quantity:
        property: seed_hydropriming_temperature
        unit: C
        value: 40
        basis: '24-hour warm water soak achieving 77.33% germination vs control or over-soaking'
      applicability:
        conditions: 'Sexual seed yields roughly mixed male/female seedlings; keep vigorous female lines alongside pollen-bearing males.'
      evidence:
        - source_id: pmc_shivani_2021
          relation: supports
          locator: '40 C 24 h hydropriming (77.33%, 12 d) vs 72 h drop (49.78%)'
        - source_id: pmc_ma_2024_greenhouse
          relation: supports
          locator: 'Seed-coat removal and 2-minute 10% bleach sterilization protocol'
    - id: monk-fruit-mandatory-manual-pollination
      kind: recommendation
      statement: 'Hand-pollinate every receptive Stage III open female flower manually because open-air natural pollination fails (~0% fruit set where nectarless female flowers and sticky pollen deter insects); transfer fresh pollen via fine paintbrush during the 2-day female floral life (documented early morning at flower opening in greenhouse protocols).'
      quantity:
        property: female_flower_receptive_lifespan
        unit: day
        value: 2
        basis: 'Short receptive window peaking at fully open Stage III anthesis'
      applicability:
        conditions: 'Requires daily flower monitoring throughout bloom; field anecdotes also cite afternoon timing in wet morning climates (unresolved regional comparison).'
      evidence:
        - source_id: pmc_shivani_2021
          relation: supports
          locator: '0% unassisted natural set, nectarless female flowers, sticky pollen, Stage III 2-day window'
        - source_id: pmc_ma_2024_greenhouse
          relation: supports
          locator: 'Morning paintbrush transfer at flower opening in greenhouse'
    - id: monk-fruit-dap-harvest-and-drying
      kind: recommendation
      statement: 'Tag pollination dates on each gourd and harvest at 70-85 days after pollination (DAP, ~80 DAP optimum) when bitter precursor mogroside IIE gives way to sweet mogroside V, then dry ~74.5% fresh moisture gourds promptly via controlled ~70 C hot air (96 hours) to <=15% storage moisture rather than >90 C traditional scorching.'
      quantity:
        property: harvest_maturity_dap
        unit: day
        min: 70
        max: 85
        basis: 'Days after hand pollination for sharp mogroside-V peak accumulation (~80 DAP benchmark)'
      applicability:
        conditions: 'Enzymatic mogroside activity stops above 40-50 C while traditional 45-70 C 6-8 d or >90 C kilns degrade color/sweetness differently.'
      evidence:
        - source_id: pmc_shivani_2021
          relation: supports
          locator: '70-80+ DAP mogroside-V accumulation curve (0.69% DW at 80 DAP)'
        - source_id: pmc_li_2026_drying
          relation: supports
          locator: '80 DAP ~74.5% fresh -> ~15% target moisture, 70 C x 96 h vs >90 C scorching and 40-50 C enzyme bounds'
        - source_id: pmc_hong_2022_drying
          relation: qualifies
          locator: '45-70 C x 6-8 d traditional hot-air browning and MV loss vs vacuum/freeze drying'
        - source_id: fmr_ma_fang_2024
          relation: supports
          locator: 'Shift from bitter MIIE in unripe fruits to sweet MV in mature gourds'
---

# Monk Fruit

<a id="monk-fruit-taxonomy-and-habit"></a>**Monk fruit** (*Siraitia grosvenorii*, historically *Momordica grosvenorii*, family Cucurbitaceae) is a subtropical dioecious perennial vine (*luo han guo*) native to misty limestone hills in southern China, regrowing annually from a 10-20 cm subterranean napiform storage tuber to 3-5 m (up to 15 m in wild forest edges)[^grin_siraitia][^pmc_shivani_2021][^fmr_ma_fang_2024]. Unlike sucrose-storing grasses or root crops, its sweetness comes from heat-stable cucurbitane triterpene glycosides dominated by **mogroside V**—yielding commercial extracts roughly **300 times sweeter than sucrose** (and **425x** for purified mogroside V, **563x** for siamenoside I) with virtually zero fermentable glycemic sugar[^gbpuat_pandey_2019][^fmr_ma_fang_2024].

See linked protocols for [Establishing and Hand-Pollinating Monk Fruit Vines](../procedures/establish-monk-fruit.md) and [DAP-Timed Harvesting and Controlled Kiln Drying of Monk Fruit](../procedures/harvest-monk-fruit.md), plus the source evaluation in [Monk Fruit Research Notes](../sources/monk-fruit-research.md).

## Quick Reference

| Topic | Operational Guidance | Key Constraints / Evidence |
| --- | --- | --- |
| **Material** | Dioecious perennial Cucurbitaceae climber (*S. grosvenorii*) with separate male & female plants[^grin_siraitia][^pmc_shivani_2021] | Seedlings segregate both sexes; keep flowering males for pollen transfer or pair clonal tubers/cuttings[^pmc_shivani_2021] |
| **Climate / Soil / pH** | Misty subtropical hills (**15-30 C**, **RH >=75%**, **1500-2000 mm** rain, **6-7 h/day** short sun) or **18-32 C / ~75% RH** greenhouse; loose humus/limestone soil **pH 4.0-6.5 (target 5.5)**[^fmr_ma_fang_2024][^pmc_ma_2024_greenhouse] | Below **pH 4.0** increases toxic **cadmium** accumulation and root stress; dry hot lowland air (>32 C / low RH) stalls set[^fmr_ma_fang_2024] |
| **Seed & Propagation** | Hydroprime seeds at **40 C for 24 h** (~77.3% germination in 12 d) or peel coats & sterilize 2 min in 10% bleach[^pmc_shivani_2021][^pmc_ma_2024_greenhouse] | Avoid 72 h warm soak (drops germination below 50%); train climbing stems on vertical/overhead trellises[^pmc_shivani_2021][^pmc_ma_2024_greenhouse] |
| **Pollination (Critical)** | **Manual pollination mandatory:** transfer sticky pollen to receptive **Stage III** open female flowers using a fine brush during the **2-day floral window**[^pmc_shivani_2021][^pmc_ma_2024_greenhouse] | Open-air unassisted pollination yielded **0% set** in trials; greenhouse trials pollinate early morning at opening (while dry/afternoon schedules appear in some regional grower notes)[^pmc_shivani_2021][^pmc_ma_2024_greenhouse] |
| **Diagnostics** | Unfertilized yellowing/abscised fruitlets 2-5 d post-bloom confirm missed pollination rather than drought[^pmc_shivani_2021]; soil <pH 4.0 checks prevent stunted Cd toxicity[^fmr_ma_fang_2024] | Male flowers grow in axillary racemes, female flowers singly or in small 2-3 flower clusters with swollen inferior ovaries[^pmc_shivani_2021] |
| **Harvest & Drying** | Tag bloom date; harvest **70-85 DAP (~80 DAP peak)** when rind firmness & MV peak; dry fresh ~74.5% moisture fruits to **<=15% moisture**[^pmc_shivani_2021][^pmc_li_2026_drying] | Dry ~**70 C for 96 h** (modern hot air) vs slow **45-70 C x 6-8 d** browning; avoid **>90 C** kilns that scorch rinds and degrade flavor[^pmc_li_2026_drying][^pmc_hong_2022_drying] |
| **Safety / Palatability** | Unripe gourds (<60-70 DAP) carry bitter **mogroside IIE** rather than sweet MV[^fmr_ma_fang_2024]; fresh fruits spoil rapidly at ~74.5% moisture without Prompt enzymatic/thermal drying down to ~15%[^pmc_li_2026_drying] | Avoid acid soils <pH 4.0 in metal-contaminated beds due to cadmium bioaccumulation risk[^fmr_ma_fang_2024] |
| **Sources / Gaps** | USDA-ARS GRIN, *Food Materials Research* (2024), *Sci. Rep.* (PMC7973523), Canada greenhouse study (PMC10986896), *Foods* (PMC12841080), *Front. Nutr.* (PMC9108421) | Peer-reviewed morning vs anecdotal afternoon pollination diurnal curves, open-field commercial trellis spacing, and disease/root-knot control details |

## Microclimate, Soil Chemistry, and Dormancy Breaking

<a id="monk-fruit-mountain-humidity-and-ph"></a>Monk fruit resists conventional sunny dry-land gardening because its evolutionary niche lies on foggy, cool-night subtropical mountain slopes at 50-800 m elevation receiving filtered light (**6-7 hours/day sunshine**), **1500-2000 mm** rain, mild **15-30 C** temperatures, and **>=75% relative humidity**[^fmr_ma_fang_2024]. Outside humid southern Chinese valleys, experimental Canadian greenhouse cultivation reproduced good vine vigor at **18-32 C** and **~75% RH**[^pmc_ma_2024_greenhouse]. In root zones, vines favor loose humus-enriched sandy/loamy beds above limestone rock between **pH 4.0 and 6.5 (target pH ~5.5)**; soils testing under **pH 4.0** trigger oxidative root stress and excessive plant uptake of toxic soil **cadmium**[^fmr_ma_fang_2024].

<a id="monk-fruit-germination-priming"></a>Hard-coated seeds germinate poorly untreated. *Scientific Reports* trials demonstrated that soaking sound seeds in **40 C water for 24 hours** breaks dormancy cleanly, yielding **77.33% germination in 12 days**, whereas extending the warm soak to 72 hours slashes germination down to **49.78%** due to oxygen starvation or rot[^pmc_shivani_2021]. Alternatively, Canadian greenhouse researchers achieved clean indoor establishment by carefully removing outer seed coats and surface-sterilizing kernels in **10% household bleach for 2 minutes** prior to sowing in warm moist media[^pmc_ma_2024_greenhouse].

## Dioecious Habit and Mandatory Manual Pollination

<a id="monk-fruit-mandatory-manual-pollination"></a>Every commercial and garden grower must prepare for hand pollination from day one. In controlled trials in India, female flowers left completely unobstructed for natural insect or wind pollination set **0% fruit**, because female corollas produce no floral nectar rewards and male anthers release sticky, heavy pollen unsuited to wind transport[^pmc_shivani_2021]. Male vines produce axillary racemes of staminate flowers while female vines bear solitary or small clusters of flowers with distinctive swollen inferior ovaries; once female blossoms reach **fully open Stage III**, stigma receptivity lasts only **~2 days**[^pmc_shivani_2021].

Note a practical scheduling difference across reports: Ma et al.'s Canadian greenhouse protocol brushed pollen onto newly opened flowers **early in the morning with a fine paintbrush**[^pmc_ma_2024_greenhouse], matching peak pollen viability and stigma receptivity recorded at Stage III anthesis[^pmc_shivani_2021], whereas scattered field anecdotes elsewhere mention afternoon transfer once morning mountain fog clears—an unverified open-field timing nuance flagged cleanly as a research gap.

## DAP Maturity, Bitter-to-Sweet Biochemistry, and Kiln Drying

<a id="monk-fruit-dap-harvest-and-drying"></a>Do not harvest monk fruit purely by skin size: unfertilized or immature green fruits look large early while harboring intensely bitter precursor tri-glucosides (chiefly **mogroside IIE**), whereas enzymatic glycosylation into sweet **mogroside V** surges dramatically around **70-80 days after pollination (DAP)** (accumulating up to ~0.69-1.4% DW in ripe 70-85 DAP gourds)[^pmc_shivani_2021][^fmr_ma_fang_2024]. Tagging pollination dates with weatherproof ribbon is therefore critical.

Harvested ripe ~80 DAP gourds hold **~74.5% fresh water** and spoil rapidly if piled moist[^pmc_li_2026_drying]. Drying serves both to halt microbial mold at **~15% safe storage moisture** and to arrest metabolic enzyme drift—Key biosynthases deactivate above mild thresholds (*squalene epoxidase* <42 C, *epoxide hydrolase* ~40 C, UGTs 45-50 C)[^pmc_li_2026_drying]. While traditional wood/charcoal kilns running **45-70 C for 6-8 days** produce classic dark Maillard-browned dried gourds with slight mogroside degradation[^pmc_hong_2022_drying], uncontrolled baking above **>90 C scorches shells and destroys glycosides**; controlled **70 C hot-air drying for 96 hours** preserves phenolics, vitamin efficiency, and sweetness far more reliably[^pmc_li_2026_drying].

## References

[^grin_siraitia]: [USDA-ARS GRIN-Global Taxonomy Detail: Momordica grosvenorii (Siraitia grosvenorii)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24526)
[^fmr_ma_fang_2024]: [Ma & Fang (2024): Siraitia grosvenorii Bioactive Compounds and Cultivation Review (Food Materials Research)](https://www.maxapress.com/data/article/fmr/preview/pdf/fmr-0024-0019.pdf)
[^pmc_shivani_2021]: [Shivani et al. (2021): Phenology, Pollination Behavior, and Mogroside-V Dynamics of Monk Fruit (PMC7973523)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7973523/)
[^pmc_ma_2024_greenhouse]: [Ma et al. (2024): Cultivation and Greenhouse Manual Pollination of Monk Fruit (PMC10986896)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10986896/)
[^pmc_li_2026_drying]: [Li et al. (2026): Hot-Air Drying Quality and Enzymatic Stability in Siraitia grosvenorii (PMC12841080)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12841080/)
[^pmc_hong_2022_drying]: [Hong et al. (2022): Effects of Different Drying Methods on Monk Fruit Bioactives (PMC9108421)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9108421/)
[^gbpuat_pandey_2019]: [Pandey & Chauhan (2019): Mogroside Sweetness Properties in Siraitia grosvenorii](https://www.gbpuat.res.in/uploads/archive/17.3.1.pdf)

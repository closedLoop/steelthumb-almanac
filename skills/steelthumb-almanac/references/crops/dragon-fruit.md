---
type: Crop
title: 'Dragon Fruit (Pitaya): Selenicereus undatus, S. costaricensis, and S. megalanthus Cultivation, Supports, Nocturnal Pollination, and Harvest'
description: 'Evidence-backed cultivation overview for climbing epiphytic pitaya cacti covering cured cladode propagation, stout 5-6 ft concrete/wood umbrella posts, sharp drainage, nocturnal cross-pollination of self-incompatible lines, anthracnose/sunburn diagnostics, and non-climacteric harvest.'
status: draft
sources:
- id: grin_df_undatus
  title: 'Selenicereus undatus (Haw.) D. R. Hunt - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=490920'
- id: grin_df_megalanthus
  title: 'Selenicereus megalanthus (K. Schum. ex Vaupel) Moran - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=410976'
- id: nparks_df
  title: 'Selenicereus undatus (Haw.) D.R.Hunt - NParks Flora & Fauna Web'
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/1/4/1419'
- id: ctahr_fn9
  title: 'Pitaya (Dragon Fruit, Strawberry Pear) (UH-CTAHR F&N-9)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-9.pdf'
- id: ctahr_fn28
  title: 'Dragon Fruit: Postharvest Quality-Maintenance Guidelines (UH-CTAHR F&N-28)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-28.pdf'
- id: fshs_114264
  title: 'Harvest Maturity Affects Fruit Quality and Postharvest Behavior of Red-fleshed Pitaya Fruit (Proc. Fla. State Hort. Soc. 130:185-190)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/114264/109577'
- id: fshs_106060
  title: 'Postharvest Storage Temperature and Coating Effects on Fruit Quality of Red-fleshed Pitaya (Proc. Fla. State Hort. Soc. 129:190-194)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/106060/101712'
- id: fshs_86079
  title: 'Anthracnose of Pitahaya: A New Disease on a New Crop in South Florida (Proc. Fla. State Hort. Soc. 119:50-51)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/86079/82995'
- id: frontiers_df_2026
  title: 'Phenological and agronomic behavior of dragon fruit under concrete post training (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1901632/full'
- id: frontiers_med_2026
  title: 'Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: df-taxonomy-species-split
    kind: descriptive
    statement: 'Cultivated dragon fruit comprises climbing semi-epiphytic cacti historically classified under Hylocereus and now merged phylogenetically into Selenicereus: white-fleshed red-skinned S. undatus, red/purple-fleshed betalain-rich lines often cited as H. costaricensis / S. monacanthus (ORAC 7.6 vs. 3.0 in white pulp), and spiny yellow-peeled S. megalanthus.'
    applicability:
      conditions: 'Global cultivated pitaya germplasm'
    evidence:
    - source_id: grin_df_undatus
      relation: supports
      locator: 'Taxon #490920: Selenicereus undatus (syn. Hylocereus undatus)'
    - source_id: grin_df_megalanthus
      relation: supports
      locator: 'Taxon #410976: Selenicereus megalanthus'
    - source_id: fshs_106060
      relation: supports
      locator: 'Betalain ORAC comparison (7.6 vs. 3.0)'
    - source_id: nparks_df
      relation: supports
      locator: 'Botanical description of three-ribbed climbing cactus'
  - id: df-curing-cuttings
    kind: recommendation
    statement: 'Cure detached dragon fruit cladode cuttings (15-20 cm / 6-8 in in Hawaii extension practice or 30 cm / 12 in in Mediterranean field trials) in cool dry shade for 5-7 days to callus the slanted basal cut before setting into moist potting mix or soil.'
    applicability:
      conditions: 'Vegetative stem-cutting propagation'
    quantity:
      property: curing_duration
      unit: d
      min: 5
      max: 7
    evidence:
    - source_id: ctahr_fn9
      relation: supports
      locator: 'Propagation (6-8 in cuttings, 5-7 day dry shade curing)'
    - source_id: frontiers_df_2026
      relation: qualifies
      locator: 'Materials (30 cm rooted cuttings)'
  - id: df-post-support-structure
    kind: recommendation
    statement: 'Train climbing pitaya stems onto stout 5-6.5 ft permanent concrete or decay-resistant wooden umbrella posts (such as 2.0 m posts buried 0.5 m or 6x6 in x 78 in posts) topped with a wheel/crossbar ring rather than flimsy trellises, planting stems ~15 cm from the post on sharply drained mounds.'
    applicability:
      conditions: 'Field and perennial container-trellis cultivation'
    quantity:
      property: post_height_above_grade
      unit: ft
      min: 5
      max: 6.5
    evidence:
    - source_id: frontiers_df_2026
      relation: supports
      locator: '2.0 m concrete posts buried 0.5 m (1.5 m / ~5 ft above ground)'
    - source_id: ctahr_fn9
      relation: supports
      locator: '6x6 in x 78 in (6.5 ft) pillar/umbrella frame & top tipping'
  - id: df-nocturnal-pollination-split
    kind: descriptive
    statement: 'Dragon fruit flowers open nocturnally (~6:40-7:00 PM), wilt around 2:00 AM, and close by dawn; while S. megalanthus and many S. undatus clones (such as Vietnam White) are self-fertile, numerous red-fleshed S. costaricensis clones are self-incompatible and require nocturnal hand cross-pollination with compatible pollen because honeybees are inefficient at night.'
    applicability:
      conditions: 'Bearing plants under night anthesis'
    evidence:
    - source_id: ctahr_fn9
      relation: supports
      locator: 'Flowering window (6:40 PM to 2:00 AM / dawn) and hand pollination'
    - source_id: frontiers_df_2026
      relation: supports
      locator: 'Vietnam White self-fertility vs. red-fleshed self-incompatibility'
    - source_id: frontiers_med_2026
      relation: supports
      locator: 'Section 4.6 (bee inefficiency and cross-pollination fruit weight gain)'
  - id: df-non-climacteric-chilling
    kind: descriptive
    statement: 'Dragon fruit is non-climacteric and does not gain soluble solids after harvest (~28-50 days after flowering depending on temperature); store fruit at 7-10 C (avoiding <= 4-6 C cold exposure, which induces scale desiccation, dark spotting, and outer-flesh translucency).'
    applicability:
      conditions: 'Fresh harvest and refrigerated postharvest handling'
    quantity:
      property: storage_temperature
      unit: degC
      min: 7
      max: 10
    evidence:
    - source_id: ctahr_fn28
      relation: supports
      locator: 'Non-climacteric maturity and 10 C (50 F) storage guideline'
    - source_id: fshs_106060
      relation: qualifies
      locator: '7 C + carnauba wax trial (2.94% weight loss) and chilling injury below 4-6 C'
    - source_id: fshs_114264
      relation: supports
      locator: 'cv. Lisa 3/4-red optimal sugar:acid ratio and 10-day 20 C shelf life'
---
<a id="df-taxonomy-species-split"></a>**Dragon fruit (pitaya / pitahaya)** refers to fast-growing, three-ribbed climbing semi-epiphytic cacti historically named *Hylocereus* and merged phylogenetically into ***Selenicereus***: red-peel white-flesh *Selenicereus undatus*, betalain-rich red/purple-flesh selections commonly referred to as *S. costaricensis* (*Hylocereus costaricensis*, `ORAC 7.6 vs. 3.0` in white flesh), and thorny yellow-peel white-flesh *Selenicereus megalanthus*.[^grin_df_undatus][^grin_df_megalanthus][^nparks_df][^fshs_106060]

Successfully fruiting dragon fruit hinges on five practical anchors: <a id="df-curing-cuttings"></a>**5–7 day dry shade curing** of basal cuttings, <a id="df-post-support-structure"></a>**stout 5–6.5 ft concrete/hardwood umbrella posts** on sharply drained mounds, **partial shade** where intense solar heat bleaches ribs, <a id="df-nocturnal-pollination-split"></a>**nighttime (7 PM–dawn) cross-pollination** for self-incompatible cultivars, and <a id="df-non-climacteric-chilling"></a>**non-climacteric harvest with `7–10 °C` storage**.[^ctahr_fn9][^ctahr_fn28][^fshs_114264][^fshs_106060][^frontiers_df_2026][^frontiers_med_2026]

## Quick Reference

| Aspect | Summary Guidance | Linked Guides & Primary Anchors |
| :--- | :--- | :--- |
| **Material & Taxonomy** | *S. undatus* (white pulp, mostly self-fertile), *S. costaricensis* / red-pulp selections (often self-incompatible), *S. megalanthus* (yellow spiny peel, self-fertile); inspect vegetative mother stock to exclude Virus X.[^grin_df_undatus][^grin_df_megalanthus][^frontiers_df_2026][^frontiers_med_2026] | [Establish Dragon Fruit](../procedures/establish-dragon-fruit.md) |
| **Site, Drainage & Heat** | Full sun to light shade cloth in hyper-arid desert heat (Negev open-sun trials showed rib bleaching/yield loss; Hawaii warns above `100–102 °F`); sharp-drained mounded soil (`never soggy`), rich organic amendment around shallow aerial feeder roots.[^ctahr_fn9][^frontiers_med_2026] | [Establish Dragon Fruit](../procedures/establish-dragon-fruit.md) |
| **Cuttings & Support** | Cut mature `15–20 cm` (`6–8 in`, Hawaii) or `30 cm` (`12 in`, Mediterranean) cladodes, slant-trim base, cure **5–7 days in cool dry shade**. Set 2 cuttings `~15 cm` from stout **5–6.5 ft above-grade concrete/wood umbrella posts** (`2.5 x 3.0 m` spacing), train 1–2 leaders upright, and top-tip at the ring to cascade fruiting arms.[^ctahr_fn9][^frontiers_df_2026] | [Establish Dragon Fruit](../procedures/establish-dragon-fruit.md) |
| **Flowering & Pollination** | Buds take **25–35 days** (`12–14 h` long days) to bloom nocturnally (**~6:40–7:00 PM** open -> **~2:00 AM** wilt -> dawn close). *S. megalanthus* & many *S. undatus* clones self-set (cross-pollen adds fruit weight), whereas self-incompatible red-flesh clones require night hand cross-pollination because honeybees are ineffective.[^ctahr_fn9][^frontiers_df_2026][^frontiers_med_2026] | [Pollinate Dragon Fruit](../procedures/pollinate-dragon-fruit.md) |
| **Diagnostics (`Investigate`)** | Reddish-brown spots with yellow halos -> white centers with orange/salmon spore masses near spines = anthracnose (*Colletotrichum gloeosporioides*); pale yellow bleached/corky upper ribs = solar/heat scald (>100 °F); vertical peel cracks near harvest = irrigation surges; soft mushy stem collar = uncallused cutting / waterlogged soil rot.[^ctahr_fn9][^fshs_86079][^frontiers_med_2026] | [Harvest & Diagnostics](../procedures/harvest-dragon-fruit.md#investigate) |
| **Harvest & Storage** | Non-climacteric: **~28–35 days** post-flower in warm weather (45–50 d cool season). Pick when scales yellow and peel turns red; Florida red `'Lisa'` peaked at **3/4-red** (sugar:acid `52.43`, **10 d shelf life at 20 °C**) ahead of full-red (8 d, higher decay). Hold cooled fruit at **7–10 °C**; avoid `<= 4–6 °C` chilling injury.[^ctahr_fn9][^ctahr_fn28][^fshs_114264][^fshs_106060] | [Harvest Dragon Fruit](../procedures/harvest-dragon-fruit.md) |
| **Safety & Handling** | Wear heavy leather gloves when cutting or tying ribbed cactus stems and brush off sharp peel spines on *Selenicereus megalanthus* before handling or peeling fruit.[^ctahr_fn9][^grin_df_megalanthus] | [Harvest Safety](../procedures/harvest-dragon-fruit.md#df-spine-safety) |
| **Sources & Gaps** | 10 HTTP 200 sources spanning UH-CTAHR, Florida FSHS, USDA-ARS GRIN-Global, NParks, and 2026 *Frontiers* trials; key remaining gaps cover container weight/ballast sizing and cultivar-specific pollen-storage longevity tables. | [Dragon Fruit Research Notes](../sources/dragon-fruit-research.md) |

## Knowledge Architecture

- **Propagation & Post Construction:** [Establish Dragon Fruit: Curing Cuttings, Drained Mounds, 5-6.5 ft Concrete Umbrella Posts, and Shading](../procedures/establish-dragon-fruit.md)
- **Nocturnal Anthesis & Cross-Pollination:** [Pollinate Dragon Fruit: Long-Day Bud Timing, Self-Incompatible Clones, and Night Hand Pollination](../procedures/pollinate-dragon-fruit.md)
- **Maturity, Cold Chain & Diagnostics:** [Harvest and Diagnose Dragon Fruit: Non-Climacteric Timing, 7-10 C Storage, Anthracnose, and Spine Safety](../procedures/harvest-dragon-fruit.md)
- **Source Ledger & Evidence Gaps:** [Dragon Fruit Research Notes](../sources/dragon-fruit-research.md)

[^grin_df_undatus]: USDA-ARS GRIN-Global Taxonomy, *Selenicereus undatus* (Haw.) D. R. Hunt (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=490920`).
[^grin_df_megalanthus]: USDA-ARS GRIN-Global Taxonomy, *Selenicereus megalanthus* (K. Schum. ex Vaupel) Moran (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=410976`).
[^nparks_df]: NParks Flora & Fauna Web, *Selenicereus undatus* (Haw.) D.R.Hunt (`https://www.nparks.gov.sg/florafaunaweb/flora/1/4/1419`).
[^ctahr_fn9]: F. Zee, C.-R. Yen, and M. Nishina, *Pitaya (Dragon Fruit, Strawberry Pear)* (UH-CTAHR Fruits & Nuts F&N-9, 2004) (`https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-9.pdf`).
[^ctahr_fn28]: R. E. Paull, *Dragon Fruit: Postharvest Quality-Maintenance Guidelines* (UH-CTAHR Fruits & Nuts F&N-28, 2014) (`https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-28.pdf`).
[^fshs_114264]: M. Razali, S. A. Sargent, A. D. Berry, and J. K. Brecht, *Harvest Maturity Affects Fruit Quality and Postharvest Behavior of Red-fleshed Pitaya Fruit* (*Proc. Fla. State Hort. Soc.* 130:185-190, 2017) (`https://journals.flvc.org/fshs/en/article/download/114264/109577`).
[^fshs_106060]: M. Razali et al., *Postharvest Storage Temperature and Coating Effects on Fruit Quality of Red-fleshed Pitaya (Hylocereus costarricenses)* (*Proc. Fla. State Hort. Soc.* 129:190-194, 2016) (`https://journals.flvc.org/fshs/en/article/download/106060/101712`).
[^fshs_86079]: A. J. Palmateer and R. C. Ploetz, *Anthracnose of Pitahaya: A New Disease on a New Crop in South Florida* (*Proc. Fla. State Hort. Soc.* 119:50-51, 2006) (`https://journals.flvc.org/fshs/en/article/download/86079/82995`).
[^frontiers_df_2026]: Campos-Ruiz et al., *Frontiers in Plant Science* 17:1901632 (2026) (`https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1901632/full`).
[^frontiers_med_2026]: *Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps* (*Frontiers in Plant Science*, 2026) (`https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full`).

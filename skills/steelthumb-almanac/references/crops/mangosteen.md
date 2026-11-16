---
type: Crop
title: "Mangosteen (Garcinia mangostana): Botanical Profile, Juvenile Shade, Diagnostics, and Postharvest"
status: draft
license: MIT
aliases:
  - Garcinia mangostana
  - Purple Mangosteen
sources:
  - id: grin_mangosteen
    kind: dataset
    title: "USDA ARS GRIN-Global Taxonomy: Garcinia mangostana L."
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=71011
  - id: nparks_mangosteen
    kind: dataset
    title: "NParks Flora & Fauna Web: Garcinia mangostana L."
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/9/2927
  - id: ecocrop_mangosteen
    kind: dataset
    title: "FAO EcoCrop Monograph: Garcinia mangostana (Crop ID 1122)"
    resource: https://ecocrop.apps.fao.org/ecocrop/srv/en/cropView?id=1122
  - id: morton_mangosteen
    kind: reference
    title: "Morton (1987) Fruits of Warm Climates: Mangosteen (Garcinia mangostana)"
    resource: https://www.hort.purdue.edu/newcrop/morton/mangosteen.html
  - id: icraf_mangosteen
    kind: reference
    title: "ICRAF Agroforestree Database: Garcinia mangostana Species Monograph"
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Garcinia_mangostana.PDF
  - id: fshs_campbell_1966
    kind: study
    title: "Growing the Mangosteen in Southern Florida (Campbell 1966, Proc. Fla. State Hort. Soc.)"
    resource: https://journals.flvc.org/fshs/en/article/download/100453/96408/0
  - id: ctahr_fn49
    kind: extension-guide
    title: "UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide (Love, Bowen, and Fleming 2017)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: fshs_tabora_2006
    kind: study
    title: "Tabora & Atienza (2006) Wedge Grafting of Tropical Fruit Trees at Different Maturity Stages"
    resource: https://journals.flvc.org/fshs/en/article/download/86066/82982/0
  - id: pmc_yao_2023
    kind: study
    title: "Genome, Ploidy, and Facultative Apomixis in Cultivated Mangosteen (Yao et al. 2023)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10020034/
  - id: pmc_seed_2018
    kind: study
    title: "Recalcitrant Seed Development and Desiccation Sensitivity in Garcinia mangostana (2018)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6199813/
  - id: ctahr_mangosteen_fn31
    kind: extension-guide
    title: "UH-CTAHR F&N-31: Mangosteen Postharvest Quality-Maintenance Guidelines (Paull and Ketsa 2014)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-31.pdf
  - id: ctahr_fn36
    kind: extension-guide
    title: "UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits (Paull et al. 2014)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
  - id: pmc_tfd_2019
    kind: study
    title: "Translucent Flesh Disorder Associated with Water Fluctuation and Calcium/Boron Nutrition in Mangosteen (Matra et al. 2019)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6641209/
steelthumb:
  ontology_version: '0.2'
  claims:
    - id: mangosteen-ultrahumid-climate-limits
      kind: descriptive
      statement: "Mangosteen (Garcinia mangostana L., Clusiaceae) is an ultra-tropical humid lowland tree (0 to 1,000 m elevation, 80 to 100 percent RH, >=1,270 mm continuous rainfall) intolerant of frost, drought, salinity, calcareous limestone, or chilling temperatures (seedlings killed below 7.2 C and trees injured or killed below 4 C or above 38 C)."
      quantity:
        property: seedling_lethal_cold_temp
        unit: C
        value: 7.2
        basis: "Morton (1987) seedling lethal temperature floor; mature trees suffer injury below 4 C (40 F in Campbell 1966)"
      evidence:
        - source_id: grin_mangosteen
          relation: supports
        - source_id: nparks_mangosteen
          relation: supports
        - source_id: ecocrop_mangosteen
          relation: supports
        - source_id: morton_mangosteen
          relation: supports
        - source_id: fshs_campbell_1966
          relation: supports
    - id: mangosteen-apomictic-recalcitrant-seed
      kind: descriptive
      statement: "Cultivated mangosteen is a polyploid (2n = 74 to 110) reproducing predominantly by facultative adventive nucellar apomixis—producing true-to-type maternal clones without male flowers—whose seeds are strictly recalcitrant, losing viability within 5 days outside the fruit and dying upon chilling at 10 C."
      quantity:
        property: extracted_seed_viability_days
        unit: d
        value: 5
        basis: "Morton (1987) recalcitrant seed shelf life once extracted dry from aril (3-5 wk inside fruit)"
      evidence:
        - source_id: pmc_yao_2023
          relation: supports
        - source_id: morton_mangosteen
          relation: supports
        - source_id: pmc_seed_2018
          relation: supports
        - source_id: ctahr_fn49
          relation: supports
    - id: mangosteen-taproot-shade-and-slow-bearing
      kind: recommendation
      statement: "Grow mangosteen under partial shade for the first 3 to 5 years with heavy mulch and wind shelter, avoid transplanting seedlings taller than 60 cm because their fragile taproot lacks lateral root hairs and grows slowly (~2 years to reach 30 cm), avoid high-salt inorganic fertilizers, and plan an 8 to 15 year wait to first fruit (up to 20 years in cooler margins; 5 to 8 years in ideal hot equatorial lowlands)."
      quantity:
        property: early_shade_duration
        unit: yr
        min: 3
        max: 5
        basis: "Morton and ICRAF early partial-shade establishment period before full-sun canopy closure"
      evidence:
        - source_id: morton_mangosteen
          relation: supports
        - source_id: icraf_mangosteen
          relation: supports
        - source_id: ecocrop_mangosteen
          relation: supports
        - source_id: fshs_campbell_1966
          relation: supports
        - source_id: fshs_tabora_2006
          relation: supports
    - id: mangosteen-gamboge-tfd-diagnostics
      kind: descriptive
      statement: "Irregular drought followed by sudden heavy rain or irrigation around 7 to 9 weeks post-anthesis, combined with low calcium and boron nutrition or storm bruising, causes gamboge bitter yellow latex oozing and translucent flesh disorder (nue-kaew, specific gravity >1.0 sinkers) through osmotic over-turgor and middle-lamella rupture."
      evidence:
        - source_id: morton_mangosteen
          relation: supports
        - source_id: pmc_tfd_2019
          relation: supports
        - source_id: ctahr_mangosteen_fn31
          relation: supports
    - id: mangosteen-climacteric-squeeze-and-impact-rule
      kind: recommendation
      statement: "Harvest climacteric mangosteen gently by ladder or pole without dropping—because even a 10 cm drop hardens the pericarp within 24 hours—picking once irregular pink-red spots appear on pale green-white skin for shipping or at dark reddish-purple with slight finger-squeeze softness for eating."
      quantity:
        property: impact_hardening_drop_height
        unit: cm
        value: 10
        basis: "UH-CTAHR F&N-31 drop distance triggering irreversible rind hardening within 24 hours"
      evidence:
        - source_id: ctahr_mangosteen_fn31
          relation: supports
        - source_id: morton_mangosteen
          relation: supports
    - id: mangosteen-storage-temperature-conflict
      kind: descriptive
      statement: "Storage temperature guidance conflicts sharply across authorities: UH-CTAHR F&N-31 recommends 12 to 14 C at 85 to 90 percent RH (~20 days) and warns that <10 C for >15 days causes chilling hardening, whereas UH-CTAHR F&N-36 summary table prints 4 to 6 C (despite warning against <12 C in prose) and Morton cites Indian storage at 4 to 5.6 C for 49 days."
      quantity:
        property: ctahr_safe_storage_temp
        unit: C
        min: 12
        max: 14
        basis: "UH-CTAHR F&N-31 chilling-safe fresh storage range at 85-90% RH (~20 days)"
      evidence:
        - source_id: ctahr_mangosteen_fn31
          relation: supports
        - source_id: ctahr_fn36
          relation: contradicts
        - source_id: morton_mangosteen
          relation: contradicts
---

<a id="mangosteen-ultrahumid-climate-limits"></a>**Mangosteen (*Garcinia mangostana* L., Clusiaceae)**—unrelated botanically to Sapindaceae—is an ultra-tropical, slow-growing evergreen tree requiring equatorial heat, `80–100%` relative humidity, `0–1,000 m` elevation, and continuous moisture (`>=1,270 mm/yr` without prolonged drought).[^grin_mangosteen][^nparks_mangosteen][^ecocrop_mangosteen][^morton_mangosteen] Seedlings die below `7.2 °C`, established trees suffer cold injury near `4 °C` (`40 °F`) and heat shock above `38 °C`, and trees fail in alkaline limestone, saline coastal soils, or stagnant poorly drained water tables (preferring deep acidic organic loam `~1.8 m` deep near moving streams).[^morton_mangosteen][^fshs_campbell_1966]

## Quick Reference

| Aspect | Baseline Guidance | Source / Scope |
| --- | --- | --- |
| **Material** | Large plump (`>1 g`) **apomictic nucellar seeds** yield maternal clones naturally; rescue chlorotic/marginal-soil trees via approach grafting onto *Garcinia xanthochymus* (*G. tinctoria*) or third-flush wedge grafting. | [Propagation & Establishment](../procedures/establish-mangosteen.md) |
| **Site / Soil / pH** | Deep, fertile, acid organic loam (`pH 5.0–6.5` region norm; fails on limestone/high-salt sand without peat/organic amendment); wind shelter essential throughout life; never plant over stagnant water. | Morton, ICRAF, Campbell (1966) |
| **Planting / Spacing & Shade** | Pre-weathered `1.2×1.2×1.3 m` pits at `10.7–12 m`; **never bare-root or transplant `>60 cm`** (fragile taproot lacks lateral hairs); maintain **partial early shade `3–5 yr`** + `40 cm` organic mulch clear of stem; avoid soluble chemical fertilizer salts. | [Establishment Guide](../procedures/establish-mangosteen.md) |
| **Care / Bearing Horizon** | Continuous light watering (except brief gentle dry spell triggering bloom) + organic manures/low-salt feeds + foliar Ca/B during fruit fill; plan **`8–15 yr`** (`5–8 yr` hot equatorial; up to `20 yr` cooler tropics) to first crop. | EcoCrop, Morton, Campbell (1966) |
| **Diagnostics / Investigate** | Check **gamboge yellow bitter latex** (rain/storm/bruise/sun exposure), **translucent flesh disorder (*nue-kaew*)** (`>1.0` sinker test from water fluctuation + low Ca/B at `7–9 wk` post-bloom), woody "stones" in flesh, and rock-hard rind (`10 cm` drop or `<10 °C` chilling). | Diagnostics below |
| **Harvest & Postharvest** | **Climacteric**: pick via ladder/pole without dropping once irregular pink-red spots appear (shipping) or dark reddish-purple with slight finger-squeeze yield & clean dry rind; wash/scrape latex; calyx lobe count equals segment count (`4–8`); hold `12–14 °C / 85–90% RH` (`~20 d`). | [Harvest & Postharvest](../procedures/harvest-mangosteen.md) |
| **Safety / Pericarp Chemistry** | Thick rind contains `7–14%` catechin tannin and bitter resinous **gamboge latex** (skin/cloth staining, bitter taste); aril is non-toxic (`60–63 kcal/100 g`), unlike raw/unripe Sapindaceae seeds. | Morton, `F&N-31` |
| **Sources & Gaps** | 13 inspected HTTP 200 botanical, genetic, extension, Florida rootstock, TFD, and postharvest papers. | [Research Log](../sources/mangosteen-research.md) |

## Apomictic Seed Biology & Fragile Taproot Constraints

<a id="mangosteen-apomictic-recalcitrant-seed"></a>Unlike cross-pollinated Sapindaceae crops that require air-layering or budding to fix cultivars, cultivated *Garcinia mangostana* is a high-polyploid (`2n = 74–110`) whose seed embryos form asexually from inner integument maternal cells (**facultative adventive nucellar apomixis**), yielding uniform maternal clones without male trees or viable pollen (though rare sexual introgression and somatic mutations generate regional variants).[^pmc_yao_2023][^ctahr_fn49] Seeds are strongly **recalcitrant**: washed extracted seeds lose viability within `5 days` out of fruit (`3–5 weeks` left inside fruit; `1–3 months` in damp charcoal/peat at `20 °C`) and die rapidly if dried or chilled at `10 °C`.[^morton_mangosteen][^pmc_seed_2018]

<a id="mangosteen-taproot-shade-and-slow-bearing"></a>Growth is notoriously slow (`>=2 years` to reach `30 cm` height) because seedlings form a fragile vertical taproot with scarce lateral root hairs:
- **Never bare-root or transplant saplings taller than `60 cm` (`2 ft`)**; grow directly in deep pots or nursery mounds and move with completely intact soil cores.[^morton_mangosteen][^icraf_mangosteen]
- Provide **partial early shade for `3–5 years`** (palm fronds, nurse bananas/gliricidia, or shade houses) and permanent peripheral windbreaks.[^morton_mangosteen][^icraf_mangosteen][^ecocrop_mangosteen]
- Avoid soluble high-salt synthetic fertilizers on young plants—Campbell (1966) documented severe burning and chlorosis on sand/limestone rescued only by peat-sand beds, organic fertilizers, and approach grafting onto **`Garcinia xanthochymus` (`G. tinctoria`)** while keeping dual root systems until scions establish.[^fshs_campbell_1966][^morton_mangosteen] Alternatively, Tabora & Atienza (2006) achieved `100%` wedge-graft take on third-flush *G. mangostana* seedling stocks.[^fshs_tabora_2006]
- Expect **`8–15 years`** to initial bearing across typical tropical estates (`5–8 yr` in hot lowland equatorial zones, up to `20 yr` near cooler margins).[^ecocrop_mangosteen][^morton_mangosteen][^ctahr_fn36]

## Field Diagnostics: Gamboge Latex, Translucent Flesh & Hardening

- <a id="mangosteen-gamboge-tfd-diagnostics"></a>**Sticky yellow gamboge latex & water-soaked glassy segments (*nue-kaew* / TFD)**: Heavy rain, violent storms, sunburn, or abrupt heavy re-watering after a dry spell around **`7–9 weeks` post-anthesis** spike internal osmotic turgor while weak low-calcium / boron-deficient middle lamellae rupture—pushing yellow gamboge resin into rind/flesh and turning crisp white segments translucent and spongy.[^morton_mangosteen][^pmc_tfd_2019] Affected fruit have specific gravity **`>1.0` and sink in water** during flotation sorting; steady irrigation during fruit swell plus foliar **Ca + B** fertilization curb incidence.[^ctahr_mangosteen_fn31][^pmc_tfd_2019]
- **Inedible hard woody "stones" in arils**: Reported periodically in humid Central American/Honduran groves alongside excess moisture/storm gamboge leaks.[^morton_mangosteen]
- **Chlorotic stunted seedlings on alkaline/sandy yards**: Indicates high-pH calcareous intolerance (`>pH 6.8`), salinity, or inorganic fertilizer salt burn—amend trenches heavily with acidic peat/organic matter, avoid synthetic salt spikes, or approach-graft onto *Garcinia xanthochymus*.[^fshs_campbell_1966][^morton_mangosteen]
- **Rock-hard impenetrable rind on purple fruit**: Dropping fruit **`>=10 cm`** triggers rapid lignin/pericarp hardening within **`24 hours`**; prolonged cold injury `<10 °C` likewise petrifies the shell.[^ctahr_mangosteen_fn31]

## Harvest Squeezing, Calyx Rule & Storage Conflict

<a id="mangosteen-climacteric-squeeze-and-impact-rule"></a>Mangosteen is **climacteric** and continues coloring off-tree if picked at or past irregular pink-red spotting on pale green-white skin (`stage 1–2`); eating-ripe fruit turns dark reddish-purple, loses free dripping latex in the pericarp, and yields slightly under gentle thumb pressure (never hard woody rinds or green unspotted fruit).[^ctahr_mangosteen_fn31] Pick individually by hand from ladders or cloth-lined pole baskets without dropping, scrape/rinse yellow dried gamboge externally, and note the reliable consumer cue: **the persistent green calyx lobe count (`4–8`) predicts internal segment count**.[^morton_mangosteen][^ctahr_mangosteen_fn31]

<a id="mangosteen-storage-temperature-conflict"></a>Preserve two documented cold-storage disagreements carefully:
- **UH-CTAHR `F&N-31`** recommends **`12–14 °C` at `85–90% RH` (`~20 days` life)** and explicitly warns that `<10 °C` for `>15 d` (or `5 °C` for `5 d`) induces irreversible chilling skin hardening and browning; **`F&N-36`** similarly cautions `<12 °C` in its narrative text.[^ctahr_mangosteen_fn31][^ctahr_fn36]
- Conversely, the **`F&N-36` Summary Table** prints `4–6 °C` (`85–90% RH`), and **Morton (1987)** cites Indian research holding mangosteen `49 days` at **`4–5.6 °C` (`39–42 °F`)** (`85–90% RH`).[^ctahr_fn36][^morton_mangosteen]

Because `<10 °C` hardens Hawaiian and Southeast Asian export lots under standard packing, use **`12–14 °C` (`85–90% RH`)** as the chilling-safe commercial standard unless local cultivar cold tests prove tolerance down to `4–6 °C`.[^ctahr_mangosteen_fn31]

## Linked Procedures & Resources

- [Propagate, Shade, and Establish Mangosteen](../procedures/establish-mangosteen.md) — `<=5 d` recalcitrant seed handling, `20 °C` storage, `<=60 cm` transplant ceiling, `3–5 yr` partial shade, and *G. xanthochymus* approach grafting.
- [Harvest, Sort Specific Gravity, and Store Mangosteen](../procedures/harvest-mangosteen.md) — Stage 1–2 spot vs dark-purple squeeze harvest, `10 cm` drop ban, gamboge wash, `>1.0` sinker sorting for TFD, and `12–14 °C` cooling.
- [Mangosteen Research Source Log](../sources/mangosteen-research.md) — Full inspected HTTP 200 botanical, apomixis, Florida, TFD, and postharvest bibliography.

[^grin_mangosteen]: [USDA ARS GRIN-Global: Garcinia mangostana L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=71011)
[^nparks_mangosteen]: [NParks Flora & Fauna Web: Garcinia mangostana L.](https://www.nparks.gov.sg/florafaunaweb/flora/2/9/2927)
[^ecocrop_mangosteen]: [FAO EcoCrop: Garcinia mangostana](https://ecocrop.apps.fao.org/ecocrop/srv/en/cropView?id=1122)
[^morton_mangosteen]: [Morton (1987) Fruits of Warm Climates: Mangosteen](https://www.hort.purdue.edu/newcrop/morton/mangosteen.html)
[^icraf_mangosteen]: [ICRAF Agroforestree Database: Garcinia mangostana](https://apps.worldagroforestry.org/treedb/AFTPDFS/Garcinia_mangostana.PDF)
[^fshs_campbell_1966]: [Campbell (1966) Growing the Mangosteen in Southern Florida](https://journals.flvc.org/fshs/en/article/download/100453/96408/0)
[^ctahr_fn49]: [UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf)
[^fshs_tabora_2006]: [Tabora & Atienza (2006) Wedge Grafting of Tropical Fruit Trees](https://journals.flvc.org/fshs/en/article/download/86066/82982/0)
[^pmc_yao_2023]: [Yao et al. (2023) Apomixis and Ploidy in Mangosteen](https://pmc.ncbi.nlm.nih.gov/articles/PMC10020034/)
[^pmc_seed_2018]: [Recalcitrant Seed Development in Garcinia mangostana](https://pmc.ncbi.nlm.nih.gov/articles/PMC6199813/)
[^ctahr_mangosteen_fn31]: [UH-CTAHR F&N-31: Mangosteen Postharvest Quality-Maintenance Guidelines](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-31.pdf)
[^ctahr_fn36]: [UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf)
[^pmc_tfd_2019]: [Matra et al. (2019) Water Regime & Ca/B in Mangosteen Translucent Flesh Disorder](https://pmc.ncbi.nlm.nih.gov/articles/PMC6641209/)

---
type: Procedure
title: 'Establish, rootstock-filter, shape, and support pomelo trees'
description: 'Propagate or purchase certified clonal pomelo (never variable spiny seedlings or granulating Volkameriana/Macrophylla rootstocks), site on warm frost-free drained ground or raised beds, shape upright scaffolds, and prop heavy fruiting limbs.'
status: draft
sources:
- id: nparks-maxima
  title: 'NParks Singapore Flora&FaunaWeb — Citrus maxima (Burm.) Merr.'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2809
- id: itfnet-pomelo
  title: 'International Tropical Fruits Network (ITFNet) — Pomelo Propagation and Cultivation'
  resource: http://www.itfnet.org/contents/fruit/fruitInfo/html/trdLevel2043.html
- id: az-1925
  title: 'University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf
- id: morton-pummelo
  title: 'Purdue NewCROP / Morton (1987) — Pummelo (Citrus maxima)'
  resource: https://hort.purdue.edu/newcrop/morton/pummelo.html
- id: ctahr-fn17
  title: 'University of Hawaii CTAHR (F&N-17) — Pummelo in Hawaii'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-17.pdf
- id: luro-pmc12196667
  title: 'Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/
- id: ccpp-budwood
  title: 'UC Citrus Clonal Protection Program (CCPP) — Disease-Tested Budwood Supply'
  resource: https://www.ccnb.info/page.php?s=2&c=3
- id: cdfa-acp
  title: 'California Department of Food and Agriculture (CDFA) — Asian Citrus Psyllid & HLB Quarantine Advisory'
  resource: https://www.cdfa.ca.gov/plant/factsheets/ACP_FactSheet.pdf
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: tamu-citrus
  title: 'Texas A&M AgriLife Extension — Texas Citrus Home Fruit Production'
  resource: https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/
- id: uf-cg009
  title: 'UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot'
  resource: https://ask.ifas.ufl.edu/publication/CG009/pdf
- id: lsu-satsuma-prune
  title: 'LSU AgCenter — Pruning a Satsuma Tree'
  resource: https://www.lsuagcenter.com/portals/blogs/southerngarden/pruning-satsuma-tree
- id: nsw-thinning
  title: 'NSW DPI (Primefact 789) — Hand Thinning Citrus'
  resource: https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0003/242814/Hand-thinning-citrus.pdf
- id: uf-ss426
  title: 'UF/IFAS Extension (SS426 / SL 207) — Irrigation, Nutrition, and Citrus Fruit Quality'
  resource: https://ask.ifas.ufl.edu/publication/SS426/pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: clonal-propagation-and-granulation-filter
    kind: recommendation
    statement: 'Use certified clonal T-budded trees from screenhouse nurseries (never grow variable spiny seedlings or move uncertified stems across ACP/HLB quarantines), strictly avoid Volkameriana and Macrophylla rootstocks that trigger severe vesicle granulation in pomelo, and plan isolation or pollenizers around monoembryonic self-incompatibility.'
    applicability:
      conditions: In tropical quarantine-exempt regions with verified clean mother blocks, ITFNet protocols disinfest rootstock seeds in 5 percent household bleach, T-bud at 13 to 20 cm stem height, and unwrap tape at 14 to 21 days; isolated self-incompatible clones yield low-seeded fruit whereas cross-pollinated blocks yield seedier, sometimes heavier crops.
    evidence:
    - source_id: nparks-maxima
      relation: supports
      locator: Propagation (Seedlings vs Clones)
    - source_id: itfnet-pomelo
      relation: supports
      locator: Nursery T-Budding Protocol
    - source_id: ccpp-budwood
      relation: supports
      locator: Disease-Tested Budwood
    - source_id: cdfa-acp
      relation: supports
      locator: Quarantine Compliance
    - source_id: uc-ipm-hlb
      relation: supports
      locator: Certified Nursery Exclusion
    - source_id: az-1925
      relation: supports
      locator: 'Pummelo Rootstock Caution (Avoid Volkameriana & Macrophylla)'
    - source_id: luro-pmc12196667
      relation: supports
      locator: Gametophytic Self-Incompatibility
    - source_id: morton-pummelo
      relation: supports
      locator: 'Propagation / Pollination'
  - id: warm-site-beds-and-spacing
    kind: recommendation
    statement: 'Site pomelos in full frost-free warmth (25 to 30 °C tropical optimum under 400 m elevation, or warmest protected subtropical exposure), space trees 10 to 15 ft on compact raised delta beds or 15 to 20+ ft in standard subtropical orchards, pass a 24-to-36-hour drainage test, and keep the bud union at least 6 inches above soil grade.'
    quantity:
      property: minimum_bud_union_height_in
      value: 6
      unit: in
    applicability:
      conditions: Southeast Asian delta farms cultivate adapted scions on aerated clay dikes beside tidal brackish ditches (up to 2.11 percent salt) well above saturated ditches, whereas upland/desert plantings rely on standard deep drainage and moderate-salinity rootstocks.
    evidence:
    - source_id: nparks-maxima
      relation: supports
      locator: Ecological Requirements
    - source_id: morton-pummelo
      relation: supports
      locator: 'Planting / Spacing / Brackish Dike Beds'
    - source_id: az-1925
      relation: supports
      locator: 'Spacing and Tree Form'
    - source_id: tamu-citrus
      relation: supports
      locator: Soil Posthole Drainage Check
    - source_id: uf-cg009
      relation: supports
      locator: Bud Union Clearance
    - source_id: ctahr-fn17
      relation: supports
      locator: Establishment and Spacing
  - id: scaffold-shaping-and-heavy-fruit-support
    kind: recommendation
    statement: 'Shape naturally low, wide-spreading pomelo trees early to 3 or 4 strong upward scaffold branches 12 to 18 inches above soil, prop or rope heavy drooping limbs bearing 1 to 2+ kg fruit with forked stakes, thin overcrowded twins where limb weight concentrates, and avoid excess or late nitrogen that spurs thick pith and granulation.'
    quantity:
      property: minimum_scaffold_branch_count
      min: 3
      max: 4
      unit: count
    applicability:
      conditions: Clonal scions fruit within 2 to 4+ years (vs up to 8 years on thorny seedlings); apply organic matter and split early-season nutrition while holding nitrogen back as autumn approaches.
    evidence:
    - source_id: morton-pummelo
      relation: supports
      locator: 'Tree Habit / Pruning'
    - source_id: ctahr-fn17
      relation: supports
      locator: Tree Height and Early Fruiting
    - source_id: lsu-satsuma-prune
      relation: supports
      locator: Branch Propping Practice
    - source_id: nsw-thinning
      relation: supports
      locator: Post-Drop Thinning Principles
    - source_id: az-1925
      relation: supports
      locator: Granulation Prevention (Fertilizer and Harvest)
    - source_id: uf-ss426
      relation: supports
      locator: Nitrogen Peel Thickness Effects
  relations:
  - predicate: applies_to
    target: /crops/pomelo.md
---

# Establish, rootstock-filter, shape, and support pomelo trees

Use this procedure to obtain pathogen-free clonal [pomelo](../crops/pomelo.md) planting stock on non-granulating rootstocks, construct aerated raised beds or drained orchard basins, train upright scaffolds, and prop heavy fruiting limbs.

## Clonal propagation, granulation filter, and quarantine boundaries

<a id="clonal-propagation-and-granulation-filter"></a>
Never raise fruiting pomelos from open-pollinated seed: because *C. maxima* is strictly **monoembryonic and sexual**, seedlings vary wildly, sprout `5 cm` trunk spines, and delay fruiting up to `8 years`.[^nparks-maxima][^luro-pmc12196667][^ctahr-fn17] Inside ACP/HLB quarantine regions, plant ONLY certified pathogen-tested budded trees grown inside exclusionary screenhouses (`CCPP`/state nursery rules); reserve air-layering or field T-budding (`5%` bleach rootstock-seed disinfestation, T-bud at `13–20 cm`, unwrap tape after `14–21 days`) strictly for quarantine-free pathogen-indexed operations.[^ccpp-budwood][^cdfa-acp][^uc-ipm-hlb][^itfnet-pomelo]

Check rootstock identity carefully before planting: Arizona extension (`AZ1925`) explicitly cautions **against grafting pomelo onto `Volkameriana` or `Macrophylla` rootstocks**, both of which cause catastrophic internal vesicle **granulation**.[^az-1925] Also plan pollination around **gametophytic self-incompatibility**—planting a single isolated clone favors nearly seedless fruit, whereas mixed cultivars increase seediness alongside heavier set.[^morton-pummelo][^luro-pmc12196667]

## Warm frost-free beds, drainage, and spacing

<a id="warm-site-beds-and-spacing"></a>
Give pomelos the longest frost-free heat available (`25–30 °C` tropical lowlands below `400 m`, or warm frost-sheltered subtropical slopes away from freezes near `20–24 °F`).[^nparks-maxima][^az-1925] On flat orchard land, confirm `24–36 hour` posthole drainage and set the rootball slightly proud with the graft union **at least `6 inches` above finished soil**; space trees **`15–20+ ft`** in standard subtropical rows (`10–15 ft` on compact raised beds in Thai Chao Phraya delta clay dikes bordered by brackish ditches up to `2.11%` salt where roots stay aerated above the water table).[^tamu-citrus][^uf-cg009][^morton-pummelo][^az-1925][^ctahr-fn17]

## Early scaffold shaping, propping, and moderate nitrogen

<a id="scaffold-shaping-and-heavy-fruit-support"></a>
Clonal budded scions frequently crop in **`2–4+ years`** while retaining low sprawling limbs (`5–15 m` full potential).[^ctahr-fn17][^morton-pummelo][^nparks-maxima] Train **`3–4` well-angled main scaffold limbs** upright above a clean `12–18 in` lower trunk skirt, remove water sprouts and rootstock suckers below the bud union promptly, thin twin/clustered fruitlets (`20–30%` post-drop overload rule on drooping ends), and brace weighted branches carrying `1–2+ kg` globes using **forked wooden stakes, bamboo tripods, or soft overhead ropes** before limbs split.[^lsu-satsuma-prune][^nsw-thinning][^morton-pummelo] Incorporate organic matter and feed moderate split NPK earlier in spring/summer, **never pushing excessive or late-season nitrogen** that thickens white pith and amplifies dry granulation.[^az-1925][^uf-ss426]

[^nparks-maxima]: [NParks Singapore Flora&FaunaWeb — Citrus maxima (Burm.) Merr.](https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2809).
[^itfnet-pomelo]: [International Tropical Fruits Network (ITFNet) — Pomelo Propagation and Cultivation](http://www.itfnet.org/contents/fruit/fruitInfo/html/trdLevel2043.html).
[^az-1925]: [University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona](https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf).
[^morton-pummelo]: [Purdue NewCROP / Morton (1987) — Pummelo (Citrus maxima)](https://hort.purdue.edu/newcrop/morton/pummelo.html).
[^ctahr-fn17]: [University of Hawaii CTAHR (F&N-17) — Pummelo in Hawaii](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-17.pdf).
[^luro-pmc12196667]: [Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/).
[^ccpp-budwood]: [UC Citrus Clonal Protection Program (CCPP) — Disease-Tested Budwood Supply](https://www.ccnb.info/page.php?s=2&c=3).
[^cdfa-acp]: [California Department of Food and Agriculture (CDFA) — Asian Citrus Psyllid & HLB Quarantine Advisory](https://www.cdfa.ca.gov/plant/factsheets/ACP_FactSheet.pdf).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^tamu-citrus]: [Texas A&M AgriLife Extension — Texas Citrus Home Fruit Production](https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/).
[^uf-cg009]: [UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot](https://ask.ifas.ufl.edu/publication/CG009/pdf).
[^lsu-satsuma-prune]: [LSU AgCenter — Pruning a Satsuma Tree](https://www.lsuagcenter.com/portals/blogs/southerngarden/pruning-satsuma-tree).
[^nsw-thinning]: [NSW DPI (Primefact 789) — Hand Thinning Citrus](https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0003/242814/Hand-thinning-citrus.pdf).
[^uf-ss426]: [UF/IFAS Extension (SS426 / SL 207) — Irrigation, Nutrition, and Citrus Fruit Quality](https://ask.ifas.ufl.edu/publication/SS426/pdf).

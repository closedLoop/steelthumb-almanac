---
title: 'Establish and Manage Pecan Orchards'
type: Procedure
status: draft
summary: 'Step-by-step establishment and orchard management guide for Carya illinoinensis covering Type I/Type II dichogamy pairing, deep-taproot planting, central-leader training, foliar zinc rosette treatment, leaf sampling, and scab risk control.'
tags:
  - establishment
  - pecan
  - pollination
  - zinc-rosette
  - pecan-scab
sources:
  - id: ncsu_pecan
    title: 'Carya illinoinensis (Pecan)'
    resource: 'https://plants.ces.ncsu.edu/plants/carya-illinoinensis/'
    publisher: NC State Extension Gardener Plant Toolbox
  - id: mu_af1002
    title: 'Growing Pecans in Missouri (AF1002-2022)'
    resource: 'https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1002.pdf'
    publisher: University of Missouri Center for Agroforestry
    year: 2022
  - id: usda_cail2
    title: 'Pecan (Carya illinoinensis) Plant Guide'
    resource: 'https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_cail2.pdf'
    publisher: USDA Natural Resources Conservation Service
  - id: uf_pecan
    title: 'Pecan - Gardening Solutions'
    resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/trees/pecan/'
    publisher: University of Florida IFAS Extension
  - id: uga_b1332
    title: 'Nutritional, Environmental, and Cultural Disorders of Pecan (Bulletin 1332)'
    resource: 'https://fieldreport.caes.uga.edu/publications/B1332/nutritional-environmental-and-cultural-disorders-of-pecan/'
    publisher: University of Georgia Cooperative Extension
  - id: uga_home
    title: 'Growing home pecans as much an art as a science'
    resource: 'https://fieldreport.caes.uga.edu/news/growing-home-pecans-as-much-an-art-as-a-science/'
    publisher: University of Georgia Cooperative Extension
  - id: uga_scab
    title: 'Pecan Scab - Cultivars'
    resource: 'https://pecanbreeding.uga.edu/cultivars/pecan-scab.html'
    publisher: University of Georgia Pecan Breeding
  - id: uga_varieties
    title: 'New Grower Pecan Varieties'
    resource: 'https://pecans.uga.edu/content/dam/caes-subsite/pecans/docs/presentations/2021-beginners-class/21-New-Grower-Pecan-Varieties.pdf'
    publisher: University of Georgia Cooperative Extension
    year: 2021
  - id: nmsu_h602
    title: 'Pecan Orchard Fertilization (Guide H-602)'
    resource: 'https://pubs.nmsu.edu/_h/H602/index.html'
    publisher: New Mexico State University Extension
    year: 2005
  - id: ua_az1789
    title: 'Zinc Management in Arid Region Pecan Orchards (AZ1789)'
    resource: 'https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1789-2019.pdf'
    publisher: University of Arizona Cooperative Extension
    year: 2019
  - id: nmsu_scab
    title: 'Pecan Scab'
    resource: 'https://pecantoolbox.nmsu.edu/node/33.html'
    publisher: New Mexico State University Extension Pecan Toolbox
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/pecan.md
  claims:
    - id: establish-pecan-pollination-and-cultivars
      kind: recommendation
      statement: 'Select climate-matched, scab-resistant cultivars spanning both Type I (protandrous) and Type II (protogynous) flowering groups planted within 250 ft (76 m) of one another.'
      quantity:
        property: cultivar_pollination_types_min
        value: 2
        unit: dichogamy_groups
      evidence:
        - source_id: mu_af1002
          relation: supports
        - source_id: ncsu_pecan
          relation: supports
          note: 'Recommends 3 or more cultivars across both dichogamy groups'
        - source_id: uga_home
          relation: supports
        - source_id: uga_varieties
          relation: supports
    - id: establish-pecan-spacing-and-taproot
      kind: recommendation
      statement: 'Plant dormant bare-root or container pecans between November and early spring at initial orchard spacing of 30 to 35 ft or wider (planning 50% thinning at canopy crowding), digging narrow deep holes for the taproot without pruning sound lateral roots back excessively.'
      quantity:
        property: initial_tree_spacing
        min: 30
        max: 35
        unit: ft
      evidence:
        - source_id: mu_af1002
          relation: supports
        - source_id: uf_pecan
          relation: supports
          note: 'Recommends dormant Nov-Feb planting, central leader training, and 10 gal watering'
        - source_id: usda_cail2
          relation: supports
    - id: establish-pecan-zinc-spray-and-sampling
      kind: recommendation
      statement: 'Treat and prevent pecan zinc rosette with early-season foliar zinc sulfate sprays (2 to 3 lb 36% ZnSO4 plus 1.5 qt 32% urea-ammonium-nitrate per 100 gal water) applied starting at bud break on expanding shoots, verified by annual mid-summer (late July to early August) leaflet tissue analysis.'
      quantity:
        property: znso4_foliar_rate_per_100gal
        min: 2
        max: 3
        unit: lb
      evidence:
        - source_id: nmsu_h602
          relation: supports
        - source_id: ua_az1789
          relation: supports
          note: 'Specifies 3-5 sprays at 2-week intervals for mature trees and weekly up to 12+ sprays for young rapid-flush trees on alkaline calcareous soils'
        - source_id: uga_b1332
          relation: qualifies
          note: 'Warns against over-applying zinc on sandy acidic soils where it can trigger nickel mouse-ear deficiency'
    - id: establish-pecan-late-season-irrigation
      kind: recommendation
      statement: 'Supply deep supplemental irrigation during dry spells (1 to 2 in/week, with 1.5 in/week critical in early September) to drive kernel filling and prevent premature shuck problems.'
      quantity:
        property: september_kernel_fill_water
        value: 1.5
        unit: in_per_wk
      evidence:
        - source_id: uga_home
          relation: supports
        - source_id: mu_af1002
          relation: supports
---

# Establish and Manage Pecan Orchards

This procedure applies to [Pecan (*Carya illinoinensis*)](../crops/pecan.md) established in home landscapes, northern/midwestern orchards, southeastern groves, or irrigated western blocks.

## 1. Site Assessment & Climate-Matched Cultivars

1. **Verify deep soil and pH:** Avoid shallow claypans, bedrock `< 3 ft` deep, or poorly drained flats[^mu_af1002]. Aim for `pH 6.0–6.5` in humid regions[^uga_home] (`6.0–7.5` native alluvial range[^mu_af1002]). Expect alkaline soils (`pH 7.8–8.4`) to require sustained micronutrient foliar or chelate management[^ua_az1789].
2. **Design Type I + Type II pollination:** <a id="establish-pecan-pollination-and-cultivars"></a>Match cultivar growing-season length (`northern` vs. `southern`) and combine **Type I (protandrous)** and **Type II (protogynous)** partners within **`250 ft` (`76 m`)** — ideally `>= 3` complementary cultivars on small properties[^mu_af1002][^ncsu_pecan][^uga_varieties]:
   - **Midwest / Northern shorter-season example pair:** `'Pawnee'` or `'Major'` (Type I) + `'Kanza'` or `'Lakota'` (Type II)[^mu_af1002].
   - **Humid Southeast scab-resistant home pairs:** `'Caddo'` or `'Pawnee'` (Type I, check regional scab susceptibility) with `'Elliott'`, `'Gloria Grande'`, or `'Sumner'` (Type II, strong scab resistance)[^uga_home][^uga_varieties].
3. **Prioritize genetic scab resistance on low-spray sites:** In humid summer regions (`> 4–12 h` recurring dew/rain wetness at `59–77 °F`), home growers cannot effectively run `7–10` air-blast fungicide sprays to the top of `70–100 ft` canopies; prioritize resistant selections and note that even established cultivars require monitoring as pathogen races shift[^uga_scab][^uga_home][^nmsu_scab].

## 2. Plant Dormantly & Train a Central Leader

1. **Plant in winter dormancy (Nov–early spring):** <a id="establish-pecan-spacing-and-taproot"></a>Maintain **`>= 30–35 ft`** initial orchard spacing (planning to thin alternate diagonal trees at crowding to `>= 60–70 ft`), or give home shade trees ample room away from buildings and septic lines[^mu_af1002][^ncsu_pecan]. Dig deep holes matching the long taproot rather than coiling or severely shortening it; trim only broken root tips, backfill without air pockets, and settle with `10 gal` deep establishment water[^uf_pecan][^usda_cail2][^mu_af1002].
2. **Top-prune & protect trunk bark:** Head tall bare-root whips mildly if root volume was reduced during digging to balance top-to-root ratio, and shield thin young bark against rodents, string trimmers, and winter southwest sunscald[^mu_af1002].
3. **Train strong scaffold crotches:** Over years `1–5`, select one dominant **central leader** and space lateral scaffolds vertically with wide `45–60°` crotch angles (removing weak narrow `V`-crotches prone to ice and storm splitting as crops grow heavy)[^uf_pecan][^mu_af1002].

## 3. Diagnose & Spray Zinc Rosette (Without Inducing Mouse-Ear)

1. **Scout expanding spring shoots:** Look early for bunched short internodes, yellow interveinal chlorosis, wavy margins, narrowed leaflets, and dieback (**zinc rosette**)[^uga_b1332][^ua_az1789]. Simultaneously check unfolding parachute-stage leaves for blunt rounded leaflet tips (**nickel mouse-ear**) — if present, **do not apply zinc**, because excess Zn on sandy/acidic soils worsens Ni tie-up[^uga_b1332].
2. **Spray zinc foliarly when leaves are immature:** <a id="establish-pecan-zinc-spray-and-sampling"></a>Because foliar Zn is phloem-immobile and mature leaves absorb almost none, direct sprays onto expanding foliage at night or early calm morning (`wind < 7 mph`, avoid `> 15 mph`)[^ua_az1789]. Mix **`2–3 lb` zinc sulfate (`36% Zn`) + `1.5 qt` (`3 pints`) 32% liquid nitrogen (`UAN32`) per `100 gal` water** (or label-equivalent liquid chelate)[^nmsu_h602][^ua_az1789]:
   - **Bearing / mature trees:** `1st` spray at bud break/leaf burst, `2nd` after `7–14 days`, `3rd` after `14 days`, and `4th` (`+14–21 days`), totaling `3–5` sprays across early shoot expansion (`4–6 lb Zn/ac/yr` commercial total)[^nmsu_h602][^ua_az1789].
   - **Young vigorous non-bearing trees (especially calcareous arid `pH > 7.5` soils):** spray every `7–14 days` through late June/July (up to `12+` weekly passes where growth continues in arid desert blocks), or consider fertigated **`Zn-EDTA`** via microsprinklers (`70 ml/tree` `9% Zn-EDTA` at planting or `2–8 lb Zn/ac` split fertigation in irrigated Southwest orchards)[^ua_az1789][^nmsu_h602][^usda_cail2].
3. **Verify annually via leaf tissue testing (July 7 – early August):** Collect `>= 60` sunlit middle-pair leaflets per orchard block from mid-shoot compound leaves (`0.1%` HCl wash if sprayed that summer)[^ua_az1789][^uga_home]. Compare against your regional benchmark: **`>= 50 ppm`** Zn target (`< 40 ppm` visual warning) in humid Georgia[^uga_b1332] vs. **`30–100 ppm`** adequate (`< 30 ppm` block deficient) in arid Southwest fertigation trials[^ua_az1789]. Split nitrogen cautiously (`March` & `mid-June`; avoid N on young trees after June so shoots harden before winter freeze)[^nmsu_h602].

## 4. Irrigate Through Early-September Nut Fill

<a id="establish-pecan-late-season-irrigation"></a>Maintain weed-free mulched rings around young trees and supply **`1–2 inches/week`** during summer drought (`1.5 inches/week` is critical in early September during liquid-to-solid kernel filling; late drought yields wafery light kernels and stuck shucks, while sudden heavy rain after extreme drought causes water-stage fruit splitting)[^mu_af1002][^uga_home][^uga_b1332].

[^ncsu_pecan]: NC State Extension Plant Toolbox *Carya illinoinensis*: <https://plants.ces.ncsu.edu/plants/carya-illinoinensis/>
[^mu_af1002]: University of Missouri Center for Agroforestry, AF1002-2022: <https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1002.pdf>
[^usda_cail2]: USDA NRCS *Carya illinoinensis* Plant Guide: <https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_cail2.pdf>
[^uf_pecan]: UF/IFAS Gardening Solutions Pecan: <https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/trees/pecan/>
[^uga_b1332]: UGA Cooperative Extension Bulletin 1332: <https://fieldreport.caes.uga.edu/publications/B1332/nutritional-environmental-and-cultural-disorders-of-pecan/>
[^uga_home]: UGA Extension Home Pecans: <https://fieldreport.caes.uga.edu/news/growing-home-pecans-as-much-an-art-as-a-science/>
[^uga_scab]: UGA Pecan Breeding Scab Guide: <https://pecanbreeding.uga.edu/cultivars/pecan-scab.html>
[^uga_varieties]: UGA Beginners Class Pecan Varieties (2021): <https://pecans.uga.edu/content/dam/caes-subsite/pecans/docs/presentations/2021-beginners-class/21-New-Grower-Pecan-Varieties.pdf>
[^nmsu_h602]: NMSU Extension Guide H-602: <https://pubs.nmsu.edu/_h/H602/index.html>
[^ua_az1789]: UA Cooperative Extension AZ1789 (2019): <https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1789-2019.pdf>
[^nmsu_scab]: NMSU Extension Pecan Toolbox Scab: <https://pecantoolbox.nmsu.edu/node/33.html>

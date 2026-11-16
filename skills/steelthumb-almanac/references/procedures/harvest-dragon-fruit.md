---
type: Procedure
title: 'Harvest and Diagnose Dragon Fruit: Non-Climacteric Timing, 7-10 C Storage, Anthracnose, and Spine Safety'
description: 'How to harvest non-climacteric dragon fruit between 3/4-red and full-red color break (28-50 DAA), store safely at 7-10 C without chilling injury, diagnose anthracnose and sunburn, and handle spiny cladodes and yellow pitahaya peel.'
status: draft
sources:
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
- id: frontiers_med_2026
  title: 'Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full'
- id: grin_df_megalanthus
  title: 'Selenicereus megalanthus (K. Schum. ex Vaupel) Moran - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=410976'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/dragon-fruit.md
  claims:
  - id: df-harvest-maturity-conflict
    kind: recommendation
    statement: 'Because dragon fruit is non-climacteric and fails to sweeten off the plant, harvest only after peel coloring (~28-35 days post-anthesis in hot summers or up to 45-50 days in cool conditions) and scale-tip yellowing; note that in humid Florida trials on red-fleshed cv. Lisa, 3/4-red harvest maximized sugar:acid ratio (52.43, 9.36% SSC) and 20 C shelf life (10 days), whereas waiting to full-red dropped shelf life to 8 days from lesions and weight loss.'
    applicability:
      conditions: 'Commercial shipping or humid field harvests'
    quantity:
      property: bloom_to_harvest_warm
      unit: d
      min: 28
      max: 35
    evidence:
    - source_id: ctahr_fn28
      relation: supports
      locator: 'Non-climacteric maturity and 30-50 DAA range'
    - source_id: ctahr_fn9
      relation: supports
      locator: 'Harvest ~28-35 DAA + avoiding late-season fruit splitting'
    - source_id: fshs_114264
      relation: qualifies
      locator: 'cv. Lisa 3/4-red vs. full-red SSC, ratio 52.43, and 10 d vs. 8 d shelf life'
    - source_id: frontiers_med_2026
      relation: supports
      locator: 'Negev ~28-day post-bloom maturity window'
  - id: df-cold-chain-chilling-limit
    kind: recommendation
    statement: 'Hold harvested dragon fruit around 7-10 C (10 C / 50 F per UH-CTAHR guidelines, or 7 C with carnauba coating cutting Florida weight loss to 2.94%) and avoid prolonged storage at or below 4-6 C, which induces chilling injury with scale desiccation, dark spotting, and translucent outer flesh.'
    applicability:
      conditions: 'Postharvest cold storage'
    quantity:
      property: chilling_injury_threshold
      unit: degC
      min: 4
      max: 6
    evidence:
    - source_id: ctahr_fn28
      relation: supports
      locator: '10 C (50 F) recommended postharvest temperature and chilling symptoms'
    - source_id: fshs_106060
      relation: qualifies
      locator: '7 C + carnauba wax trial (2.94% loss) and <=4-6 C chilling injury'
  - id: df-anthracnose-diagnostic
    kind: descriptive
    statement: 'Reddish-brown necrotic spots bordered by yellow halos that coalesce into pale white centers dotted with orange-to-salmon spore masses around cactus spines or fruit scales diagnose Colletotrichum gloeosporioides anthracnose rather than benign sun-bleaching.'
    applicability:
      conditions: 'Warm humid stems and maturing fruits'
    evidence:
    - source_id: fshs_86079
      relation: supports
      locator: 'pp. 50-51 (yellow halos, white centers, orange/salmon acervuli)'
    - source_id: fshs_114264
      relation: supports
      locator: 'Full-red harvest body-rot and yellow-lesion decay acceleration'
  - id: df-spine-safety
    kind: recommendation
    statement: 'Wear heavy leather gloves when pruning ribs or picking fruit, and brush the sharp persistent peel spines off yellow Selenicereus megalanthus fruit in the field before bare-hand handling or slicing.'
    applicability:
      conditions: 'Pruning and harvest across all pitaya species, especially S. megalanthus'
    evidence:
    - source_id: ctahr_fn9
      relation: supports
      locator: 'Spine safety and brushing spines off ripe yellow pitaya'
    - source_id: grin_df_megalanthus
      relation: supports
      locator: 'Yellow spiny fruit morphology (S. megalanthus)'
---
This procedure guides harvest timing, cold storage, disease diagnostics, and spine safety for [dragon fruit](../crops/dragon-fruit.md).

## 1. Time Harvest on Non-Climacteric Color Break

- <a id="df-harvest-maturity-conflict"></a>**No postharvest sugar rise (3/4-red vs. full-red nuance):** Dragon fruit is **non-climacteric**—berries never increase soluble solids after detaching from the stem, so unripe picks stay flat and sour (`5.80%` SSC at 1/2-red in Florida trials).[^ctahr_fn28][^fshs_114264]
  - **General warm-season window:** Fruit reaches harvest maturity roughly **28–35 days after nocturnal flowering** under summer heat (extending to **45–50 days** in cool winter waves) as red peel coloration fills out and bract/scale tips shift greenish-yellow.[^ctahr_fn9][^ctahr_fn28][^frontiers_med_2026]
  - **Humid shipping vs. local pick trade-off:** While fresh local growers often wait for uniform full red peel, Florida trials on red-fleshed *H. costaricensis* cv. `'Lisa'` showed **3/4-red harvest** delivered peak balance (`52.43` sugar:acid ratio, `9.36%` SSC) and **10-day shelf life at 20 °C**, whereas holding until full-red shrank shelf life to **8 days** due to higher water loss and anthracnose/yellow lesions.[^fshs_114264]
- **Prevent late rain/irrigation splitting:** Clip fruit carefully with clean bypass shears rather than twisting/tearing the stem base, and maintain steady modest soil moisture near maturity because sudden heavy watering triggers longitudinal **fruit splitting**.[^ctahr_fn9]

## 2. Cool & Hold at 7–10 °C (Avoid `<= 4–6 °C` Chilling)

- <a id="df-cold-chain-chilling-limit"></a>**Cold-chain bounds:** Cool fruit promptly into ventilated cartons around **7–10 °C** (`10 °C / 50 °F` standard UH-CTAHR recommendation; Florida red-fleshed trials held fruit successfully at **`7 °C`**, where food-grade carnauba coating held moisture loss down to `2.94%`).[^ctahr_fn28][^fshs_106060] Never leave pitaya in deep produce coolers **at or below `4–6 °C`**, which triggers **chilling injury** marked by shriveled papery scales, sunken dark peel blotches, and translucent water-soaked outer flesh upon warming.[^ctahr_fn28][^fshs_106060]

## <a id="investigate"></a>3. Diagnostics (Inspect Symptoms Before Spraying)

- <a id="df-anthracnose-diagnostic"></a>**Reddish-brown spots + yellow halos -> white centers + orange/salmon spore masses -> Anthracnose (*Colletotrichum gloeosporioides*):** Inspect cladode spine bases and maturing fruit scales after warm rain; coalescing lesions form raised salmon spore pustules and postharvest body rot.[^fshs_86079][^fshs_114264] Prune severely scarred ribs during dry weather, avoid overhead misting, pick humid crops by **3/4-red**, and manage field inoculum.[^fshs_86079][^fshs_114264]
- **Pale bleached-yellow or corky top surfaces on sunlit ribs -> Solar bleaching / >100 °F heat scald:** Occurs strictly on upper sun-exposed sides during intense heatwaves (`>100–102 °F`) without fungal halos or salmon spores; add light shade cloth and do not mistake heat scald for anthracnose.[^ctahr_fn9][^frontiers_med_2026]
- **Vertical cracks splitting maturing fruit -> Water-surge splitting:** Sudden irrigation spikes or rain after drought rupture expanding peel—keep drip schedules uniform during final week before pick.[^ctahr_fn9]
- **Soft brown mushy stem collar -> Basal stem/wet-soil rot:** Check whether cuttings were set without 5–7 day curing or drainage failed around the base.[^ctahr_fn9]

## 4. Safe Spine & Fruit Handling

- <a id="df-spine-safety"></a>**Leather gloves & bristle brush:** All *Selenicereus* species carry sharp areole spines along wavy stem margins—wear thick leather gloves when tipping or tying stems.[^ctahr_fn9] Mature fruit of yellow pitahaya (*Selenicereus megalanthus*) bears dense tufts of sharp peel spines that detach at full ripeness; **brush spines off with a soft broom or gloved cloth outdoors** before packing or peeling.[^ctahr_fn9][^grin_df_megalanthus]

[^ctahr_fn9]: F. Zee, C.-R. Yen, and M. Nishina, *Pitaya (Dragon Fruit, Strawberry Pear)* (UH-CTAHR Fruits & Nuts F&N-9, 2004) (`https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-9.pdf`).
[^ctahr_fn28]: R. E. Paull, *Dragon Fruit: Postharvest Quality-Maintenance Guidelines* (UH-CTAHR Fruits & Nuts F&N-28, 2014) (`https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-28.pdf`).
[^fshs_114264]: M. Razali, S. A. Sargent, A. D. Berry, and J. K. Brecht, *Harvest Maturity Affects Fruit Quality and Postharvest Behavior of Red-fleshed Pitaya Fruit* (*Proc. Fla. State Hort. Soc.* 130:185-190, 2017) (`https://journals.flvc.org/fshs/en/article/download/114264/109577`).
[^fshs_106060]: M. Razali et al., *Postharvest Storage Temperature and Coating Effects on Fruit Quality of Red-fleshed Pitaya (Hylocereus costarricenses)* (*Proc. Fla. State Hort. Soc.* 129:190-194, 2016) (`https://journals.flvc.org/fshs/en/article/download/106060/101712`).
[^fshs_86079]: A. J. Palmateer and R. C. Ploetz, *Anthracnose of Pitahaya: A New Disease on a New Crop in South Florida* (*Proc. Fla. State Hort. Soc.* 119:50-51, 2006) (`https://journals.flvc.org/fshs/en/article/download/86079/82995`).
[^frontiers_med_2026]: *Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps* (*Frontiers in Plant Science*, 2026) (`https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full`).
[^grin_df_megalanthus]: USDA-ARS GRIN-Global Taxonomy, *Selenicereus megalanthus* (K. Schum. ex Vaupel) Moran (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=410976`).

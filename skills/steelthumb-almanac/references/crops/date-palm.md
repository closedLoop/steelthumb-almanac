---
type: Crop
title: Date Palm
description: 'Dioecious desert monocot fruit palm (Phoenix dactylifera L.) requiring clonal offshoot or tissue-culture propagation for known sex and cultivar identity, high summer heat, manual spathe pollination, bunch thinning/bagging against rain spoilage, and khalal/rutab/tamr stage-matched harvest.'
status: draft
sources:
- id: grin-phoenix
  title: 'USDA ARS GRIN-Global: Phoenix dactylifera L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=28046
- id: fao-ch1-botany
  title: 'FAO Date Palm Cultivation (Ch. I): Botanical and Systematic Description'
  resource: https://www.fao.org/4/y4360e/y4360e05.htm
- id: fao-ch4-climate
  title: 'FAO Date Palm Cultivation (Ch. IV): Climatic Requirements of Date Palm'
  resource: https://www.fao.org/4/y4360e/y4360e08.htm
- id: fao-ch5-prop
  title: 'FAO Date Palm Cultivation (Ch. V): Date Palm Propagation'
  resource: https://www.fao.org/4/y4360e/y4360e09.htm
- id: fao-ch6-planting
  title: 'FAO Date Palm Cultivation (Ch. VI): Land Preparation, Planting Operation and Fertilisation Requirements'
  resource: https://www.fao.org/4/y4360e/y4360e0a.htm
- id: fao-ch8-pollinate
  title: 'FAO Date Palm Cultivation (Ch. VIII): Pollination and Bunch Management'
  resource: https://www.fao.org/4/y4360e/y4360e0c.htm
- id: fao-ch9-harvest
  title: 'FAO Date Palm Cultivation (Ch. IX): Date Harvesting, Packinghouse Management and Marketing Aspects'
  resource: https://www.fao.org/4/y4360e/y4360e0d.htm
- id: fao-ch12-pests
  title: 'FAO Date Palm Cultivation (Ch. XII): Diseases and Pests of Date Palm'
  resource: https://www.fao.org/4/y4360e/y4360e0g.htm
- id: az-palms
  title: 'University of Arizona Cooperative Extension: Arizona Landscape Palms and Their Management (AZ2021-2023)'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az2021-2023.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: date-palm-monocot-clonality
    kind: descriptive
    statement: 'Phoenix dactylifera L. (Arecaceae) is a dioecious woody monocot whose growth originates from a single apical meristem (injury or rot to the terminal bud kills the palm) and must be propagated via rooted basal offshoots or hardened clonal tissue culture plantlets because seedlings segregate ~50% non-fruiting males and produce variable heterozygous fruit.'
    applicability:
      conditions: 'Global clonal propagation and structural palm biology'
    evidence:
    - source_id: grin-phoenix
      relation: supports
      locator: 'Accepted taxon Phoenix dactylifera L., Family Arecaceae'
    - source_id: az-palms
      relation: supports
      locator: 'pp. 1-5, single apical meristem fatality, non-healing trunk anatomy, and dioecious habit'
    - source_id: fao-ch5-prop
      relation: supports
      locator: 'Seed propagation ~50% males/<10% acceptable fruit vs true-to-type offshoot/tissue-culture cloning'
  - id: date-palm-climate-water
    kind: descriptive
    statement: 'Date palm growth begins above 7 C, peaks near 32 C, endures ~56 C under irrigation, and suffers frond/inflorescence freeze injury from -6 C down to -15 C; despite desert adaptation, commercial yields demand abundant irrigation in deep (>2 m water-percolating) soil without stagnant salinity, and less than 50 mm/month rain during fruit ripening.'
    applicability:
      conditions: 'Hot arid and semi-arid basins with rainless late-summer to autumn maturation windows'
    quantity:
      property: vegetative growth optimum temperature
      value: 32
      unit: '°C'
      basis: 'FAO growth-rate peak above 7 C zero vegetation point before tapering above 38-40 C'
    evidence:
    - source_id: fao-ch4-climate
      relation: supports
      locator: 'Sections 1-3, 7 C rest, 32 C opt, -6 to -15 C frost damage, <50 mm/month rain threshold, and non-halophyte water need'
    - source_id: fao-ch6-planting
      relation: supports
      locator: 'Section I, >=2 m deep permeable soil and leaching for saline/alkaline (ECe >4 dS/m, pH >8.5) ground'
  - id: date-palm-manual-pollination
    kind: recommendation
    statement: 'Commercial orchards keep only ~1 male per 50 females (2%) and manually apply pollen to freshly cracked female spathes within 2 to 4 days (followed by a second pass 3-4 days later) using 2-3 inverted male strands or dried pollen-filler dust during warm midday hours (10:00-15:00) because wind alone sets uneven fruit and leaves excess unfertilized parthenocarpic carpels.'
    applicability:
      conditions: 'Bearing dioecious date plantations across arid production basins'
    quantity:
      property: modern orchard male-to-female tree ratio
      value: 2
      unit: '%'
      basis: '1 selected male palm per 50 female palms under manual or mechanical pollination'
    evidence:
    - source_id: fao-ch8-pollinate
      relation: supports
      locator: '1:50 (2%) male ratio, 2-3 male strands, 2-4 day receptivity window (Medjool 3 d vs Deglet Nour 7-12 d), and metaxenia'
  - id: date-palm-ripening-spoilage
    kind: recommendation
    statement: 'Harvest and handle dates according to stage moisture and cultivar—fresh low-tannin ''Barhee'' at crisp khalal (50-85% moisture), soft ''Medjool'' or ''Deglet Nour'' at rutab (30-45% moisture), or shelf-stable cured tamr (<25% moisture; <20% for unrefrigerated keeping)—while protecting ripening bunches with waxed kraft paper or breathable covers and avoiding humid intercrops to prevent epidermal checking, blacknose, souring, and Aspergillus niger rot.'
    applicability:
      conditions: 'Fruit maturation, preharvest rain protection, and packinghouse moisture stabilization'
    quantity:
      property: maximum non-refrigerated tamr storage moisture ceiling
      value: 20
      unit: '%'
      basis: 'FAO moisture ceiling (<20%, often 15-20%) keeping Equilibrium Moisture Content <65% against fermentation/mold'
    evidence:
    - source_id: fao-ch1-botany
      relation: supports
      locator: 'Section 3.2.5, five Arabic maturation stages (hababouk, kimri, khalal, rutab, tamar/tamr)'
    - source_id: fao-ch9-harvest
      relation: supports
      locator: 'Sections 2-3, khalal/rutab/tamr moisture ranges, <20% dehydration ceiling, 1 C khalal storage, and microbial defects'
    - source_id: fao-ch4-climate
      relation: supports
      locator: 'Sections 2-3, pre-khalal humidity checking, blacknose, rutab/tamr rain rot, and kraft paper protection'
---

Date palm (*Phoenix dactylifera* L.) is a tall, dioecious desert monocot prized for high-energy fruit harvested across distinct ripening stages—crisp *khalal*, soft *rutab*, and cured *tamr* (*tamar*)—under intense summer heat and dry late-season skies.

## Monocot Anatomy and True-to-Type Clonality

<a id="date-palm-monocot-clonality"></a>
Unlike branched dicot nut trees, *Phoenix dactylifera* lacks secondary vascular cambium and grows from a **single terminal apical meristem** encased at the crown[^grin-phoenix][^az-palms]. Trunks widen only during early juvenile establishment before shooting vertically; trunk wounds never heal radially, and mechanical injury, deep crown burying, or bud rot that kills the single apical growing point kills the entire palm[^az-palms][^fao-ch6-planting]. Because date palm is dioecious and highly heterozygous, planting seed yields roughly **50% male trees** and fewer than **10% acceptable-fruited females** that take ~7 years to flower[^fao-ch5-prop]. Commercial plantings rely exclusively on **rooted basal offshoots** or hardened **clonal tissue-culture plantlets** from named female cultivars (`'Medjool'`, `'Deglet Nour'`, `'Barhee'`, `'Zahidi'`, `'Khadrawy'`, `'Halawy'`, `'Khalas'`) and selected male clones (`'Fard No. 4'`, `'Jarvis No. 1'`, `'Boyer No. 11'`)[^fao-ch5-prop][^fao-ch8-pollinate][^fao-ch9-harvest].

## Climate, Irrigation, and Soil Constraints

<a id="date-palm-climate-water"></a>
Vegetative growth halts below **7 °C**, reaches optimum near **32 °C**, remains active up to 38–40 °C, and endures brief extremes up to **~56 °C** under irrigation, whereas freezes from **-6 °C to -15 °C** scorch pinnae, kill inflorescences, and can defoliate crowns[^fao-ch4-climate]. Although tolerating saline (`ECe >4 dS/m`) and alkaline (`pH >8.5`) soils better than most tree fruits, FAO emphasizes that date palm is **neither a xerophyte nor a true halophyte**: deep (**>=2 m**) permeable profiles, generous clean irrigation, salt leaching, and under **50 mm/month** of rain during late-summer and autumn ripening produce top fruit quality[^fao-ch4-climate][^fao-ch6-planting].

## Manual Spathe Pollination

<a id="date-palm-manual-pollination"></a>
Modern plantations hold just **~1 male per 50 females (2%)**—often grouped separately out of high wind—and apply pollen directly onto freshly cracked female spathes rather than leaving wind to pollinate sparsely[^fao-ch8-pollinate]. Workers place **2 to 3 inverted fresh male flower strands** or puff dried pollen-filler dust into each receptive female inflorescence within **2 to 4 days** of spathe cracking (repeating 3–4 days later or after rain within 4–6 hours), working during warm midday hours (**10:00–15:00** above 18 °C) to prevent unpollinated seedless *sich* fruit[^fao-ch8-pollinate]. Selected male pollen also exerts **metaxenia** effects on ripening speed (for example, `'Fard No. 4'` advances ripening ~2 weeks to beat autumn rain)[^fao-ch8-pollinate].

## Khalal, Rutab, and Tamr Ripening vs Rain Spoilage

<a id="date-palm-ripening-spoilage"></a>
Fruit develops through five Arabic-named phases: *hababouk* (pea-sized post-set, 4–5 wk), *kimri* (rapidly growing hard green berry, 9–14 wk), **khalal** (physiologically mature, crisp yellow/red/scarlet, **50–85% moisture**, edible fresh only in low-tannin cultivars like `'Barhee'`, `'Khalas'`, `'Zaghlool'`), **rutab** (apex softening and browning, sugars inverting, **30–45% moisture**, highly perishable, prime harvest for `'Medjool'` and `'Deglet Nour'`), and **tamr** (*tamar*; full brown/dark, dry-to-pliable **<25% moisture**—dehydrated below **20%** to keep Equilibrium Moisture Content <65% for ambient storage)[^fao-ch1-botany][^fao-ch9-harvest]. Rain or high relative humidity immediately before *khalal* causes transverse skin checking and blackened tips (**blacknose**, worst in `'Deglet Nour'` and `'Hayani'`), while rain at *rutab* and *tamr* drives cracking, fruit drop, alcoholic yeast fermentation, lactobacilli souring, and black cavity *Aspergillus niger* mold unless bunches are spaced cleanly and hooded with waxed kraft paper sleeves[^fao-ch4-climate][^fao-ch9-harvest][^fao-ch12-pests].

## Quick Reference

| Aspect | Specification / Key Action |
| --- | --- |
| Material | *Phoenix dactylifera* L. (Arecaceae); dioecious monocot. Plant clonal rooted basal offshoots (3–5 yr, 20–35 cm base, 10–25 kg) or hardened 4-pinnae tissue-culture plantlets—never seedlings for named fruit. |
| Site / Climate / Soil | Long hot summers (**~32 °C** growth opt; rainless <50 mm/mo harvest); >=2 m permeable soil with clean irrigation & salt leaching; tolerates salinity (`>4 dS/m`) and alkalinity (`pH >8.5`) with reduced yield; avoid frost **< -6 °C**. |
| Planting / Spacing | Standard **9×9 m** (121/ha) or **10×8 m** (125/ha); widen to **10×10 m** (100/ha) in humid/rain-prone sites for airflow; **~2% (1:50)** males. Keep root-collar / greatest bulb diameter at soil surface—never bury or submerge heart. |
| Care / Pruning / Nutrition | **Single apical meristem**: protect growing bud, apply NPK away from young stipes, feed K on sandy soils (excess N triggers K deficiency); limit green pruning first 2 yr; sanitize pruning/offshoot saws (`Diplodia`); ~10 leaves per fruit bunch. |
| Pollinate & Thin | Pollinate within **2–4 days** of spathe crack (3 d receptor window `'Medjool'` vs 7–12 d `'Deglet Nour'`) at **10:00–15:00** (>18 °C) using 2–3 fresh male strands or dry pollen; thin bunches ~1/3 leaving 5–6 cm inside stubs; support heavy stalks with two ropes. |
| Harvest & Postharvest | Match target stage: crisp `'Barhee'` **khalal** (`50–85%` H2O, `1 °C` cold chain); soft `'Medjool'`/`'Deglet Nour'` **rutab** (`30–45%`); cured **tamr** (`<25%`, or `<20%` shelf-stable). Cover maturing bunches with waxed kraft paper/mesh before rain or *rutab*; never soil-collect crushed wet fruit. |
| Diagnostics & Hazards | **One-sided frond pinnae whitening + dorsal brown rachis stain** = *Bayoud* quarantine emergency; **oldest frond tips yellow-speckled** = K deficiency vs **youngest central bud rot** = *Phytophthora* (death if terminal bud rots); **check/blackened tips** = pre-*khalal* humidity *blacknose*; **souring/black cavity** = *A. niger*/yeast; sharp rachis spines require **dethorning** and crown climbing harnesses/lifts carry fall risk. |
| Sources / Gaps | Anchored in USDA ARS GRIN, FAO *Date Palm Cultivation* Ch. I/IV/V/VI/VIII/IX/XI/XII, and U of A *AZ2021-2023*. Regional cultivar cold-hardiness limits across marginal desert transitions and modern Coachella automated packing QC parameters remain secondary to FAO global syntheses. See [Date Palm Research Sources](../sources/date-palm-research.md). |

## Procedures

- [Establishing a Clonal Date Palm Plantation](../procedures/establish-date-palm.md)
- [Manual Spathe Pollination and Bunch Thinning in Date Palm](../procedures/pollinate-date-palm.md)
- [Rain Protection, Khalal-Rutab-Tamr Harvesting, and Diagnostics in Date Palm](../procedures/harvest-date-palm.md)

[^grin-phoenix]: [USDA ARS GRIN-Global: Phoenix dactylifera L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=28046)
[^fao-ch1-botany]: [FAO Date Palm Cultivation (Ch. I): Botanical and Systematic Description](https://www.fao.org/4/y4360e/y4360e05.htm)
[^fao-ch4-climate]: [FAO Date Palm Cultivation (Ch. IV): Climatic Requirements of Date Palm](https://www.fao.org/4/y4360e/y4360e08.htm)
[^fao-ch5-prop]: [FAO Date Palm Cultivation (Ch. V): Date Palm Propagation](https://www.fao.org/4/y4360e/y4360e09.htm)
[^fao-ch6-planting]: [FAO Date Palm Cultivation (Ch. VI): Land Preparation, Planting Operation and Fertilisation Requirements](https://www.fao.org/4/y4360e/y4360e0a.htm)
[^fao-ch8-pollinate]: [FAO Date Palm Cultivation (Ch. VIII): Pollination and Bunch Management](https://www.fao.org/4/y4360e/y4360e0c.htm)
[^fao-ch9-harvest]: [FAO Date Palm Cultivation (Ch. IX): Date Harvesting, Packinghouse Management and Marketing Aspects](https://www.fao.org/4/y4360e/y4360e0d.htm)
[^fao-ch12-pests]: [FAO Date Palm Cultivation (Ch. XII): Diseases and Pests of Date Palm](https://www.fao.org/4/y4360e/y4360e0g.htm)
[^az-palms]: [University of Arizona Cooperative Extension: Arizona Landscape Palms and Their Management (AZ2021-2023)](https://extension.arizona.edu/sites/default/files/2024-08/az2021-2023.pdf)

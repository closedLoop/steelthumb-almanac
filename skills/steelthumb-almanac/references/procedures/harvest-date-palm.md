---
type: Procedure
title: 'Rain Protection, Khalal-Rutab-Tamr Harvesting, and Diagnostics in Date Palm'
description: 'Ripening stage identification (hababouk, kimri, khalal, rutab, tamr/tamar), rain and humidity bunch bagging, clean harvest and moisture stabilization, packinghouse defect culling, and field diagnostics for date palm (Phoenix dactylifera).'
status: draft
sources:
- id: fao-ch1-botany
  title: 'FAO Date Palm Cultivation (Ch. I): Botanical and Systematic Description'
  resource: https://www.fao.org/4/y4360e/y4360e05.htm
- id: fao-ch4-climate
  title: 'FAO Date Palm Cultivation (Ch. IV): Climatic Requirements of Date Palm'
  resource: https://www.fao.org/4/y4360e/y4360e08.htm
- id: fao-ch6-planting
  title: 'FAO Date Palm Cultivation (Ch. VI): Land Preparation, Planting Operation and Fertilisation Requirements'
  resource: https://www.fao.org/4/y4360e/y4360e0a.htm
- id: fao-ch9-harvest
  title: 'FAO Date Palm Cultivation (Ch. IX): Date Harvesting, Packinghouse Management and Marketing Aspects'
  resource: https://www.fao.org/4/y4360e/y4360e0d.htm
- id: fao-ch11-cal
  title: 'FAO Date Palm Cultivation (Ch. XI): Date Palm Technical Calendar'
  resource: https://www.fao.org/4/y4360e/y4360e0f.htm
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
  - id: harv-date-rain-bagging
    kind: recommendation
    statement: 'Cover ripening bunches with breathable net bags (80% shade) or waxed kraft paper sleeves after the Kimri-to-Khalal color break and strictly before Rutab softening in rain-risk orchards, avoid humid intercrops like citrus or alfalfa under palms, and cull fallen/fermenting fruits in-field.'
    applicability:
      conditions: 'Preharvest rain, dew, bird, and nitidulid-beetle protection during fruit coloration and softening'
    evidence:
    - source_id: fao-ch4-climate
      relation: supports
      locator: 'Sections 2-3, checking/blacknose at pre-khalal, rutab/tamr rain rot, kraft paper covers, and avoiding citrus/lucerne intercrops'
    - source_id: fao-ch9-harvest
      relation: supports
      locator: 'Sections 2.1-2.2, waxed paper/nylon rain sleeves and orchard sanitation culling sour/fallen fruit'
    - source_id: fao-ch11-cal
      relation: supports
      locator: 'Section 3 October/November, 80% net bags applied at Kimri-to-Khalal transition before Rutab'
  - id: harv-date-ripening-stages
    kind: descriptive
    statement: 'Match harvest timing and cold chain to cultivar ripening physiology across the five stages (hababouk, kimri, khalal, rutab, tamr): harvest crisp low-tannin ''Barhee'' at khalal (50-85% moisture, store at ~1 C, never methyl-bromide fumigate fresh khalal), harvest soft ''Medjool'' and ''Deglet Nour'' at rutab (30-45% moisture, cool immediately to block souring), or leave firm/dry varieties (''Zahidi'', ''Thoory'', ''Khadrawy'', ''Halawy'') to cure into non-perishable tamr (<25% moisture).'
    applicability:
      conditions: 'Stage-specific harvest selection and postharvest shelf-life management'
    quantity:
      property: fresh khalal fruit cold storage temperature
      value: 1
      unit: '°C'
      basis: 'FAO recommended storage temperature preserving crisp khalal ''Barhee'' and ''Zaghlool'' without fumigation'
    evidence:
    - source_id: fao-ch1-botany
      relation: supports
      locator: 'Section 3.2.5, five developmental stages and Barhee checking risk under over-thinning'
    - source_id: fao-ch9-harvest
      relation: supports
      locator: 'Sections 2, 3.2, and 4; khalal 50-85%, rutab 30-45%, tamr <25%, 1 C khalal storage, no fresh fumigation'
  - id: harv-date-cure-moisture
    kind: recommendation
    statement: 'Dehydrate soft-ripening tamr dates below 20% moisture (typically 15-20% for ''Khadrawy'', ''Halawy'', and ''Medjool'' to keep Equilibrium Moisture Content <65%) when storing without continuous refrigeration, or hydrate excessively dry, hard ''Deglet Nour'' up to 23-25% moisture under cold storage; discard all souring, alcoholic-yeast, or black Aspergillus niger cavity-infected dates.'
    applicability:
      conditions: 'Packinghouse moisture adjustment, sorting, and microbiological defect control'
    quantity:
      property: ambient shelf-stable target moisture range for cured tamr dates
      min: 15
      max: 20
      unit: '%'
      basis: 'FAO range maintaining EMC <65% to inhibit yeast, lactobacilli, and mold spoilage'
    evidence:
    - source_id: fao-ch9-harvest
      relation: supports
      locator: 'Sections 2 and 3.2-3.3, 15-20% preservation range, 23-25% Deglet Nour hydration, EMC <65%, and Aspergillus niger culling'
  - id: harv-date-diagnostics
    kind: descriptive
    statement: 'Distinguish key date palm disorders before cutting or treating: asymmetric single-sided pinnae whitening progressing up one side then down the other with a lengthwise brown dorsal rachis stain indicates fatal quarantine Bayoud wilt (Fusarium oxysporum f. sp. albedinis); yellow speckling on oldest frond tips indicates potassium deficiency (often worsened by high N) rather than Phytophthora bud rot (which kills youngest central leaves and terminal bud); and blackened, transversely cracked tips denote pre-khalal humidity blacknose.'
    applicability:
      conditions: 'Pre-harvest and canopy triage in date plantations'
    evidence:
    - source_id: fao-ch12-pests
      relation: supports
      locator: 'Sections 2.1, 2.2, 2.5, and 5.1; Bayoud unilateral whitening, Black scorch, Graphiola sori, and blacknose checking'
    - source_id: az-palms
      relation: supports
      locator: 'pp. 4-5, old-frond K deficiency specks vs young-leaf Phytophthora terminal bud rot'
  relations:
  - predicate: applies_to
    target: /crops/date-palm.md
---

This procedure guides preharvest bunch protection, *hababouk*–*kimri*–*khalal*–*rutab*–*tamr* harvest selection, postharvest moisture curing, and canopy/fruit disorder triage for [date palm](../crops/date-palm.md).

## 1. Preharvest Bunch Bagging and Humidity Hygiene

<a id="harv-date-rain-bagging"></a>
1. Protect bunches from rain, heavy dew, birds, wasps, and calyx-entering sour/fermenting beetles by installing breathable **80% mesh bags or waxed kraft paper sleeves** during the **Kimri-to-Khalal color transition** and strictly before **Rutab** softening begins[^fao-ch4-climate][^fao-ch9-harvest][^fao-ch11-cal]. Note that even a light cloudy drizzle with prolonged stillness ruins ripe fruit worse than a brief shower dried quickly by sun and dry wind[^fao-ch4-climate].
2. Maintain wide airflow (**10×10 m** in humid valleys), trim overhanging dried/half-dried fronds cleanly out of bunches before wind gusts scar soft *rutab* skins, and **do not intercrop citrus or alfalfa (lucerne)** beneath bearing palms, since understory transpiration spikes grove relative humidity[^fao-ch4-climate][^fao-ch11-cal].
3. Harvest cleanly straight into rigid shallow trays or smooth plastic bins—never shake fruit onto soil or stack wet *rutab* fruit deep where weight crushes berries—and collect/destroy soured, crushed, unpollinated, or insect-bored fruit rather than leaving cull piles in the grove[^fao-ch9-harvest].

## 2. Identifying the Five Fruit Stages and Timing Harvest

<a id="harv-date-ripening-stages"></a>
Monitor representative spikelets from fruit set onward across the five standard Arabic stages[^fao-ch1-botany][^fao-ch9-harvest]:

| Stage | Visual & Textural Cues | Moisture & Chemistry | Harvest / Handling Action |
| --- | --- | --- | --- |
| **Hababouk** | First 4–5 weeks post-pollination; calyx covers pea-sized (~1 g) berry as 2 unfertilized carpels abscise[^fao-ch1-botany]. | Slow growth | Never harvest; complete thinning/positioning gently after set[^fao-ch1-botany][^fao-ch11-cal]. |
| **Kimri** | Hard apple-green berry elongating over 9–14 weeks[^fao-ch1-botany]. | Highest moisture & acidity; astringent tannins[^fao-ch1-botany] | Unsuitable for eating; check pre-*khalal* humidity (checking occurs just before *khalal* color break)[^fao-ch4-climate]. |
| **Khalal** | Hard, crisp, bright yellow, red, or scarlet (3–5 wk)[^fao-ch1-botany][^fao-ch9-harvest]. | **50–85% moisture**, sucrose peaking[^fao-ch1-botany][^fao-ch9-harvest] | **Harvest only low-tannin cultivars (`'Barhee'`, `'Khalas'`, `'Zaghlool'`, `'Hayany'`)** fresh on strands; move in cool morning, hold at **~1 °C**, and **never methyl-bromide fumigate** fresh *khalal*[^fao-ch9-harvest]. |
| **Rutab** | Tip softens and browns/darkens over 2–4 weeks; astringent tannins precipitate[^fao-ch1-botany][^fao-ch9-harvest]. | **30–45% moisture**, rapid sugar inversion[^fao-ch1-botany][^fao-ch9-harvest] | Selective multi-pick harvest of soft **`'Medjool'`** and semi-soft **`'Deglet Nour'`**; highly perishable—cool immediately to stop souring[^fao-ch1-botany][^fao-ch9-harvest]. |
| **Tamr** (*Tamar*) | Fully brown to dark amber/black; skin adheres and wrinkles[^fao-ch1-botany][^fao-ch9-harvest]. | **<25% (to <=10%) moisture**[^fao-ch9-harvest] | Non-perishable harvest stage for **`'Zahidi'`**, **`'Khadrawy'`**, **`'Halawy'`**, **`'Thoory'`**, **`'Sayer'`**, **`'Dayri'`**; ideal for cured ambient marketing[^fao-ch9-harvest]. |

## 3. Moisture Adjustment and Defect Sorting

<a id="harv-date-cure-moisture"></a>
1. When *tamr* dates arrive above target moisture without refrigerated cold chain, **dehydrate gently in warm air chambers below 20% moisture** (typically **15–20%** for `'Khadrawy'`, `'Halawy'`, and `'Medjool'`), lowering Equilibrium Moisture Content (**EMC <65%**) so yeasts, lactobacilli, and molds cannot proliferate[^fao-ch9-harvest].
2. Conversely, California `'Deglet Nour'` often cures hard and overly dry on the palm and requires controlled **hydration back to 23–25% moisture** (paired with cold storage)[^fao-ch9-harvest]. Where hot dry winds ("white shoulder") desiccate dates straight from *khalal* to *tamr* leaving hard pale shoulders on `'Medjool'`, integrate controlled warmth and moisture conditioning[^fao-ch9-harvest].
3. Knife-cut sample berries during sorting to reject **alcoholic fermentation**, **lactobacilli/acetobacter souring**, **black internal *Aspergillus niger* mycelium** in the seed cavity, unfertilized rubbery *sich* berries, and loose-skin (>20–25%) or crystallized-sugar Class II lots[^fao-ch9-harvest][^fao-ch1-botany]. Keep harvested/packed lots physically isolated from pest re-infestation[^fao-ch9-harvest].

## 4. Field Diagnostics: Vascular Wilt, Bud Rot, Deficiencies, and Checking

<a id="harv-date-diagnostics"></a>
| Observed Sign | Most Likely Cause | Confirmatory Check & Immediate Action |
| --- | --- | --- |
| **Mid-crown frond turns ash-grey, whitens up one pinnae side then down the other**, + brown dorsal rachis stripe | **Bayoud disease** (*Fusarium oxysporum* f. sp. *albedinis*)[^fao-ch12-pests] | Cut rachis for reddish-brown vascular bundles and submit to lab; **quarantine/eradicate** infected palms immediately (fatal; do not move offshoots or alfalfa/soil from site)[^fao-ch12-pests]. |
| **Yellow-orange speckling starting on tips of oldest fronds** | **Potassium deficiency** (common on sandy soils; worsened by heavy N)[^az-palms] | Confirm oldest-frond localization vs fungal spots; rebalance fertilization with potassium rather than excessive nitrogen[^az-palms]. |
| **Youngest central spear leaves die first** + soft foul rot at terminal bud | ***Phytophthora* bud rot** (fatal if apical meristem dies)[^az-palms][^fao-ch12-pests] | Check drainage/crown wetting; keep irrigation water off trunk hearts and exclude infected nursery stock[^az-palms][^fao-ch6-planting]. |
| **Small 1–3 mm yellow-brown/black eruptive sori on 2–3 yr pinnae** | **Graphiola false smut** (*Graphiola phoenicis*)[^fao-ch12-pests] | Occurs in humid/coastal climates (absent in dry oases); prune/burn badly spotted old fronds and improve airflow[^fao-ch4-climate][^fao-ch12-pests]. |
| **Dark blackened shriveled stylar fruit tips with fine transverse cracks** | **Blacknose** (humidity-induced checking just before *khalal*; worst in `'Deglet Nour'`)[^fao-ch4-climate][^fao-ch12-pests] | Avoid pre-*khalal* over-irrigation, weeds/intercrops, and over-thinning; cover bunches with brown kraft paper sleeves ahead of color break[^fao-ch12-pests][^fao-ch4-climate]. |

[^fao-ch1-botany]: [FAO Date Palm Cultivation (Ch. I): Botanical and Systematic Description](https://www.fao.org/4/y4360e/y4360e05.htm)
[^fao-ch4-climate]: [FAO Date Palm Cultivation (Ch. IV): Climatic Requirements of Date Palm](https://www.fao.org/4/y4360e/y4360e08.htm)
[^fao-ch6-planting]: [FAO Date Palm Cultivation (Ch. VI): Land Preparation, Planting Operation and Fertilisation Requirements](https://www.fao.org/4/y4360e/y4360e0a.htm)
[^fao-ch9-harvest]: [FAO Date Palm Cultivation (Ch. IX): Date Harvesting, Packinghouse Management and Marketing Aspects](https://www.fao.org/4/y4360e/y4360e0d.htm)
[^fao-ch11-cal]: [FAO Date Palm Cultivation (Ch. XI): Date Palm Technical Calendar](https://www.fao.org/4/y4360e/y4360e0f.htm)
[^fao-ch12-pests]: [FAO Date Palm Cultivation (Ch. XII): Diseases and Pests of Date Palm](https://www.fao.org/4/y4360e/y4360e0g.htm)
[^az-palms]: [University of Arizona Cooperative Extension: Arizona Landscape Palms and Their Management (AZ2021-2023)](https://extension.arizona.edu/sites/default/files/2024-08/az2021-2023.pdf)

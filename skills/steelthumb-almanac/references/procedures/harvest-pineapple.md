---
type: Procedure
title: 'Harvest, Ratoon, and Diagnose Pineapple: Maturity Cues, Non-Climacteric Quality, and Root/Wilt Checks'
description: 'How to judge on-plant pineapple ripeness via basal yellowing and flat glossy eyes, manage chilling-sensitive storage, prune back to a single ratoon, and separate heart rot, root rot, and mealybug wilt.'
status: draft
sources:
- id: ctahr_fn32
  title: 'Pineapple: Postharvest Quality-Maintenance Guidelines (UH-CTAHR F&N-32)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-32.pdf'
- id: ctahr_fn7
  title: 'Pineapple Cultivation in Hawaii (UH-CTAHR F&N-7)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-7.pdf'
- id: ctahr_pd106
  title: 'Heart and Root Rots of Pineapple (UH-CTAHR PD-106)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-106.pdf'
- id: uf_pineapple
  title: 'Pineapple - UF/IFAS Gardening Solutions'
  resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/pineapple/'
- id: morton_pineapple
  title: 'Fruits of Warm Climates: Pineapple (Julia F. Morton)'
  resource: 'https://hort.purdue.edu/newcrop/morton/pineapple.html'
- id: tnau_pineapple
  title: 'Horticulture :: Fruits :: Pineapple (TNAU Agritech Portal)'
  resource: 'https://agritech.tnau.ac.in/horticulture/horti_fruits_pineapple.html'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/pineapple.md
  claims:
  - id: harvest-basal-yellow-flat-eyes
    kind: recommendation
    statement: 'Harvest pineapples only after fruit reaches eating sweetness on the plant—indicated by shell yellowing starting at the base, flattening of individual fruitlet eyes toward the base, glossy skin, and aroma—and avoid judging ripeness by tugging crown leaves or thumping the fruit.'
    applicability:
      conditions: 'Standard yellowing cultivars (some green-skinned or low-acid clones such as MD-2 require cultivar-specific eye flatness and Brix checks)'
    evidence:
    - source_id: ctahr_fn32
      relation: supports
      locator: 'Maturity Indices and Quality Characteristics & Special Considerations'
    - source_id: morton_pineapple
      relation: supports
      locator: 'Harvesting section (no post-pick sugar increase)'
    - source_id: uf_pineapple
      relation: qualifies
      locator: 'Waiting for Fruit (aroma and golden-brown base cue)'
  - id: postharvest-storage-chilling
    kind: recommendation
    statement: 'Cut the fruit with a 2 cm peduncle stub, protect against bruising, and store ripe fruit at 7 to 12 C (45 to 54 F) at 85 to 95 percent RH; avoid temperatures at or below 7 C for prolonged periods to prevent internal browning (blackheart chilling injury).'
    applicability:
      conditions: 'Fresh-market storage up to 2-4 weeks depending on maturity at pick'
    quantity:
      property: storage_temperature
      min: 7
      max: 12
      unit: degC
    evidence:
    - source_id: ctahr_fn32
      relation: supports
      locator: 'Optimum Storage Conditions and Chilling Injury sections'
  - id: ratoon-sucker-retention
    kind: recommendation
    statement: 'After harvesting the plant crop (1 plant crop yields 1 syncarp), remove excess slips and weak suckers and leave 1 to 2 vigorous basal suckers or subterranean ratoons to bear the second (ratoon) crop.'
    applicability:
      conditions: 'Healthy beds free of mealybug wilt or root rot; commonly 1-2 ratoon cycles'
    evidence:
    - source_id: ctahr_fn7
      relation: supports
      locator: 'Ratoon Crop Management (1-2 suckers/ratoons)'
    - source_id: uf_pineapple
      relation: supports
      locator: 'Waiting for Fruit (keep 1 ratoon, remove extra pups)'
    - source_id: tnau_pineapple
      relation: supports
      locator: 'Yield section (1 plant crop + 2 ratoons, up to 5 in Mauritius)'
  - id: investigate
    kind: descriptive
    statement: 'Diagnose pineapple decline with a two-part tug check: easily detached soft-rotting center heart leaves indicate Phytophthora heart rot, whereas whole-plant uplift with stripped blackened roots indicates root rot, pink-bronze inwardly curling leaves indicate ant-tended mealybug wilt, and twisted narrow heart growth indicates zinc crookneck deficiency.'
    applicability:
      conditions: 'Stunted, discolored, or collapsing plants in field or pots'
    evidence:
    - source_id: ctahr_pd106
      relation: supports
      locator: 'Disease Symptoms (Heart Rot vs Aboveground/Root Rot tug tests), pp. 3-4'
    - source_id: ctahr_fn7
      relation: supports
      locator: 'Pests and Diseases (mealybug wilt and nematodes)'
    - source_id: morton_pineapple
      relation: supports
      locator: 'Pests and Diseases (mealybug wilt symptoms and Zn crookneck)'
---

# Harvest, Ratoon, and Diagnose Pineapple

Once floral initiation begins (naturally at 35–80 leaves under cool/short days and ripening 5–7 months after flowering, totaling 18–24 months in commercial plantings or 18–32 months in backyard setups), managing [pineapple](../crops/pineapple.md) centers on accurate on-plant maturity timing, chilling-safe storage, clean ratoon selection, and rapid root/heart/wilt diagnostics[^ctahr_fn7][^uf_pineapple][^tnau_pineapple].

## Step 1: Time Harvest by Eyes and Base Color (Non-Climacteric!)

1. <a id="harvest-basal-yellow-flat-eyes"></a>Leave the fruit attached until flavor and sugars peak on the mother plant: unlike climacteric bananas or mangoes, pineapple has minimal starch reserves and **does NOT continue to sweeten once cut** (while shell color may yellow slightly indoors after harvest, eating quality is fixed at pick; green-picked fruit stays sour)[^ctahr_fn32][^morton_pineapple].
2. Check two visual cues together: the **basal 1/4 to 1/2 of the shell turns yellow** (for golden-ripening varieties; note some `'Queen'`/`'MD-2'` lines show flatter color cues), and individual fruitlet **"eyes" flatten from pointed to smooth and glossy** around the lower half while emitting sweet aroma[^ctahr_fn32][^uf_pineapple].
3. **Do not rely on pulling central crown leaves or thumping the fruit** to gauge ripeness; UH-CTAHR postharvest testing warns both methods are unreliable across cultivars and moisture conditions[^ctahr_fn32].

## Step 2: Cut Cleanly, Store Above Chilling Thresholds, and Select Ratoons

1. <a id="postharvest-storage-chilling"></a>Slice the peduncle cleanly leaving roughly **2 cm** of stem attached, keep the crown unbruised, and shade harvested fruit immediately[^ctahr_fn32]. Store whole pineapples at **7 to 12 °C (45 to 54 °F)** and 85–95% relative humidity; avoid holding partially ripe or green-shoulder fruit at or below **7 °C** for extended periods because chilling triggers internal brown spot ("blackheart") upon warming[^ctahr_fn32].
2. In kitchen prep, peel deeply enough to remove sunken eyes, **discard the woody core** (to prevent intestinal fiber-ball formation/bezoars), and never serve **unripe green fruit**, which causes painful throat irritation and severe purgation[^morton_pineapple].
3. <a id="ratoon-sucker-retention"></a>Each main stem bears a single syncarp. After harvest, twist off surplus slips and excess stems (save large clean ones to cure for new beds) and retain **1 to 2 vigorous suckers or underground ratoons** per healthy stool for a faster ratoon harvest ~12–15 months later[^ctahr_fn7][^uf_pineapple][^tnau_pineapple].

## Diagnostics and Troubleshooting (`Investigate`)

<a id="investigate"></a>Inspect stunted, yellowing, or wilting plants before replacing planting stock so oomycetes or wilt are not carried into fresh beds[^ctahr_pd106][^ctahr_fn7]:

- **Heart leaves pull free with soft, foul-smelling white rot at the meristem -> *Phytophthora* heart rot:** Caused by soil splash into the central whorl during cool/wet weather (*P. cinnamomi*, *P. parasitica*). Destroy badly rotted crowns, improve drainage, avoid overhead mud splash, and cure fresh propagules thoroughly[^ctahr_pd106].
- **Foliage turns reddish-purple or dull yellow and whole plant pulls out cleanly -> *Pythium*/*Phytophthora* root rot or nematodes:** Check root tips—translucent watery rot points to *Pythium arrhenomanes*, whereas blackened roots whose outer cortex strips off like a sleeve point to *Phytophthora*; gnarled galls indicate root-knot nematodes. Move future beds to acidic (pH 4.5–5.5) raised mounds and sanitize tools/shoes[^ctahr_pd106][^ctahr_fn7].
- **Pink-bronze leaf reddening, downward/inward leaf-tip rolling, and slow wilt from tips inward -> Mealybug wilt:** Check the white basal leaf sheaths and roots for *Dysmicoccus* mealybugs attended by ants; control ant colonies first and never harvest slips/suckers from wilt-symptomatic stools[^ctahr_fn7][^morton_pineapple].
- **Distorted, brittle, crooked central growth neck -> Zinc ("crookneck") or iron chlorosis:** Verify soil pH is not above 6.5–7.0 and apply foliar zinc sulfate (and ferrous sulfate where Fe is locked up in calcareous soil)[^tnau_pineapple][^morton_pineapple].

[^ctahr_fn32]: [Pineapple: Postharvest Quality-Maintenance Guidelines (UH-CTAHR F&N-32)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-32.pdf)
[^ctahr_fn7]: [Pineapple Cultivation in Hawaii (UH-CTAHR F&N-7)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-7.pdf)
[^ctahr_pd106]: [Heart and Root Rots of Pineapple (UH-CTAHR PD-106)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-106.pdf)
[^uf_pineapple]: [Pineapple - UF/IFAS Gardening Solutions](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/pineapple/)
[^morton_pineapple]: [Fruits of Warm Climates: Pineapple (Julia F. Morton)](https://hort.purdue.edu/newcrop/morton/pineapple.html)
[^tnau_pineapple]: [Horticulture :: Fruits :: Pineapple (TNAU Agritech Portal)](https://agritech.tnau.ac.in/horticulture/horti_fruits_pineapple.html)

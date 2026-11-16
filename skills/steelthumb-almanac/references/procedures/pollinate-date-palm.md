---
type: Procedure
title: Manual Spathe Pollination and Bunch Thinning in Date Palm
description: 'Pollination and fruit-load management procedure for dioecious date palm (Phoenix dactylifera): male pollen collection/drying/cold storage, cultivar stigma receptivity timing, strand or dried-pollen application, metaxenia maturity adjustment, and post-set bunch thinning.'
status: draft
sources:
- id: fao-ch4-climate
  title: 'FAO Date Palm Cultivation (Ch. IV): Climatic Requirements of Date Palm'
  resource: https://www.fao.org/4/y4360e/y4360e08.htm
- id: fao-ch8-pollinate
  title: 'FAO Date Palm Cultivation (Ch. VIII): Pollination and Bunch Management'
  resource: https://www.fao.org/4/y4360e/y4360e0c.htm
- id: fao-ch11-cal
  title: 'FAO Date Palm Cultivation (Ch. XI): Date Palm Technical Calendar'
  resource: https://www.fao.org/4/y4360e/y4360e0f.htm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: poll-date-pollen-prep
    kind: recommendation
    statement: 'Cut freshly opened male spathes early in the morning once browned and split (excluding Khamedj inflorescence-rot infected males), dry male strands or clusters in shade without direct sunlight or oven heat to prevent mold and viability loss, and store surplus dried pollen cool and dry (e.g., over CaCl2 desiccant at 4-7 C or frozen at -4 to -18 C) for off-season pollination.'
    applicability:
      conditions: 'Pollen harvesting, dehydration, and cold storage across asynchronous male/female bloom'
    quantity:
      property: annual pollen yield per good mature male palm
      min: 500
      max: 1000
      unit: g/palm
      basis: 'FAO target pollen output (avg ~700 g), sufficient for ~47-50 female palms (~15-20 g/female)'
    evidence:
    - source_id: fao-ch8-pollinate
      relation: supports
      locator: 'Sections I.2-4, early-morning spathe harvest, shade drying, CaCl2 desiccant @ 4-7 C or freezer storage, and Khamedj check'
    - source_id: fao-ch11-cal
      relation: supports
      locator: 'Section 3 July, 500-1000 g/male (avg 700 g) for ~47 females (~15-20 g/female)'
  - id: poll-date-spathe-timing
    kind: recommendation
    statement: 'Pollinate freshly cracked female spathes during warm midday hours (10:00-15:00, air temperature >=18 C) within 2-4 days of opening and repeat once 2-4 days later (or repeat if rain falls within 4-6 hours to 2-3 days), respecting cultivar stigma windows such as only ~3 days for ''Medjool'' versus 7-12 days for ''Deglet Nour''.'
    applicability:
      conditions: 'Spring pollination window (March-April Northern Hemisphere; July-August Southern Hemisphere)'
    quantity:
      property: optimal initial pollination delay after female spathe cracking
      min: 2
      max: 4
      unit: days
      basis: 'FAO recommended initial pass before stigma receptivity drops sharply after 7-10 days'
    evidence:
    - source_id: fao-ch8-pollinate
      relation: supports
      locator: 'Sections I.4, I.6, and Table 60; Medjool 3 d vs Deglet Nour 7-12 d receptivity and 10:00-15:00 window'
    - source_id: fao-ch4-climate
      relation: supports
      locator: 'Section 2, repeat pollination when rain occurs within 4-6 hours'
    - source_id: fao-ch11-cal
      relation: supports
      locator: 'Section 3 July, 10:00-15:00 >=18 C, 2-3 day repeat, and 2-3 day post-rain re-pollination check'
  - id: poll-date-application-method
    kind: recommendation
    statement: 'Apply pollen either by inverting 2-3 fresh male flower strands inside the female cluster (tying the outer bunch tips 5-7 cm from ends with palm-leaflet twine) or by dusting/puffing dried viable pollen mixed 1:4 to 1:10 with non-perfumed talc or wheat flour (only ~10% pollen for ''Medjool'' to limit overset); deploy early-ripening metaxenia males like ''Fard No. 4'' where escaping autumn rain is critical.'
    applicability:
      conditions: 'Manual crown climbing and ground-puffer pollination across commercial date cultivars'
    quantity:
      property: fresh male strands inserted per female inflorescence
      min: 2
      max: 3
      unit: strands
      basis: 'USDA Indio / FAO standard sufficient across nearly 100 date cultivars'
    evidence:
    - source_id: fao-ch8-pollinate
      relation: supports
      locator: 'Sections I.1.1, I.1.3, I.4; 2-3 male strands, 5-7 cm tip tie, 1:4 to 1:10 filler, and Fard 4 metaxenia'
    - source_id: fao-ch11-cal
      relation: supports
      locator: 'Section 3 July, Medjool low-pollen ratio (10% pollen/talc) and twice-per-spathe application'
  - id: poll-date-thinning-tie
    kind: recommendation
    statement: 'Retain roughly 10 healthy leaves per fruit bunch, thin excess berries by cutting back the outer tips or removing roughly one-third of interior strands while leaving 5-6 cm basal stubs (aiming for ~30 spikelets x 10 fruits in ''Medjool'' vs 45-50 x 20-25 in ''Barhee''), and gently bend and tie thinning-balanced stalks with two ropes to upper and lower petioles before heavy fruit snaps the fruitstalk.'
    applicability:
      conditions: 'Post-pollination fruit sizing, alternate-bearing prevention, and stalk support (6-8 weeks post-pollination)'
    quantity:
      property: minimum functional leaves retained per fruiting bunch
      value: 10
      unit: leaves/bunch
      basis: 'FAO leaf-to-bunch equilibrium preventing biennial bearing and small skinny fruit'
    evidence:
    - source_id: fao-ch11-cal
      relation: supports
      locator: 'Section 3 April/May-September, spine trimming, 10 leaves/bunch, 1/3 inside strand thinning w/ 5-6 cm stub, Barhee/Medjool targets, and two-rope stalk support'
    - source_id: fao-ch8-pollinate
      relation: supports
      locator: 'Section II, fruit thinning benefits against alternate bearing and poor fruit size'
  relations:
  - predicate: applies_to
    target: /crops/date-palm.md
---

This procedure covers male pollen collection and preservation, warm midday spathe pollination, metaxenia timing, and post-set bunch thinning for dioecious [date palm](../crops/date-palm.md).

## 1. Preparing Palm Crowns and Harvesting Viable Male Pollen

<a id="poll-date-pollen-prep"></a>
1. Ahead of bloom, trim sharp lower petiolar spines ("dethorning") from the **20–25 outer leaves** around the crown zone so workers can safely reach emerging spathes and maturing bunches[^fao-ch11-cal].
2. Inspect male inflorescences before cutting: **never harvest pollen from males showing Khamedj inflorescence rot (*Mauginiella scaettae*)**, because contaminated pollen transmits spores directly into female flowers[^fao-ch8-pollinate].
3. Cut freshly cracked brown male spathes **early in the morning** to avoid wind/bee pollen loss; never bake moist pollen in direct sun or near heat sources, which destroys viability[^fao-ch8-pollinate].
4. Spread strands thinly on paper in a shaded, dry room or wire-screen trays to dry immediately (preventing molds), then test viability and store excess dry pollen over **CaCl2 desiccant (500 g per 2–3 kg pollen) in airtight jars at 4–7 °C** or frozen (**-4 to -18 °C**) for early-season female spathes that open ahead of males[^fao-ch8-pollinate]. A healthy mature male produces **500–1,000 g** of pollen annually (~700 g average), enough for ~47–50 female palms[^fao-ch11-cal].

## 2. Spathe Opening and Timing Windows

<a id="poll-date-spathe-timing"></a>
1. Pollinate only between **10:00 a.m. and 3:00 p.m.** when air temperatures are **>=18 °C** (35 °C supports peak pollen tube germination; cold early mornings reduce set by 10–15%)[^fao-ch8-pollinate][^fao-ch11-cal].
2. Apply pollen **within 2 to 4 days after a female spathe cracks** and make a **second pass 2 to 4 days later** (especially during cool springs); repeat if rain washes spathes within **4–6 hours** (or 2–3 days per stricter calendar protocols)[^fao-ch4-climate][^fao-ch8-pollinate][^fao-ch11-cal].
3. Prioritize tight-window cultivars first: pistil receptivity drops sharply after **only ~3 days in `'Medjool'`**, compared with ~8 days in `'Ghars'` and **7–12 days in `'Deglet Nour'`** (beyond receptivity limits, >40% seedless parthenocarpic *sich* fruit develops)[^fao-ch8-pollinate].
4. When cold spring snaps follow pollination, slip a fastened **kraft paper bag (40–70 cm)** over the pollinated spathe for **8–10 days (up to 2–3 weeks)** to retard stigma drying and protect ovule fertilization, then remove before bunch elongation[^fao-ch8-pollinate][^fao-ch11-cal].

## 3. Manual Pollination and Metaxenia Selection

<a id="poll-date-application-method"></a>
1. Gently peel open splitting female spathe bracts without bruising inner flowers[^fao-ch11-cal]:
   - **Fresh male strands (standard crown method)**: shake pollen gently over the female cluster, insert **2 to 3 fresh male strands upside down** lengthwise among the female spikelets, and lightly tie the cluster tips **5–7 cm from their outer ends** with a palm-leaflet strip or twine so strands stay together during rapid growth[^fao-ch8-pollinate].
   - **Dried pollen (cotton / hand bulb puffer)**: dust walnut-sized cotton wads or blow diluted pollen-filler mixtures (**1:4** to **1:10** pollen to unperfumed talc or wheat flour—`'Medjool'` benefits from ~**10% pollen dilution** to prevent excessive thinning labor) into cracked spathes[^fao-ch8-pollinate][^fao-ch11-cal].
2. Where early autumn rain threatens ripe fruit, choose pollen from early-ripening **metaxenia** males such as **`'Fard No. 4'`**, which can advance harvest maturity by roughly **2 weeks**[^fao-ch8-pollinate].

## 4. Bunch Removal, Thinning, and Stalk Support (6–8 Weeks Post-Pollination)

<a id="poll-date-thinning-tie"></a>
1. Remove excess/poorly set bunches to balance load at approximately **10 functional leaves per fruiting bunch** (start with 1 bunch in year 1 of bearing, 2 in year 2, scaling to evenly spaced crown rings on mature palms) to avoid alternate bearing[^fao-ch11-cal][^fao-ch8-pollinate].
2. Trim back outer strand tips at pollination (~1/3 on long strands) and **thin out roughly one-third of interior spikelets 6–8 weeks post-set**, leaving **5–6 cm basal stubs** (cutting flush invites drying and fungal entry)[^fao-ch11-cal]:
   - Target **`'Barhee'`**: ~**45–50 spikelets/bunch × 20–25 fruits/spikelet** (900–1,250 fruits, ~13.5–18.8 kg/bunch)[^fao-ch11-cal].
   - Target **`'Medjool'`**: ~**30 spikelets/bunch × 10 fruits/spikelet** (~300 fruits, ~6 kg/bunch for premium large fruit)[^fao-ch11-cal].
3. Once bunches are thinned and stalks remain pliable, **pull down and position bunches gently with both hands** so they clear sharp petioles without kinking, and tie each fruitstalk with **two support ropes** anchored to both the upper and lower fronds[^fao-ch11-cal].

[^fao-ch4-climate]: [FAO Date Palm Cultivation (Ch. IV): Climatic Requirements of Date Palm](https://www.fao.org/4/y4360e/y4360e08.htm)
[^fao-ch8-pollinate]: [FAO Date Palm Cultivation (Ch. VIII): Pollination and Bunch Management](https://www.fao.org/4/y4360e/y4360e0c.htm)
[^fao-ch11-cal]: [FAO Date Palm Cultivation (Ch. XI): Date Palm Technical Calendar](https://www.fao.org/4/y4360e/y4360e0f.htm)

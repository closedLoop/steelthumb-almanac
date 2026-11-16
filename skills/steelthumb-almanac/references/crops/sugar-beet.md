---
type: Crop
title: 'Sugar Beet'
description: 'Biennial temperate root crop (Beta vulgaris subsp. vulgaris sucrose cultivars, distinct from culinary table beet) managed on deep stone-free alkaline-tolerant beds for high-purity root sucrose accumulation.'
status: draft
sources:
  - id: grin_betavulgaris
    title: 'USDA-ARS GRIN-Global: Beta vulgaris L. subsp. vulgaris'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057'
  - id: uw_sugarbeet
    title: 'UW/NDSU/UMN Extension: Sugarbeet (Alternative Field Crops Manual)'
    resource: 'https://corn.agronomy.wisc.edu/Crops/Sugarbeet.aspx'
  - id: umn_boron
    title: 'UMN Extension: Boron in Minnesota Soils'
    resource: 'https://extension.umn.edu/micro-and-secondary-macronutrients/boron-minnesota-soils'
  - id: umn_nitrogen
    title: 'UMN Extension: Sugarbeet Fertilizer Guidelines'
    resource: 'https://extension.umn.edu/crop-specific-needs/sugarbeet-fertilizer-guidelines'
  - id: ndsu_a1698
    title: 'NDSU Extension Pub. A1698: Sugarbeet Production Guide'
    resource: 'https://www.ndsu.edu/agriculture/sites/default/files/2022-01/a1698.pdf'
  - id: smbsc_2024
    title: 'Southern Minnesota Beet Sugar Cooperative: 2024 Sugar Beet Production Guide'
    resource: 'https://www.smbsc.com/agronomy/Quicksheets/2024%20SMBSC%20Sugar%20Beet%20Production%20Guide.pdf'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  category: aquatic-and-specialty
  taxon: 'Beta vulgaris L. subsp. vulgaris (Sucrose / Altissima Group)'
  claims:
    - id: sugar-beet-botany-and-sucrose
      kind: descriptive
      statement: 'Sugar beet (Beta vulgaris L. subsp. vulgaris, distinct from culinary red table beet) is a biennial temperate crop grown as a first-year annual for conical white taproots yielding 13-22% fresh-weight sucrose while sending fibrous feeder roots 1.5-2.4 m (5-8 ft) deep.'
      quantity:
        property: root_sucrose_fraction
        unit: percent
        min: 13.0
        max: 22.0
        basis: 'Fresh taproot sucrose concentration at autumn harvest'
      applicability:
        conditions: 'Deep temperate soils free of stones and compacted hardpans.'
      evidence:
        - source_id: grin_betavulgaris
          relation: supports
          locator: 'Taxon record 7057 (Beta vulgaris subsp. vulgaris, sugar beet group)'
        - source_id: uw_sugarbeet
          relation: supports
          locator: 'Botany, 13-22% sucrose concentration, and 5-8 ft rooting depth'
    - id: sugar-beet-ph-and-lime-tolerance
      kind: recommendation
      statement: 'Grow sugar beet in stone-free well-drained beds between pH 6.0 and 8.0, avoiding acidic ground below pH 6.0 unless limed to pH 7.0 or higher (using precipitated calcium carbonate / lime above 3 ton/ac when below pH 6.5 where Aphanomyces root rot threatens).'
      quantity:
        property: soil_ph
        unit: pH
        min: 6.0
        max: 8.0
        basis: 'Acceptable soil pH range; >=7.0 preferred on Aphanomyces-prone soils'
      applicability:
        conditions: 'Temperate loam and silt-loam beds; also determines P soil-test method (Olsen P above pH 7.0).'
      evidence:
        - source_id: uw_sugarbeet
          relation: supports
          locator: 'Soil pH 6.0-8.0 and liming acidic ground below 6.0 to >=7.0'
        - source_id: smbsc_2024
          relation: supports
          locator: 'Neutral pH 7.0 target and spent lime / PCC threshold for Aphanomyces'
        - source_id: ndsu_a1698
          relation: supports
          locator: 'Olsen phosphorus testing on calcareous soils above pH 7.0'
    - id: sugar-beet-seeding-and-spacing
      kind: recommendation
      statement: 'Direct-seed into a firm fine seedbed at 2.0-3.8 cm (0.75-1.5 in) depth in 45-60 cm (18-24 in, 22 in standard) rows thinned to ~11-13 cm (4.5-5 in) apart (175-200 uniform plants per 100 ft of row), keeping in-furrow starter N + K2O at or below 5.6 kg/ha (5 lb/ac) to prevent seedling salt burn.'
      quantity:
        property: seeding_depth
        unit: cm
        min: 2.0
        max: 3.8
        basis: '0.75-1.5 in across UW/NDSU/SMBSC spring planting windows'
      applicability:
        conditions: 'Early spring planting once topsoil drains and warms; precision shallow placement prevents crusted stand gaps.'
      evidence:
        - source_id: uw_sugarbeet
          relation: supports
          locator: '0.75-1.5 in depth, 18-24 in rows, firm shallow spring tillage'
        - source_id: ndsu_a1698
          relation: supports
          locator: '1-1.25 in depth, 4.5-5 in spacing in 22 in rows, <=5 lb/ac N+K2O salt limit'
        - source_id: smbsc_2024
          relation: supports
          locator: '1-1.5 in seed depth and target stand uniformity'
    - id: sugar-beet-boron-heart-rot
      kind: recommendation
      statement: 'Inspect young crown leaves 50-80 days after planting for stunted curled yellow centers, brittle cracked petioles, and blackened dead growing points (heart rot) caused by boron deficiency; maintain 31-200 ppm foliar boron and broadcast 2.2-4.5 kg B/ha (2-4 lb/ac) preplant only where soil tests below 1.0 ppm B because excess boron above 3 lb/ac is phytotoxic.'
      quantity:
        property: foliar_boron_sufficiency
        unit: ppm
        min: 31
        max: 200
        basis: 'Young mature leaf blade concentration sampled 50-80 days after planting'
      applicability:
        conditions: 'Coarse, leached, low-organic-matter, or drought-prone calcareous soils where boron availability drops.'
      evidence:
        - source_id: umn_boron
          relation: supports
          locator: 'Heart rot crown symptoms, 31-200 ppm sufficiency, <1.0 ppm soil test threshold, toxicity caution'
        - source_id: smbsc_2024
          relation: supports
          locator: 'Boron deficiency symptoms and management notes'
    - id: sugar-beet-nitrogen-exhaustion-and-crown-hygiene
      kind: recommendation
      statement: 'Manage nitrogen strictly to exhaust available soil nitrate before harvest—excess or late N dilutes root sucrose and raises soluble sodium, potassium, and amino-N impurities—and cultivate cleanly without throwing soil onto beet crowns, which triggers Rhizoctonia crown rot.'
      applicability:
        conditions: 'Avoid siting immediately after alfalfa or heavy fresh manure; protect crowns from soil hilling and mechanical scarring.'
      evidence:
        - source_id: umn_nitrogen
          relation: supports
          locator: 'Nitrogen impact on sucrose purity vs extraction impurities and deep nitrate credits'
        - source_id: smbsc_2024
          relation: supports
          locator: 'Do not throw soil on crowns (Rhizoctonia solani management)'
    - id: sugar-beet-autumn-sucrose-ripening
      kind: descriptive
      statement: 'After full canopy formation (~90 days after emergence), bright sunny days around 18-27 C (65-80 F) paired with cool nights around 4-10 C (40-50 F) drive peak sucrose translocation and storage ahead of late-September to October lifting and clean leaf defoliation.'
      quantity:
        property: ripening_night_temperature
        unit: F
        min: 40
        max: 50
        basis: 'Cool autumn nights following sunny 65-80 F days starting >90 days after emergence'
      applicability:
        conditions: 'Frost-hardy autumn sugar-accumulation window prior to frozen-ground lifting.'
      evidence:
        - source_id: uw_sugarbeet
          relation: supports
          locator: 'Climatic sucrose-accumulation physiology, late Sept-Oct lifting, and complete defoliation before storage'
---

# Sugar Beet

<a id="sugar-beet-botany-and-sucrose"></a>**Sugar beet** comprises specialized white, conical sucrose cultivars of *Beta vulgaris* L. subsp. *vulgaris* bred to accumulate 13-22% fresh-weight sucrose in deep taproots, making it botanically conspecific with but agronomically and culinary distinct from shallow red culinary [Beet](../crops/beet.md) cultivars grown for tender tops and small boiled roots[^grin_betavulgaris][^uw_sugarbeet]. A healthy sugar beet develops a deep, fibrous feeder root system descending 1.5-2.4 m (5-8 ft), demanding deep, stone-free, non-compacted soil profiles for smooth root geometry and high sugar purity[^uw_sugarbeet].

See linked procedures for [Establishing and Thinning Sugar Beet on Stone-Free Limed Beds](../procedures/establish-sugar-beet.md) and [Autumn Sucrose Lifting, Defoliation, and Root Sugar Preparation](../procedures/harvest-sugar-beet.md), plus the source evaluation in [Sugar Beet Research Notes](../sources/sugar-beet-research.md).

## Quick Reference

| Topic | Operational Guidance | Key Constraints / Evidence |
| --- | --- | --- |
| **Material** | Sucrose cultivars of *Beta vulgaris* subsp. *vulgaris* (monogerm/hybrid beet seed); distinct from garden [Beet](../crops/beet.md)[^grin_betavulgaris][^uw_sugarbeet] | Seedlings are salt-sensitive and require monogerm precision or hand thinning[^ndsu_a1698] |
| **Site / Soil / pH** | Deep stone-free loam/silt loam; tolerant of calcareous soils (**pH 6.0-8.0**, **>=7.0** target)[^uw_sugarbeet][^smbsc_2024] | Do not plant <pH 6.0 without liming to >=7.0; below pH 6.5 *Aphanomyces* rot escalates[^uw_sugarbeet][^smbsc_2024] |
| **Planting / Spacing** | Direct-seed **2.0-3.8 cm** (0.75-1.5 in) deep in **45-60 cm** (22 in standard) rows thinned to **11-13 cm** (4.5-5 in)[^uw_sugarbeet][^ndsu_a1698] | Cap in-furrow N + K2O starter at <=5.6 kg/ha (5 lb/ac) to avoid germination injury[^ndsu_a1698] |
| **Care / Fertility** | Moderate early N calibrated so nitrate is exhausted by late summer; maintain boron if soil <1.0 ppm[^umn_nitrogen][^umn_boron] | Excess/late N depresses sucrose purity and raises extraction impurities; never throw soil onto crowns[^umn_nitrogen][^smbsc_2024] |
| **Diagnostics** | Check young center leaves 50-80 DAP: curled/yellow dwarf center, brittle cracked petioles, black growing point (**heart rot** = B deficiency); check crown vs root lesions (*Rhizoctonia* vs *Cercospora* spots)[^umn_boron][^uw_sugarbeet][^smbsc_2024] | Foliar B sufficiency is 31-200 ppm; >3 lb/ac preplant B can cause boron toxicity burn[^umn_boron] |
| **Harvest & Prep** | Wait through cool autumn ripening (**65-80 F** sunny days, **40-50 F** nights after ~90 DAE); lift late Sept-Oct[^uw_sugarbeet] | Trim/defoliate green leaves & woody crown tops cleanly before cool humid storage or slicing/hot-water sucrose extraction[^uw_sugarbeet] |
| **Safety / Culinary** | Wash soil thoroughly, peel woody skin/crown, slice roots thin and hot-water diffuse/boil rather than eating high-oxalate leafy crowns or earthy raw skin; handle boron amendments carefully | Never graze or eat wilted nitrate-spiked or rotten frosted roots; maintain narrow B application rate[^umn_boron] |
| **Sources / Gaps** | Grounded in USDA-ARS GRIN, UW/NDSU/UMN Extension, NDSU Pub. A1698, and SMBSC 2024 Guide[^grin_betavulgaris][^uw_sugarbeet][^ndsu_a1698][^smbsc_2024] | Small-scale home-kitchen hot-water diffuser recovery yields remain less documented than farm agronomy |

## Soil Architecture, pH Tolerance, and Seeding Geometry

<a id="sugar-beet-ph-and-lime-tolerance"></a>Unlike acid-loving berries, sugar beet excels in neutral to moderately alkaline soils (**pH 6.0-8.0**, targeting **pH 7.0 or slightly above**) and tolerates calcareous ground well[^uw_sugarbeet][^smbsc_2024]. Planting into acid soil below pH 6.0 stunts stands and invites severe damping-off and chronic root rot; commercial Minnesota guidelines recommend applying over 3 ton/ac of agricultural or spent lime (precipitated calcium carbonate) whenever soil pH sits below 6.5 specifically to suppress *Aphanomyces cochlioides*[^uw_sugarbeet][^smbsc_2024]. Because calcareous soils above pH 7.0 tie up phosphorus differently from acid soils, use the Olsen soil P test rather than Bray-1 when calibrating preplant phosphate[^ndsu_a1698].

<a id="sugar-beet-seeding-and-spacing"></a>Because sugar beet has small seeds with low emergence vigor through soil crusts, prepare a firm, smooth, stone-free bed with only shallow spring tillage (~2.5-5 cm / 1-2 in) to preserve seed-zone moisture[^uw_sugarbeet]. Direct-seed cleanly at **2.0-3.8 cm** (0.75-1.5 in, typically 1-1.25 in) in rows 45-60 cm apart (56 cm / 22 in standard) and thin early to one uniform seedling every ~11-13 cm (4.5-5 in, targeting ~175-200 plants per 100 ft of row or 30,000-40,000 plants/ac)[^uw_sugarbeet][^ndsu_a1698][^smbsc_2024]. Never place high-salt starter blends with the seed: keep total in-furrow N + K2O at or below 5.6 kg/ha (5 lb/ac)[^ndsu_a1698].

## Nutrient Balance, Boron Heart Rot, and Crown Hygiene

<a id="sugar-beet-boron-heart-rot"></a>Boron nutrition requires vigilant midseason inspection because boron is immobile inside the plant and moves slowly toward the meristem during dry summer periods on sandy, leached, or high-pH beds[^umn_boron]. Deficiency strikes the newest crown foliage first (typically around 50-80 days after planting): young heart leaves dwarf, curl, and yellow; petioles become brittle with corky transverse surface cracks; and the terminal bud blackens and dies, progressing into dry internal blackened **heart rot** inside the crown[^umn_boron][^smbsc_2024]. Tissue sufficiency at 50-80 DAP sits between **31 and 200 ppm B**; apply 2.2-4.5 kg/ha (2-4 lb B/ac) broadcast and incorporated preplant only when soil tests read under 1.0 ppm B, never exceeding ~3-4 lb B/ac or banding near seed because boron's toxicity threshold sits dangerously close to deficiency[^umn_boron].

<a id="sugar-beet-nitrogen-exhaustion-and-crown-hygiene"></a>Unlike leafy garden greens, excess nitrogen is counterproductive in sugar beets: high soil nitrate late in the season prolongs green top growth, lowers taproot sucrose concentration, and elevates sodium, potassium, and alpha-amino nitrogen impurities that make extracted syrup dark, salty, and hard to crystallize[^umn_nitrogen][^uw_sugarbeet]. Account for deep subsoil nitrate before fertilizing, avoid siting sugar beets directly after alfalfa or heavy fresh manure, and during mechanical or hand weeding never push soil up onto exposed root crowns—trapping moist soil against petioles promotes *Rhizoctonia solani* crown and root rot, distinct from circular gray *Cercospora beticola* foliar leaf spots or powdery white *Erysiphe betae* mildew on mature leaves[^umn_nitrogen][^smbsc_2024][^uw_sugarbeet].

## Cool Autumn Ripening and Sucrose Lifting

<a id="sugar-beet-autumn-sucrose-ripening"></a>Once plants achieve full vegetative leaf cover (~90 days after emergence), root weight and sugar percentage climb steeply whenever crisp sunny autumn days (**18-27 C / 65-80 F**) pair with chilly nights (**4-10 C / 40-50 F**), which slow vegetative respiration while keeping photosynthesis pumping sucrose down into the taproot[^uw_sugarbeet]. Delay lifting until late September through October (just ahead of hard ground freezing) to capture peak sucrose; immediately upon lifting, cut off green petioles and woody crown tissue cleanly without gouging root shoulders so respiratory sugar loss and storage rot stay minimal[^uw_sugarbeet].

## References

[^grin_betavulgaris]: [USDA-ARS GRIN-Global Taxonomy Detail: Beta vulgaris L. subsp. vulgaris](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057)
[^uw_sugarbeet]: [UW/NDSU/UMN Extension: Sugarbeet (Alternative Field Crops Manual)](https://corn.agronomy.wisc.edu/Crops/Sugarbeet.aspx)
[^umn_boron]: [University of Minnesota Extension: Boron in Minnesota Soils](https://extension.umn.edu/micro-and-secondary-macronutrients/boron-minnesota-soils)
[^umn_nitrogen]: [University of Minnesota Extension: Sugarbeet Fertilizer Guidelines](https://extension.umn.edu/crop-specific-needs/sugarbeet-fertilizer-guidelines)
[^ndsu_a1698]: [NDSU Extension Pub. A1698: Sugarbeet Production Guide](https://www.ndsu.edu/agriculture/sites/default/files/2022-01/a1698.pdf)
[^smbsc_2024]: [Southern Minnesota Beet Sugar Cooperative: 2024 Sugar Beet Production Guide](https://www.smbsc.com/agronomy/Quicksheets/2024%20SMBSC%20Sugar%20Beet%20Production%20Guide.pdf)

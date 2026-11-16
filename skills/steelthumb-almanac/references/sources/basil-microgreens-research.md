---
type: Source
title: 'Research Notes and Source Synthesis: Basil Microgreens'
description: 'Evidence audit, mucilage dry-sowing biology, seeding-rate divergences, seed-borne disease management, and chilling-injury synthesis for Ocimum basilicum microgreens.'
status: draft
sources:
  - id: grin_ocimum_basilicum
    title: 'GRIN-Global Taxonomy: Ocimum basilicum L.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25478'
  - id: vt_basil_mucilage
    title: 'The Production and Function of Mucilage by Sweet Basil (Ocimum basilicum L.) Seed — VTechWorks'
    resource: 'https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361'
  - id: usu_microgreens
    title: 'Grow Your Own Microgreens — Utah State University Extension'
    resource: 'https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf'
  - id: usu_basil_garden
    title: 'How to Grow Basil in Your Garden — USU Extension'
    resource: 'https://extension.usu.edu/yardandgarden/research/basil-in-the-garden'
  - id: purdue_ho189
    title: 'Growing Basil (HO-189) — Purdue Extension'
    resource: 'https://www.extension.purdue.edu/extmedia/ho/ho-189.html'
  - id: johnny_yield_trial
    title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf'
  - id: johnny_production_pdf
    title: 'Microgreens Production Tech Sheet — Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf'
  - id: johnny_genovese_basil
    title: 'Basil, Genovese — Microgreen Seed (3303M)'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-genovese-microgreen-seed-3303M.html'
  - id: johnny_italian_basil
    title: 'Basil, Italian Large Leaf Organic Microgreen Seed (944MG)'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-italian-large-leaf-organic-microgreen-seed-944MG.html'
  - id: johnny_dark_opal_basil
    title: 'Basil, Dark Opal — Microgreen Seed (902M)'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-dark-opal-microgreen-seed-902M.html'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens — Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: psu_food_safety
    title: 'Ensuring Food Safety in Microgreens Production — Penn State Extension'
    resource: 'https://extension.psu.edu/ensuring-food-safety-in-microgreens-production'
  - id: ufl_microgreens
    title: 'Microgreens — UF/IFAS Gardening Solutions'
    resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/'
  - id: cornell_downy_mildew
    title: 'Managing Basil Downy Mildew in the Greenhouse — Cornell Vegetables'
    resource: 'https://www.vegetables.cornell.edu/pest-management/disease-factsheets/basil-downy-mildew/managing-basil-downy-mildew-in-the-greenhouse/'
  - id: uconn_downy_mildew
    title: 'Downy Mildew on Basil in the Greenhouse (EXT034) — UConn Extension'
    resource: 'https://extension.uconn.edu/publication/downy-mildew-on-basil-in-the-greenhouse/'
  - id: ncsu_fusarium_basil
    title: 'Fusarium Wilt of Basil — NC State Extension Growing Small Farms'
    resource: 'https://growingsmallfarms.ces.ncsu.edu/growingsmallfarms-fusariumbasil/'
  - id: egro_chilling_e306
    title: 'Preventing Chilling Injury on Sweet Basil — e-GRO Edible Alert Vol. 3 No. 6'
    resource: 'https://e-gro.org/pdf/E306.pdf'
  - id: rutgers_fs1283
    title: 'Ultra-Niche Crops Series: Basil Postharvest Handling and Food Safety — Rutgers Cooperative Extension (FS1283)'
    resource: 'https://extension.rutgers.edu/fs1283'
  - id: purdue_foodlink
    title: 'Microgreens — FoodLink, Purdue Extension'
    resource: 'https://extension.purdue.edu/foodlink/food.php?food=microgreens'
  - id: pmc9864543_review
    title: 'Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: basil-seeding-density-divergence
      kind: descriptive
      statement: 'Primary production guides span 5 g to 28 g of dry Ocimum basilicum seed per 1020 flat: Johnny''s recommends 5–6.5 g (harvested at 19–25.5 d first true leaf for 5.5–7.5 oz), PSU trialed 10–15 g averaging 164.5 g in 2 weeks, and USU Extension specifies 28 g/flat finishing in 12–16 days.'
      evidence:
        - source_id: johnny_yield_trial
          relation: supports
          locator: '2017 Yield Trial averages (944M 6.5 g -> 7.5 oz / 19 d; 924MG 6 g -> 5.5 oz / 25.5 d; 902M 5 g -> 6 oz / 25.5 d)'
        - source_id: psu_growing_microgreens
          relation: qualifies
          locator: 'PSU 10–15 g rate averaging 164.5 g/tray (0.36 lb) in 2 weeks'
        - source_id: usu_microgreens
          relation: qualifies
          locator: 'USU Table 1 dense 28 g/tray, 12–16 d protocol'
    - id: basil-postharvest-chilling-exception
      kind: descriptive
      statement: 'Whereas Penn State cites 41 °F (5 °C) dark refrigeration for general microgreens shelf life, e-GRO (E306) and Rutgers (FS1283) document rapid chilling injury on Ocimum basilicum below 50–54 °F (10–12 °C), fixing the safe holding range at 54–55 °F (12–13 °C) at 90–95% RH.'
      evidence:
        - source_id: psu_growing_microgreens
          relation: qualifies
          locator: '41 °F generic microgreen cold storage rule'
        - source_id: egro_chilling_e306
          relation: contradicts
          locator: 'Sweet basil chilling injury below 50–54 °F (<10–12 °C)'
        - source_id: rutgers_fs1283
          relation: supports
          locator: '54–55 °F (12–13 °C) optimal holding recommendation'
---

This synthesis records primary evidence reviewed for [Basil Microgreens](../crops/basil-microgreens.md) (*Ocimum basilicum* L., microgreen stage).

## Source Base Summary

1. **Botany & Seed Mucilage Mechanism:** USDA GRIN-Global (`id=25478`) establishes *Ocimum basilicum* L. in Lamiaceae [^grin_ocimum_basilicum]. Virginia Tech VTechWorks (`ec766826-ac8a-4d95-8051-111228b80361`) characterizes pericarp columnar mucilage unfolding within minutes of hydration (`4×` seed water uptake, soil anchoring, and germination impairment if chemically stripped) [^vt_basil_mucilage].
2. **Indoor Propagation & Cultivar Benchmarks:** USU Extension supplies warm root-zone setpoints (`74 °F` germ, `72/68 °F` day/night), `"Presoak: no"`, blackout cover (`4–7 d`), bottom watering (`200 mL/day`), and constant airflow [^usu_microgreens]; UF/IFAS adds `"light cover"` guidance for delicate misted basil [^ufl_microgreens]; Purdue `HO-189` and USU garden guides document warm-season sensitivity [^purdue_ho189][^usu_basil_garden]; Johnny's `8079` Production Tech Sheet, Yield Trial PDF, `3303M`, `944MG`, and `902M` quantify green vs purple maturity lag (`19 d` vs `25.5 d`) and light aromatic seeding weights (`5–6.5 g/flat`) [^johnny_production_pdf][^johnny_yield_trial][^johnny_genovese_basil][^johnny_italian_basil][^johnny_dark_opal_basil]; PSU Extension adds 2-week unlit `164.5 g` yield and live-tray marketing [^psu_growing_microgreens].
3. **Seed-Borne Disease IPM:** Cornell Vegetables (McGrath 2021) and UConn Extension (`EXT034`, May 2024) provide definitive epidemiology and steam-treated seed protocols for *Peronospora belbahrii* downy mildew—explicitly explaining why mucilage precludes hot-water baths [^cornell_downy_mildew][^uconn_downy_mildew]. NC State Growing Small Farms covers seed-borne *Fusarium oxysporum* f. sp. *basilici* [^ncsu_fusarium_basil].
4. **Chilling Injury, Hygiene & Phytonutrients:** e-GRO (`E306.pdf`) and Rutgers (`FS1283`) prove `54–55 °F` (`12–13 °C`) chilling-safe postharvest rules and afternoon `4 PM` harvest benefits [^egro_chilling_e306][^rutgers_fs1283]; Penn State Food Safety and Purdue FoodLink govern clean tools, mold disposal, and consumer rinse [^psu_food_safety][^purdue_foodlink]; `PMC9864543` records Opal basil vitamin K / phylloquinone richness [^pmc9864543_review].

<a id="basil-seeding-density-divergence"></a>
<a id="basil-postharvest-chilling-exception"></a>
## Explicit Conflicts & Remaining Evidence Gaps

- **Seeding weight (`5–6.5 g` vs `10–15 g` vs `28 g`):** Johnny's light aromatic true-leaf runs (`5–6.5 g`) maximize individual leaf airflow and aroma, PSU sits mid-range (`10–15 g`), and USU reaches `28 g/1020 flat` (`12–16 d`) with aggressive fan ventilation—never collapsed into a single deceptive average [^johnny_yield_trial][^psu_growing_microgreens][^usu_microgreens].
- **Generic `41 °F` cold chain vs `54–55 °F` basil chilling threshold:** Penn State's generic `41 °F` microgreen refrigeration guidance applies strictly to cool-season crops and directly conflicts with sweet basil physiology (`e-GRO E306` / `Rutgers FS1283`) [^psu_growing_microgreens][^egro_chilling_e306][^rutgers_fs1283].
- **Remaining Gaps:** Replicated microgreen bench comparisons measuring *Fusarium*/*Pythium* incidence between steam-treated vs raw *Ocimum basilicum* seed lots, quantitative phenylpropanoid (`estragole`) levels specifically at the 1st true-leaf microgreen stage across cultivars, and standardized green-vs-purple harvest offset schedules for mixed trays.

[^grin_ocimum_basilicum]: [GRIN-Global: Ocimum basilicum L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25478)
[^vt_basil_mucilage]: [Virginia Tech VTechWorks: Production and Function of Mucilage by Sweet Basil Seed](https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf)
[^usu_basil_garden]: [USU Extension: How to Grow Basil in Your Garden](https://extension.usu.edu/yardandgarden/research/basil-in-the-garden)
[^purdue_ho189]: [Purdue Extension: Growing Basil (HO-189)](https://www.extension.purdue.edu/extmedia/ho/ho-189.html)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_production_pdf]: [Johnny's Selected Seeds: Microgreens Production Tech Sheet](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf)
[^johnny_genovese_basil]: [Johnny's Selected Seeds: Basil, Genovese Microgreen Seed (3303M)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-genovese-microgreen-seed-3303M.html)
[^johnny_italian_basil]: [Johnny's Selected Seeds: Basil, Italian Large Leaf Organic Microgreen Seed (944MG)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-italian-large-leaf-organic-microgreen-seed-944MG.html)
[^johnny_dark_opal_basil]: [Johnny's Selected Seeds: Basil, Dark Opal Microgreen Seed (902M)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-dark-opal-microgreen-seed-902M.html)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^cornell_downy_mildew]: [Cornell Vegetables: Managing Basil Downy Mildew in the Greenhouse](https://www.vegetables.cornell.edu/pest-management/disease-factsheets/basil-downy-mildew/managing-basil-downy-mildew-in-the-greenhouse/)
[^uconn_downy_mildew]: [UConn Extension: Downy Mildew on Basil in the Greenhouse (EXT034)](https://extension.uconn.edu/publication/downy-mildew-on-basil-in-the-greenhouse/)
[^ncsu_fusarium_basil]: [NC State Extension: Fusarium Wilt of Basil](https://growingsmallfarms.ces.ncsu.edu/growingsmallfarms-fusariumbasil/)
[^egro_chilling_e306]: [e-GRO Edible Alert E306: Preventing Chilling Injury on Sweet Basil](https://e-gro.org/pdf/E306.pdf)
[^rutgers_fs1283]: [Rutgers Cooperative Extension FS1283: Basil Postharvest Handling and Food Safety](https://extension.rutgers.edu/fs1283)
[^purdue_foodlink]: [Purdue Extension FoodLink: Microgreens](https://extension.purdue.edu/foodlink/food.php?food=microgreens)
[^pmc9864543_review]: [Bhaswant et al. (2023): Microgreens Bioactive Molecules Review (PMC9864543)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/)

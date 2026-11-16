---
type: Crop
title: 'Mizuna microgreens: fast-germinating mild peppery Brassica rapa shoots'
status: draft
sources:
- id: grin-nipposinica
  title: 'USDA GRIN-Global Taxonomy: Brassica rapa L. subsp. nipposinica (L. H. Bailey) Hanelt (Mizuna Group)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=319651
- id: umd-microgreens
  title: Growing Microgreens and Baby Greens Indoors (University of Maryland Extension)
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: psu-microgreens
  title: Growing Microgreens (Penn State Extension)
  resource: https://extension.psu.edu/growing-microgreens
- id: psu-damping-off
  title: Damping-Off (Penn State Extension Plant Pathology)
  resource: https://extension.psu.edu/damping-off
- id: lsu-microgreens
  title: 'Microgreens: Small Plants, Big Flavors (LSU AgCenter)'
  resource: https://www.lsuagcenter.com/articles/page1625257098667
- id: johnny-prod
  title: 'Micro Greens Production: Growing From Seed (Johnny''s Selected Seeds)'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: johnny-mizuna-2883
  title: 'Mizuna Organic Microgreen Seed (Johnny''s Selected Seeds 2883MG)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-organic-microgreen-seed-2883MG.html
- id: johnny-mizuna-4546
  title: 'Mizuna Microgreen Seed (Johnny''s Selected Seeds 4546M)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-microgreen-seed-4546M.html
- id: johnny-mizuna-5343
  title: 'Mizuna, Red Microgreen Seed (Johnny''s Selected Seeds 5343M)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-red-microgreen-seed-5343M.html
- id: digioia-2023
  title: 'Comparative morphometric, mineral, and nitrate evaluation of ten microgreen species (Di Gioia et al., 2023)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
- id: kyriacou-2019
  title: 'Functional Quality in Novel Food Sources: Genotypic Variation in Microgreens (Kyriacou et al., 2019)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
- id: kyriacou-2021
  title: 'Developmental Stage and Genotype Shape Bioactive Phytochemicals in Microgreens (Kyriacou et al., 2021)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
- id: najera-2024
  title: 'Agro-industrial compost ratios modify yield and nitrate compliance in Mizuna Red Empire F1 microgreens (Najera et al., 2024)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10901005
- id: pmc-8781578
  title: 'Continuous 24 h LED illumination effects on mizuna microgreens (PMC8781578, 2022)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8781578
- id: gupta-2023
  title: 'Brassicaceae microgreens: bioactive phytochemicals and cultivation review (Gupta et al., 2023)'
  resource: https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1053810/pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: mizuna-microgreens-taxonomy-stage
    kind: descriptive
    statement: Mizuna microgreens are crisp, mild-to-peppery shoots of Brassica rapa L. subsp. nipposinica (Mizuna Group) grown indoors from dry-sown green or purple-red cultivars and eaten raw within 7 to 16 days, distinct from mature multi-cut outdoor rosettes.
    applicability:
      conditions: Indoor tray, greenhouse, or vertical-farm production targeting raw culinary microgreens.
    evidence:
    - source_id: grin-nipposinica
      relation: supports
      locator: Taxon record 319651 for Brassica rapa subsp. nipposinica
    - source_id: gupta-2023
      relation: supports
      locator: Brassicaceae microgreen crop classification
    - source_id: johnny-mizuna-2883
      relation: supports
      locator: Commercial green mizuna microgreen product positioning
    - source_id: johnny-mizuna-5343
      relation: qualifies
      locator: Red mizuna cultivar option with spicier flavor profile
  - id: mizuna-microgreens-no-soak-germ
    kind: recommendation
    statement: Sow mizuna dry without pre-soaking (seed averages 1.72 to 2.025 g per 1,000 seeds, or roughly 236,800 to 300,000 seeds/lb) because Brassica rapa seed imbibes rapidly in wet media (~36 h to 3 d) and develops mucilaginous clumping if soaked beforehand.
    applicability:
      conditions: Direct broadcast onto pre-moistened media or inert fibrous mats at 70 to 75 °F (22 to 24 °C).
    quantity:
      property: germination_time
      unit: d
      min: 1.5
      max: 3.0
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Brassica microgreens germinate ~36 hours at 72 °F without pre-soak
    - source_id: johnny-mizuna-2883
      relation: supports
      locator: Trial average 3 days germination, unsoaked
    - source_id: kyriacou-2019
      relation: supports
      locator: Seed mass 172 mg per 100 seeds (cv. Greens)
    - source_id: digioia-2023
      relation: supports
      locator: Seed mass 2.025 g per 1,000 seeds and 95% germination (cv. America)
    - source_id: johnny-mizuna-5343
      relation: qualifies
      locator: Red mizuna finer at 300,000 seeds/lb vs 236,800 to 271,200 seeds/lb green lots
  - id: mizuna-microgreens-short-blackout-airflow
    kind: recommendation
    statement: Keep blackout brief (2 days in controlled chambers, or remove domes within 1 to 2 days after emergence) and shift promptly to bottom watering with brisk canopy airflow because dense fast-emerging mizuna mats trap humid microclimates vulnerable to damping-off.
    applicability:
      conditions: High-density 3 to 7 seeds/cm2 trays where cotyledons close canopy early.
    quantity:
      property: chamber_blackout_duration
      unit: d
      min: 2
      max: 3
    evidence:
    - source_id: kyriacou-2021
      relation: supports
      locator: 2 day dark 24 °C / 100% RH germination before 300 PPFD light phase
    - source_id: najera-2024
      relation: supports
      locator: Red Empire F1 2 day dark period at 23 °C
    - source_id: lsu-microgreens
      relation: supports
      locator: Dome removal 1 to 2 days after emergence and bottom watering transition
    - source_id: psu-damping-off
      relation: supports
      locator: Humidity reduction and airflow to halt Pythium/Rhizoctonia stem collapse
  - id: mizuna-microgreens-fast-vs-true-leaf-harvest
    kind: descriptive
    statement: Mizuna shoots can be cut cleanly at 7 to 10 days after sowing for delicate mild cotyledons, or extended to 10 to 16 days at the first-to-second true leaf, where biomass surged +80.1% between day 7 (1.56 kg/m2) and day 12 (2.81 kg/m2) alongside sharper peppery mustard aromatics.
    applicability:
      conditions: Tradeoff between ultra-fast mild tender cotyledons and maximum tray yield/serrated leaf form.
    quantity:
      property: harvest_window
      unit: d
      min: 7
      max: 16
    evidence:
    - source_id: kyriacou-2021
      relation: supports
      locator: Stage S1 (7 DAS, 1.56 kg/m2) vs S2 (12 DAS, 2.81 kg/m2, +80.1% FW increase)
    - source_id: johnny-mizuna-2883
      relation: supports
      locator: Commercial 7 to 12 or 10 to 15 day range; trial harvested at 12 d first true leaf (10 oz/tray)
    - source_id: psu-microgreens
      relation: supports
      locator: About 2 weeks to harvest averaging 176.5 g per 12x20-inch tray
    - source_id: kyriacou-2019
      relation: qualifies
      locator: 16 DAS harvest yielding 2.63 to 3.52 kg/m2
  - id: mizuna-microgreens-photoperiod-and-nitrate
    kind: descriptive
    statement: Green mizuna exhibits very high baseline fresh-weight nitrate accumulation (4,602 mg/kg FW, highest of ten species tested by Di Gioia et al., and 2,856 mg/kg FW in Kyriacou et al.), while blending 50:50 agro-compost:peat tripled yield cleanly below EU nitrate limits whereas 75:25 compost exceeded the EU cap by 30%.
    applicability:
      conditions: Fertilized media or compost-rich mixes relative to low-input peat/coir; 16 to 24 h LED illumination tolerances also tested.
    quantity:
      property: fresh_nitrate_range
      unit: mg/kg
      min: 2856
      max: 4602
    evidence:
    - source_id: digioia-2023
      relation: supports
      locator: Highest nitrate among ten microgreens at 4,602 mg/kg FW (cv. America)
    - source_id: kyriacou-2019
      relation: supports
      locator: Mizuna Greens nitrate 2,856 mg/kg FW
    - source_id: najera-2024
      relation: supports
      locator: 50:50 agro-compost:peat (2.60-3.08 kg/m2, 15-35% below EU limit) vs 75:25 (+30% over limit)
    - source_id: pmc-8781578
      relation: qualifies
      locator: 24 h continuous LED boosted FW/DW and antioxidants at 12 DAS without leaf injury
---
Mizuna microgreens (*Brassica rapa* subsp. *nipposinica*, Mizuna Group) produce fast, reliable, mild-to-peppery shoots prized in raw culinary mixes for crisp white-to-green or deep purple-red stems and delicately lobed early leaves.[^grin-nipposinica][^johnny-mizuna-2883][^johnny-mizuna-5343] <a id="mizuna-microgreens-taxonomy-stage"></a>Although botanically identical to outdoor [mizuna](../crops/mizuna.md), culinary microgreens are managed purely as a 7-to-16-day protected indoor crop inside [indoor microgreen trays](../systems/indoor-microgreen-trays.md) under raw ready-to-eat hygiene practices defined in the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md), rather than field-planted for serrated mature rosettes.[^gupta-2023][^psu-microgreens]

<a id="mizuna-microgreens-no-soak-germ"></a>Seed averages 1.72 to 2.025 g per 1,000 seeds (roughly 236,800 to 271,200 seeds/lb in standard green strains and up to 300,000 seeds/lb in finer red types) and requires zero pre-soaking: moistened *Brassica* coats turn slick and clump when soaked, whereas unsoaked broadcast seed germinates in roughly 36 hours to 3 days at 70 to 75 °F.[^umd-microgreens][^johnny-mizuna-2883][^johnny-mizuna-4546][^johnny-mizuna-5343][^kyriacou-2019][^digioia-2023] <a id="mizuna-microgreens-short-blackout-airflow"></a>Because stands emerge densely at 3 to 7 seeds/cm2, blackout covers should remain short (about 2 days in chambers, lifting domes 1 to 2 days post-emergence) followed immediately by bottom hydration and lively canopy airflow to prevent damp-off lodging in saturated collars as detailed in [establishing mizuna microgreens](../procedures/establish-mizuna-microgreens.md).[^kyriacou-2021][^najera-2024][^lsu-microgreens][^psu-damping-off]

<a id="mizuna-microgreens-fast-vs-true-leaf-harvest"></a>Growers face a sharp culinary-versus-biomass choice documented in [harvesting mizuna microgreens](../procedures/harvest-mizuna-microgreens.md): a fast 7-to-10-day cotyledon harvest captures mild flavor and peak phenolic/ascorbate density (1,933 ug phenolics/g DW and 119.3 mg ascorbate/kg FW measured in green mizuna), whereas waiting to 10 to 16 days at the first-to-second true leaf drove an +80.1% fresh-weight jump in Kyriacou et al. (1.56 kg/m2 at 7 DAS vs. 2.81 kg/m2 at 12 DAS, matching Johnny's 10 oz/1020 tray and Penn State's 176.5 g per 12x20 tray) while accentuating characteristic allyl and 3-butenyl isothiocyanate pepperiness.[^kyriacou-2021][^johnny-mizuna-2883][^psu-microgreens][^kyriacou-2019]

<a id="mizuna-microgreens-photoperiod-and-nitrate"></a>Unlike slow amaranth, mizuna tolerates bright continuous 24 h LED schedules without photodamage at 12 DAS, yet it is a vigorous nitrate accumulator: Di Gioia et al. measured 4,602 mg NO3-/kg FW (highest of ten tested species), and Najera et al. showed that while a 50:50 agro-compost:peat substrate nearly tripled 'Red Empire F1' yield cleanly below EU nitrate caps (2.60 to 3.08 vs. 1.03 to 1.27 kg/m2 in 100% peat), raising compost to 75% pushed shoot nitrate 30% past regulatory thresholds.[^pmc-8781578][^digioia-2023][^kyriacou-2019][^najera-2024]

## Quick Reference

| Field | Summary |
| :--- | :--- |
| **Material** | Untreated culinary *Brassica rapa* subsp. *nipposinica* seed: green types ('2883MG' ~236.8k/lb, '4546M' ~271.2k/lb, 'Greens' 1.72 g/1,000, 'America' 2.025 g/1,000) or spicy purple-red types ('Red 5343M' 300k/lb, 'Red Empire F1'). |
| **Site/Soil/pH or Substrate** | Sterile fine peat/coir mix, 50:50 compost:peat (avoid >=75% heavy compost), or inert hydroponic mat; ~70–75 °F (23–24 °C), moderate RH after day 2, strong horizontal airflow. |
| **Planting/Spacing/Propagules** | Dry seed only—no pre-soak; ~9.5–15 g per 1020/12x20 tray (or 3–7 seeds/cm2); shallow surface scatter on pre-wet mix; short 2 d dark cover without muddy oversaturation. |
| **Care/Pruning/Training or Sanitation** | Remove dome within 1–2 d post-emergence; switch to bottom-watering; avoid high-nitrogen over-fertigation given strong basal NO3- uptake; tolerates 16–24 h LEDs at ~300 PPFD. |
| **Diagnostics/Investigate** | Separate bright white brassica **root hairs** around radicles (vanish with light mist, crisp scent) from spreading gray damping-off cobweb webbing and collapsed pinched hypocotyls caused by trapped dome humidity or excess misting. |
| **Harvest & Postharvest/Preparation** | 7–10 d mild cotyledons (~1.56 kg/m2) or 10–16 d first/second true leaf (176.5 g to 10 oz/tray; 2.63–3.52 kg/m2) with sharper peppery ITC bite; shear dry and chill promptly. |
| **Safety/Toxins/Lookalikes** | Raw ready-to-eat produce hygiene (sanitized blades/trays; distinct from mature [mizuna](../crops/mizuna.md)); moderate soluble N fertilization and high-compost blends (`<=50%`) to avoid excess `>4,000 mg/kg FW` shoot nitrate. |
| **Sources/Gaps** | Backed by USDA GRIN, UMD, Penn State, LSU, Johnny's trials, Kyriacou 2019 & 2021, Di Gioia 2023, Najera 2024, PMC8781578; multi-day cold clamshell glucosinolate/respiration curves specific to mizuna remain sparse. |

[^grin-nipposinica]: USDA GRIN-Global Taxonomy, *Brassica rapa* L. subsp. *nipposinica* (L. H. Bailey) Hanelt: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=319651
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-damping-off]: Penn State Extension Plant Pathology, *Damping-Off*: https://extension.psu.edu/damping-off
[^lsu-microgreens]: LSU AgCenter, *Microgreens: Small Plants, Big Flavors*: https://www.lsuagcenter.com/articles/page1625257098667
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-mizuna-2883]: Johnny's Selected Seeds, *Mizuna Organic Microgreen Seed (2883MG)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-organic-microgreen-seed-2883MG.html
[^johnny-mizuna-4546]: Johnny's Selected Seeds, *Mizuna Microgreen Seed (4546M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-microgreen-seed-4546M.html
[^johnny-mizuna-5343]: Johnny's Selected Seeds, *Mizuna, Red Microgreen Seed (5343M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-red-microgreen-seed-5343M.html
[^digioia-2023]: Di Gioia et al. (2023), *Frontiers in Plant Science* 14:1220691: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
[^kyriacou-2019]: Kyriacou et al. (2019), *Frontiers in Plant Science* 10:1501: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
[^kyriacou-2021]: Kyriacou et al. (2021), *Foods* 10(5):1032 (PMC8151805): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
[^najera-2024]: Najera et al. (2024), *Red Empire F1 compost-peat study* (PMC10901005): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10901005
[^pmc-8781578]: Continuous 24 h LED illumination on *Brassica rapa* var. *nipposinica* microgreens (2022, PMC8781578): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8781578
[^gupta-2023]: Gupta et al. (2023), *Frontiers in Genetics* 14:1053810: https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1053810/pdf

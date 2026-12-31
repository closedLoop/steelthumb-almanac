---
type: Crop
title: 'Amaranth microgreens: warm-germinating magenta shoots vulnerable to damping-off'
status: draft
sources:
- id: grin-tricolor
  title: 'USDA GRIN-Global Taxonomy: Amaranthus tricolor L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2807
- id: grin-cruentus
  title: 'USDA GRIN-Global Taxonomy: Amaranthus cruentus L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70070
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
- id: johnny-garnet-2247
  title: 'Amaranth, Garnet Red Organic Microgreen Seed (Johnny''s Selected Seeds 2247MG)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-garnet-red-organic-microgreen-seed-2247MG.html
- id: johnny-bicolor-4426
  title: 'Amaranth, Bicolor Microgreen Seed (Johnny''s Selected Seeds 4426M)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-bicolor-microgreen-seed-4426M.html
- id: digioia-2023
  title: 'Yield performance, mineral profile, and nitrate content in a selection of seventeen microgreen species (Di Gioia et al., 2023)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
- id: kyriacou-2019
  title: 'Genotype-Specific Modulatory Effects of Select Spectral Bandwidths on the Nutritive and Phytochemical Composition of Microgreens (Kyriacou et al., 2019)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
- id: bucky-2024
  title: 'Blue LED spectrum boosts betalains and phenols in Amaranthus tricolor Red Aztec microgreens (Bucky et al., 2024)'
  resource: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
- id: souza-2025
  title: 'Seeding density and electrical conductivity for Amaranthus cruentus cv. Asteca microgreens (Souza et al., 2025)'
  resource: https://revista.lapprudes.net/RM/en/article/download/1573/1451
- id: senevirathne-2019
  title: 'Seed dormancy and slow emergence in tropical leafy vegetable microgreen lots including Amaranthus (Senevirathne et al., 2019)'
  resource: https://storage.googleapis.com/jnl-sljo-j-cjs-files/journals/1/articles/7593/submission/proof/7593-1-26819-1-10-20190311.pdf
- id: pmc-10930722
  title: 'Bioactive properties and phenolic profile of microgreen juices including amaranth (Frontiers / PMC10930722, 2024)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10930722
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: amaranth-microgreens-taxonomy-stage
    kind: descriptive
    statement: Amaranth microgreens are immature tender shoots of Amaranthus tricolor (commonly red-magenta Garnet Red, Red Aztec, or Bicolor types) and Amaranthus cruentus (such as cv. Asteca) harvested indoors at the cotyledon to second-true-leaf stage, distinct from mature field-grown greens and grain crops.
    applicability:
      conditions: Protected indoor tray, greenhouse, or controlled-environment cultivation using untreated culinary-stage seed.
    evidence:
    - source_id: grin-tricolor
      relation: supports
      locator: Taxon record 2807 for Amaranthus tricolor L.
    - source_id: grin-cruentus
      relation: supports
      locator: Taxon record 70070 for Amaranthus cruentus L.
    - source_id: souza-2025
      relation: supports
      locator: Amaranthus cruentus cv. Asteca microgreen study, Materials and Methods
    - source_id: bucky-2024
      relation: supports
      locator: Amaranthus tricolor Red Aztec microgreen trial, Introduction and Methods
  - id: amaranth-microgreens-seed-size-no-soak
    kind: recommendation
    statement: Sow ultra-fine amaranth seed dry without pre-soaking because seeds average about 0.75 to 0.78 g per 1,000 seeds (approximately 670,200 seeds/lb in Bicolor) and clump unevenly when wetted.
    applicability:
      conditions: Broadcast sowing onto damp peat, coir-vermiculite, or inert mat substrates.
    quantity:
      property: thousand_seed_weight
      unit: g/1000 seeds
      min: 0.75
      max: 0.78
    evidence:
    - source_id: kyriacou-2019
      relation: supports
      locator: Table 1, Red garnet 75 mg per 100 seeds
    - source_id: digioia-2023
      relation: supports
      locator: Table 1, Garnet red 0.779 g per 1,000 seeds
    - source_id: johnny-bicolor-4426
      relation: supports
      locator: Seed specs, 670,200 seeds/lb
    - source_id: johnny-garnet-2247
      relation: supports
      locator: Cultural guidelines, no pre-soak broadcast sowing
  - id: amaranth-microgreens-warm-germination
    kind: recommendation
    statement: Maintain a warm germination zone around 70 to 75 °F (21 to 24 °C, and up to 25 °C in controlled rooms) because cold wet substrate below 68 °F delays emergence and strongly predisposes ultra-fine seedlings to Pythium damping-off.
    applicability:
      conditions: Imbibition and emergence window in trays or growth chambers prior to canopy opening.
    quantity:
      property: germination_temperature
      unit: °F
      min: 70
      max: 75
    evidence:
    - source_id: psu-damping-off
      relation: supports
      locator: Warmth and Pythium sections, bottom heat 70 to 75 °F vs under 68 °F risk
    - source_id: bucky-2024
      relation: qualifies
      locator: Controlled chamber germination at 25 °C and 70 to 75% RH
  - id: amaranth-microgreens-damping-off-airflow
    kind: recommendation
    statement: Mist only lightly to settle seed on pre-moistened medium, remove humidity domes within 1 to 2 days after germination, switch early to gentle bottom watering, and provide high horizontal post-blackout airflow to suppress Pythium and Rhizoctonia damping-off.
    applicability:
      conditions: Fine-seeded Amaranthus trays where dense thin stems trap stem-base humidity after emergence.
    evidence:
    - source_id: lsu-microgreens
      relation: supports
      locator: Dome removal 1 to 2 days after germination and bottom watering
    - source_id: psu-damping-off
      relation: supports
      locator: Cultural sanitation, moisture management, and air circulation controls
    - source_id: kyriacou-2019
      relation: supports
      locator: Sub-root wash-bottle fertigation around stem bases to minimize stem-collar wetness
    - source_id: johnny-prod
      relation: supports
      locator: Production watering and airflow guidance to reduce damping-off pressure
  - id: amaranth-microgreens-harvest-window-split
    kind: descriptive
    statement: Harvest timing diverges sharply by production system, taking 9 to 12 days after sowing at cotyledon to early first-true-leaf expansion in warm high-EC vertical farms versus 16 to 25 days at the first-to-second true leaf in standard soil trays so slower understory stems catch up.
    applicability:
      conditions: Comparing rapid controlled-environment hydroponics against dense peat/compost 1020 tray trials.
    quantity:
      property: days_to_harvest
      unit: d
      min: 9
      max: 25
    evidence:
    - source_id: johnny-garnet-2247
      relation: supports
      locator: Product range 16 to 25 days and trial harvest at 17 days / second true leaf
    - source_id: bucky-2024
      relation: qualifies
      locator: Red Aztec harvested 9 days after sowing in coir-vermiculite chamber
    - source_id: souza-2025
      relation: qualifies
      locator: Asteca harvested 10 days after sowing (2 d cover plus 8 d greenhouse)
    - source_id: pmc-10930722
      relation: qualifies
      locator: Harvested 12 days after germination at first true leaf for microgreen juice
  - id: amaranth-microgreens-fertility-yield
    kind: descriptive
    statement: Controlled trials yield roughly 0.70 to 1.36 kg/m2 (about 6.5 oz per 1020 tray in Garnet Red trials), while plain water (0.3 dS/m) in inert foam cuts fresh biomass by roughly 62% compared with nutrient solution at 1.0 to 2.0 dS/m.
    applicability:
      conditions: Inert hydroponic/foam beds versus organically buffered peat/coir tray media.
    quantity:
      property: fresh_yield
      unit: kg/m2
      min: 0.7
      max: 1.36
    evidence:
    - source_id: kyriacou-2019
      relation: supports
      locator: Red garnet yield 1.24 to 1.36 kg/m2 across photoperiod/nutrient treatments
    - source_id: digioia-2023
      relation: qualifies
      locator: Garnet red tray yield 897.2 g/m2 at 18 DAS
    - source_id: johnny-garnet-2247
      relation: qualifies
      locator: Average 6.5 oz per 1020 tray at 7.5 g seeding rate
    - source_id: souza-2025
      relation: supports
      locator: Plain water 0.3 dS/m 62% FW loss vs EC 1.0 dS/m (702.5 g/m2) and EC 2.0 dS/m (784.85 g/m2)
  - id: amaranth-microgreens-minerals-nitrates
    kind: descriptive
    statement: Kyriacou et al. reported amaranth species means of 2386 ± 139 mg nitrate/kg fresh weight and 20.17 ± 0.94 g magnesium/kg dry weight in Table 1 (mean ± standard error).
    applicability:
      conditions: Amaranthus tricolor 'Red garnet' from Condor Seed Production, peat trays in Nicosia growth chambers, harvested just after second true-leaf appearance at 19 days after sowing; species means across three spectral treatments, not a prediction range or safety threshold.
    evidence:
    - source_id: kyriacou-2019
      relation: supports
      locator: Plant Material and Growth-Chamber Conditions; Sampling and Fresh Yield Assessment; Table 1 species row and uncertainty footnote
  - id: amaranth-microgreens-seed-germ-variability
    kind: descriptive
    statement: Unverified commercial amaranth seed lots can carry deep dormancy or low vigor, in one trial producing only 7 to 10% paper-towel germination by day 7 at 25 °C (over 14 days to 75% germination) despite greater than 80% package labeling, mimicking disease failure when cool or dry spots compound emergence lag.
    applicability:
      conditions: Unprimed lots lacking lot-specific germination verification prior to heavy misting.
    quantity:
      property: day7_germination_outlier
      unit: '%'
      min: 7
      max: 10
    evidence:
    - source_id: senevirathne-2019
      relation: supports
      locator: Germination assay of red amaranth at 25 °C in light and dark, G75 >14 d
---
Amaranth microgreens (*Amaranthus tricolor* and *Amaranthus cruentus*) are grown for crisp, vivid crimson-magenta hypocotyls, delicate cotyledons, and tender early true leaves used raw as bright garnishes, salads, and juices.[^grin-tricolor][^grin-cruentus][^pmc-10930722] <a id="amaranth-microgreens-taxonomy-stage"></a>Unlike outdoor [leaf amaranth](../crops/leaf-amaranth.md) or [grain amaranth](../crops/grain-amaranth.md) managed through full canopy branching or seed-head maturity, culinary amaranth microgreens are cropped indoors or in protected benches inside [indoor microgreen trays](../systems/indoor-microgreen-trays.md) before stem fiber develops, following hygienic raw produce rules outlined in the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md) rather than mature field agronomy.[^umd-microgreens][^johnny-prod]

<a id="amaranth-microgreens-seed-size-no-soak"></a>Because amaranth seeds are ultra-fine—measured at 0.75 to 0.78 g per 1,000 seeds in 'Garnet Red' trials and roughly 670,200 seeds/lb in 'Bicolor'—pre-soaking causes clumping and patchy stands; seed is always broadcast dry onto an even, pre-wetted fine bed as detailed in [establishing amaranth microgreens](../procedures/establish-amaranth-microgreens.md).[^kyriacou-2019][^digioia-2023][^johnny-bicolor-4426][^johnny-garnet-2247] <a id="amaranth-microgreens-warm-germination"></a>Amaranth is a warm-season crop requiring 70 to 75 °F (21 to 24 °C, or up to 25 °C in controlled rooms) to emerge quickly; temperatures below 68 °F stall germination and shift competitive advantage sharply toward *Pythium* and *Rhizoctonia* damping-off.[^psu-damping-off][^bucky-2024]

<a id="amaranth-microgreens-damping-off-airflow"></a>Above all other troubleshooting issues, excessive surface misting and stagnant humidity decimate young amaranth stands. Fine stems lie close together and rot rapidly at the media line when kept under domes too long or overhead-watered after emergence: growers should mist only lightly until seedlings anchor, remove domes 1 to 2 days post-germination, transition early to bottom-watering (or careful sub-root irrigation), and maintain brisk horizontal airflow across the tray rim.[^lsu-microgreens][^psu-damping-off][^kyriacou-2019][^johnny-prod]

<a id="amaranth-microgreens-harvest-window-split"></a>Commercial and trial sources report two distinct harvest windows depending on system intensity: warm controlled-environment hydroponics or coir chambers frequently harvest *A. tricolor* 'Red Aztec' or *A. cruentus* 'Asteca' at 9 to 12 days after sowing (cotyledon to early first true leaf), whereas dense peat-based 1020 trays of 'Garnet Red' or 'Bicolor' commonly run 16 to 25 days (averaging 17 days in Johnny's trials) so shorter understory stems grow past the initial emergence lag before cutting in [harvesting amaranth microgreens](../procedures/harvest-amaranth-microgreens.md).[^bucky-2024][^souza-2025][^pmc-10930722][^johnny-garnet-2247]

<a id="amaranth-microgreens-fertility-yield"></a>Yields range near 0.70 to 1.36 kg/m2 across tested cultivars (averaging 6.5 oz per 1020 tray from 7.5 g seed in Johnny's 'Garnet Red' trial, and 897.2 g/m2 at 18 DAS in Di Gioia et al. 2023), and nutrient fertility is decisive on inert media: supplying plain water (0.3 dS/m) instead of 1.0 to 2.0 dS/m nutrient solution cut fresh biomass by roughly 62% in *A. cruentus* 'Asteca'.[^kyriacou-2019][^digioia-2023][^johnny-garnet-2247][^souza-2025] <a id="amaranth-microgreens-minerals-nitrates"></a>In Kyriacou et al.'s chamber experiment, *A. tricolor* ‘Red garnet’ was harvested just after the second true leaf appeared, at 19 days after sowing. The amaranth species means were **2386 ± 139 mg nitrate/kg fresh weight** and **20.17 ± 0.94 g magnesium/kg dry weight** (mean ± standard error).[^kyriacou-2019] These differently based measurements are not a food-safety limit, a serving-value estimate or a home nitrate forecast. See the [assay scope note](../sources/amaranth-microgreens-research.md#assay-scope) before interpreting them. <a id="amaranth-microgreens-seed-germ-variability"></a>Finally, growers diagnosing weak early stands should test seed vigor before blaming pathogens alone: one germination trial found a red amaranth lot labeled over 80% germination yielded only 7 to 10% sprouting by day 7 at 25 °C and required more than 14 days to reach 75% emergence.[^senevirathne-2019]

## Quick Reference

| Field | Summary |
| :--- | :--- |
| **Material** | Untreated culinary microgreen seed of *Amaranthus tricolor* (e.g., 'Garnet Red', 'Red Aztec', 'Bicolor') or *A. cruentus* (e.g., 'Asteca'); ultra-fine ~0.75–0.78 g/1,000 seeds; dry-sown only. |
| **Site/Soil/pH or Substrate** | Sterile fine peat/coir-vermiculite (e.g., 75:25) or clean hydroponic phenolic foam/mats; warm zone 70–75 °F (up to 25 °C), 70–75% RH max early, high horizontal airflow after un-doming. |
| **Planting/Spacing/Propagules** | No pre-soak; ~7.5 g per 1020 tray (7.5–8 seeds/cm2; ~67–70 g/m2 in 'Asteca'); very light surface mist to settle seed on pre-wetted medium; brief 2–3.5 d blackout/cover without muddy compaction. |
| **Care/Pruning/Training or Sanitation** | Remove dome 1–2 d post-emergence; switch immediately to gentle bottom-watering or sub-root irrigation; maintain strong canopy airflow; keep EC 1.0–1.8 dS/m on inert media or water cleanly in rich mix. |
| **Diagnostics/Investigate** | Separate bright white taproot **root hairs** (disappear when misted, no odor) from *Pythium*/damp-off webbing and pinched/water-soaked magenta stems at media line; inspect unsprouted seed coats for dormant slow lots (`>14 d` G75) vs. mushy rot before over-misting; wait for 2nd true leaf (~17 d) when dense stands show understory lag. |
| **Harvest & Postharvest/Preparation** | Cut ~5 mm above substrate with sanitized sharp scissors at 9–12 DAS (uniform hydroponic/VF cotyledons) or 16–25 d (soil trays waiting for 2nd true leaf); delicate magenta stems crush if washed roughly. |
| **Safety/Toxins/Lookalikes** | Use untreated non-pelleted seed under GAP clean-tray sanitation (raw ready-to-eat crop, distinct from mature [leaf amaranth](../crops/leaf-amaranth.md) / [grain amaranth](../crops/grain-amaranth.md)); the [inspected nitrate assays](../sources/amaranth-microgreens-research.md#assay-scope) do not establish a universal safe concentration or fertilizer rule. |
| **Sources/Gaps** | Grounded in USDA GRIN, Penn State, UMD, LSU, Johnny's trials, Kyriacou 2019, Di Gioia 2023, Bucky 2024, Souza 2025, Senevirathne 2019; cold shelf-life curves and amaranth-specific cotyledon oxalate assays remain open gaps. |

[^grin-tricolor]: USDA GRIN-Global Taxonomy, *Amaranthus tricolor* L.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2807
[^grin-cruentus]: USDA GRIN-Global Taxonomy, *Amaranthus cruentus* L.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70070
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-damping-off]: Penn State Extension Plant Pathology, *Damping-Off*: https://extension.psu.edu/damping-off
[^lsu-microgreens]: LSU AgCenter, *Microgreens: Small Plants, Big Flavors*: https://www.lsuagcenter.com/articles/page1625257098667
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-garnet-2247]: Johnny's Selected Seeds, *Amaranth, Garnet Red Organic Microgreen Seed (2247MG)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-garnet-red-organic-microgreen-seed-2247MG.html
[^johnny-bicolor-4426]: Johnny's Selected Seeds, *Amaranth, Bicolor Microgreen Seed (4426M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-bicolor-microgreen-seed-4426M.html
[^digioia-2023]: Di Gioia et al. (2023), *Frontiers in Plant Science* 14:1220691: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
[^kyriacou-2019]: Kyriacou et al. (2019), *Frontiers in Plant Science* 10:1501: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
[^bucky-2024]: Bucky et al. (2024), *Frontiers in Nutrition* 11:1386988: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
[^souza-2025]: Souza et al. (2025), *Revista de la Facultad de Agronomia* / Lapprudes Amaranthus cruentus 'Asteca': https://revista.lapprudes.net/RM/en/article/download/1573/1451
[^senevirathne-2019]: Senevirathne et al. (2019), *Ceylon Journal of Science* (seed dormancy and germination): https://storage.googleapis.com/jnl-sljo-j-cjs-files/journals/1/articles/7593/submission/proof/7593-1-26819-1-10-20190311.pdf
[^pmc-10930722]: *Broccoli, Amaranth, and Red Beet Microgreen Juices* (2024, PMC10930722): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10930722

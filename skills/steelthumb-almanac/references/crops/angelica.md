---
type: Crop
title: Garden Angelica
description: Stout biennial-to-monocarpic Apiaceae herb (Angelica archangelica) grown from fresh cold-stratified seed in cool, moist loam for aromatic stems, leaves, fruits, and essential-oil-rich taproots, requiring strict Apiaceae hemlock exclusion and sap-UV precautions.
status: draft
sources:
- id: grin-angelica
  title: Taxon Angelica archangelica L. — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3415
- id: ncsu-angelica
  title: Angelica archangelica — NC State Extension Gardener Plant Toolbox
  resource: https://plants.ces.ncsu.edu/plants/angelica-archangelica/
- id: rhs-angelica-grow
  title: How to grow angelica — Royal Horticultural Society
  resource: https://www.rhs.org.uk/plants/angelica/how-to-grow-angelica
- id: rhs-angelica-details
  title: Angelica archangelica — Royal Horticultural Society Plant Details
  resource: https://www.rhs.org.uk/plants/1274/angelica-archangelica/details
- id: ufl-angelica
  title: Angelica — Angelica archangelica L. (HS587) — UF/IFAS Extension EDIS
  resource: https://journals.flvc.org/edis/en/article/download/139436/144494
- id: kylin-2010
  title: Angelica archangelica L. (SLU Master Thesis Literature Review) — Mikaela Kylin (2010)
  resource: https://stud.epsilon.slu.se/818/4/Kylin_M_100128.pdf
- id: ema-angelica-furocoumarin
  title: Final Reflection Paper on the Risks Associated with Furocoumarins Contained in Preparations of Angelica archangelica L. — EMA/HMPC/317913/2006
  resource: https://www.ema.europa.eu/en/documents/herbal-report/final-reflection-paper-risks-associated-furocoumarins-contained-preparations-angelica-archangelica-l_en.pdf
- id: umn-poison-hemlock
  title: Poison Hemlock (Conium maculatum) — University of Minnesota Extension
  resource: https://extension.umn.edu/natural-resources/forestry-and-wildlife/invasive-species/poison-hemlock
- id: psu-water-hemlock
  title: Not So Nice Native Plants (Water Hemlock & Cow Parsnip) — Penn State Extension
  resource: https://extension.psu.edu/not-so-nice-native-plants
- id: ucipm-poison-hemlock
  title: Poison Hemlock (Conium maculatum) Weed Gallery — UC IPM
  resource: https://ipm.ucanr.edu/weeds-identification-gallery/poison-hemlock/
- id: cfr-182-20
  title: '21 CFR 182.20: Essential Oils, Oleoresins, and Natural Extractives (GRAS) — US FDA / eCFR'
  resource: https://www.law.cornell.edu/cfr/text/21/182.20
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: taxonomy-monocarpic-habit
    kind: descriptive
    statement: 'Garden angelica (Angelica archangelica L., Apiaceae) is a cool-climate biennial or short-lived monocarpic perennial native across northern and eastern Europe, Siberia, and the Caucasus that grows a deep fleshy taproot in Year 1 and typically bolts to 1.5–2.5 m before dying after seed set.'
    quantity:
      property: mature_flowering_height
      unit: m
      min: 1.5
      max: 2.5
      basis: typical garden cultivation height in RHS and NC State extension profiles; sheltered specimens occasionally reach 3.0 m
    evidence:
    - source_id: grin-angelica
      relation: supports
      locator: Taxonomy, Common Names, and Native Distribution
    - source_id: rhs-angelica-details
      relation: supports
      locator: RHS Height, Spread, and Lifecycle
    - source_id: ncsu-angelica
      relation: supports
      locator: Attributes, Dimensions (4–8 ft), and Description
    - source_id: kylin-2010
      relation: supports
      locator: Section 3.1 Botanical description (p. 11)
  - id: short-seed-viability-stratification
    kind: recommendation
    statement: 'Sow fresh Angelica archangelica seed immediately after late-summer ripening or refrigerate dry seed and moist-stratify for 4–6 weeks near 4 °C (or 1–4 weeks at 5–10 °C for pre-swelled commercial seed), keeping the photoblastic seed shallow or at the soil surface because germination declines sharply after dry room-temperature storage.'
    applicability:
      conditions: Applies to standard seed-propagated root or herb stands; dark warm storage quickly destroys viability and excessive deep burial suppresses light-stimulated germination.
    quantity:
      property: cold_stratification_duration
      unit: week
      min: 1
      max: 6
      basis: '1–4 weeks at 5–10 °C for pre-swelled seed in Bomme (2001) vs 4–6 weeks near 4 °C in RHS guidance'
    evidence:
    - source_id: rhs-angelica-grow
      relation: supports
      locator: How to sow angelica seeds
    - source_id: kylin-2010
      relation: supports
      locator: Section 10.1 Temperature and Section 10.6.3 Sowing (pp. 32, 38)
  - id: soil-ph-no-containers
    kind: recommendation
    statement: 'Grow garden angelica in deep, consistently moist, humus-rich loam between pH 4.5 and 7.3 (often centered near pH 6.3–6.8) in sheltered partial shade or cool moist sun, and avoid containers because the deep napiform taproot becomes stunted or dries rapidly.'
    applicability:
      conditions: Coarse sandy soils reduce first-year root yield by roughly half due to drought stress, whereas hot dry exposures accelerate bolting.
    quantity:
      property: soil_ph_range
      unit: pH
      min: 4.5
      max: 7.3
      basis: literature span reported by Hornok (1992) with neutral-slightly acidic 6.3–6.8 target in Kylin (2010) and RHS
    evidence:
    - source_id: rhs-angelica-grow
      relation: supports
      locator: Soil, Aspect, and Container Exclusion
    - source_id: kylin-2010
      relation: supports
      locator: Section 10.2 Soil/growing media and Section 11 Discussion (pp. 33, 52)
    - source_id: ncsu-angelica
      relation: supports
      locator: Cultural Conditions (pH, Light, Soil Drainage)
  - id: furocoumarin-phototoxicity-risk
    kind: descriptive
    statement: 'All plant tissues—especially fresh sap, roots, and fruits—contain linear and angular furocoumarins (including bergapten/5-MOP, xanthotoxin/8-MOP, imperatorin, and angelicin) that trigger blistering phytophotodermatitis on UV-exposed skin and carry photogenotoxicity alerts in concentrated extracts.'
    evidence:
    - source_id: ema-angelica-furocoumarin
      relation: supports
      locator: Sections 2, 3, and 4 Biological activity, Human skin phototoxicity, and Photomutagenicity (pp. 3–5)
    - source_id: kylin-2010
      relation: supports
      locator: Section 10.7 Pruning safety and Section 11 Discussion (pp. 39, 53)
    - source_id: ncsu-angelica
      relation: supports
      locator: Poisonous / Contact Dermatitis Caution
  - id: hemlock-lookalike-exclusion
    kind: recommendation
    statement: 'Never harvest wild or self-sown Apiaceae for angelica without verifying green ribbed hollow stems, musky celery-herb scent, and known cultivated provenance so fatal poison hemlock (Conium maculatum) and water hemlock (Cicuta maculata) are strictly excluded.'
    evidence:
    - source_id: umn-poison-hemlock
      relation: supports
      locator: Identification (smooth purple-spotted stems, lacy leaves) and Toxicity
    - source_id: psu-water-hemlock
      relation: supports
      locator: Water hemlock (Cicuta maculata) leaf vein and rootstock diagnostic traits
    - source_id: ucipm-poison-hemlock
      relation: supports
      locator: Conium maculatum morphological traits and toxic coniine alkaloids
  - id: root-harvest-window-yield
    kind: descriptive
    statement: 'Vegetative rosettes grown for medicinal or aperitif root are lifted in autumn (late September to mid-October) of Year 1 (if wide-spaced) or Year 2 before flowering stalks bolt, washed in coarse chunks, and gently dried at 35–45 °C to 10% or lower moisture; roots typically yield 0.5–1.0% essential oil on dry matter.'
    applicability:
      conditions: Fresh garden roots average 150–250 g; Nordic field root yields range lower (0.6–2 t/ha) than Central European trials (8–22 t/ha fresh / 1.6–6 t/ha dry).
    quantity:
      property: root_essential_oil_content
      unit: percent
      min: 0.5
      max: 1.0
      basis: dry-matter essential oil range in Dragland (2000) reported by Kylin (2010)
    evidence:
    - source_id: kylin-2010
      relation: supports
      locator: Section 10.8.2 Root harvest, Section 10.9.2 Drying, and Table 4 (pp. 40–45)
    - source_id: cfr-182-20
      relation: supports
      locator: 21 CFR 182.20 GRAS listing for Angelica archangelica root, seed, and stem extractives
    - source_id: ufl-angelica
      relation: supports
      locator: Culinary stems, root harvest timing, and garden use
---

# Garden Angelica

<a id="taxonomy-monocarpic-habit"></a>Garden angelica (*Angelica archangelica* L., family Apiaceae) is a cool-climate biennial or short-lived monocarpic perennial native to northern and eastern Europe, Siberia, and the Caucasus, widely cultivated in moist northern herb gardens and European aperitif botanic farms (`USDA Zones 4–9`)[^grin-angelica][^ncsu-angelica][^rhs-angelica-details]. Plants form a large Year 1 basal rosette of `60–90 cm` 2-to-3-pinnate leaves above a thick napiform taproot before sending up stout ribbed hollow flowering stalks `1.5–2.5 m` tall crowned by greenish-yellow globular umbels (`8–15 cm` across), usually dying after seed maturation[^rhs-angelica-details][^ncsu-angelica][^kylin-2010].

## Quick reference

| Decision area | Working baseline | See also / verify |
| --- | --- | --- |
| **Material** | *Angelica archangelica* L. (monocarpic Apiaceae); distinct from ornamental wild angelica (*A. sylvestris*) and **strictly separated** from lethal *Conium* / *Cicuta* hemlocks[^grin-angelica][^umn-poison-hemlock] | [Research Summary](../sources/angelica-research.md) |
| **Site / Soil / pH** | Deep, constantly moist, humus-rich loam (`pH 4.5–7.3`, target `~6.3–6.8`); cool partial shade or moist full sun; **not suitable for containers** due to deep taproot[^rhs-angelica-grow][^kylin-2010] | [Establish Garden Angelica](../procedures/establish-angelica.md) |
| **Planting / Spacing** | Fresh summer-ripened seed sown immediately on the soil surface (`0–1 cm`, light-promoted) or dry seed cold-stratified (`4–6 weeks` at `4 °C`, or `1–4 weeks` at `5–10 °C` pre-swelled); space `50–90 cm` (`2–3 ft`)[^rhs-angelica-grow][^kylin-2010] | [Establish Garden Angelica](../procedures/establish-angelica.md) |
| **Care / Pruning / Rotation** | Maintain even spring–summer moisture (May–June drought triggers premature bolting); cut flower stalks out early to prolong plant life ~1 year and protect root aroma; rotate `5–6 years` away from rapeseed/clover (*Sclerotinia* hosts)[^rhs-angelica-grow][^kylin-2010] | [Establish Garden Angelica](../procedures/establish-angelica.md) |
| **Diagnostics / Investigate** | Top-down collapse of flowering stalk with black sclerotia inside pith -> *Sclerotinia* rot; May white leaf powder -> *Erysiphe umbelliferarum*; crown/stem tunneling caterpillars -> *Dasypolia templi*; sand-soil stalling[^kylin-2010] | [Establish Garden Angelica](../procedures/establish-angelica.md) |
| **Harvest & Postharvest** | Young leaf blades from 3–4 weeks post-emergence (dry `30–40 °C`); non-bolted roots lifted Sept–Oct Year 1–2 (`0.5–1.0%` oil DM), washed in coarse chunks, dried `35–45 °C` to `<=10%` moisture; umbel seeds July–Aug[^kylin-2010][^cfr-182-20] | [Harvest and Dry Garden Angelica](../procedures/harvest-angelica.md) |
| **Safety / Toxins / Lookalikes** | **CRITICAL:** Exclude poison hemlock (*Conium maculatum*: hairless **purple-spotted hollow stems**, finely lacy leaves, mousy odor) and water hemlock (*Cicuta maculata*: leaf veins terminating in tooth **notches**, chambered toxic crown); wear gloves, sleeves, and wash fresh sap before UV exposure due to furocoumarins (`5-MOP`, `8-MOP`, `angelicin`) causing blistering phytophotodermatitis[^ema-angelica-furocoumarin][^umn-poison-hemlock][^psu-water-hemlock][^ucipm-poison-hemlock] | [Harvest and Dry Garden Angelica](../procedures/harvest-angelica.md) |
| **Sources / Gaps** | Grounded in 11 verified institutional, extension, regulatory, and thesis sources; lacks modern controlled cultivar trials, container-failure threshold measurements, and candied-stem furocoumarin residuals | [Research Summary](../sources/angelica-research.md) |

## Propagation, site selection, and culture

<a id="short-seed-viability-stratification"></a>Unlike many long-lived umbellifers kept dry in packets, *Angelica archangelica* seed loses viability rapidly at ambient room temperatures and exhibits physiological dormancy broken by light and cold moisture[^rhs-angelica-grow][^kylin-2010]. Sowing freshly ripened seed immediately in late summer directly onto damp compost surfaces gives the most reliable emergence, whereas stored seed requires `4–6 weeks` of moist refrigerator chilling around `4 °C` (or `1–4 weeks` at `5–10 °C` after a `24 h` soak in commercial Bavarian protocols) and very shallow or surface placement (`0–1 cm`) because burial blocks light-triggered germination[^rhs-angelica-grow][^kylin-2010].

<a id="soil-ph-no-containers"></a>In field and garden sites, deep, moisture-retentive, fertile humic loams across `pH 4.5–7.3` (commonly centered near `pH 6.3–6.8`) outperform light sands, where moisture deficits cut first-year root tonnage by roughly half despite easier root washing[^kylin-2010][^ncsu-angelica]. Because the thick taproot often reaches `~50 cm` with wide lateral roots, RHS guidance explicitly excludes container culture and advises fertile beds with partial shade in warm summer zones or moist open sun in cool northern latitudes[^rhs-angelica-grow][^ufl-angelica][^kylin-2010]. See [Establish Garden Angelica](../procedures/establish-angelica.md) for sowing depth, transplant size limits (`10–25 cm`), and crop rotation.

## Harvest, food/aperitif use, and postharvest

<a id="root-harvest-window-yield"></a>Root quality peaks during autumn dormancy (late September to mid-October) on plants that have **not** yet sent up flowering stalks, because bolting lignifies and exhausts the root; March spring lifting is possible at a yield penalty[^kylin-2010][^ufl-angelica]. Dried root averages `0.5–1.0%` essential oil (seeds `0.6–1.5%`, leaves `0.2–0.3%`), and US food flavoring regulations list *Angelica archangelica* root, seed, and stem oils and extractives as GRAS (`21 CFR 182.20`)[^kylin-2010][^cfr-182-20]. Rapid postharvest washing of coarsely halved/quartered roots (avoiding fine mincing before washing) followed by `35–45 °C` forced-air drying to `<=10%` residual moisture preserves volatile lactones and phellandrenes without scorching[^kylin-2010]. Full steps live in [Harvest and Dry Garden Angelica](../procedures/harvest-angelica.md).

## Safety, lookalike exclusion, and phototoxicity

<a id="furocoumarin-phototoxicity-risk"></a>Fresh sap, roots, stems, and seeds of *Angelica archangelica* contain linear and angular furocoumarins—including imperatorin, isoimperatorin, oxypeucedanin, xanthotoxin (`8-MOP`), bergapten (`5-MOP`), and angelicin—that absorb UV-A light on exposed skin and provoke acute phytophotodermatitis (erythema, painful vesicles, and lingering hyperpigmentation), while EMA assessment highlights photogenotoxic risks for concentrated extracts containing psoralens[^ema-angelica-furocoumarin][^kylin-2010][^ncsu-angelica]. Always cut stalks, trim leaves, or dig roots wearing waterproof gloves, long sleeves, and eye protection, ideally in overcast conditions or late afternoon, and wash sap off skin before sunlight exposure[^kylin-2010][^ema-angelica-furocoumarin].

<a id="hemlock-lookalike-exclusion"></a>Strict Apiaceae verification is non-negotiable whenever angelica is grown near hedgerows or ditches where self-sown weedy umbellifers colonize[^umn-poison-hemlock][^psu-water-hemlock]:
- **Poison hemlock (*Conium maculatum*):** Hairless, smooth hollow stems conspicuously blotched with **reddish-purple spots**, finely divided fern-like lacy leaves (`3–4` pinnate), and an unpleasant mousy odor when crushed; all parts contain lethal piperidine alkaloids (`coniine`) that cause ascending paralysis and respiratory failure[^umn-poison-hemlock][^ucipm-poison-hemlock].
- **Water hemlock (*Cicuta maculata*):** Thrives in wet soils/ditches, displays **lateral leaf veins terminating directly in the notches (sinuses)** between leaf teeth rather than at the tooth tips, and contains a chambered basal rootstock exuding toxic yellow sap loaded with lethal convulsant cicutoxin[^psu-water-hemlock].

Do not consume any unverified volunteer umbellifer; harvest only positively identified, garden-seeded *Angelica archangelica* stocks with uniformly green ribbed stems, broad `2–3`-pinnate leaflets (`5–8 cm` wide segments), and the characteristic sweet-musky angelica aroma[^kylin-2010][^umn-poison-hemlock].

[^grin-angelica]: Taxon Angelica archangelica L. — USDA-ARS GRIN-Global — [npgsweb.ars-grin.gov](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3415)
[^ncsu-angelica]: Angelica archangelica — NC State Extension Gardener Plant Toolbox — [plants.ces.ncsu.edu](https://plants.ces.ncsu.edu/plants/angelica-archangelica/)
[^rhs-angelica-grow]: How to grow angelica — Royal Horticultural Society — [rhs.org.uk](https://www.rhs.org.uk/plants/angelica/how-to-grow-angelica)
[^rhs-angelica-details]: Angelica archangelica — Royal Horticultural Society Plant Details — [rhs.org.uk](https://www.rhs.org.uk/plants/1274/angelica-archangelica/details)
[^ufl-angelica]: Angelica — Angelica archangelica L. (HS587) — UF/IFAS Extension EDIS — [journals.flvc.org](https://journals.flvc.org/edis/en/article/download/139436/144494)
[^kylin-2010]: Angelica archangelica L. (SLU Master Thesis Literature Review) — Mikaela Kylin (2010) — [stud.epsilon.slu.se](https://stud.epsilon.slu.se/818/4/Kylin_M_100128.pdf)
[^ema-angelica-furocoumarin]: Final Reflection Paper on the Risks Associated with Furocoumarins Contained in Preparations of Angelica archangelica L. — EMA/HMPC/317913/2006 — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-report/final-reflection-paper-risks-associated-furocoumarins-contained-preparations-angelica-archangelica-l_en.pdf)
[^umn-poison-hemlock]: Poison Hemlock (Conium maculatum) — University of Minnesota Extension — [extension.umn.edu](https://extension.umn.edu/natural-resources/forestry-and-wildlife/invasive-species/poison-hemlock)
[^psu-water-hemlock]: Not So Nice Native Plants (Water Hemlock & Cow Parsnip) — Penn State Extension — [extension.psu.edu](https://extension.psu.edu/not-so-nice-native-plants)
[^ucipm-poison-hemlock]: Poison Hemlock (Conium maculatum) Weed Gallery — UC IPM — [ipm.ucanr.edu](https://ipm.ucanr.edu/weeds-identification-gallery/poison-hemlock/)
[^cfr-182-20]: 21 CFR 182.20 Essential Oils, Oleoresins, and Natural Extractives — US FDA / eCFR — [law.cornell.edu](https://www.law.cornell.edu/cfr/text/21/182.20)

---
title: 'Root Chicory: Cichorium intybus var. sativum'
type: Crop
status: draft
categories:
- root-and-allium
- crop
summary: Full-season biennial/perennial Asteraceae taproot grown in deep, uncompacted lime-sufficient loam for inulin extraction or washed, cubed, dried, and roasted caffeine-free beverage coffee substitute.
updated: '2026-11-14'
sources:
- id: npgs-grin-cichorium
  title: 'USDA-ARS NPGS GRIN-Global Taxonomy: Cichorium intybus L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10543
  license: Public Domain
- id: uf-ifas-chicory
  title: 'Chicory — Cichorium intybus L. (UF/IFAS Extension HS580)'
  resource: https://journals.flvc.org/edis/en/article/download/139591/144629/279061
  license: Institutional publication
- id: purdue-2025-chicory
  title: 'Chicory Adorning Our Country Roadsides & Root Cultivation (Purdue Extension 2025)'
  resource: https://extension.purdue.edu/news/county/whitley/2025/07/chicory-adorning-our-country-roadsides.html
  license: Institutional publication
- id: usu-garden-chicory
  title: 'Chicory in the Garden (Utah State University Extension)'
  resource: https://extension.usu.edu/yardandgarden/research/chicory-in-the-garden
  license: Institutional publication
- id: msu-forage-contrast
  title: 'Chicory (Cichorium intybus) — Forage Agronomics Contrast (Mississippi State University Extension)'
  resource: https://extension.msstate.edu/chicory-cichorium-intybus
  license: Institutional publication
- id: ndsu-sbreb-chicory-2018
  title: 'Chicory Agronomy & Harvest Guide (Frahm, Peters & Tvedt 2018, NDSU/SBREB)'
  resource: https://www.sbreb.org/wp-content/uploads/2019/03/Chicory.final_.01302018.pdf
  license: Institutional publication
- id: cwalina-2022-poland
  title: 'Yield, quality and foliar health of root chicory under nitrogen fertilization (Cwalina-Ambroziak et al. 2022)'
  resource: https://czasopisma.up.lublin.pl/index.php/asphc/article/download/4518/3264
  license: CC-BY
- id: balzarini-2018-drying
  title: 'Effect of convective and vacuum drying on quality of chicory roots (Balzarini et al. 2018)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6133863/
  license: CC-BY
- id: wei-2016-roasting
  title: 'Flavor-active and Maillard chemicals formed in roasted chicory (Wei et al. 2016)'
  resource: https://pages.uoregon.edu/chendon/coffee_literature/old_literature/2016%20J.%20Agric.%20Food%20Chem.,%20Chemicals%20in%20roasted%20chicory.pdf
  license: Institutional publication
- id: wu-2017-uiuc
  title: 'Effects of chicory root roasting conditions on chemical and sensory properties (Wu 2017, UIUC)'
  resource: https://www.ideals.illinois.edu/items/103497/bitstreams/328917/data.pdf
  license: Institutional publication
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop:
    scientific_name: Cichorium intybus
    common_names:
    - Root chicory
    - Coffee chicory
    - Industrial chicory
    - Magdeburg chicory
    family: Asteraceae
    lifecycle: biennial
    growth_habit: deep-taprooted-rosette
  claims:
  - id: chicory-root-identity-vs-witloof
    kind: descriptive
    statement: Root chicory (Cichorium intybus var. sativum—typified by Magdeburg, Brunswick, Polanowicka, Orchies, and Chrysolite) is bred for full-season, straight, 5 × 30 cm (~2 × 12 in) storage taproots rich in inulin for drying, roasting, and caffeine-free beverage use, distinct from Witloof forcing chicory (var. foliosum) grown for dark-forced blanched chicons and forage cultivars (Puna, Oasis).
    applies_when: Selecting cultivars and distinguishing root crops from leafy forcing or grazing chicories.
    evidence:
    - source_id: npgs-grin-cichorium
      relation: supports
    - source_id: uf-ifas-chicory
      relation: supports
    - source_id: msu-forage-contrast
      relation: qualifies
  - id: chicory-root-soil-depth-and-ph
    kind: recommendation
    statement: Grow root chicory in deep, stone-free, friable loam or sandy loam loosened 35–46 cm (14–18 in) deep with lime-sufficient pH ≥5.5 (field root trials succeed at pH(KCl) 5.04–5.54, while extensions favor lime-rich soil); avoid heavy clay that restricts root expansion and clings during harvest washing, and avoid planting directly after spring cereals that harbor cutworms.
    applies_when: Field selection and deep primary tillage before seedbed firming.
    quantity:
      property: tillage_uncompacted_depth
      unit: cm
      min: 35
      max: 46
    evidence:
    - source_id: purdue-2025-chicory
      relation: supports
    - source_id: msu-forage-contrast
      relation: supports
    - source_id: ndsu-sbreb-chicory-2018
      relation: supports
    - source_id: cwalina-2022-poland
      relation: qualifies
  - id: chicory-root-seeding-and-moisture
    kind: recommendation
    statement: Direct-sow shallowly at 0.6–1.3 cm (0.25–0.5 in) into a fine, firm seedbed once soil temperatures reach 18–21 °C (germination slows markedly above 27 °C), maintaining steady surface moisture across the 7–10 day emergence window and weeding early because slow juvenile rosettes are outcompeted rapidly.
    applies_when: Spring direct seeding into garden rows or commercial root beds.
    quantity:
      property: germination_temperature
      unit: degC
      min: 18
      max: 21
    evidence:
    - source_id: purdue-2025-chicory
      relation: supports
    - source_id: usu-garden-chicory
      relation: supports
    - source_id: ndsu-sbreb-chicory-2018
      relation: supports
  - id: chicory-root-nitrogen-conflict
    kind: recommendation
    statement: Restrict nitrogen fertilization to restrained levels—target ~112 kg/ha (~100 lb/ac) total available soil N in the top 90 cm alongside P, K, Mg, and B without seed-furrow N in North American root production, or even 0 kg/ha added N on fertile European loam where unfertilized Chrysolite peaked at 83 Mg/ha while 80–120 kg N/ha reduced yield and worsened fungal leaf spot—never applying the heavy 100–150 lb N/ac/yr split topdressings recommended for leafy forage cultivars.
    applies_when: Nutrient management across commercial root vs. forage/garden soils.
    evidence:
    - source_id: ndsu-sbreb-chicory-2018
      relation: supports
    - source_id: cwalina-2022-poland
      relation: supports
    - source_id: msu-forage-contrast
      relation: contradicts
  - id: chicory-root-diagnostics-and-weeding
    kind: descriptive
    statement: Differentiate excess-nitrogen foliar disease buildup (Golovinomyces cichoracearum white powdery mildew, Botrytis cinerea gray mold on cool damp foliage, and Alternaria/Cercospora necrotic leaf spots), post-cereal Agrotis/cutworm stand clipping, and moisture-stress root bitterness; cultivate shallowly between rows and irrigate evenly (25–50 mm/wk in dry spells) so shallow feeder roots and central taproots are neither cut nor forked.
    applies_when: Summer canopy management and stand establishment scouting.
    evidence:
    - source_id: usu-garden-chicory
      relation: supports
    - source_id: ndsu-sbreb-chicory-2018
      relation: supports
    - source_id: cwalina-2022-poland
      relation: supports
  - id: chicory-root-harvest-inulin-and-roast
    kind: descriptive
    statement: Harvest autumn roots from late September through early November (near-doubling yield between September and mid-November as roots reach 29–32% dry matter and 40–70% dry-matter inulin depending on cultivar and assay), using narrower conveyor links and softer grab rolls than sugarbeet lifters; scrub clean, cube or dice (~3–10 mm), dry cleanly (60–80 °C hot air or 60 °C vacuum), and direct-fire roast into caffeine-free chicory tea (strong fire 11–45 min to 118–167 °C, pH 4.1) or chicory coffee (medium fire 13–55 min to 100–173 °C, pH 3.9).
    applies_when: Autumn root lifting, frozen/cold storage, dehydration, and beverage roasting.
    quantity:
      property: dry_roasting_temperature
      unit: degC
      min: 100
      max: 173
    evidence:
    - source_id: ndsu-sbreb-chicory-2018
      relation: supports
    - source_id: cwalina-2022-poland
      relation: supports
    - source_id: balzarini-2018-drying
      relation: supports
    - source_id: wei-2016-roasting
      relation: supports
    - source_id: wu-2017-uiuc
      relation: supports
  - id: chicory-root-dietary-and-contact-safety
    kind: descriptive
    statement: Roasted root chicory is naturally caffeine-free, distinguishing it sharply from coffee, guarana, and kola, yet fresh sap and leaves contain sesquiterpene lactones that can trigger Asteraceae contact dermatitis or pollen-allergic reactions, while concentrated inulin fructans can provoke bloating or osmotic gas in FODMAP-sensitive individuals.
    applies_when: Harvesting fresh foliage/roots and dosing roasted chicory beverages.
    evidence:
    - source_id: wu-2017-uiuc
      relation: supports
    - source_id: npgs-grin-cichorium
      relation: qualifies
---

# Root Chicory (*Cichorium intybus* var. *sativum*)

Root chicory (*Cichorium intybus* var. *sativum*) is an herbaceous biennial Asteraceae crop grown across cool-temperate to warm-temperate field belts for its long, thick, inulin-rich storage taproot—washed, cubed, dried, and roasted into a **naturally caffeine-free** coffee-like beverage or dark brewing blend. It is horticulturally and postharvest-distinct from [Forced Witloof Chicory](../crops/chicory-forcing.md) (*C. intybus* var. *foliosum*), whose medium-sized roots are lifted intact, vernalized, and forced in dark bins solely to harvest tender blanched leaf buds (`chicons`).

## Quick Reference

| Area | Baseline Guidance |
| :--- | :--- |
| **Material** | Open-pollinated heritage root cultivars **`Magdeburg`** (erect ~38 cm smooth leaves) and **`Brunswick`** (dandelion-lobed leaves; classic garden/roasting roots ~5 × 30 cm / 2 × 12 in), or commercial high-inulin low-bitterness European/US cultivars **`Chrysolite`**, **`Orchies`**, and **`Polanowicka`**. Distinct from *var. foliosum* ([Forced Witloof Chicory](../crops/chicory-forcing.md)) and grazing cultivars (`Puna`, `Oasis`). |
| **Site / Soil / pH** | Deep, friable, stone-free loam or sandy loam uncompacted to **35–46 cm (14–18 in)** for straight un-forked roots; avoid heavy clay (impedes washing) and avoid spring cereal stubble (cutworm risk). Lime-sufficient **`pH ≥5.5`** (`pH(KCl) 5.04–5.54` in Polish field trials). |
| **Planting / Spacing** | Direct-seed in spring at **0.6–1.3 cm (1/4–1/2 in)** into a fine, firm seedbed at **18–21 °C** (`>27 °C` inhibits germination). Keep moist **7–10 days**. Space **45–60 cm** rows thinned to **15–25 cm** in gardens, or **22–30 in / 40 × 15 cm** (`60,000–80,000 plants/ac`) commercially. |
| **Fertility & Care** | **Restrained N only:** ~112 kg/ha (~100 lb/ac) total available N in top 90 cm + P, K, Mg, B (or **0 kg/ha** on rich loess loam where excess N cuts yield and triggers leaf fungi); **never apply** forage N rates (`100–150 lb N/ac`). Weed shallowly early and maintain even **25–50 mm/wk** moisture. |
| **Diagnostics / Investigate** | **White powdery coating on leaves:** *Golovinomyces cichoracearum* powdery mildew (worse at `80–120 kg N/ha`). **Dark leaf spots / gray mold on dense wet tops:** *Alternaria* / *Cercospora* / *Botrytis* (cut excess N and widen airflow). **Seedlings sheared at soil line:** cutworms from cereal stubble. **Forked or excessively bitter roots:** shallow subsoil compaction, excessive dryness, or bolting heat. |
| **Harvest & Processing** | Lift **late September–November** (root dry matter ~29–32%, yield nearly doubles Sep -> mid-Nov) using narrow harvester links/soft rollers to retain slim taproot tips. Store in cold ventilated indoor storage or frozen piles; scrub clean, dice **~3–10 mm**, dry (**60–80 °C** hot air or **60 °C vacuum**), and roast (**100–173 °C**). |
| **Safety / Dietary** | **100% caffeine-free.** Wear gloves if sap-sensitive (**Asteraceae sesquiterpene lactone** contact dermatitis / allergy); start roasted/inulin infusions gradually because non-digestible **inulin** fructans can trigger gas and bloating. |
| **Sources & Gaps** | Anchored on USDA-ARS NPGS GRIN, UF/IFAS, Purdue, USU, MSU, NDSU/SBREB (2018), Cwalina-Ambroziak et al. (2022), Balzarini et al. (2018), Wei et al. (2016), and Wu (2017). Controlled organic root-rot thresholds and exact cold-storage humidity decay curves remain primary gaps. See [Chicory Root Research Sources](../sources/chicory-root-research.md). |

## Identity & Contrast with Forced Witloof Chicory

<a id="chicory-root-identity-vs-witloof"></a>
*Cichorium intybus* L. spans three agriculturally distinct cultivar groups under one polymorphic Asteraceae species [^npgs-grin-cichorium]:
1. **Root / coffee chicory (*C. intybus* var. *sativum*):** Selected for a large, smooth, fleshy taproot averaging roughly **5 cm wide × 30 cm long (`2 × 12 in`)** in classic cultivars **`Magdeburg`** (tall ~38 cm upright smooth leaves) and **`Brunswick`** (deeper lobed foliage), alongside modern Belgian/Dutch/US industrial lines (**`Chrysolite`**, **`Orchies`**, **`Polanowicka`**) harvested solely for dried/roasted roots or inulin extraction [^npgs-grin-cichorium] [^uf-ifas-chicory] [^ndsu-sbreb-chicory-2018] [^cwalina-2022-poland].
2. **Witloof / forcing chicory (*C. intybus* var. *foliosum*):** Managed via [Forced Witloof Chicory](../crops/chicory-forcing.md) protocols to build uniform mid-sized vernalizable roots specifically for dark indoor etiolated leaf-bud production (`chicons`), rather than bulk field inulin or deep Maillard roasting [^npgs-grin-cichorium] [^uf-ifas-chicory].
3. **Forage / grazing chicory (`Puna`, `Oasis`):** Erect multi-cut perennial grazing stands engineered for repeated leafy regrowth and heavy split nitrogen feeding—an unsuitable nutrient regime for taproot production [^msu-forage-contrast].

## Deep Root Bed, pH & Seeding Window

<a id="chicory-root-soil-depth-and-ph"></a>
Because beverage chicory requires straight, un-forked taproots that clean easily without mud pockets, physical rooting depth governs site choice. Loosen soil cleanly to **35–46 cm (`14–18 in`)** via fall moldboard plowing or zone tillage and select friable loams or sandy loams rather than sticky clays, which choke washing lines and deform roots [^ndsu-sbreb-chicory-2018]. Avoid sowing directly after spring small cereals (cutworm carryover) and confirm lime-sufficient reaction—US extensions target **`pH ≥5.5`** or lime-rich ground, while Polish field trials succeeded down to `pH(KCl) 5.04–5.54` [^purdue-2025-chicory] [^msu-forage-contrast] [^ndsu-sbreb-chicory-2018] [^cwalina-2022-poland].

<a id="chicory-root-seeding-and-moisture"></a>
Prepare a finely pulverized, well-firmed seedbed and shallow-sow tiny seeds at **0.6–1.3 cm (`1/4–1/2 in`)** depth once topsoil warms to **18–21 °C (`65–70 °F`)**—temperatures above **27 °C (`80 °F`)** induce thermoinhibition [^purdue-2025-chicory] [^usu-garden-chicory] [^ndsu-sbreb-chicory-2018]. Hold the top centimeter evenly moist across the **7–10 day** emergence period, and control weeds early (chemical or shallow hoeing) because slow seedling rosettes easily lose light to fast annual weeds [^purdue-2025-chicory] [^ndsu-sbreb-chicory-2018].

## Nitrogen Contrast, Field Care & Diagnostics

<a id="chicory-root-nitrogen-conflict"></a>
Root chicory exhibits a sharp **fertility conflict** against leafy forage guidance:
- MSU forage management applies **100–150 lb N/ac/yr** split-applied to push perpetual leaf regrowth in `Puna`/`Oasis` pastures [^msu-forage-contrast].
- By contrast, North Dakota/Minnesota root chicory targets roughly **`~112 kg/ha` (`~100 lb/ac`) total available residual + applied N in the top 90 cm (`3 ft`)**, paired with P, K, Mg, and boron—never placing fertilizer N inside the seed furrow [^ndsu-sbreb-chicory-2018].
- Even more starkly, three-year Polish trials across `Polanowicka`, `Orchies`, and `Chrysolite` (`0`, `80`, and `120 kg N/ha`) showed **unfertilized (`0 kg N/ha`) `Chrysolite` achieved top root yield (`83 Mg/ha`)**, while high N pushed lush, disease-prone tops and depressed root mass [^cwalina-2022-poland].

<a id="chicory-root-diagnostics-and-weeding"></a>
Scout canopies and lifted test roots to separate four primary field disorders:
1. **Powdery mildew (*Golovinomyces cichoracearum*) & fungal leaf blights (*Botrytis cinerea*, *Alternaria cichorii*, *Cercospora cichorii*):** White powdery patches vs. gray-brown necrotic spots and damp mold—significantly worsened by excessive `80–120 kg N/ha` canopy density and late-season rain [^cwalina-2022-poland].
2. **Cutworm stand shearing:** Seedlings clipped cleanly at ground level in May, strongly linked to prior spring-cereal residue [^ndsu-sbreb-chicory-2018].
3. **Excessive root bitterness or bolting:** Triggered by uneven moisture stress; maintain **25–50 mm (`1–2 in`) water per week** uniformly [^usu-garden-chicory].
4. **Root galling/forking from tillage or cultivation:** Shallow weeding strictly in surface layers preserves lateral feeder roots and prevents scarred, mud-trapping taproots [^usu-garden-chicory].

## Lifting, Drying, Roasting & Consumption Safety

<a id="chicory-root-harvest-inulin-and-roast"></a>
Root biomass and carbohydrate accumulation surge dramatically during cool autumn days—nearly **doubling between September and mid-November** to **29–32% dry matter**, with reported inulin concentrations spanning **up to ~40% dry weight** in roasting profiles (Wu 2017) up to **~70% dry matter** in industrial `Chrysolite` breeding claims [^ndsu-sbreb-chicory-2018] [^cwalina-2022-poland] [^wu-2017-uiuc]. Lift with narrower harvester chains and softer grab rolls than sugarbeets, store whole washed/unwashed roots either cold (like potatoes) or frozen-piled under controlled aeration, then scrub, dice (`~3–10 mm`), dry (`60–80 °C` hot air or gentler `60 °C / 25 mmHg` vacuum), and direct-fire roast (**100–173 °C**) into light tea or dark coffee styles [^ndsu-sbreb-chicory-2018] [^balzarini-2018-drying] [^wei-2016-roasting] [^wu-2017-uiuc] — detailed step-by-step in [Harvest, Dry, and Roast Chicory Root](../procedures/harvest-chicory-root.md) and [Establish Chicory Root](../procedures/establish-chicory-root.md).

<a id="chicory-root-dietary-and-contact-safety"></a>
**Safety & dietary profile:** Unlike roasted *Coffea*, [Guarana](../crops/guarana.md), or [Kola Nut](../crops/kola-nut.md), roasted *C. intybus* var. *sativum* is **naturally caffeine-free** [^wu-2017-uiuc]. However, raw milky sap and leaves in Asteraceae contain bitter **sesquiterpene lactones** capable of triggering contact dermatitis or pollen cross-allergy in sensitive handlers, and high **inulin fructan** intake (`non-digestible prebiotic fiber`) can cause bloating and gas if introduced rapidly in large servings [^npgs-grin-cichorium] [^wu-2017-uiuc].

[^npgs-grin-cichorium]: USDA-ARS NPGS GRIN-Global — *Cichorium intybus* L. ([npgsweb.ars-grin.gov](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10543))
[^uf-ifas-chicory]: Stephens JM — *Chicory (Cichorium intybus L., UF/IFAS HS580)* ([journals.flvc.org](https://journals.flvc.org/edis/en/article/download/139591/144629/279061))
[^purdue-2025-chicory]: Purdue Extension 2025 — *Chicory Adorning Our Country Roadsides* ([extension.purdue.edu](https://extension.purdue.edu/news/county/whitley/2025/07/chicory-adorning-our-country-roadsides.html))
[^usu-garden-chicory]: Utah State University Extension — *Chicory in the Garden* ([extension.usu.edu](https://extension.usu.edu/yardandgarden/research/chicory-in-the-garden))
[^msu-forage-contrast]: Mississippi State University Extension — *Chicory (Cichorium intybus)* ([extension.msstate.edu](https://extension.msstate.edu/chicory-cichorium-intybus))
[^ndsu-sbreb-chicory-2018]: Frahm, Peters & Tvedt 2018 — *Chicory Production Guide (NDSU/SBREB)* ([sbreb.org](https://www.sbreb.org/wp-content/uploads/2019/03/Chicory.final_.01302018.pdf))
[^cwalina-2022-poland]: Cwalina-Ambroziak et al. 2022 — *Yield, quality and foliar health of root chicory under nitrogen fertilization* ([czasopisma.up.lublin.pl](https://czasopisma.up.lublin.pl/index.php/asphc/article/download/4518/3264))
[^balzarini-2018-drying]: Balzarini et al. 2018 — *Effect of convective and vacuum drying on quality of chicory roots* ([pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC6133863/))
[^wei-2016-roasting]: Wei et al. 2016 — *Chemicals formed in roasted chicory (J. Agric. Food Chem.)* ([pages.uoregon.edu](https://pages.uoregon.edu/chendon/coffee_literature/old_literature/2016%20J.%20Agric.%20Food%20Chem.,%20Chemicals%20in%20roasted%20chicory.pdf))
[^wu-2017-uiuc]: Wu 2017 — *Effects of chicory root roasting conditions on chemical and sensory properties (UIUC)* ([ideals.illinois.edu](https://www.ideals.illinois.edu/items/103497/bitstreams/328917/data.pdf))

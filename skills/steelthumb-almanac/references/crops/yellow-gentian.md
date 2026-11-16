---
type: Crop
title: Yellow Gentian (Gentiana lutea)
description: 'Slow-maturing subalpine perennial (Gentiana lutea) grown ~5–7+ years from cold-stratified 2-year nursery crowns for ultra-bitter amarogentin/gentiopicroside aperitif roots; EU Habitats Annex V protected and fatally confused pre-bloom with Veratrum album.'
status: draft
sources:
- id: grin-gentian
  title: 'Gentiana lutea L. (Taxon Detail 17392) — USDA-ARS GRIN-Global'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=17392
- id: rhs-gentian
  title: 'Gentiana lutea (great yellow gentian) — Royal Horticultural Society'
  resource: https://www.rhs.org.uk/plants/7793/gentiana-lutea/details
- id: radanovic-2013
  title: 'Possibilities for Establishment of Seedlings of Yellow Gentian (Gentiana lutea L.) Using Different Cultivation Methods (Radanović et al., 2013)'
  resource: https://scindeks-clanci.ceon.rs/data/pdf/1821-3944/2013/1821-39441303013R.pdf
- id: iadk-gentian
  title: 'Gentiana – Gentiana lutea L. Cultivation Guide — Initiative for Agricultural Development of Kosovo (IADK)'
  resource: https://iadk.org/en/news/gentiana-gentiana-lutea-l
- id: pmc7210811-germination
  title: 'Seed Germination Ecology of Gentiana lutea: Cold Stratification and Warm Inhibition (PMC7210811)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7210811/
- id: pmc4106047-conservation
  title: 'In Vitro Propagation and Conservation of Gentiana lutea (PMC4106047)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4106047/
- id: sobral-2015-annex-v
  title: 'Conservation Status and Habitats Directive Annex V Listing of Gentiana lutea — Sobral et al. (2015), PLOS ONE'
  resource: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0132522
- id: ema-gentian-monograph
  title: 'European Union Herbal Monograph on Gentiana lutea L., radix — EMA/HMPC/607861/2017 Rev. 1'
  resource: https://www.ema.europa.eu/en/documents/herbal-monograph/european-herbal-monograph-gentiana-lutea-l-radix-revision-1_en.pdf
- id: ema-gentian-ar
  title: 'Assessment Report on Gentiana lutea L., radix — EMA/HMPC/607863/2017 Rev. 1'
  resource: https://www.ema.europa.eu/en/documents/herbal-report/assessment-report-gentiana-lutea-l-radix-revision-1_en.pdf
- id: ncsu-veratrum
  title: 'Veratrum viride (False Hellebore Diagnostic Comparison) — NC State Extension Gardener Plant Toolbox'
  resource: https://plants.ces.ncsu.edu/plants/veratrum-viride/
- id: cfr-172-510
  title: '21 CFR 172.510: Natural Flavoring Substances and Natural Substances Used in Conjunction with Flavors — US FDA / eCFR'
  resource: https://www.law.cornell.edu/cfr/text/21/172.510
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: deep-rooted-subalpine-cycle
    kind: descriptive
    statement: 'Gentiana lutea L. (Gentianaceae) is a long-lived subalpine perennial (natural mountain range 800–2,500 m; flowering stems 1–1.5 m tall in Years 4–5+) that spends its early 3–4 years solely as a deep-rooted vegetative rosette before producing axillary whorls of golden-yellow flowers and deep branched yellow-interior bitter roots harvested around Years 5–7+.'
    quantity:
      property: commercial_root_harvest_age
      unit: yr
      min: 5
      max: 7
      basis: 'Typically Year 5 in intensive Kosovo/Balkan plantations (IADK), extending 5–7+ years in slower cool high-altitude systems'
    evidence:
    - source_id: grin-gentian
      relation: supports
      locator: Taxonomy and European-Anatolian mountain origin
    - source_id: rhs-gentian
      relation: supports
      locator: Basal rosette habit and 1–1.5 m flowering height
    - source_id: iadk-gentian
      relation: supports
      locator: Morphology (3–4 yr rosette phase, 5–7 parallel veins) and Year-5 root harvest
  - id: cold-stratification-and-2yr-nursery
    kind: recommendation
    statement: 'Break morphophysiological seed dormancy with >=60–90 days moist cold stratification near 1–2 °C (avoiding 25–30 °C warm inhibition and noting GA3 risks off-type seedlings), and establish plantations from 2-year outdoor winter-sown nursery crowns (~4.9 g fresh root, 1.2 cm collar, 195–243 plants/m²) rather than direct seeding or 1-year plantlets prone to frost heave and >30 °C summer die-off.'
    quantity:
      property: cold_stratification_days
      unit: d
      min: 60
      max: 90
      basis: '>=60–90 d near 1±1 °C in PMC7210811; 70–75 d at ~2 °C in IADK cultivation guide'
    evidence:
    - source_id: pmc7210811-germination
      relation: supports
      locator: Stratification >=60–90 days at 1±1 °C vs 25–30 °C warm inhibition
    - source_id: iadk-gentian
      relation: supports
      locator: Seed hollow rate (~30%), 70–75 d cold treatment, and GA3 comparison
    - source_id: pmc4106047-conservation
      relation: supports
      locator: Off-type seedling cautions from artificial GA3 treatment
    - source_id: radanovic-2013
      relation: supports
      locator: Direct-seeding failure and 2-yr nursery crown superiority over 1-yr and 3-yr stock
  - id: soil-ph-divergence-and-altitude
    kind: descriptive
    statement: 'Contrary to oversimplified "strictly calcareous" generalizations, wild Gentiana lutea colonizes both calcareous and siliceous alpine pastures, and successful cultivated stands perform best in deep, stone-free, high-aeration mountain cambisol or loam near pH 5.6–6.7 (recommended <=6.5 in IADK) with cool temperatures and higher amarogentin accumulation above 1,100 m.'
    evidence:
    - source_id: ema-gentian-ar
      relation: supports
      locator: Calcareous vs siliceous alpine habitat occurrence
    - source_id: radanovic-2013
      relation: supports
      locator: Mountain cambisol pH 6.61–6.69 (H2O) / 5.59–5.71 (KCl) nursery and field performance
    - source_id: iadk-gentian
      relation: supports
      locator: Deep soil permeability, pH <=6.5 recommendation, and >50% amarogentin rise above 1,100 m
  - id: annex-v-conservation-no-cites
    kind: recommendation
    statement: 'Propagate solely from cultivated nursery stock and obtain permits before any regional wild collection: Gentiana lutea is NOT listed on CITES Appendices, but unsustainable wild digging (~6,000 t/yr demand) has placed it under EU Habitats Directive Annex V (92/43/EEC) regulation and strict national protection laws.'
    evidence:
    - source_id: sobral-2015-annex-v
      relation: supports
      locator: EU Habitats Directive Annex V (92/43/EEC) protection status
    - source_id: pmc4106047-conservation
      relation: supports
      locator: ~6,000 tonnes/year harvest pressure and threatened wild stands
  - id: fatal-veratrum-album-lookalike
    kind: recommendation
    statement: 'Strictly inspect phyllotaxy and leaf pleating BEFORE any pre-bloom root harvest or leaf contact: white false hellebore (Veratrum album) co-occurs on mountain pastures with deceptively similar broad parallel-veined leaves and causes lethal steroidal-alkaloid poisoning (bradycardia, hypotension, severe vomiting), whereas true Gentiana lutea always bears strictly OPPOSITE (paired) smooth non-pleated leaves with 5–7 arcuate veins.'
    evidence:
    - source_id: ema-gentian-ar
      relation: supports
      locator: Accidental Veratrum album root adulteration and human poisoning outbreaks
    - source_id: ncsu-veratrum
      relation: supports
      locator: False hellebore alternate/spiral pleated leaves and veratrum steroidal alkaloid toxicity
    - source_id: iadk-gentian
      relation: supports
      locator: Gentiana lutea smooth 5–7-veined leaf and ringed yellow-interior root morphology
  - id: ulcer-contraindication-and-use-bounds
    kind: recommendation
    statement: 'Yellow gentian root is permitted for US food/beverage flavoring (21 CFR 172.510), and EMA authorizes short-term adult bitter teas (0.6–2 g dried root in 150 mL boiling water 1–3x/day, 0.6–6 g/day, max 2 weeks), but its intense gastric-acid stimulation strictly contraindicates active gastric or duodenal ulcers and is excluded in <18 years, pregnancy, and lactation.'
    quantity:
      property: herbal_tea_daily_dose
      unit: g/day
      min: 0.6
      max: 6.0
      basis: 'EMA/HMPC/607861/2017 comminuted gentian root infusion range (0.6–2 g 1–3x/day, max 2 weeks)'
    evidence:
    - source_id: cfr-172-510
      relation: supports
      locator: Gentian rhizome and roots (Gentiana lutea L.) US food flavoring allowance
    - source_id: ema-gentian-monograph
      relation: supports
      locator: Sections 4.2–4.6 Adult posology (0.6–6 g/day), gastric/duodenal ulcer contraindication, and pregnancy/<18 exclusion
---

# Yellow Gentian (*Gentiana lutea*)

*Gentiana lutea* L. (Gentianaceae) is a slow-growing, deep-rooted European mountain perennial prized in alpine *gentiane* aperitifs, amari, and aromatic bitters for `secoiridoid` bitter glycosides (`gentiopicroside 2–3.5%`, `amarogentin 0.15–0.20%`) rather than tannins or volatile oils[^grin-gentian][^iadk-gentian].

## Quick reference

| Dimension | Guidance |
| :--- | :--- |
| **Material** | Verified nursery seed or **2-year** bare-root/plug crowns of *Gentiana lutea*; vegetative rosette (`3–4 yr`) with **strictly OPPOSITE** broad ovate leaves (`5–7` arcuate-parallel veins, smooth non-pleated surface) followed in `Years 4–5+` by `1–1.5 m` hollow flowering stems bearing yellow whorls; allow `~30%` hollow seed in lot weights (`0.82–0.88 g` / `1,000` seeds)[^rhs-gentian][^iadk-gentian][^radanovic-2013]. |
| **Site / Soil / pH** | Deep, loose, stone-free, permeable mountain loam or cambisol (`800–2,500 m` natural belt; cool exposures at lower sites); tolerates calcareous to slightly acidic mountain soils (**`pH <=6.5–6.7`** in managed Balkan field production, vs calcareous/siliceous alpine meadows)[^iadk-gentian][^radanovic-2013][^ema-gentian-ar]. Avoid drought-prone sands, standing water, and hot lowland summers (`>30 °C` heat spikes stress young stands)[^radanovic-2013]. |
| **Planting / Spacing** | Break dormancy (`>=60–90 d` moist cold at `1–2 °C`, or outdoor snow-bed sowing Jan–Apr; avoid `25–30 °C` warm inhibition and GA3 off-types); grow `2 yr` in open nursery beds (`195–243 plants/m²` -> `~4.9 g` root, `1.2 cm` collar), then transplant into deeply tilled soil at **`50–70 cm` between rows × `20 cm` in-row** (`50,000–100,000 plants/ha`)[^pmc7210811-germination][^radanovic-2013][^iadk-gentian][^pmc4106047-conservation]. |
| **Care / Weeding / Irrigation** | Weed manually or mechanically **`3–5 times/year`** during early slow-rosette years so broad neighbors never smother young gentians; **irrigate regularly during Year 1 post-transplant** while roots remain shallow and during multi-week droughts thereafter[^iadk-gentian]. |
| **Diagnostics / Investigate** | **Spring root crowns pushed above soil surface:** winter **frost heaving** of underdeveloped `1-yr` transplants (use `2-yr` `~1.2 cm` collar stock). **Mid-summer browning/stand collapse:** `>30 °C` heat stress + shallow Year-1 moisture deficit. **Empty seed flats:** lack of `>=60–90 d` `1–2 °C` cold stratification or `~30%` natural hollow seed fraction[^radanovic-2013][^pmc7210811-germination][^iadk-gentian]. |
| **Harvest & Postharvest** | Lift deep fleshy roots typically in **Year 5** (range `5–7+ yr`; **spring** for medicinal bitters vs **autumn** for liqueur/aperitif distillation); clean soil, ring-cut, and dry rapidly at **`50–60 °C` (`~24 h`)** (`24–40 t/ha` fresh -> `5–8 t/ha` dry at `100,000/ha`), sealing hermetically (hygroscopic!)—or process **fresh un-dried roots** for regional macerated aperitifs (traditional fermented heap drying excluded by `Ph. Eur.`)[^iadk-gentian][^ema-gentian-ar]. |
| **Safety / Toxins / Protection** | **CONSERVATION:** **NOT CITES-listed**, but strictly protected on **EU Habitats Directive Annex V (`92/43/EEC`)** + national laws—never dig wild stands. **FATAL LOOKALIKE:** Pre-bloom ***Veratrum album*** (white false hellebore) has **ALTERNATE/SPIRAL, heavily pleated** leaves and lethal steroidal alkaloids (**opposite smooth veins = *Gentiana*; alternate pleated = *Veratrum***). **HEALTH:** `EMA` contraindicates **gastric/duodenal ulcers**, `<18 yr`, pregnancy, and lactation (`0.6–6 g/day`, max `2 wks`)[^sobral-2015-annex-v][^ema-gentian-ar][^ncsu-veratrum][^ema-gentian-monograph]. |
| **Sources / Gaps** | High confidence in stratification, 2-yr nursery vigor, Year-5 yield/drying, EU Annex V legal clarity, and *Veratrum* exclusion; formal foliar fungal/pest IPM tables for intensive plantings remain an explicit gap. |

## Botanical cycle, long wait to harvest, and altitude effect

<a id="deep-rooted-subalpine-cycle"></a>*Gentiana lutea* prioritizes below-ground storage before reproduction: plants form only basal leaf rosettes (`5–7` prominent arcuate-parallel veins above thick branched taproots) for the first `3–4` seasons, send up unbranched hollow `1–1.5 m` flower stalks carrying dense axillary whorls of golden blossoms in Years `4–5+`, and reach peak harvest root mass around **Years `5–7+`** (most cultivated plantations lift in Year `5`)[^grin-gentian][^rhs-gentian][^iadk-gentian]. Root bitterness tracks elevation strongly—roots harvested above `1,100 m` accumulate **`>50%` higher `amarogentin`** than lower-elevation `450 m` plantings[^iadk-gentian].

## Seed dormancy breaking and 2-year nursery superiority

<a id="cold-stratification-and-2yr-nursery"></a>Commercial failure usually starts in Year 1 from ignoring morphophysiological dormancy and weak direct-sown seedlings:
- **Cold-stratify properly:** Expect `~30%` hollow/undeveloped achenes per seed lot (`1,000`-seed weight `0.82–0.88 g`, up to `1.3 g`)[^iadk-gentian]. Warm dry sowing or short cold intervals (`0–30 d`) fail, and temperatures of **`25–30 °C` actively inhibit germination**[^pmc7210811-germination]. Instead, moist-stratify for **`>=60–90 days` near `1–2 °C`** (or winter-sow outdoors under snow from January–April), sow shallowly (`a few mm`), and germinate cool near `18–20 °C` (`10–14 d` emergence)[^pmc7210811-germination][^iadk-gentian]. Although `200 ppm GA3` (`24 h`) breaks dormancy artificially, tissue-culture and seed literature cautions it increases off-type growth irregularities compared with natural cold[^iadk-gentian][^pmc4106047-conservation].
- **Use 2-year nursery crowns:** Radanović et al. (2013) proved **direct field seeding fails**, **1-year** spring transplants (`1.5 g` fresh root) suffer catastrophic **winter frost heaving** and **`>30 °C` summer dry-farming mortality**, and **3-year** seedlings (`15.6 g`) become overly gnarled/forked—making **2-year open winter-bed nursery plants (`~4.9 g` fresh root, `10.8 cm` length, `1.2 cm` collar at `195–243/m²`)** the decisive sweet spot[^radanovic-2013].

## Soil chemistry nuance: calcareous pastures vs. acidic cambisol

<a id="soil-ph-divergence-and-altitude"></a>Old gardening handbooks often state *Gentiana lutea* requires lime-rich chalk soil, yet EMA's Assessment Report confirms wild stands grow across **both calcareous and siliceous** alpine meadows[^ema-gentian-ar]. Agronomic trials go further: Radanović et al. produced vigorous nursery and field stands on slightly acidic mountain cambisol (`pH 6.61–6.69 H2O` / `5.59–5.71 KCl`), and Kosovo's IADK production guide explicitly advises deep, aerated, stone-free soils at **`pH <=6.5`** (`pH >7` is not strictly required if calcium/aeration balance is healthy)[^radanovic-2013][^iadk-gentian].

## Wild conservation law: EU Annex V (not CITES)

<a id="annex-v-conservation-no-cites"></a>Because European and Eurasian markets consume ~`6,000 tonnes/year` of *G. lutea* root predominantly from wild digging—leaving hundreds of alpine stands fragmented—foraging triggers strict legal limits[^pmc4106047-conservation]. Specifically, *Gentiana lutea* is **not globally CITES-listed**, but **is protected on Annex V of the EU Habitats Directive (`92/43/EEC`)**, regulating wild exploitation alongside outright national/cantonal bans across France, Switzerland, Spain, Italy, and the Balkans (`Sobral et al. 2015`)[^sobral-2015-annex-v]. Always establish plantings from **propagated nursery seed or crowns**.

## Lethal pre-bloom lookalike check: *Veratrum album* (white false hellebore)

<a id="fatal-veratrum-album-lookalike"></a>Before yellow flower whorls appear (or on vegetative `Years 1–4` rosettes), *Gentiana lutea* shares subalpine pastures and broad oval parallel-veined foliage with ***Veratrum album*** (white false hellebore, Melanthiaceae)—repeatedly implicated in **fatal and severe accidental poisoning outbreaks** (`EMA AR`) when roots or rosette leaves are harvested for herbal tea or homemade *gentiane* bitters[^ema-gentian-ar]. *Veratrum* contains cardiotoxic/neurotoxic **steroidal alkaloids** causing violent vomiting, profound bradycardia, and hypotension (`NCSU Veratrum`, `EMA AR`)[^ema-gentian-ar][^ncsu-veratrum]. Always execute this **three-part binary verification**:
1. **Leaf arrangement (Decisive non-bloom check):** ***Gentiana lutea*** always has **OPPOSITE** leaves (paired directly across each stem node); ***Veratrum*** leaves are **ALTERNATE / SPIRAL** around the stem[^ncsu-veratrum].
2. **Leaf surface texture:** *Gentiana lutea* leaves feel **smooth and flat/un-pleated** between `5–7` arcuate veins; *Veratrum* leaves are **deeply pleated/accordion-corrugated lengthwise**[^iadk-gentian][^ncsu-veratrum].
3. **Stem & flower / root check:** *G. lutea* produces whorled axillary golden-yellow flowers and a brownish wrinkled bark housing bright **yellow bitter flesh**, whereas *Veratrum* bears branched terminal panicles of greenish-white flowers and pale/odorous rhizomes[^rhs-gentian][^iadk-gentian].

## Culinary clearance and ulcer contraindication

<a id="ulcer-contraindication-and-use-bounds"></a>US `21 CFR 172.510` permits *Gentiana lutea* rhizome and roots directly in food and alcoholic/non-alcoholic flavoring under Good Manufacturing Practice[^cfr-172-510]. For medicinal digestive/appetite teas (`0.6–2 g` comminuted root in `150 mL` boiling water `1–3×/d`, **`0.6–6 g/day`**, max **`2 weeks`**), EMA strictly **contraindicates active gastric or duodenal ulcers** (reflex gastric acid stimulation) and excludes **under-18s, pregnancy, and lactation**[^ema-gentian-monograph].

## Related procedures and evidence synthesis

- Stratification, 2-year nursery beds, and field transplanting: [Establish Yellow Gentian](../procedures/establish-yellow-gentian.md)
- Year-5 lifting, liqueur vs. Ph. Eur. drying, and *Veratrum* gate: [Harvest and Cure Yellow Gentian Root](../procedures/harvest-yellow-gentian.md)
- Literature synthesis and gaps: [Yellow Gentian Source Synthesis](../sources/yellow-gentian-research.md)

[^grin-gentian]: Gentiana lutea L. (Taxon Detail 17392) — USDA-ARS GRIN-Global — [npgsweb.ars-grin.gov](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=17392)
[^rhs-gentian]: Gentiana lutea | great yellow gentian — Royal Horticultural Society — [rhs.org.uk](https://www.rhs.org.uk/plants/7793/gentiana-lutea/details)
[^radanovic-2013]: Establishment of Gentiana lutea Seedlings — Radanović et al. (2013) — [scindeks-clanci.ceon.rs](https://scindeks-clanci.ceon.rs/data/pdf/1821-3944/2013/1821-39441303013R.pdf)
[^iadk-gentian]: Gentiana – Gentiana lutea L. Cultivation Guide — IADK — [iadk.org](https://iadk.org/en/news/gentiana-gentiana-lutea-l)
[^pmc7210811-germination]: Seed Germination Ecology of Gentiana lutea — [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC7210811/)
[^pmc4106047-conservation]: Conservation and Propagation of Gentiana lutea — [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC4106047/)
[^sobral-2015-annex-v]: Habitats Directive Annex V Listing of Gentiana lutea — Sobral et al. (2015) — [journals.plos.org](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0132522)
[^ema-gentian-monograph]: European Union Herbal Monograph on Gentiana lutea L., radix (EMA/HMPC/607861/2017 Rev. 1) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-monograph/european-herbal-monograph-gentiana-lutea-l-radix-revision-1_en.pdf)
[^ema-gentian-ar]: Assessment Report on Gentiana lutea L., radix (EMA/HMPC/607863/2017 Rev. 1) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-report/assessment-report-gentiana-lutea-l-radix-revision-1_en.pdf)
[^ncsu-veratrum]: Veratrum viride Diagnostic Profile — NC State Extension — [plants.ces.ncsu.edu](https://plants.ces.ncsu.edu/plants/veratrum-viride/)
[^cfr-172-510]: 21 CFR 172.510 Natural Flavoring Substances — US FDA / eCFR — [law.cornell.edu](https://www.law.cornell.edu/cfr/text/21/172.510)

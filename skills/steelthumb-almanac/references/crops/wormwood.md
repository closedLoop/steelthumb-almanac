---
type: Crop
title: Wormwood (Artemisia absinthium)
description: 'Drought-adapted, lean-soil bitter Asteraceae perennial (Artemisia absinthium) requiring sharp drainage, spring cutback, cool shade drying, and strict thujone dosing and biliary/pregnancy exclusions.'
status: draft
sources:
- id: grin-wormwood
  title: 'Artemisia absinthium L. (Taxon Detail 4274) — USDA-ARS GRIN-Global'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=4274
- id: ncsu-wormwood
  title: Artemisia absinthium (Wormwood / Absinthe) — NC State Extension Gardener Plant Toolbox
  resource: https://plants.ces.ncsu.edu/plants/artemisia-absinthium/
- id: cornell-wormwood
  title: Wormwood (Artemisia absinthium) Growing Guide — Cornell University Home Gardening
  resource: http://www.gardening.cornell.edu/homegardening/scene6b34.html
- id: rhs-wormwood
  title: 'Artemisia absinthium (wormwood) — Royal Horticultural Society'
  resource: https://www.rhs.org.uk/plants/1625/artemisia-absinthium/details
- id: usfs-feis-artabs
  title: 'Artemisia absinthium (Absinth Wormwood) — USDA Forest Service FEIS'
  resource: https://research.fs.usda.gov/feis/species-reviews/artabs
- id: pmc7570121-wormwood
  title: 'Artemisia absinthium L.—Importance in the History of Medicine, Phytochemistry and Culinary Uses (Szopa et al., 2020)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7570121/
- id: ema-absinth-monograph
  title: 'European Union Herbal Monograph on Artemisia absinthium L., herba — EMA/HMPC/751490/2016 Corr. 1'
  resource: https://www.ema.europa.eu/en/documents/herbal-monograph/final-european-union-herbal-monograph-artemisia-absinthium-l-herba_en.pdf
- id: ema-absinth-ar
  title: 'Assessment Report on Artemisia absinthium L., herba — EMA/HMPC/751484/2016'
  resource: https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-artemisia-absinthium-l-herba_en.pdf
- id: ema-thujone-statement
  title: 'Public Statement on the Use of Herbal Medicinal Products Containing Thujone — EMA/HMPC/732886/2010 Rev. 1'
  resource: https://www.ema.europa.eu/en/documents/scientific-guideline/public-statement-use-herbal-medicinal-products-containing-thujone-revision-1_en.pdf
- id: pmc8912113-monoterpenes
  title: 'Toxicity of Selected Monoterpenes and Essential Oils Rich in These Compounds (Wojtunik-Kulesza, 2022)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8912113/
- id: cfr-172-510
  title: '21 CFR 172.510: Natural Flavoring Substances and Natural Substances Used in Conjunction with Flavors — US FDA / eCFR'
  resource: https://www.law.cornell.edu/cfr/text/21/172.510
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: dry-lean-drainage-and-habit
    kind: descriptive
    statement: 'Artemisia absinthium L. (Asteraceae) is a silvery-pubescent woody-based perennial subshrub (Zones 3–9; 0.5–1.5 m tall) that demands full sun and lean, dry, sharply drained soil around pH 6.0–7.0, because rich nitrogen promotes floppy leggy growth and wet poorly drained soils cause rapid crown and root rot.'
    quantity:
      property: soil_ph_target
      unit: pH
      min: 6.0
      max: 7.0
      basis: 'Cornell Home Gardening optimal soil pH 6.0–7.0 under lean well-drained siting'
    evidence:
    - source_id: grin-wormwood
      relation: supports
      locator: Artemisia absinthium L. taxonomy and Eurasia origin
    - source_id: ncsu-wormwood
      relation: supports
      locator: Full sun, poor/gravelly fertility tolerance, and root-rot wet-soil failure
    - source_id: cornell-wormwood
      relation: supports
      locator: Dry lean pH 6.0–7.0 growing profile
    - source_id: rhs-wormwood
      relation: supports
      locator: Compact upright habit (0.5–1 m)
  - id: spring-cutback-allelopathy-nuance
    kind: recommendation
    statement: 'Pinch or shear overwintered wormwood tops in spring (and trim leggy shoots back near half-height in early summer above live lower buds, dividing every 3–4 years if centers open), deadhead before seed shatter where invasive, and note that aqueous leaf allelopathy is species-specific (Hoffman & Hazlett 1977 found inhibition of Hesperostipa comata alongside stimulation of Stipa viridula).'
    evidence:
    - source_id: ncsu-wormwood
      relation: supports
      locator: Spring tip pinching, deadheading, and Midwest noxious-weed notice
    - source_id: cornell-wormwood
      relation: supports
      locator: Spring/June pruning above live wood and 3–4 year crown division
    - source_id: usfs-feis-artabs
      relation: supports
      locator: Hoffman & Hazlett (1977) selective allelopathy response across grass species
  - id: flowering-top-oil-and-room-temp-drying
    kind: descriptive
    statement: 'Wormwood foliage and flowering shoots contain 0.2–1.5% essential oil peaking in June–July (higher in humid climates than dry ones), with chemotype shifting toward alpha-thujone above 1,000 m a.s.l. and (Z)-epoxyocimene below 1,000 m; cut flowering shoots cleanly above the woody base and dry thinly in shaded airy rooms at ambient temperature rather than heated air.'
    quantity:
      property: herb_essential_oil_content
      unit: percent
      min: 0.2
      max: 1.5
      basis: 'Dry (0.2%) to humid (1.5%) climate essential-oil span reviewed by Szopa et al. (2020)'
    evidence:
    - source_id: pmc7570121-wormwood
      relation: supports
      locator: Section 2 harvesting/ambient drying and Section 3 chemotype/altitude oil range (0.2–1.5%)
  - id: thujone-neurotoxicity-and-regulatory-limits
    kind: recommendation
    statement: 'Restrict wormwood solely to culinary/botanical micro-dosing or regulated short courses because alpha-thujone antagonizes GABA_A receptors (triggering neurotoxicity, stupor, and convulsions at high exposure): US FDA 21 CFR 172.510 requires finished foods/beverages containing Artemisia spp. to be thujone-free, whereas EU Regulation (EC) 1334/2008 permits up to 35 mg/kg in Artemisia spirits (0.5 mg/kg non-alcoholic) and EMA restricts therapeutic adults to <6.0 mg thujone/day (<=2–3 g herb/day tea) for <=2 weeks, strictly excluding pregnancy, lactation, <18 years, Asteraceae allergy, and biliary/liver obstruction.'
    quantity:
      property: ema_thujone_daily_max
      unit: mg/day
      value: 6.0
      basis: 'EMA/HMPC/751490/2016 Corr. 1 short-term adult medicinal daily thujone ceiling (<6.0 mg/day, <=2 weeks)'
    evidence:
    - source_id: ema-absinth-monograph
      relation: supports
      locator: Sections 4.2–4.6 Adult posology (<6.0 mg thujone/day, 2-week cap) and pregnancy/biliary contraindications
    - source_id: ema-absinth-ar
      relation: supports
      locator: Aqueous infusion (~35% extraction) vs 95% ethanol (62 mg/L) thujone differential and rat implantation loss
    - source_id: ema-thujone-statement
      relation: supports
      locator: GABA_A receptor blockade mechanism and EU Regulation 1334/2008 limits
    - source_id: pmc8912113-monoterpenes
      relation: supports
      locator: Thujone neurotoxicity, teratogenicity, and mouse 14-day toxicity (1 vs 25 mg/kg)
    - source_id: cfr-172-510
      relation: supports
      locator: US finished food thujone-free requirement under AOAC 9.129
---

# Wormwood (*Artemisia absinthium*)

*Artemisia absinthium* L. is a strongly aromatic, silver-felted bitter perennial herb in Asteraceae cultivated in sun-baked lean soils for traditional vermouth, absinthe, and digestif bitters flavoring under strict thujone regulatory limits[^grin-wormwood][^pmc7570121-wormwood].

## Quick reference

| Dimension | Guidance |
| :--- | :--- |
| **Material** | Woody-based herbaceous perennial (`0.5–1.0 m` in cool `RHS` borders up to `2–5 ft / 0.6–1.5 m` in fertile/warm `NCSU` sites), silky silver-grey `2–3`-pinnatisect aromatic leaves, `5`-ribbed stems, and nodding panicles of tiny greenish-yellow florets[^ncsu-wormwood][^rhs-wormwood][^pmc7570121-wormwood]. |
| **Site / Soil / pH** | **Full sun** (`>=6 h`; part shade causes flopping) in **lean, dry, sharply drained loam/gravel** around **`pH 6.0–7.0`** (`Zones 3–9`); skip compost/heavy fertilizer and avoid wet clay or humid stagnation[^ncsu-wormwood][^cornell-wormwood]. |
| **Planting / Spacing** | Start spring surface-pressed seed (light-dependent, slow germination) or faster **softwood/semi-ripe cuttings** and crown divisions; space `2–3 ft` (`Cornell`) up to `5 ft` (`NCSU` sprawling clumps) apart[^ncsu-wormwood][^cornell-wormwood]. |
| **Care / Pruning / Weed Control** | **Pinch/cut back overwintered shoots in spring** and shear back ~halfway in early summer above live green nodes (never cut flush into bare dead wood) to prevent splayed crowns; divide every `3–4 yr` if centers hollow; **deadhead flowers** before achene shatter because wind-blown seeds naturalize aggressively (noxious weed in Midwest US)[^ncsu-wormwood][^cornell-wormwood]. |
| **Diagnostics / Investigate** | **Sudden yellowing/mushy crown collapse:** excessive moisture / wet soil **root rot** (`Pythium`/`Phytophthora`-type wet-soil failure)—immediately improve drainage and halt irrigation. **Floppy pale green stalks:** over-fertilization or insufficient sunlight. **Stunted nearby plants:** check site competition or species-specific allelopathy (not universally toxic—inhibits *Hesperostipa comata* yet stimulates *Stipa viridula*)[^ncsu-wormwood][^pmc7570121-wormwood][^usfs-feis-artabs]. |
| **Harvest & Postharvest** | Cut **leafy non-woody shoots and emerging flowering tops in June–July** (leaving the woody base intact; multiple cuts possible); spread **thinly in shaded airy rooms at ambient room temperature** (`0.2–1.5%` oil; even mild artificial heat degrades oil aroma)[^pmc7570121-wormwood]. |
| **Safety / Toxins / Compliance** | Contains convulsant `GABA_A` antagonist **thujone** (`alpha`/`beta`) + bitter sesquiterpene lactones (`absinthin`); **US `21 CFR 172.510` mandates thujone-free finished food/drinks** (`AOAC 9.129`), whereas **EU `1334/2008` caps `Artemisia` spirits at `35 mg/kg`**. Therapeutic EMA limit: **`<6.0 mg thujone/day`** (`<=2–3 g herb/day` tea) for **`<=2 weeks`**. Strictly **exclude pregnancy, lactation, `<18 yr`, Asteraceae allergy, biliary obstruction/cholangitis, and liver disease**; wear gloves if dermatitis-prone[^ema-absinth-monograph][^ema-thujone-statement][^cfr-172-510][^ncsu-wormwood]. |
| **Sources / Gaps** | High confidence in drainage/cutback horticulture, chemotype/extraction variation, and EU vs US thujone regulation; open-access cultivar registries profiling low-thujone commercial clones vs wild chemotypes remain thin. |

## Growing site, habit, and spacing range

<a id="dry-lean-drainage-and-habit"></a>Adapted to stony Eurasian wastelands and scree (`Zones 3–9`), *A. absinthium* relies on dense T-shaped protective leaf trichomes to resist heat and prolonged drought, whereas excess fertility and moisture destabilize the plant[^grin-wormwood][^pmc7570121-wormwood][^ncsu-wormwood]. Note genuine regional size differences across primary guides: RHS records compact British border form (`0.5–1.0 m` height × `0.1–0.5 m` spread), Cornell reports `2–3 ft` clumps at `pH 6.0–7.0`, and NC State documents vigorous North American clumps reaching `2–5 ft` high and wide (`5 ft` bed spacing)[^rhs-wormwood][^cornell-wormwood][^ncsu-wormwood]. Across all regions, wet soils trigger fast root rot, and humid summer climates (`Coastal/Piedmont NC`) strain persistence unless raised in sandy/gravelly ridges[^ncsu-wormwood][^pmc7570121-wormwood].

## Spring cutback, weed containment, and allelopathy nuance

<a id="spring-cutback-allelopathy-nuance"></a>Two seasonal maintenance actions keep culinary wormwood dense, productive, and neighbor-safe:
- **Spring/June cutback:** Pinch tips in spring to force branching and shear splayed stems back by roughly half in early summer (`Cornell`), taking care **never to hack deep into bare, dormant woody base stubs** that fail to push fresh foliage; lift and divide thinning crowns every `3–4 years`[^ncsu-wormwood][^cornell-wormwood].
- **Deadheading & realistic allelopathy expectations:** Clip nodding summer panicles before dry achenes scatter—because wormwood is listed as a noxious weed in several US Midwest jurisdictions—and keep companion beds sensibly spaced without assuming universal chemical exclusion: `USFS FEIS` highlights Hoffman & Hazlett's (1977) finding that *A. absinthium* aqueous extracts significantly inhibited *Hesperostipa comata* yet **stimulated** germination/growth in *Stipa viridula*[^ncsu-wormwood][^usfs-feis-artabs].

## Essential oil peak, chemotypes, and shade drying

<a id="flowering-top-oil-and-room-temp-drying"></a>Essential oil accumulates inside glandular leaf trichomes between `0.2%` (arid habitats) and `1.5%` (moist temperate seasons), reaching highest oil content as flower buds open in **June–July**[^pmc7570121-wormwood]. Crucially, chemotype composition shifts sharply with altitude and genetics: European populations grown **`>1,000 m a.s.l.`** concentrate `alpha-thujone`, whereas populations **`<1,000 m a.s.l.`** are frequently dominated by `(Z)-epoxyocimene`, alongside regional `beta-thujone`, `sabinyl acetate`, and `chrysanthenyl acetate` profiles[^pmc7570121-wormwood]. During postharvest curing, cut tender leafy shoots above woody bases and cure only in **thin layers in shaded, ventilated ambient-temperature rooms**, because heated dryers alter volatile terpenes and dull organoleptic quality[^pmc7570121-wormwood].

## Thujone neurotoxicity, culinary micro-dosing, and strict contraindications

<a id="thujone-neurotoxicity-and-regulatory-limits"></a>`alpha-Thujone` (more potent than `beta-thujone`) non-competitively blocks **`GABA_A` chloride channels**, producing central nervous excitation, dizziness, tremors, and dose-dependent convulsions alongside animal hepatorenal and reproductive toxicity (`1 mg/kg` NOAEL vs `25 mg/kg` 14-day mouse disturbance; reduced rat uterine implantation sites)[^ema-thujone-statement][^pmc8912113-monoterpenes][^ema-absinth-ar]. Consequently:
1. **Extraction method dramatically shifts dose:** Hot water herbal infusions transfer only `~35%` of herb thujone (delivering micrograms to low milligrams per cup), whereas prolonged `95% ethanol` home maceration can extract `~62 mg/L`+ thujone depending on chemotype (`EMA AR`)[^ema-absinth-ar].
2. **US vs. EU regulatory rules diverge cleanly:** US FDA `21 CFR 172.510` mandates **thujone-free** finished food and beverages (`AOAC 9.129` method; typically met via fractional distillation or thujone-free extracts/chemotypes)[^cfr-172-510]; EU Regulation `(EC) 1334/2008` allows up to **`35 mg/kg`** total thujone in *Artemisia* alcoholic spirits (`10 mg/kg` other spirits, `0.5 mg/kg` non-alcoholic *Artemisia* beverages), while banning pure thujone addition in both jurisdictions[^ema-thujone-statement].
3. **Strict medicinal caps & exclusions:** EMA `EMA/HMPC/751490/2016` limits traditional bitter tea (`<=1.5 g` cut herb per `150 mL` boiling water `2–3×/d`, max `2–3 g/d`) to **`<6.0 mg thujone/day`** for **`<=2 weeks`**, and **contraindicates use in pregnancy** (uterine/embryo hazard), **lactation**, **age `<18 years`**, **Asteraceae hypersensitivity** (and contact dermatitis on handling), **biliary duct obstruction / cholangitis**, and **liver disease** (`choleretic` stimulation risks biliary colic)[^ema-absinth-monograph][^ema-absinth-ar]. Culinary amateurs should strictly avoid unregulated home essential-oil dosing or high-proof raw crude tinctures and restrict garden herb use to verified micro-dosed culinary/aromatic infusions within legal limits.

## Related procedures and evidence synthesis

- Planting, spring cutback, and drainage management: [Establish and Prune Wormwood](../procedures/establish-wormwood.md)
- Flowering-top harvest, room-temperature drying, and extraction caution: [Harvest and Cure Wormwood](../procedures/harvest-wormwood.md)
- Literature synthesis and gaps: [Wormwood Source Synthesis](../sources/wormwood-research.md)

[^grin-wormwood]: Artemisia absinthium L. (Taxon Detail 4274) — USDA-ARS GRIN-Global — [npgsweb.ars-grin.gov](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=4274)
[^ncsu-wormwood]: Artemisia absinthium — NC State Extension — [plants.ces.ncsu.edu](https://plants.ces.ncsu.edu/plants/artemisia-absinthium/)
[^cornell-wormwood]: Wormwood (Artemisia absinthium) Growing Guide — Cornell University — [gardening.cornell.edu](http://www.gardening.cornell.edu/homegardening/scene6b34.html)
[^rhs-wormwood]: Artemisia absinthium | wormwood — Royal Horticultural Society — [rhs.org.uk](https://www.rhs.org.uk/plants/1625/artemisia-absinthium/details)
[^usfs-feis-artabs]: Artemisia absinthium FEIS Review — USDA Forest Service — [research.fs.usda.gov](https://research.fs.usda.gov/feis/species-reviews/artabs)
[^pmc7570121-wormwood]: Artemisia absinthium L. Phytochemistry and Culinary Uses — Szopa et al. (2020) — [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC7570121/)
[^ema-absinth-monograph]: European Union Herbal Monograph on Artemisia absinthium L., herba (EMA/HMPC/751490/2016 Corr. 1) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-monograph/final-european-union-herbal-monograph-artemisia-absinthium-l-herba_en.pdf)
[^ema-absinth-ar]: Assessment Report on Artemisia absinthium L., herba (EMA/HMPC/751484/2016) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-artemisia-absinthium-l-herba_en.pdf)
[^ema-thujone-statement]: Public Statement on Thujone (EMA/HMPC/732886/2010 Rev. 1) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/scientific-guideline/public-statement-use-herbal-medicinal-products-containing-thujone-revision-1_en.pdf)
[^pmc8912113-monoterpenes]: Toxicity of Selected Monoterpenes and Essential Oils — Wojtunik-Kulesza (2022) — [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC8912113/)
[^cfr-172-510]: 21 CFR 172.510 Natural Flavoring Substances — US FDA / eCFR — [law.cornell.edu](https://www.law.cornell.edu/cfr/text/21/172.510)

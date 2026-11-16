---
type: Procedure
title: Harvest and Cure Wormwood
description: 'Harvesting Artemisia absinthium flowering tops above woody stems at peak June–July oil, shade-drying thinly at room temperature, and enforcing US/EU thujone and contraindication safeguards.'
status: draft
sources:
- id: ncsu-wormwood
  title: Artemisia absinthium (Wormwood / Absinthe) — NC State Extension Gardener Plant Toolbox
  resource: https://plants.ces.ncsu.edu/plants/artemisia-absinthium/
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
- id: cfr-172-510
  title: '21 CFR 172.510: Natural Flavoring Substances and Natural Substances Used in Conjunction with Flavors — US FDA / eCFR'
  resource: https://www.law.cornell.edu/cfr/text/21/172.510
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/wormwood.md
  claims:
  - id: early-bloom-top-harvest-and-ambient-drying
    kind: recommendation
    statement: 'Harvest tender leafy shoots and upper flowering tops just as first florets open in June–July while leaving lower woody stems on the plant, and cure thinly spread herb in dark, well-ventilated rooms at ambient room temperature (avoiding even gentle heat dryers that degrade essential-oil aroma).'
    evidence:
    - source_id: pmc7570121-wormwood
      relation: supports
      locator: Section 2 first-flower harvest above woody stems and ambient shade-room drying
    - source_id: ncsu-wormwood
      relation: supports
      locator: Contact dermatitis glove handling caution
  - id: extraction-safety-and-thujone-caps
    kind: recommendation
    statement: 'Confine culinary or medicinal preparation to verified micro-dosing—hot-water infusions transfer roughly 35% of herb thujone versus far higher high-proof ethanol extraction (62 mg/L reported)—adhering to US thujone-free food law (21 CFR 172.510), EU spirit ceilings (35 mg/kg), EMA adult limits (<6.0 mg thujone/day, <=2–3 g/day dried herb, max 2 weeks), and strict exclusion of pregnancy, lactation, <18 years, Asteraceae allergy, and biliary/liver disease.'
    quantity:
      property: ema_herbal_tea_daily_max
      unit: g/day
      max: 3.0
      min: 2.0
      basis: 'EMA/HMPC/751490/2016 Corr. 1 adult herbal tea daily range (1.0–1.5 g twice or <=1.5 g 2–3x daily; max 2–3 g herb/day with <6.0 mg thujone)'
    evidence:
    - source_id: ema-absinth-monograph
      relation: supports
      locator: Adult posology (<=2–3 g/day herb, <6.0 mg thujone/day), 2-week cap, and biliary/pregnancy contraindications
    - source_id: ema-absinth-ar
      relation: supports
      locator: Water (~35% extraction) vs 95% ethanol (62 mg/L) thujone extraction comparison
    - source_id: ema-thujone-statement
      relation: supports
      locator: EU Regulation 1334/2008 limits and GABA_A convulsant alert
    - source_id: cfr-172-510
      relation: supports
      locator: US FDA finished food thujone-free rule
---

# Harvest and Cure Wormwood

This procedure applies to [Wormwood](../crops/wormwood.md) (*Artemisia absinthium* L.) when cutting foliage/flowering tops cleanly and keeping culinary or botanical infusions strictly within thujone safety limits.

## Step 1 — Cut tender flowering tops cleanly and dry at ambient temperature

<a id="early-bloom-top-harvest-and-ambient-drying"></a>Wear light gloves and long sleeves if sensitive to Asteraceae sesquiterpene lactone dermatitis[^ncsu-wormwood], then harvest and dry for peak oil preservation:
1. **Timing & cut height:** Begin harvest as first yellow-green flower buds open (**June–July**, when essential-oil yield peaks between `0.2%` dry and `1.5%` humid climate levels)[^pmc7570121-wormwood]. Cut only tender leafy shoots, flowering tops (inflorescence stems `<=2.5 mm` diameter), and healthy basal leaves—always leave older woody lower branches intact so plants regenerate cleanly for a second light cut later in the season[^pmc7570121-wormwood].
2. **Thin-layer ambient drying:** Do **not** stack wet bundles deeply (thick piles heat up, blacken, and lose aromatics slowly) and avoid heated dehydrators—Szopa et al. note even slight air warming alters organoleptic essential-oil quality[^pmc7570121-wormwood]. Spread thin single layers on mesh screens inside a dark, dry, well-ventilated room at **ambient room temperature** until crisp, then seal in dark airtight glass jars.

## Step 2 — Enforce extraction selectivity, dosing limits, and strict exclusions

<a id="extraction-safety-and-thujone-caps"></a>Home-grown *A. absinthium* lacks standardized analytical thujone testing and can shift sharply in `alpha-thujone` vs `(Z)-epoxyocimene` content depending on altitude (`>1,000 m` favors `alpha-thujone`) and clone:
- **Never concentrate crude essential oil or high-proof raw tinctures for casual sipping:** While hot-water tea transfers only `~35%` of crude herb thujone, high-proof `95% ethanol` maceration has been measured extracting **`62 mg/L`**+ thujone directly into solution without fractional distillation (`EMA AR`)[^ema-absinth-ar].
- **Honor jurisdictional food laws:** Commercial foods and spirits sold in the United States must meet **`21 CFR 172.510` "thujone-free"** standards (`AOAC 9.129`), whereas European spirits using *Artemisia* spp. are capped at **`35 mg/kg`** (`0.5 mg/kg` non-alcoholic beverages; direct addition of pure thujone banned in both EU and US)[^cfr-172-510][^ema-thujone-statement].
- **Strict consumer/herbal safety boundaries:** For traditional adult bitter infusion (`1.0–1.5 g` cut dried herb steeped in `150 mL` boiling water `2×/day`, max **`2–3 g/day`**), EMA mandates keeping total intake **`<6.0 mg thujone/day`** for **`<=2 weeks`** and **strictly excludes**: **pregnancy & lactation** (reduced rat implantation / uterine effects), **children/adolescents `<18 years`**, **Asteraceae allergy**, and **biliary duct obstruction, cholangitis, or liver disease** (choleretic stimulation hazards)[^ema-absinth-monograph].

[^ncsu-wormwood]: Artemisia absinthium — NC State Extension — [plants.ces.ncsu.edu](https://plants.ces.ncsu.edu/plants/artemisia-absinthium/)
[^pmc7570121-wormwood]: Artemisia absinthium L. Phytochemistry and Culinary Uses — Szopa et al. (2020) — [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC7570121/)
[^ema-absinth-monograph]: European Union Herbal Monograph on Artemisia absinthium L., herba (EMA/HMPC/751490/2016 Corr. 1) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-monograph/final-european-union-herbal-monograph-artemisia-absinthium-l-herba_en.pdf)
[^ema-absinth-ar]: Assessment Report on Artemisia absinthium L., herba (EMA/HMPC/751484/2016) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-artemisia-absinthium-l-herba_en.pdf)
[^ema-thujone-statement]: Public Statement on Thujone (EMA/HMPC/732886/2010 Rev. 1) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/scientific-guideline/public-statement-use-herbal-medicinal-products-containing-thujone-revision-1_en.pdf)
[^cfr-172-510]: 21 CFR 172.510 Natural Flavoring Substances — US FDA / eCFR — [law.cornell.edu](https://www.law.cornell.edu/cfr/text/21/172.510)

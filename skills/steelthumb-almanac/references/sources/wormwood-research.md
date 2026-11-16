---
type: Source
title: 'Wormwood Research Synthesis: Horticulture, Allelopathy, and Thujone Regulation'
description: 'Comparative review of USDA, Cornell, RHS, and NC State cultivation profiles alongside EMA HMPC monographs, FDA 21 CFR 172.510, and phytochemical chemotype studies for Artemisia absinthium.'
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
  - id: wormwood-horticultural-consensus
    kind: descriptive
    statement: 'Primary extension and botanical guides concur on full sun, lean sharply drained soil near pH 6.0–7.0, spring/June cutback preserving lower woody growth, wet-soil root rot sensitivity, invasive self-seeding control, and cool shaded ambient-temperature drying of June–July flowering tops.'
    evidence:
    - source_id: grin-wormwood
      relation: supports
      locator: Taxonomy and Eurasia origin
    - source_id: cornell-wormwood
      relation: supports
      locator: pH 6.0–7.0, spring/June pruning, and 3–4 yr division
    - source_id: ncsu-wormwood
      relation: supports
      locator: Drought/lean soil tolerance, wet root rot, pinching, and deadheading
    - source_id: rhs-wormwood
      relation: supports
      locator: Compact garden habit reference (0.5–1 m)
    - source_id: usfs-feis-artabs
      relation: supports
      locator: Mixed species-specific allelopathy findings (Hoffman & Hazlett 1977)
    - source_id: pmc7570121-wormwood
      relation: supports
      locator: Flowering-top harvest, room-temperature drying, and 0.2–1.5% oil chemistry
  - id: wormwood-regulatory-and-chemotype-divergences
    kind: descriptive
    statement: 'Sources diverge across US vs EU thujone food laws (US 21 CFR 172.510 finished-food thujone-free vs EU Regulation 1334/2008 allowing 35 mg/kg in Artemisia spirits), across historical EMA 3 mg/day vs revised 2016 <6.0 mg/day short-term limits, across water-tea (~35%) vs 95% ethanol (62 mg/L) thujone extraction, and across >1,000 m alpha-thujone vs <1,000 m (Z)-epoxyocimene altitude chemotypes.'
    evidence:
    - source_id: cfr-172-510
      relation: supports
      locator: US finished food thujone-free requirement
    - source_id: ema-thujone-statement
      relation: supports
      locator: Prior 3 mg limit, EU 35 mg/kg spirit limit, and GABA_A mechanism
    - source_id: ema-absinth-monograph
      relation: supports
      locator: Revised <6.0 mg thujone/day adult ceiling and pregnancy/biliary contraindications
    - source_id: ema-absinth-ar
      relation: supports
      locator: Tea vs ethanol extraction differential and animal reproductive data
    - source_id: pmc8912113-monoterpenes
      relation: supports
      locator: Monoterpene dose-dependent neurotoxicity/organ-weight review
    - source_id: pmc7570121-wormwood
      relation: supports
      locator: Altitude-linked chemotype shift above/below 1,000 m a.s.l.
---

# Wormwood Research Synthesis

This bibliography supports [Wormwood](../crops/wormwood.md) (`w2-c9-aperitif-botanicals`).

## Horticultural consensus and field nuances

<a id="wormwood-horticultural-consensus"></a>University extension and European herb monographs align cleanly on site requirements, canopy renewal, and postharvest preservation for *Artemisia absinthium*[^grin-wormwood][^cornell-wormwood][^ncsu-wormwood][^pmc7570121-wormwood]:
- **Site & Drainage:** Full sun, `pH 6.0–7.0`, and lean coarse soil prevent lush floppy foliage and fatal root rot under excess irrigation (`Cornell`, `NCSU`, `Szopa et al. 2020`)[^cornell-wormwood][^ncsu-wormwood][^pmc7570121-wormwood]. Regional clump size varies from compact `RHS` garden dimensions (`0.5–1.0 m` height, `0.1–0.5 m` spread) to broad `NCSU` North American clumps (`2–5 ft`), and we reflect both ranges rather than collapsing them[^rhs-wormwood][^ncsu-wormwood].
- **Maintenance & Allelopathy Precision:** Spring pinching, June half-cutback above live buds, `3–4 yr` crown division, and flower deadheading (`Cornell`, `NCSU`) maintain productivity and curb Midwest noxious-weed escape, while `USFS FEIS` prevents oversimplifying companion allelopathy by showing opposite species responses (`Hesperostipa` inhibition vs `Stipa` stimulation)[^cornell-wormwood][^ncsu-wormwood][^usfs-feis-artabs].

## Divergent thujone regulations, dosing updates, and extraction science

<a id="wormwood-regulatory-and-chemotype-divergences"></a>Thujone regulation and exposure risk cannot be summarized with a single universal number because legal frameworks, EMA revisions, extraction solvents, and altitude chemotypes diverge dramatically:
- **US vs. EU food/beverage law:** `21 CFR 172.510` requires US foods and alcoholic beverages containing *Artemisia* spp. to be **thujone free** per `AOAC 9.129`[^cfr-172-510], whereas EU Regulation `(EC) 1334/2008` allows **`35 mg/kg`** in *Artemisia*-based spirits (`10 mg/kg` other spirits, `0.5 mg/kg` non-alcoholic *Artemisia* drinks)[^ema-thujone-statement]. Note `NCSU` briefly writes "the ban was lifted as of 2007," which requires pairing with `21 CFR 172.510` so readers understand modern US spirits remained allowed only when analytically thujone-free (not free of thujone limits).
- **EMA limit revision & solvent differential:** While EMA's 2012 Public Statement discussed an earlier `3 mg/day` interim *Absinthii herba* limit against Council of Europe's `10 ug/kg bw/day` TDI, the corrected monograph `EMA/HMPC/751490/2016 Corr. 1` sets a short-term medicinal ceiling of **`<6.0 mg thujone/day`** (`<=2–3 g herb/day`, max `2 weeks`), recognizing `~35%` low aqueous extraction in tea versus up to `62 mg/L` in `95% ethanol` (`EMA AR`)[^ema-thujone-statement][^ema-absinth-monograph][^ema-absinth-ar]. Convulsant `GABA_A` antagonism, hepatorenal stress at `25 mg/kg` IP in mice (`PMC8912113`), rat uterine implantation reduction, and biliary-duct colic risk motivate absolute exclusion of pregnancy, lactation, `<18 yr`, Asteraceae allergy, and biliary/liver disease[^pmc8912113-monoterpenes][^ema-absinth-monograph].
- **Chemotype drift:** Populations above `1,000 m a.s.l.` skew heavily toward `alpha-thujone`, whereas lower-altitude ecotypes frequently accumulate `(Z)-epoxyocimene` (`Szopa et al. 2020`), making verified low-thujone commercial material indispensable for regulated aperitif crafting[^pmc7570121-wormwood].

## Open research gaps

- **Registered cultivar & low-thujone clone tables:** Named horticultural and distiller selections comparing absinthin bitterness retention vs. thujone-free genotypes remain poorly represented in open-access public extension handbooks.
- **Commercial biomass & fertilization trials:** Quantified multi-year dried herb yield (`t/ha`) by plant spacing (`2–5 ft`) and harvest frequency (`1–2+ cuts/yr`) warrants dedicated European/US agronomic trial lookup.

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

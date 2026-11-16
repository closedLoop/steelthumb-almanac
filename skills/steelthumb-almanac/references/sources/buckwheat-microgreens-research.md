---
type: Source
title: 'Buckwheat microgreens research dossier: achene hydration, hull shedding, fagopyrin pharmacology, and storage'
status: draft
sources:
- id: grin-esculentum
  title: 'USDA GRIN-Global Taxonomy: Fagopyrum esculentum Moench'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=16528
- id: cornell-buckwheat
  title: 'Fagopyrum esculentum (Buckwheat): Photosensitization and Allergy Profile (Cornell Poisonous Plants)'
  resource: https://poisonousplants.ansci.cornell.edu/buckwheat.html
- id: johnny-buckwheat-2151
  title: 'Buckwheat Organic Shoot Seed (Johnny''s Selected Seeds 2151SG)'
  resource: https://www.johnnyseeds.com/vegetables/shoots/buckwheat-organic-shoot-seed-2151SG.html
- id: johnny-shoots-8222
  title: 'Shoots Growing Instructions: Sunflower, Pea, Buckwheat (Johnny''s Selected Seeds 8222)'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
- id: umd-microgreens
  title: Growing Microgreens and Baby Greens Indoors (University of Maryland Extension)
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: ifas-edis-hs1164
  title: 'Microgreens: A New Specialty Crop (UF/IFAS Extension EDIS HS1164)'
  resource: https://journals.flvc.org/edis/en/article/download/123356/124773
- id: psu-food-safety
  title: Ensuring Food Safety in Microgreens Production (Penn State Extension)
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: sdsu-microgreens
  title: Growing Microgreens at Home (South Dakota State University Extension)
  resource: https://extension.sdstate.edu/growing-microgreens-home
- id: unh-fsma
  title: 'Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA? (UNH Extension)'
  resource: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
- id: fda-produce-safety
  title: FSMA Final Rule on Produce Safety (US FDA)
  resource: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
- id: park-2022
  title: 'Hull stripping with double-layer steel net vs dehulled groats in buckwheat sprout/shoot trays (Park et al., 2022)'
  resource: https://ojs.sazu.si/fagopyrum/article/download/8014/7499
- id: kalinova-2023
  title: 'Comparison of bitterness and phenolics across unsoaked Jana buckwheat sprouts and microgreens (Pexova Kalinova & Mayowa Nojeem, 2023)'
  resource: https://ojs.sazu.si/fagopyrum/article/download/8045/7523
- id: janovska-2010
  title: 'Antioxidants, carotene, and lutein in common vs Tartary buckwheat shoots (Janovska et al., 2010)'
  resource: https://journals.uni-lj.si/aas/article/download/14779/12931
- id: pmc-9689458
  title: 'Postharvest storage temperatures and sanitization shelf life in buckwheat microgreens (PMC9689458, 2022)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9689458
- id: kreft-2013
  title: 'Fagopyrin localization in cotyledons and recommended daily raw intake cap (Kreft, Janes & Kreft, 2013)'
  resource: https://reference-global.com/article/10.2478/acph-2013-0031
- id: eguchi-2009
  title: 'Tissue distribution of fagopyrin and light conversion of protofagopyrin in common buckwheat (Eguchi et al., 2009)'
  resource: https://www.jstage.jst.go.jp/article/pps/12/4/12_4_475/_pdf
- id: pmc-13606827
  title: 'Fagopyrin F quantification, thermal reduction, and fagopyrism evidence review (PMC13606827, 2026)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13606827
- id: pmc-4869006
  title: 'Buckwheat sprouts and microgreens: nutritional profile, heavy-metal uptake, and fagopyrin safety (Sytar et al., 2016)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4869006
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: buckwheat-microgreens-source-evidence-scope
    kind: descriptive
    statement: Verified literature combines USDA GRIN taxonomy, Cornell Poisonous Plants phototoxicity and allergy records, extension and Johnny's shoot manuals, Czech/Slovenian/Korean Fagopyrum shoot trials (hull nets, unsoaked mats, bitterness timing), postharvest cooling curves, and four analytical fagopyrin studies.
    applicability:
      conditions: Evidence synthesis backing buckwheat-microgreens crop and procedural pages.
    evidence:
    - source_id: grin-esculentum
      relation: supports
      locator: Fagopyrum esculentum taxon record
    - source_id: johnny-shoots-8222
      relation: supports
      locator: Commercial 2 to 3 d weighted stack, brushing hulls, and cut-above-hulls protocol
    - source_id: park-2022
      relation: supports
      locator: 2 cm double-layer steel net and dehulled groat trials
    - source_id: kalinova-2023
      relation: supports
      locator: Unsoaked Jana protocol and late true-leaf bitterness confirmation
    - source_id: kreft-2013
      relation: supports
      locator: Cotyledon fagopyrin localization and <40 g/day guideline
    - source_id: pmc-13606827
      relation: qualifies
      locator: Fagopyrin F chemistry, scarce human case data, and thermal reduction
  - id: buckwheat-microgreens-source-gaps
    kind: descriptive
    statement: Controlled human clinical dose-response trials defining exact fagopyrin F photosensitization thresholds in raw microgreen juice consumers, as well as direct 1020 soil-tray ounce yield trials pitting 8 h soaked achenes against dry-mat direct sowing, remain open evidence gaps.
    applicability:
      conditions: Knowledge gaps identified in toxicology and horticultural trial literature.
    evidence:
    - source_id: pmc-13606827
      relation: supports
      locator: Notes lack of controlled human clinical dose-response studies on raw fagopyrin
    - source_id: pmc-9689458
      relation: qualifies
      locator: Tested 8-12 d cold shelf life directly on Tartary buckwheat while citing 5 °C optimum for F. esculentum
---
This source catalog documents all HTTP 200 primary sources verified for [buckwheat microgreens](../crops/buckwheat-microgreens.md).

<a id="buckwheat-microgreens-source-evidence-scope"></a>
## Verified Source Synthesis

- **Taxonomy & Toxicology Authorities**: USDA GRIN-Global verifies *Fagopyrum esculentum* Moench (`16528`)[^grin-esculentum], while Cornell University's Poisonous Plants database documents primary photosensitization (**fagopyrism**) and occasional IgE allergy across *Fagopyrum* species[^cornell-buckwheat].
- **Seed-House & Extension Shoot Guidance**: Johnny's organic buckwheat shoot page (`2151SG`) and multi-shoot sheet (`8222`) define `16,100 seeds/lb`, `8 h` soak, `2–3 d` weighted stacking (`~1 in.` lift), mist/hand-brush hull release, and cutting above pericarps at `3–4 in.` (`7–12 d`) or `3–6 in.` (`7–21 d`)[^johnny-buckwheat-2151][^johnny-shoots-8222]. UMD, UF/IFAS (`HS1164`), Penn State Food Safety, SDSU, UNH, and US FDA bracket `6–12 h` vs `12 h + 2 d` soaks, untreated seed sourcing, soak-water mold avoidance, and raw produce separation from sprouts[^umd-microgreens][^ifas-edis-hs1164][^psu-food-safety][^sdsu-microgreens][^unh-fsma][^fda-produce-safety].
- **Peer-Reviewed *Fagopyrum* Cultivation & Storage Trials**: Park et al. (2022) test a `2 cm` double-layer steel net for physical pericarp stripping vs `6 h` pre-moistened undamaged dehulled groats[^park-2022]. Pexová Kalinová & Mayowa Nojeem (2023) demonstrate unsoaked `'Jana'` achenes sown directly on soaked hemp mats (`5 d` cover `25 °C`, cut `10 mm` above mat at `11 DAS`) while confirming sharp bitterness as shoots advance into true leaves[^kalinova-2023]. Janovská et al. (2010) measure `>100x` carotene, lutein, and DPPH surges at `10 d`, and PMC9689458 confirms `1–2 d` ambient collapse vs `5 °C` cooling (`8–12 d` on sanitized LDPE packs)[^janovska-2010][^pmc-9689458].
- **Fagopyrin Chemistry & Safety**: Eguchi et al. (2009) locate `0.39 mg/g DW` fagopyrin in leaves (`0.02 mg/g DW` hulls, ND groats) and prove light converts protofagopyrin to fagopyrin[^eguchi-2009]. Kreft et al. (2013) and Sytar et al. (2016) pinpoint cotyledon localization, propose the `<40 g/day` fresh cotyledon limit, affirm gluten-free status, and flag soil Al/Pb uptake risks[^kreft-2013][^pmc-4869006], while the 2026 UPLC-MS/MS study confirms thermal reduction vs raw ingestion and highlights scarce human clinical dose-response evidence[^pmc-13606827].

<a id="buckwheat-microgreens-source-gaps"></a>
## Open Research Gaps

- **Human dose-response toxicology for raw buckwheat shoot juice**: Current `<40 g/day` intake ceilings extrapolate cautiously from animal fagopyrism and hypericin phototoxicity rather than prospective human UV-sensitivity clinical trials.[^pmc-13606827][^kreft-2013]
- **Direct *F. esculentum* cold shelf-life curves**: Multi-day ClO2/citric-acid chilled storage trials ran directly on Tartary shoots (`PMC9689458`) while citing `5 °C` optimality for common buckwheat, warranting dedicated *F. esculentum* dry vs sanitized wash curves.[^pmc-9689458]
- **Soak vs dry-mat `1020` tray net yield**: Head-to-head clean edible weight (`oz/1020`, excluding discarded hull-bound shoots) comparing `8 h` soak + nested weight against direct mat sowing without soak awaits standardized commercial trials.

[^grin-esculentum]: USDA GRIN-Global Taxonomy, *Fagopyrum esculentum* Moench: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=16528
[^cornell-buckwheat]: Cornell University Poisonous Plants, *Fagopyrum esculentum (Buckwheat)*: https://poisonousplants.ansci.cornell.edu/buckwheat.html
[^johnny-buckwheat-2151]: Johnny's Selected Seeds, *Buckwheat Organic Shoot Seed (2151SG)*: https://www.johnnyseeds.com/vegetables/shoots/buckwheat-organic-shoot-seed-2151SG.html
[^johnny-shoots-8222]: Johnny's Selected Seeds, *Shoots Growing Instructions (8222)*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^ifas-edis-hs1164]: UF/IFAS EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^psu-food-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^sdsu-microgreens]: South Dakota State University Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-produce-safety]: US FDA, *FSMA Final Rule on Produce Safety*: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^park-2022]: Park et al. (2022), *Fagopyrum* (double-layer steel net & groat sprouts): https://ojs.sazu.si/fagopyrum/article/download/8014/7499
[^kalinova-2023]: Pexová Kalinová & Mayowa Nojeem (2023), *Fagopyrum* ('Jana' buckwheat microgreens & bitterness): https://ojs.sazu.si/fagopyrum/article/download/8045/7523
[^janovska-2010]: Janovská et al. (2010), *Acta Agriculturae Slovenica* (common vs Tartary buckwheat shoots): https://journals.uni-lj.si/aas/article/download/14779/12931
[^pmc-9689458]: Postharvest storage temperatures and sanitization shelf life in buckwheat microgreens (2022, PMC9689458): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9689458
[^kreft-2013]: Kreft, Janeš & Kreft (2013), *Acta Pharmaceutica* (fagopyrin localization & <40 g/day limit): https://reference-global.com/article/10.2478/acph-2013-0031
[^eguchi-2009]: Eguchi et al. (2009), *Plant Production Science* 12(4):475 (protofagopyrin light conversion): https://www.jstage.jst.go.jp/article/pps/12/4/12_4_475/_pdf
[^pmc-13606827]: Fagopyrin F quantification and fagopyrism evidence review (2026, PMC13606827): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13606827
[^pmc-4869006]: Sytar et al. (2016), *Molecules* (PMC4869006, buckwheat sprout nutrition & safety): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4869006

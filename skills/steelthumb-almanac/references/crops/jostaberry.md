---
type: Crop
title: 'Jostaberry (Ribes x nidigrolaria)'
description: 'Cultivation hub for thornless interspecific blackcurrant x gooseberry hybrid Ribes x nidigrolaria: tri-species parentage, pollination set challenges, 1-to-3-year spur-wood renewal pruning, mildew resistance vs WPBR quarantine/vCr breakdown nuance, and purple-black harvest.'
status: draft
sources:
- id: grin_nidigrolaria
  title: 'USDA ARS GRIN-Global — Ribes x nidigrolaria Rud. Bauer & A. Bauer (Jostaberry)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=318352
- id: ui_bul855
  title: 'University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West'
  resource: https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf
- id: csu_7005
  title: 'Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries'
  resource: https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/
- id: osu_anr0162
  title: 'Ohio State University CFAES (ANR-0162) — Growing Currants, Gooseberries, and Jostaberries in Ohio'
  resource: https://cfaes.osu.edu/fact-sheet/growing-currants-gooseberries-and-jostaberries-ohio
- id: umn_ribes
  title: 'University of Minnesota Extension — Growing Currants and Gooseberries in the Home Garden'
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-currants-and-gooseberries-in-the-home-garden
- id: omafra_22_033
  title: 'OMAFRA (Publication 22-033) — Growing Currants and Gooseberries for Home Gardens'
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
- id: cornell_cox_2014
  title: 'Cornell Fruit Expo (Cox 2014) — White Pine Blister Rust and Ribes Management'
  resource: http://www.hort.cornell.edu/expo/proceedings/2014/Berries/Currant%20Production%20Cox.pdf
- id: nhbugs_wpbr
  title: 'NHBugs (UNH / NH Dept of Agriculture) — White Pine Blister Rust'
  resource: https://www.nhbugs.org/damaging-insects-diseases/white-pine-blister-rust
- id: maine_wpbr
  title: 'Maine DACF — White Pine Blister Rust Quarantine Rule (Chapter 1)'
  resource: https://www.maine.gov/dacf/mfs/forest_health/diseases/white_pine_blister_rust_rule.htm
- id: ri_wpbr
  title: 'Rhode Island DEM — White Pine Blister Rust Regulations (250-RICR-40-10-2)'
  resource: https://dem.ri.gov/sites/g/files/xkgbur861/files/pubs/regs/regs/agric/pinebls2.pdf
- id: umass_diseases
  title: 'UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries: Diseases'
  resource: https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries/pest-management/diseases
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: jst-hybrid-pedigree
    kind: descriptive
    statement: 'Jostaberry (Ribes x nidigrolaria Rud. Bauer & A. Bauer) is a vigorous thornless interspecific hybrid combining blackcurrant (R. nigrum), coastal black gooseberry (R. divaricatum), and European gooseberry (R. uva-crispa), forming large upright-spreading shrubs taller and wider than standard gooseberry.'
    evidence:
    - source_id: grin_nidigrolaria
      relation: supports
      locator: 'Accepted hybrid binomial and R. nigrum x R. divaricatum x R. uva-crispa pedigree'
    - source_id: csu_7005
      relation: supports
      locator: 'Thornless large bush growth habit and German cross origins'
    - source_id: ui_bul855
      relation: supports
      locator: 'Thornless vigorous habit exceeding gooseberry/currant cordon geometry'
  - id: jst-pollination-set
    kind: descriptive
    statement: 'Although North America''s predominant cultivar ''Josta'' is sold as self-fertile, growers often observe poor fruit set on solitary plants, and ''Jostine'' plus ''Jogranda'' are partially self-sterile—making multi-cultivar or red-plus-black companion planting prudent.'
    evidence:
    - source_id: ui_bul855
      relation: supports
      locator: '''Josta'' solitary fruit-set problem and partial self-sterility of ''Jostine'' and ''Jogranda'''
    - source_id: csu_7005
      relation: supports
      locator: 'Recommendation to pair red and black jostaberry selections for improved set'
    - source_id: osu_anr0162
      relation: supports
      locator: 'Early-bloom dependence on bumblebees and hoverflies'
  - id: jst-1to3-wood-renewal
    kind: recommendation
    statement: 'Unlike blackcurrant (which crops predominantly on 1-year shoots), jostaberry fruits mainly on short spurs along 2- and 3-year-old wood plus basal 1-year wood—maintain 9 to 12 upright canes evenly balanced (3 to 4 each of 1-, 2-, and 3-year wood) and remove >=4-year wood.'
    quantity:
      property: retained-canes-per-mature-bush
      unit: count
      min: 9
      max: 12
    applicability:
      conditions: 'Mature dormant free-standing jostaberry shrub after Year 3'
    evidence:
    - source_id: ui_bul855
      relation: supports
      locator: 'Explicit spur biology on 2-3 year wood (9-12 canes total) distinct from blackcurrant'
    - source_id: csu_7005
      relation: supports
      locator: 'March pruning keeping 3 canes each of 1-, 2-, and 3-year wood'
    - source_id: omafra_22_033
      relation: supports
      locator: 'Wood-age fruiting alignment with red currants and gooseberries rather than black currants'
  - id: jst-mildew-vs-wpbr-nuance
    kind: descriptive
    statement: 'Jostaberry ranks lowest in American powdery mildew susceptibility among cultivated Ribes and shows strong foliar resistance compared to European gooseberry, yet virulent Cronartium ribicola races (vCr) have infected jostaberry in New Hampshire and Ribes quarantines still apply.'
    evidence:
    - source_id: ui_bul855
      relation: supports
      locator: 'Lowest relative powdery mildew susceptibility ranking across Ribes and field blister-rust resistance of ''Josta'''
    - source_id: umn_ribes
      relation: supports
      locator: 'Foliar mildew and leaf-spot disease resistance versus standard gooseberries'
    - source_id: cornell_cox_2014
      relation: qualifies
      locator: '2013 NH detection of virulent vCr blister rust breaking resistance on jostaberry and immune blackcurrants'
    - source_id: nhbugs_wpbr
      relation: qualifies
      locator: 'NH permits jostaberry by permit even after Cr-immune blackcurrants were removed; generic Ribes rules apply in ME and RI'
  - id: jst-purple-black-harvest
    kind: descriptive
    statement: 'Jostaberries grow 2 to 3 times larger than red currants in small clusters, soften to glossy reddish-black to dark purple-black without harsh blackcurrant musk, and hang 2 to 4 weeks on bushes (4 to 8 quarts per mature shrub), though sensory reviews diverge between sweet fresh-eating praise and mild/bland notes.'
    quantity:
      property: on-bush-ripe-hang-window
      unit: wk
      min: 2
      max: 4
    applicability:
      conditions: 'Ripe purple-black berries prior to shriveling or bird loss'
    evidence:
    - source_id: ui_bul855
      relation: supports
      locator: 'Dark purple mild berries lacking sharp blackcurrant aroma and 2-4 week ripe hang'
    - source_id: csu_7005
      relation: supports
      locator: '2-3x red currant size, reddish-black to black harvest, 4-8 quarts/bush, and long shelf life'
    - source_id: osu_anr0162
      relation: supports
      locator: 'Grape-sized sweeter berries with lower commercial demand'
    - source_id: nhbugs_wpbr
      relation: contradicts
      locator: 'Characterizes German jostaberry fruit as bland-flavored'
---

# Jostaberry (*Ribes × nidigrolaria*)

## At a Glance & Quick Reference

<a id="jst-hybrid-pedigree"></a>Pronounced "yostaberry," **Jostaberry (*Ribes × nidigrolaria* Rud. Bauer & A. Bauer)** is a vigorous, completely **thornless** fertile complex hybrid bred in Germany (`1930s–1940s`) combining **blackcurrant (*R. nigrum*) × coastal black gooseberry (*R. divaricatum*) × European gooseberry (*R. uva-crispa*)**[^grin_nidigrolaria][^csu_7005][^ui_bul855]. The shrub merges gooseberry-like berry size (`2–3×` a red currant, small-grape size) and **wood-age spur fruiting** with clean **thornless canes** and strong resistance against **American powdery mildew** and foliar leaf spots—though it requires noticeably **wider spacing (`5 × 10–12 ft`)** than either parent and suffers sporadic pollination set on isolated single bushes[^ui_bul855][^csu_7005][^umn_ribes].

<a id="jst-mildew-vs-wpbr-nuance"></a>**Critical Blister-Rust & Disease Clarification:** Jostaberry sits at the **bottom of North American *Ribes* susceptibility to powdery mildew (*Podosphaera mors-uvae*)** (`UI BUL 855`: European gooseberry > blackcurrant > American gooseberry > red/white currant > jostaberry) and shrugs off most anthracnose leaf spot and cane-borer setbacks common on [gooseberry](./gooseberry.md)[^ui_bul855][^umn_ribes][^umass_diseases]. **However, do not treat Jostaberry as legally or biologically exempt from White Pine Blister Rust (*Cronartium ribicola*):** although Northwest extensions rate `'Josta'` field-resistant, Cox (2014) confirmed **virulent resistance-breaking blister-rust races (`vCr`) infecting Jostaberry across New Hampshire farms in 2013**, and statutory quarantines in **Maine Chapter 1** and **Rhode Island (`250-RICR-40-10-2`)** regulate *all Ribes* genus plants indiscriminately (`whereas New Hampshire currently leaves 'Jostaberry' on its permit list even after purging Cr blackcurrants like 'Titania'`)[^ui_bul855][^cornell_cox_2014][^maine_wpbr][^ri_wpbr][^nhbugs_wpbr].

| Dimension | Practical Jostaberry Guidance | Key Disagreements & Limits |
| :--- | :--- | :--- |
| **Material & Cultivars** | `'Josta'` (most common NA cultivar), `'Jostine'`, `'Jogranda'` (`'Jostagranda'`/`'Jostaki'`). Completely **thornless**, broad bush (`4–6+ ft` tall × wide). | `'Josta'` sold as self-fertile yet often shows low single-plant set; `'Jostine'` & `'Jogranda'` partially self-sterile (`UI`, `CSU`). |
| **Site, Soil & pH** | Moist organic-rich loam (`pH 5.5–7.0`, `≥1,000 ppm Ca`); full sun in cool northern regions vs **morning sun / afternoon shade** in hot dry regions (`CSU`). **Avoid KCl** (`UMass`). | Check state/town WPBR rules first (`ME` banned towns; `RI` $50 permit / `900 ft` pines; `1,000 ft` pine buffer target). |
| **Spacing & Support** | Plant **`5 ft`** apart in rows **`10–12 ft` (`OSU` `10 ft`; `CSU` `6–8 × 3.5–4.5 ft`)**; grow strictly as open **free-standing bushes**. | **Do NOT train to tight single-stem cordons/trellises**—cane vigor overpowers rigid wires (`UI BUL 855`). |
| **Pruning & Renewal** | Prune dormant (late winter/March): keep **`9–12` sturdy canes (`3–4` each of 1-, 2-, and 3-yr wood)**; cut **`≥4-yr` wood** + low ground-hugging canes flush at crown. | Crops on **2–3 yr fruiting spurs** (`like gooseberry & redcurrant`)—**never apply blackcurrant `>2-yr` severe removal!** (`UI`, `OMAFRA`, `CSU`). |
| **Diagnostics & IPM** | Very low powdery mildew/leaf-spot/sawfly pressure vs gooseberry, **but scout leaf undersides in humid regions for virulent blister rust orange pustules**, clear *Carex* sedges, and check aphids/borer tips. | Avoid high-N excessive lush shoots (`UI`) and check spray restrictions near early spring bumblebee/hoverfly bloom (`OSU`). |
| **Harvest & Storage** | Pick glossy reddish-black to **deep purple-black soft berries** (`4–8 qt/bush`), mild taste without blackcurrant musk; **`2–4 wk` bush hang**, chill unwashed near **`31–32 °F, 90–95% RH`** (*Ribes* proxy). | **Flavor/appeal conflict:** `OSU` & `UMN` praise sweeter dessert notes vs gooseberry, while `NHBugs` calls fruit **"bland"** and `UI` notes poor set slows adoption. |

## Linked Knowledge Modules

- [Establish jostaberry](../procedures/establish-jostaberry.md) — *Ribes* WPBR legal check & *vCr* pine buffer, companion cultivar pairing for fruit set, wide `5 × 10–12 ft` spacing, why cordons fail, `pH 5.5–7.0`, and chloride-free potassium nutrition.
- [Prune jostaberry](../procedures/prune-jostaberry.md) — the 1-to-3-year spur wood cycle (contrasted sharply against [blackcurrant](./blackcurrant.md)), balanced `9–12` cane framework (`3–4` per age cohort), basal `≥4-yr` cutbacks, and heading-cut caution.
- [Harvest jostaberry](../procedures/harvest-jostaberry.md) — purple-black softness/ripeness cues (`2–3×` red currant), `4–8 qt/bush` yields, long `2–4 week` bush hang, unwashed `31–32 °F` *Ribes* proxy cooling, and juice/preserve uses.
- [Jostaberry research sources](../sources/jostaberry-research.md) — complete verification notes across taxonomic, North American extension, Cox 2014 WPBR pathology, and statutory sources.

## Diagnostic Triage Highlights

- <a id="jst-pollination-set"></a>**Abundant spring blossoms followed by tiny scattered clusters or bare drops on a healthy solitary `'Josta'` bush:** check pollination rather than soil fertility—lone `'Josta'` plants frequently set poorly despite nursery "self-fertile" tags (`and 'Jostine'/'Jogranda' are partially self-sterile`), plus cold wet bloom winds deter wild **bumblebees and hoverflies**[^ui_bul855][^osu_anr0162]. Interplant multiple clones or red + black jostaberry lines (`CSU 7.005`) alongside bee-sheltered hedgerows[^csu_7005][^ui_bul855].
- <a id="jst-1to3-wood-renewal"></a>**Dense non-fruiting woodpile choking the shrub (`or severe crop drop after applying blackcurrant pruning`):** cutting everything older than 2 years strips away jostaberry's prime **2- and 3-year fruiting spurs**, whereas leaving neglected canes past Year 4 shades out buds[^ui_bul855][^csu_7005][^omafra_22_033]. Reset cleanly every dormant March to `3–4` canes each of 1-, 2-, and 3-year wood (`9–12` total) and keep centers open[^csu_7005][^ui_bul855].
- **Bright rusty-orange spore mats underneath late-summer leaves in white-pine regions (`even on 'resistant' labels`):** inspect for **virulent white pine blister rust (`vCr` race)** confirmed on northeastern Jostaberry stands (`Cox 2014`); maintain `1,000 ft` pine buffers, remove low shaded canes speeding humidity drying (`>85 °F` suppresses spores), and rake fallen leaves[^cornell_cox_2014][^umass_diseases].
- <a id="jst-purple-black-harvest"></a>**Mild "underwhelming" raw flavor at reddish-purple stage vs sweet aromatic soft black stage:** unripe reddish-black berries carry tart skin notes while fully soft purple-black fruit (`left hanging 1–3 weeks into midsummer`) drops harsh acidity and develops rounded sweet mild berry flavor ideal for jams, syrups, pies, and fresh eating (`though palates expecting intense blackcurrant perfume or sharp gooseberry punch often judge it mild/bland`)[^csu_7005][^ui_bul855][^osu_anr0162][^nhbugs_wpbr].

## Evidence Gaps & Research Notes

Dedicated jostaberry-specific postharvest cold-storage life trials (`separating R. × nidigrolaria respiration rates from blackcurrant and gooseberry benchmarks in UMaine #4135`), controlled multi-state yield comparisons across `'Josta'`, `'Jostine'`, and `'Jogranda'` pairing combinations, and USDA nutrient tables specific to *Ribes × nidigrolaria* remain missing.

[^grin_nidigrolaria]: [USDA ARS GRIN-Global — Ribes x nidigrolaria Rud. Bauer & A. Bauer (Jostaberry)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=318352).
[^ui_bul855]: [University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West](https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf).
[^csu_7005]: [Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries](https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/).
[^osu_anr0162]: [Ohio State University CFAES (ANR-0162) — Growing Currants, Gooseberries, and Jostaberries in Ohio](https://cfaes.osu.edu/fact-sheet/growing-currants-gooseberries-and-jostaberries-ohio).
[^umn_ribes]: [University of Minnesota Extension — Growing Currants and Gooseberries in the Home Garden](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-currants-and-gooseberries-in-the-home-garden).
[^omafra_22_033]: [OMAFRA (Publication 22-033) — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).
[^cornell_cox_2014]: [Cornell Fruit Expo (Cox 2014) — White Pine Blister Rust and Ribes Management](http://www.hort.cornell.edu/expo/proceedings/2014/Berries/Currant%20Production%20Cox.pdf).
[^nhbugs_wpbr]: [NHBugs (UNH / NH Dept of Agriculture) — White Pine Blister Rust](https://www.nhbugs.org/damaging-insects-diseases/white-pine-blister-rust).
[^maine_wpbr]: [Maine DACF — White Pine Blister Rust Quarantine Rule (Chapter 1)](https://www.maine.gov/dacf/mfs/forest_health/diseases/white_pine_blister_rust_rule.htm).
[^ri_wpbr]: [Rhode Island DEM — White Pine Blister Rust Regulations (250-RICR-40-10-2)](https://dem.ri.gov/sites/g/files/xkgbur861/files/pubs/regs/regs/agric/pinebls2.pdf).
[^umass_diseases]: [UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries: Diseases](https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries/pest-management/diseases).

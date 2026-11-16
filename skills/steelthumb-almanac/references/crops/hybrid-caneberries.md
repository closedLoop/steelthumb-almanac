---
type: Crop
title: 'Hybrid Caneberries (Boysenberry, Loganberry, Tayberry, Marionberry)'
description: 'Cultivation hub for trailing biennial Rubus caneberries (Boysenberry, Loganberry, Tayberry, and trailing blackberry Marionberry): interspecific parentage versus trailing blackberry lineage, cold-hardiness limits, fan/wire separation of floricanes and primocanes, and receptacle-in picking.'
status: draft
sources:
- id: grin_rubus_ursinus
  title: 'USDA ARS GRIN-Global — Rubus ursinus Cham. & Schltdl.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32482
- id: ars_marion_2010
  title: 'USDA-ARS (Du, Finn & Qian 2010) — Volatile Composition and Pedigree of Marion Blackberry (J. Agric. Food Chem. 58:1860-1869)'
  resource: https://www.ars.usda.gov/ARSUserFiles/1718/PDF/2010/2010_J_Agric_food_chem_58_1860_1869.pdf
- id: ars_finn_2006
  title: 'USDA-ARS (Finn 2006) — Caneberry Breeders in North America (HortScience 41:22-24)'
  resource: https://www.ars.usda.gov/research/publications/publication/?seqNo115=187512
- id: ucanr_berry_confusing
  title: 'UC ANR Under the Solano Sun — Berry Confusing'
  resource: https://ucanr.edu/blog/under-solano-sun/article/berry-confusing
- id: osu_ec1303
  title: 'Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden'
  resource: https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden
- id: osu_ec1617
  title: 'Oregon State University Extension (EC 1617) — Blackberry Cultivars for Oregon'
  resource: https://extension.oregonstate.edu/catalog/ec-1617-blackberry-cultivars-oregon
- id: wsu_ch9
  title: 'Washington State University Extension — The Pacific Northwest Gardener''s Handbook: Chapter 9, Berries and Small Fruits'
  resource: https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/
- id: wsu_skagit
  title: 'WSU Skagit County Extension — Caneberry Management and Spacing Chart (082407)'
  resource: https://s3.wp.wsu.edu/uploads/sites/2073/2014/03/082407.pdf
- id: rhs_hybrid_grow
  title: 'Royal Horticultural Society (RHS) — Blackberries and Hybrid Berries: Grow Your Own'
  resource: https://www.rhs.org.uk/fruit/blackberries-and-hybrid-berries/grow-your-own
- id: rhs_hybrid_prune
  title: 'Royal Horticultural Society (RHS) — Blackberries and Hybrid Berries: Pruning and Training'
  resource: https://www.rhs.org.uk/fruit/blackberries-and-hybrid-berries/pruning-training
- id: psu_brambles
  title: 'Penn State Extension — Brambles in the Home Fruit Planting'
  resource: https://extension.psu.edu/brambles-in-the-home-fruit-planting
- id: csu_blackberry
  title: 'Colorado State University Extension (GardenNotes #762) — Growing Blackberries in Colorado Gardens'
  resource: https://extension.colostate.edu/resource/growing-blackberries-in-colorado-gardens/
- id: ask_ext_trailing
  title: 'eXtension / Ask Extension FAQ (#439387) — Primocane Management on Trailing Loganberry, Marionberry, and Boysenberry'
  resource: https://ask.extension.org/kb/faq.php?id=439387
- id: ucipm_redberry
  title: 'UC IPM — Redberry Mite on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/redberry-mite/
- id: rhs_redberry
  title: 'Royal Horticultural Society (RHS) — Red Berry Mite (Acalitus essigi)'
  resource: https://www.rhs.org.uk/biodiversity/red-berry-mite
- id: ucipm_cane_rust
  title: 'UC IPM — Cane and Leaf Rust on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/cane-and-leaf-rust/
- id: ucipm_orange_rust
  title: 'UC IPM — Orange Rust on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/orange-rust/
- id: ucipm_swd
  title: 'UC IPM — Spotted Wing Drosophila on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/spotted-wing-drosophila/
- id: tenn_sp768
  title: 'University of Tennessee / UGA Extension (SP768-F) — Storage of Fresh Produce'
  resource: https://rutherford.tennessee.edu/wp-content/uploads/sites/200/2022/05/SP768-F-Storage-of-Fresh-Produce.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: hc-parentage-split
    kind: descriptive
    statement: 'Loganberry, Boysenberry, and Tayberry are interspecific Rubus hybrids combining trailing western blackberry (Rubus ursinus heritage) and red raspberry (R. idaeus), whereas Marionberry (''Marion'') is classified botanically as a trailing blackberry derived from ''Chehalem'' x ''Olallie'' carrying trace red-raspberry ancestry.'
    evidence:
    - source_id: ucanr_berry_confusing
      relation: supports
      locator: 'Origins of Loganberry (1880), Boysenberry (late 1920s), and Marion (1956)'
    - source_id: ars_marion_2010
      relation: supports
      locator: '''Marion'' pedigree (''Chehalem'' x ''Olallie'') and red-raspberry introgression'
    - source_id: grin_rubus_ursinus
      relation: supports
      locator: 'Native Pacific Coast trailing blackberry parent species'
    - source_id: wsu_ch9
      relation: supports
      locator: 'Cultivar table comparing Loganberry, Tayberry, Boysenberry, and Marionberry'
  - id: hc-tayberry-thorniness-conflict
    kind: descriptive
    statement: 'Standard ''Tayberry'' carries densely prickly canes while ''Buckingham Tayberry'' is a thornless sport; reference tables that label generic ''Tayberry'' thornless omit this cultivar distinction.'
    evidence:
    - source_id: rhs_hybrid_grow
      relation: supports
      locator: 'Original prickly ''Tayberry'' contrasted with thornless ''Buckingham Tayberry'''
    - source_id: wsu_skagit
      relation: supports
      locator: 'Spiny cane characterization of standard Tayberry'
    - source_id: wsu_ch9
      relation: contradicts
      locator: 'Table 5 listing Tayberry generically under thornless description'
  - id: hc-trailing-crown-habit
    kind: descriptive
    statement: 'Hybrid caneberries and trailing ''Marion'' produce vigorous prostrate primocanes strictly from the perennial crown rather than from root suckers, fruit on two-year floricanes, and must NOT be summer-tipped.'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Crown-origin trailing habit and summer-tipping prohibition'
    - source_id: ask_ext_trailing
      relation: supports
      locator: 'Do not top or summer-prune primocanes on Marion, Boysen, or Logan'
    - source_id: rhs_hybrid_prune
      relation: supports
      locator: 'Biennial fan-training cane cycle'
  - id: hc-cold-hardiness-floor
    kind: descriptive
    statement: 'Trailing hybrid caneberries suffer midwinter cane injury near 5 to 13 F (-15 to -11 C), with ''Boysen'' injured around 10 F, restricting unprotected perennial fruiting mainly to maritime Pacific Northwest, mild California, and temperate UK climates.'
    quantity:
      property: winter-cane-injury-threshold
      unit: degF
      min: 5
      max: 13
    applicability:
      conditions: 'Dormant exposed trailing canes without snow or row-floor mulch cover'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Trailing blackberry cold-injury thresholds'
    - source_id: wsu_ch9
      relation: supports
      locator: 'Boysenberry ~10 F midwinter sensitivity'
    - source_id: psu_brambles
      relation: supports
      locator: 'Unreliability of Boysenberry, Loganberry, Tayberry, and Marionberry in Pennsylvania winters'
  - id: hc-receptacle-in-harvest
    kind: descriptive
    statement: 'Unlike red and black raspberries that slip hollow off the torus, Boysenberry, Loganberry, Tayberry, and Marionberry retain the soft fleshy receptacle inside each picked berry and store for only 2 to 3 days at 31 to 32 F.'
    quantity:
      property: cold-storage-duration
      unit: d
      min: 2
      max: 3
    applicability:
      conditions: 'Unwashed fresh hybrid berries held immediately at 31 to 32 F and 90 to 95% RH'
    evidence:
    - source_id: csu_blackberry
      relation: supports
      locator: 'Receptacle retained with picked blackberry and hybrid caneberry fruit'
    - source_id: rhs_hybrid_grow
      relation: supports
      locator: 'Picking hybrid berries with hull/core intact'
    - source_id: tenn_sp768
      relation: supports
      locator: 'Boysenberries 31 to 32 F storage life of 2 to 3 days'
---

# Hybrid Caneberries (*Rubus* Trailing Hybrids & Trailing *'Marion'*)

## At a Glance & Quick Reference

<a id="hc-parentage-split"></a><a id="hc-tayberry-thorniness-conflict"></a>Hybrid caneberries unite vigorous, prostrate, biennial trailing brambles grown on fan or multi-wire trellises—specifically the true raspberry × blackberry interspecific hybrids **Loganberry** (*Rubus × loganobaccus*, ca. 1880), **Boysenberry** (late 1920s complex blackberry–raspberry–dewberry cross), and **Tayberry** (SCRI Scotland: `'Aurora'` blackberry × tetraploid red raspberry)—alongside **Marionberry (`'Marion'`)**, which is botanically a Pacific Northwest trailing blackberry bred from `'Chehalem' × 'Olallie'` with trace red-raspberry ancestry contributing its distinctive aromatic profile[^ucanr_berry_confusing][^ars_marion_2010][^grin_rubus_ursinus][^wsu_ch9][^ars_finn_2006]. Note a persistent nursery labeling quirk: original `'Tayberry'` has densely prickly canes whereas `'Buckingham Tayberry'` is its thornless sport, even though generic extension summary tables occasionally list `'Tayberry'` as thornless[^rhs_hybrid_grow][^wsu_skagit][^wsu_ch9].

<a id="hc-trailing-crown-habit"></a>Unlike [erect and semi-erect blackberries](./blackberry.md) that produce free-standing or thick arching primocanes needing June–July summer tipping, and unlike [red and black raspberries](./raspberry.md) whose fruit slips hollow off a white receptacle cone, trailing hybrid caneberries share three unifying management traits[^osu_ec1303][^ask_ext_trailing][^csu_blackberry]:

1. <a id="hc-cold-hardiness-floor"></a>**Crown-only prostrate canes (never summer-tipped):** long (`10–20 ft`) flexible vegetative primocanes emerge only from the crown, scramble along the ground in Year 1, and are NEVER soft-tipped during summer[^osu_ec1303][^ask_ext_trailing][^rhs_hybrid_prune].
2. **Maritime winter sensitivity:** trailing canes suffer midwinter injury around `5–13 °F` (`Boysenberry` near `10 °F`), making these reliable open-field perennials west of the Cascades, in coastal California, and across lowland UK gardens, while eastern and continental growers must drop and mulch canes on the ground or choose hardier erect blackberries[^osu_ec1303][^wsu_ch9][^psu_brambles].
3. <a id="hc-receptacle-in-harvest"></a>**Receptacle-in fragile berries:** ripe fruit retains its soft edible core and lasts only `2–3 days` at `31–32 °F`, suiting fresh immediate picking, jams, pies, and tray freezing over long-distance shipping[^csu_blackberry][^rhs_hybrid_grow][^tenn_sp768][^ucanr_berry_confusing].

| Dimension | Practical Hybrid Caneberry Guidance | Key Disagreements & Limits |
| :--- | :--- | :--- |
| **Material & Cultivars** | **Loganberry** (`'LY 654'` thornless / thorny original); **Boysenberry** (thorny or thornless); **Tayberry** (prickly `'Tayberry'` vs. thornless `'Buckingham Tayberry'`); **Marionberry (`'Marion'`)** (thorny trailing blackberry). | Standard `'Tayberry'` thorniness vs. `'Buckingham'` (`RHS`/`WSU Skagit` vs. `WSU Ch. 9`); `'Marion'` aromatic blackberry vs. hybrid heritage (`USDA-ARS`). |
| **Site, Soil & pH** | Full sun (`≥6–8 h`, wind-sheltered), well-drained loam/sandy loam `pH 5.6–6.5`; avoid cold frost pockets and former Solanaceae/strawberry ground (`3–5 yr` *Verticillium* gap). | Raised beds (`12–18 in`) required over heavy/wet clay; `RHS` tolerates light afternoon shade in mild summer districts (`osu_ec1303`, `rhs_hybrid_grow`). |
| **Spacing & Planting** | PNW wires: `4 ft` (`Boysen`) to `5–6 ft` (`Marion`/vigorous) in-row × `8–10 ft` rows; UK garden fan spacing `2.4–3 m` (`8–10 ft`) (`1.5–1.8 m` compact). | Wide UK RHS spacing spreads fans horizontally on 4-wire walls; PNW row spacing accommodates loop-weaving (`wsu_skagit`, `osu_ec1303`, `rhs_hybrid_grow`). |
| **Trellising & Pruning** | Multi-wire trellis (`42–60 in` WSU; `4.5 & 6 ft` OSU; `30–45 cm` wire tiers RHS). Fan or row-floor bundle separates floricanes from rising primocanes; cut spent floricanes flush post-harvest. | Mild PNW/UK ties new primocanes in Aug–Sept (`OSU`/`RHS`); freeze-prone zones leave Year-1 canes mulched on ground until late Feb (`OSU`/`CSU`). |
| **Diagnostics & IPM** | **Redberry mite** = rock-hard sour red basal drupelets on ripening `'Marion'`/`'Boysen'`; **Cane & leaf rust** = yellow/orange floricane leaf/cane pustules (non-systemic) vs. **Orange rust** = spindly orange-blistered primocanes (rogue plant); **SWD** in soft pink-red berries. | Distinguish heat-induced red drupelet reversion (soft/tan shoulder) from mite-hardened green-red drupelets (`UC IPM`, `RHS`). Clean 2-day picks + airflow reduce SWD (`UC IPM`). |
| **Harvest & Storage** | Pick with core intact every `2 days` in cool dry mornings: **Logan** dark claret-red, **Tay** rich red-purple (`up to 4 cm`), **Boysen** dull maroon-black, **Marion** glossy-to-dull charcoal black. Cool fast to `31–32 °F` (`2–3 days` max). | Fragile Boysen/Logan/Tay skins tear if stacked `>2 layers` or washed before storage (`tenn_sp768`, `ucanr_berry_confusing`). |

## Linked Knowledge Modules

- [Establish hybrid caneberries](../procedures/establish-hybrid-caneberries.md) — site selection, *Verticillium* and wild-bramble isolation, soil pH/raised beds, plant spacing by vigor, and Year-1 floor bundling.
- [Prune and train hybrid caneberries](../procedures/prune-and-train-hybrid-caneberries.md) — two-wire PNW weaving versus RHS open-center fan/alternate-side wiring, cold-climate floor overwintering, and post-harvest floricane removal.
- [Harvest hybrid caneberries](../procedures/harvest-hybrid-caneberries.md) — cultivar color/softness cues (Logan, Tay, Boysen, Marion), receptacle-retained picking, SWD checks, and 2–3 day cold chain.
- [Hybrid caneberries research sources](../sources/hybrid-caneberries-research.md) — full verification audit of primary botanical, USDA-ARS, university extension, IPM, and postharvest cold-chain publications.

## Diagnostic Triage Highlights

- **Hard bright-red sour drupelets clustering at the berry shoulder while remaining drupelets turn dark (`'Marion'`, `'Boysen'`):** test for **redberry mite (*Acalitus essigi*)** overwintering under bud scales rather than assuming poor pollination or sunscald; sun-scalded drupelets turn soft or papery tan on exposed sunward faces, whereas mite-fed drupelets stay unnaturally firm, vivid red, and unripe at full harvest[^ucipm_redberry][^rhs_redberry].
- **Lemon-yellow to orange dusty pustules on fruiting floricanes vs. uniform waxy orange blisters under young upright primocane leaves:** floricane-confined pustules point to non-systemic **cane and leaf rust (*Kuehneola uredinis*)**, managed by prompt post-harvest removal of spent floricanes and canopy thinning[^ucipm_cane_rust]; systemic **orange rust** produces weak, thornless spindly primocanes coated underneath in waxy orange aecia and requires digging and destroying the entire infected crown[^ucipm_orange_rust].
- **Rapid softening, juice leaks, or tiny white larvae inside Boysenberry or Tayberry pockets within 24 hours of warm harvest:** check for **spotted wing drosophila (*Drosophila suzukii*)** oviposition using saltwater flotation on suspect ripe berries, tighten harvest cadence to every 2 days, prune out crowded basal spurs/leaves for sunlight penetration, and chill fruit immediately toward `31–32 °F`[^ucipm_swd][^tenn_sp768].

## Evidence Gaps & Research Notes

Controlled cold-storage shelf-life comparisons isolating `'Tayberry'` and `'Loganberry'` from `'Boysenberry'` (`SP768-F`), side-by-side organic row-cover winter survival trials in Zones 5–6 for `'Boysenberry'` and `'Marion'`, and cultivar-specific Brix/titratable acidity harvest standards remain thin in open extension literature.

[^grin_rubus_ursinus]: [USDA ARS GRIN-Global — Rubus ursinus Cham. & Schltdl.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32482).
[^ars_marion_2010]: [USDA-ARS (Du, Finn & Qian 2010) — Volatile Composition and Pedigree of Marion Blackberry (J. Agric. Food Chem. 58:1860-1869)](https://www.ars.usda.gov/ARSUserFiles/1718/PDF/2010/2010_J_Agric_food_chem_58_1860_1869.pdf).
[^ars_finn_2006]: [USDA-ARS (Finn 2006) — Caneberry Breeders in North America (HortScience 41:22-24)](https://www.ars.usda.gov/research/publications/publication/?seqNo115=187512).
[^ucanr_berry_confusing]: [UC ANR Under the Solano Sun — Berry Confusing](https://ucanr.edu/blog/under-solano-sun/article/berry-confusing).
[^osu_ec1303]: [Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden](https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden).
[^osu_ec1617]: [Oregon State University Extension (EC 1617) — Blackberry Cultivars for Oregon](https://extension.oregonstate.edu/catalog/ec-1617-blackberry-cultivars-oregon).
[^wsu_ch9]: [Washington State University Extension — The Pacific Northwest Gardener's Handbook: Chapter 9, Berries and Small Fruits](https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/).
[^wsu_skagit]: [WSU Skagit County Extension — Caneberry Management and Spacing Chart (082407)](https://s3.wp.wsu.edu/uploads/sites/2073/2014/03/082407.pdf).
[^rhs_hybrid_grow]: [Royal Horticultural Society (RHS) — Blackberries and Hybrid Berries: Grow Your Own](https://www.rhs.org.uk/fruit/blackberries-and-hybrid-berries/grow-your-own).
[^rhs_hybrid_prune]: [Royal Horticultural Society (RHS) — Blackberries and Hybrid Berries: Pruning and Training](https://www.rhs.org.uk/fruit/blackberries-and-hybrid-berries/pruning-training).
[^psu_brambles]: [Penn State Extension — Brambles in the Home Fruit Planting](https://extension.psu.edu/brambles-in-the-home-fruit-planting).
[^csu_blackberry]: [Colorado State University Extension (GardenNotes #762) — Growing Blackberries in Colorado Gardens](https://extension.colostate.edu/resource/growing-blackberries-in-colorado-gardens/).
[^ask_ext_trailing]: [eXtension / Ask Extension FAQ (#439387) — Primocane Management on Trailing Loganberry, Marionberry, and Boysenberry](https://ask.extension.org/kb/faq.php?id=439387).
[^ucipm_redberry]: [UC IPM — Redberry Mite on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/redberry-mite/).
[^rhs_redberry]: [Royal Horticultural Society (RHS) — Red Berry Mite (Acalitus essigi)](https://www.rhs.org.uk/biodiversity/red-berry-mite).
[^ucipm_cane_rust]: [UC IPM — Cane and Leaf Rust on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/cane-and-leaf-rust/).
[^ucipm_orange_rust]: [UC IPM — Orange Rust on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/orange-rust/).
[^ucipm_swd]: [UC IPM — Spotted Wing Drosophila on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/spotted-wing-drosophila/).
[^tenn_sp768]: [University of Tennessee / UGA Extension (SP768-F) — Storage of Fresh Produce](https://rutherford.tennessee.edu/wp-content/uploads/sites/200/2022/05/SP768-F-Storage-of-Fresh-Produce.pdf).

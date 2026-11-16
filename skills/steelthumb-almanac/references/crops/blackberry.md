---
type: Crop
title: 'Blackberry (Rubus subg. Rubus)'
description: 'Perennial-crown, biennial-cane bramble aggregate spanning erect, semi-erect, and trailing types, with receptacle-retained fruit, dull-black ripeness cues, and orange rust vs cane-rust diagnostics.'
status: draft
sources:
- id: grin_rubus_fruticosus
  title: 'USDA ARS GRIN-Global — Rubus fruticosus auct. (Rubus sect. Rubus aggregate)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=419819
- id: grin_rubus_ursinus
  title: 'USDA ARS GRIN-Global — Rubus ursinus Cham. & Schltdl.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32482
- id: osu_ec1303
  title: 'Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden'
  resource: https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden
- id: isu_tipping
  title: 'Iowa State University Extension — Summer Pruning and Tipping Raspberries, Blackberries, Black Raspberries, and Other Brambles'
  resource: https://yardandgarden.extension.iastate.edu/article/2022/06/summer-pruning-and-tipping-raspberries-blackberries-black-raspberries-and-other-brambles
- id: ncsu_pruning
  title: 'NC State Extension (AG-990) — Blackberry Pruning: A Practical Guide'
  resource: https://eit-wagpress-prod.s3.amazonaws.com/media/documents/blackberry-pruning-a-practical-guide.pdf
- id: psu_orange_rust
  title: 'Penn State Extension — Bramble Disease: Managing Orange Rust'
  resource: https://extension.psu.edu/bramble-disease-managing-orange-rust
- id: ucipm_cane_rust
  title: 'UC IPM — Cane and Leaf Rust on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/cane-and-leaf-rust/
- id: ucipm_redberry
  title: 'UC IPM — Redberry Mite on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/redberry-mite/
- id: rhs_redberry
  title: 'Royal Horticultural Society (RHS) — Red Berry Mite (Acalitus essigi)'
  resource: https://www.rhs.org.uk/biodiversity/red-berry-mite
- id: uga_c1282
  title: 'UGA Cooperative Extension (Circular 1282) — Blackberry Harvesting and Postharvest Handling'
  resource: https://fieldreport.caes.uga.edu/wp-content/uploads/2025/08/C-1282_1.pdf
- id: uky_ho15
  title: 'University of Kentucky Extension (HO-15) — Growing Blackberries & Raspberries in Kentucky'
  resource: https://publications.mgcafe.uky.edu/files/ho15.pdf
- id: wsu_ch9
  title: 'Washington State University Extension — The Pacific Northwest Gardener''s Handbook: Chapter 9, Berries and Small Fruits'
  resource: https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/
- id: ucanr_berry_confusing
  title: 'UC ANR Under the Solano Sun — Berry Confusing'
  resource: https://ucanr.edu/blog/under-solano-sun/article/berry-confusing
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: blackberry-receptacle-separation
    kind: descriptive
    statement: 'Blackberry fruit retains its white fleshy receptacle (core) when harvested rather than slipping off hollow, separating blackberries and blackberry-raspberry hybrids from red and black raspberries.'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Types / Blackberry vs raspberry receptacle retention'
    - source_id: wsu_ch9
      relation: supports
      locator: 'Blackberries overview'
  - id: blackberry-soil-ph-and-drainage
    kind: recommendation
    statement: 'Establish blackberries on full-sun, well-drained loam or raised beds with soil pH 5.6 to 6.5, avoiding winter standing water and sites planted to Solanaceae or brambles within 3 to 4 years.'
    quantity:
      property: soil_ph
      min: 5.6
      max: 6.5
      unit: pH
      basis: 'Mineral garden soils before planting'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Site selection and soil preparation'
    - source_id: uky_ho15
      relation: supports
      locator: 'Site Selection and Preparation — Verticillium rotation and raised beds'
  - id: blackberry-habit-spacing
    kind: recommendation
    statement: 'Space erect blackberries 2 to 3 ft apart in maintained 12-inch hedgerows, trailing cultivars 3 to 6 ft apart, and semi-erect crown-only types 4 to 6 ft apart in rows 8 to 12 ft wide.'
    quantity:
      property: in_row_plant_spacing
      min: 2
      max: 6
      unit: ft
      basis: 'Ranges from 2-3 ft erect hedgerow to 3-6 ft trailing and 4-6 ft semi-erect'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Spacing by growth habit'
    - source_id: wsu_ch9
      relation: supports
      locator: 'Blackberries — Establishment and Cultivation: Planting'
  - id: blackberry-primocane-tipping-distinction
    kind: recommendation
    statement: 'Summer-tip erect and semi-erect floricane-fruiting blackberry primocanes by removing 3 to 6 in at 3 to 4.5 ft height to boost lateral branching, unlike red raspberries (do not tip) or trailing blackberries (weave without tipping).'
    quantity:
      property: tipping_removal_length
      min: 3
      max: 6
      unit: in
      basis: 'Tender primocane shoot tip pinch height for erect/semi-erect types'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Pruning erect and semi-erect blackberries'
    - source_id: isu_tipping
      relation: supports
      locator: 'Summer tipping blackberries vs red raspberries'
    - source_id: ncsu_pruning
      relation: supports
      locator: 'Summer Tipping and soft vs hard tipping'
  - id: blackberry-rust-differential
    kind: descriptive
    statement: 'Orange rust is systemic with weak spindly shoots and bright orange pustules confined to leaf undersides requiring immediate whole-plant roguing, whereas non-systemic cane and leaf rust produces lemon-yellow pustules on both floricanes and leaves.'
    evidence:
    - source_id: psu_orange_rust
      relation: supports
      locator: 'Symptoms, life cycle, and whole-plant eradication'
    - source_id: ucipm_cane_rust
      relation: supports
      locator: 'Symptoms and contrast with systemic orange rust'
  - id: blackberry-redberry-vs-sunburn
    kind: descriptive
    statement: 'Microscopic redberry mites (<0.2 mm) cause hard, bright red or green unripening drupelets near the berry base, whereas UV sunburn produces bleached white or soft red drupelets on sun-exposed upper berry surfaces.'
    evidence:
    - source_id: rhs_redberry
      relation: supports
      locator: 'Pest size (<0.2 mm) and patchy hard red/green drupelets'
    - source_id: ucipm_redberry
      relation: supports
      locator: 'Eriophyid mite symptoms and oil-sulfur timing caution'
    - source_id: osu_ec1303
      relation: supports
      locator: 'Sunburn vs redberry mite fruit symptoms'
  - id: blackberry-dull-black-harvest-cue
    kind: recommendation
    statement: 'Harvest blackberries for peak sugar and flavor once berries shift from shiny jet-black to a dull black finish and detach with a gentle turn, targeting at least 7% soluble solids and <=0.8% titratable acidity.'
    quantity:
      property: soluble_solids_brix
      min: 7
      max: 14
      unit: '% Brix'
      basis: 'Minimum 7% Brix quality threshold; upper bound cultivar-dependent'
    applicability:
      conditions: 'Black-fruited cultivars; red or maroon raspberry-blackberry hybrids follow cultivar-specific color cues.'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Harvesting — shiny black vs dull black stage'
    - source_id: uga_c1282
      relation: supports
      locator: 'Harvest Guidelines — soluble solids and titratable acidity'
  - id: blackberry-cold-storage-conditions
    kind: recommendation
    statement: 'Forced-air cool harvested blackberries promptly without water washing and hold at 32 °F (+/-1 °F) and 90 to 95% relative humidity to minimize moisture loss, Botrytis decay, and red drupelet reversion.'
    quantity:
      property: storage_temperature
      min: 31
      max: 33
      unit: degF
      basis: 'Near-freezing fresh-market storage above 30.5 degF freezing threshold'
    evidence:
    - source_id: uga_c1282
      relation: supports
      locator: 'Cooling and Cold-Storage Guidelines'
---

Cultivated blackberries belong to *Rubus* subg. *Rubus* (including the Old World aggregate treated broadly as *Rubus fruticosus* auct.[^grin_rubus_fruticosus] and western North American trailing Pacific blackberry ancestry from *Rubus ursinus*[^grin_rubus_ursinus]). Culturally and structurally, blackberry splits into three distinct growth habits — **erect**, **semi-erect**, and **trailing** — plus floricane-fruiting vs primocane-fruiting flowering types, so canopy architecture and tipping rules must not be conflated with [raspberry](./raspberry.md) or [hybrid caneberries](./hybrid-caneberries.md).

## Quick Reference

| Aspect | Practical Guidance & Thresholds |
| --- | --- |
| **Material** | Biennial canes (vegetative year-1 primocanes -> fruiting year-2 floricanes unless primocane-fruiting) on perennial crowns/roots. <a id="blackberry-receptacle-separation"></a>**Receptacle (white core) stays attached inside the picked berry** (solid fruit), separating blackberries and blackberry-raspberry hybrids from hollow-core red and black [raspberries](./raspberry.md).[^osu_ec1303][^wsu_ch9] Cultivars span thorny/thornless **erect** (`'Ouachita'`, `'Apache'`, `'Navaho'`, `'Darrow'`, primocane-fruiting `'Prime-Ark 45'`, `'Prime-Jim'`), **semi-erect** (`'Chester Thornless'`, `'Triple Crown'`), and **trailing** (`'Marion'`, `'Columbia Star'`, `'Black Diamond'`).[^osu_ec1303][^uky_ho15][^wsu_ch9] Keep cultivated clones clear of invasive *Rubus armeniacus* (Himalayan blackberry).[^ucanr_berry_confusing] |
| **Site / Soil / pH** | <a id="blackberry-soil-ph-and-drainage"></a>Full sun (light afternoon shade reduces scald in hot inland climates); deep, well-drained loam or 9–12 in raised beds, **pH 5.6–6.5**.[^osu_ec1303][^uky_ho15] Never plant after tomatoes, potatoes, peppers, eggplants, tobacco, strawberries, or other brambles for 3–4 years (*Verticillium* risk), and avoid winter standing water.[^uky_ho15] Cold tolerance diverges sharply by type: trailing canes risk injury below `5–13 °F` (`20s °F` in fall/late winter), whereas adapted erect cultivars tolerate roughly `-10 to -11 °F`.[^osu_ec1303][^uky_ho15][^wsu_ch9] |
| **Planting / Spacing** | <a id="blackberry-habit-spacing"></a>**Erect**: `2–3 ft` apart maintained in a `12 in` wide hedgerow (root suckers + crown canes). **Trailing**: `3–6 ft` apart (crown-only, no root suckers). **Semi-erect**: `4–6 ft` apart (crown-only). Rows `8–12 ft` apart.[^osu_ec1303][^wsu_ch9] Containers need >=`20–30 gal` (`2 ft` diameter) limited to 4 primocanes for compact/trailing types.[^osu_ec1303] See [Establish Blackberry](../procedures/establish-blackberry.md). |
| **Care / Pruning / Training** | <a id="blackberry-primocane-tipping-distinction"></a>**Summer-tip erect and semi-erect floricane primocanes** by removing `3–6 in` of tender tips (erect at `3–4 ft`, semi-erect at `4–5 ft`, or `2 ft` where snow-cover insulation is desired) over 2–4 passes to boost branching and multiply yield; **do NOT summer-tip red raspberries or trailing blackberries**.[^osu_ec1303][^isu_tipping][^ncsu_pruning] **Soft-tip** tender shoots with fingers (`hard tipping` with pruners increases cane blight risk).[^ncsu_pruning] **Primocane-fruiting erect**: tip `6–12 in` at `3–3.5 ft`; either mow all canes late winter for one higher-quality fall crop or remove dead floricanes + spent upper tips for a double crop.[^ncsu_pruning][^wsu_ch9] **Trailing**: weave/tie crown canes to a 2-wire trellis (`4.5 & 6 ft` OSU / `42 & 60 in` WSU); in cold winters, delay tie-up until late February.[^osu_ec1303][^wsu_ch9] See [Prune and Train Blackberry](../procedures/prune-and-train-blackberry.md). |
| **Diagnostics / Investigate** | <a id="blackberry-rust-differential"></a>**Orange rust vs Cane & leaf rust**: *Orange rust* is systemic — stunted spindly "witches'-broom" shoots, pale deformed leaves, bright orange pustules **only on leaf undersides** -> **dig & destroy entire plant + roots immediately** before spores rupture (infects blackberries and black/purple raspberries, not red raspberries). *Cane & leaf rust* is non-systemic with lemon-yellow pustules on **both splitting floricanes and leaves** -> remove spent canes and fallen leaves, do not rogue healthy crowns.[^psu_orange_rust][^ucipm_cane_rust] <a id="blackberry-redberry-vs-sunburn"></a>**Redberry mite vs UV sunburn vs reversion**: Microscopic eriophyid mites (`<0.2 mm`, inspect buds/calyx under 10–20X lens) leave **hard bright-red/green drupelets** near the berry base; **UV sunburn** leaves white or soft "jammed" red drupelets on sun-exposed tops; **red drupelet reversion** turns black drupelets red postharvest after warm picking (`>73 °F`) + bruising.[^rhs_redberry][^ucipm_redberry][^osu_ec1303][^uga_c1282] Also scout for **"sterility" nubbins** (virus -> rogue entire plant), leaf/cane spot (*Sphaerulina*), *Phytophthora*, and spotted wing drosophila (SWD).[^uky_ho15][^wsu_ch9] |
| **Harvest & Postharvest** | <a id="blackberry-dull-black-harvest-cue"></a>Pick when berries transition from sour shiny jet-black to **plump, dull black** (`>=7%` soluble solids, `<=0.8%` titratable acidity), twisting/turning gently so core stays inside.[^osu_ec1303][^uga_c1282] Blackberries do not ripen or sweeten off the plant.[^uga_c1282] Pick dry early morning, pack <=3–4 berries deep in vented clamshells, **never hydro-cool or wash before storage**.[^uga_c1282] <a id="blackberry-cold-storage-conditions"></a>Forced-air cool promptly and hold at `32 °F (+/-1 °F)` and `90–95% RH` (2–3 days delicate trailing up to 7–14 days firm fresh-market cultivars).[^uga_c1282] See [Harvest and Postharvest Handling](../procedures/harvest-blackberry.md). |
| **Safety / Lookalikes** | Heavy gloves and eye protection for thorny canes (`'Marion'`, `'Kiowa'`, wild stands); never mix oil and sulfur sprays within label phytotoxicity intervals when treating redberry mite.[^ucipm_redberry][^wsu_ch9] Separate cultivated patches from wild invasive *Rubus armeniacus* and *R. phoenicolasius* virus/pest reservoirs.[^ucanr_berry_confusing][^osu_ec1303] |
| **Sources & Gaps** | Grounded in 13 verified USDA/extension/RHS sources here (plus additional sources in [Blackberry Research Sources](../sources/blackberry-research.md)). Key gaps: controlled regional Brix/chilling-hour thresholds across primocane-fruiting southern vs northern cultivars, and standardized cultivar-level tolerance data for redberry mite. |

## Procedures & Related Crops

- [Establish Blackberry](../procedures/establish-blackberry.md) — site testing, *Verticillium* rotation, spacing by erect/semi-erect/trailing habit, and trellis geometry.
- [Prune and Train Blackberry](../procedures/prune-and-train-blackberry.md) — seasonal schedules for floricane erect/semi-erect soft-tipping, primocane-fruiting single vs double cropping, trailing winter protection, and rust/SWD canopy sanitation.
- [Harvest and Postharvest Handling](../procedures/harvest-blackberry.md) — shiny-to-dull-black ripeness cue, picking technique, forced-air cooling, red drupelet reversion prevention, and cold-chain storage.
- [Blackberry Research Sources](../sources/blackberry-research.md) — curated bibliography and remaining open evidence gaps.
- Related crops: [Hybrid caneberries](./hybrid-caneberries.md) (trailing *Rubus* hybrids such as Boysenberry, Loganberry, Tayberry, and `'Marion'`), [Raspberry](./raspberry.md) (hollow-core *Rubus idaeus* and *R. occidentalis*).

## Open Research Gaps

- **Chilling hours and cold-hardiness bounds across new primocane-fruiting thornless selections**: Missing quantitative winter-injury thresholds across continental vs maritime regions -> Affects cultivar choice and overwintering cover decisions outside Arkansas/North Carolina trials -> Next evidence: Multi-site dormant bud cold-injury evaluations for recent primocane-fruiting releases.
- **Redberry mite (*Acalitus essigi*) cultivar susceptibility and organic delayed-dormant efficacy**: Note an internal source conflict where one extension summary lists mite length near 4 mm while diagnostic entomology references confirm `<0.2 mm` microscopic mites needing a 10–20X lens[^rhs_redberry][^ucipm_redberry] -> Affects field scouting accuracy and spray timing relative to sulfur/oil phytotoxicity windows -> Next evidence: Comparative spring delayed-dormant sulfur vs horticultural oil trials across trailing and late-fruiting erect cultivars.

[^grin_rubus_fruticosus]: [USDA ARS GRIN-Global — Rubus fruticosus auct. (Rubus sect. Rubus aggregate)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=419819)
[^grin_rubus_ursinus]: [USDA ARS GRIN-Global — Rubus ursinus Cham. & Schltdl.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32482)
[^osu_ec1303]: [Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden](https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden)
[^isu_tipping]: [Iowa State University Extension — Summer Pruning and Tipping Raspberries, Blackberries, Black Raspberries, and Other Brambles](https://yardandgarden.extension.iastate.edu/article/2022/06/summer-pruning-and-tipping-raspberries-blackberries-black-raspberries-and-other-brambles)
[^ncsu_pruning]: [NC State Extension (AG-990) — Blackberry Pruning: A Practical Guide](https://eit-wagpress-prod.s3.amazonaws.com/media/documents/blackberry-pruning-a-practical-guide.pdf)
[^psu_orange_rust]: [Penn State Extension — Bramble Disease: Managing Orange Rust](https://extension.psu.edu/bramble-disease-managing-orange-rust)
[^ucipm_cane_rust]: [UC IPM — Cane and Leaf Rust on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/cane-and-leaf-rust/)
[^ucipm_redberry]: [UC IPM — Redberry Mite on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/redberry-mite/)
[^rhs_redberry]: [Royal Horticultural Society (RHS) — Red Berry Mite (Acalitus essigi)](https://www.rhs.org.uk/biodiversity/red-berry-mite)
[^uga_c1282]: [UGA Cooperative Extension (Circular 1282) — Blackberry Harvesting and Postharvest Handling](https://fieldreport.caes.uga.edu/wp-content/uploads/2025/08/C-1282_1.pdf)
[^uky_ho15]: [University of Kentucky Extension (HO-15) — Growing Blackberries & Raspberries in Kentucky](https://publications.mgcafe.uky.edu/files/ho15.pdf)
[^wsu_ch9]: [Washington State University Extension — The Pacific Northwest Gardener's Handbook: Chapter 9, Berries and Small Fruits](https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/)
[^ucanr_berry_confusing]: [UC ANR Under the Solano Sun — Berry Confusing](https://ucanr.edu/blog/under-solano-sun/article/berry-confusing)

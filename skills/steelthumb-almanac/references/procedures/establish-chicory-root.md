---
title: Establish Chicory Root
type: Procedure
status: draft
categories:
- root-and-allium
- procedure
summary: Prepare a deep 35–46 cm uncompacted bed with restrained nitrogen, shallow-seed var. sativum into moist 18–21 °C topsoil, weed early, and maintain even summer moisture for straight coffee-roasting taproots.
updated: '2026-11-14'
sources:
- id: purdue-2025-chicory
  title: 'Chicory Adorning Our Country Roadsides & Root Cultivation (Purdue Extension 2025)'
  resource: https://extension.purdue.edu/news/county/whitley/2025/07/chicory-adorning-our-country-roadsides.html
  license: Institutional publication
- id: usu-garden-chicory
  title: 'Chicory in the Garden (Utah State University Extension)'
  resource: https://extension.usu.edu/yardandgarden/research/chicory-in-the-garden
  license: Institutional publication
- id: ndsu-sbreb-chicory-2018
  title: 'Chicory Agronomy & Harvest Guide (Frahm, Peters & Tvedt 2018, NDSU/SBREB)'
  resource: https://www.sbreb.org/wp-content/uploads/2019/03/Chicory.final_.01302018.pdf
  license: Institutional publication
- id: cwalina-2022-poland
  title: 'Yield, quality and foliar health of root chicory under nitrogen fertilization (Cwalina-Ambroziak et al. 2022)'
  resource: https://czasopisma.up.lublin.pl/index.php/asphc/article/download/4518/3264
  license: CC-BY
- id: msu-forage-contrast
  title: 'Chicory (Cichorium intybus) — Forage Agronomics Contrast (Mississippi State University Extension)'
  resource: https://extension.msstate.edu/chicory-cichorium-intybus
  license: Institutional publication
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/chicory-root.md
  claims:
  - id: establish-chicory-deep-tillage-rotation
    kind: recommendation
    statement: Select well-drained friable loam (never sticky clay) with lime-sufficient pH ≥5.5, rotate away from prior spring cereals that harbor stand-cutting cutworms, and loosen compaction layers 35–46 cm (14–18 in) deep via fall plowing or zone tillage before creating a firm, level top seedbed.
    applies_when: Field preparation prior to spring planting of root chicory beds.
    quantity:
      property: tillage_uncompacted_depth
      unit: cm
      min: 35
      max: 46
    evidence:
    - source_id: ndsu-sbreb-chicory-2018
      relation: supports
    - source_id: purdue-2025-chicory
      relation: supports
    - source_id: msu-forage-contrast
      relation: supports
  - id: establish-chicory-restrained-nitrogen
    kind: recommendation
    statement: Soil-test to 90 cm and restrict total available N to ~112 kg/ha (~100 lb/ac) paired with P, K, Mg, and boron in depleted fields—never placing N in the seed furrow, and omitting added N entirely on fertile loam where 0 kg/ha outperformed 80–120 kg N/ha and suppressed fungal foliar blights.
    applies_when: Pre-plant fertilization contrasting root chicory against leafy forage chicory.
    quantity:
      property: commercial_target_total_available_n
      unit: kg/ha
      min: 0
      max: 112
    evidence:
    - source_id: ndsu-sbreb-chicory-2018
      relation: supports
    - source_id: cwalina-2022-poland
      relation: supports
    - source_id: msu-forage-contrast
      relation: qualifies
  - id: establish-chicory-shallow-sowing
    kind: recommendation
    statement: Drill or direct-sow 0.6–1.3 cm (0.25–0.5 in) deep once soil reaches 18–21 °C (below 27 °C heat inhibition); keep the surface evenly moist across the 7–10 day emergence window, spacing either 45–60 cm garden rows thinned at 3–4 true leaves to 25 cm or field precision beds (40 × 15 cm or 22–30 in rows at 100,000–110,000 seeds/ac targeting 60,000–80,000 plants/ac).
    applies_when: Precision planting and early stand thinning.
    quantity:
      property: seeding_depth
      unit: cm
      min: 0.6
      max: 1.3
    evidence:
    - source_id: purdue-2025-chicory
      relation: supports
    - source_id: usu-garden-chicory
      relation: supports
    - source_id: ndsu-sbreb-chicory-2018
      relation: supports
    - source_id: cwalina-2022-poland
      relation: qualifies
  - id: establish-chicory-weed-water-management
    kind: recommendation
    statement: Eliminate competing weeds aggressively during slow seedling establishment via shallow surface cultivation (protecting fleshy roots from hoe scarring) and irrigate evenly at 25–50 mm/week during dry spells to prevent woody, excessively bitter taproots.
    applies_when: Vegetative rosette expansion before canopy closure.
    quantity:
      property: weekly_moisture_target
      unit: mm/wk
      min: 25
      max: 50
    evidence:
    - source_id: purdue-2025-chicory
      relation: supports
    - source_id: usu-garden-chicory
      relation: supports
---

# Establish Chicory Root

This procedure details open-field and garden-bed establishment for [Root Chicory](../crops/chicory-root.md) (*Cichorium intybus* var. *sativum*), differing in deep uncompacted tilth and nitrogen restraint from both leafy grazing chicory and [Forced Witloof Chicory](../crops/chicory-forcing.md).

## Rotation, pH & Deep Bed Preparation

<a id="establish-chicory-deep-tillage-rotation"></a>
1. **Site & preceding crop:** Choose deep, rock-free loam or sandy loam so taproots grow straight and wash cleanly at harvest; avoid heavy clay and do **not** plant directly after spring small cereals, whose stubble favors soil cutworms [^ndsu-sbreb-chicory-2018].
2. **pH check:** Confirm lime-sufficient soil (`pH ≥5.5` per US extension thresholds; European field sites grew well down to `pH(KCl) 5.04–5.54`) [^purdue-2025-chicory] [^msu-forage-contrast] [^cwalina-2022-poland].
3. **Deep loosening + firm surface:** Shatter plow pans or hardpan layers to **35–46 cm (`14–18 in`)** via fall moldboard plowing or spring zone tillage so elongated ~30 cm roasting roots do not fork [^ndsu-sbreb-chicory-2018]. Finish the top few centimeters into a fine, sugarbeet-grade, well-firmed seedbed to preserve uniform moisture around tiny shallow seeds [^purdue-2025-chicory] [^ndsu-sbreb-chicory-2018].

## Fertilizing for Root Quality (Not Excess Topgrowth)

<a id="establish-chicory-restrained-nitrogen"></a>
Do **not** follow grazing chicory recommendations (`100–150 lb N/ac/yr`) designed for leaf biomass in `Puna`/`Oasis` pastures [^msu-forage-contrast]. Sample the top **90 cm (`3 ft`)** for residual soil nitrate:
- **Commercial depleted prairie/mineral soils:** Top up available profile N to **~112 kg/ha (`~100 lb/ac`) total**, correcting P, K, Mg, and boron pre-plant; **never place nitrogen fertilizer directly in the seed furrow** [^ndsu-sbreb-chicory-2018].
- **Fertile loam/loess soils:** Apply **0 kg/ha** supplemental N; three-year Polish trials showed unfertilized `Chrysolite` peaked at **83 Mg/ha**, whereas **80–120 kg N/ha** reduced root yield and amplified *Golovinomyces* powdery mildew, *Botrytis*, and leaf spots [^cwalina-2022-poland].

## Precision Shallow Sowing & Thinning

<a id="establish-chicory-shallow-sowing"></a>
1. **Temperature window:** Sow in spring once topsoil reaches **18–21 °C (`65–70 °F`)**; avoid summer seeding above **27 °C (`80 °F`)**, which induces seed dormancy [^usu-garden-chicory] [^cwalina-2022-poland].
2. **Depth & moisture lock:** Place seed very shallowly at **0.6–1.3 cm (`0.25–0.5 in`)** (~**2.25 kg/ha** / `~2 lb/ac`) and supply light irrigation if surface crusting threatens during the **7–10 day** emergence period [^purdue-2025-chicory] [^ndsu-sbreb-chicory-2018].
3. **Row & stand density:**
   - *Garden/smallholder beds:* Space rows **45–60 cm** apart and thin seedlings at the **3–4 true-leaf stage** to **~25 cm (`10 in`)** for thick 5 × 30 cm Magdeburg/Brunswick roots [^purdue-2025-chicory] [^usu-garden-chicory].
   - *Commercial root stands:* Sow at **100,000–110,000 seeds/ac** in **22–30 in** sugarbeet-width rows targeting **60,000–80,000 plants/ac** (or **40 × 15 cm** European drills) [^ndsu-sbreb-chicory-2018] [^cwalina-2022-poland].

## Early Weeding & Summer Irrigation

<a id="establish-chicory-weed-water-management"></a>
1. **Protect slow seedlings:** Weed meticulously in the first month while rosettes expand slowly; keep mechanical sweeps or hoes shallow between rows so swollen taproots and shallow feeder roots are never sliced [^purdue-2025-chicory] [^usu-garden-chicory].
2. **Even moisture:** Provide **25–50 mm (`1–2 in`) water weekly** across rain and irrigation to keep roots succulent, smooth, and free of woody stress-bitterness [^usu-garden-chicory].

[^purdue-2025-chicory]: Purdue Extension 2025 — *Chicory Adorning Our Country Roadsides* ([extension.purdue.edu](https://extension.purdue.edu/news/county/whitley/2025/07/chicory-adorning-our-country-roadsides.html))
[^usu-garden-chicory]: Utah State University Extension — *Chicory in the Garden* ([extension.usu.edu](https://extension.usu.edu/yardandgarden/research/chicory-in-the-garden))
[^ndsu-sbreb-chicory-2018]: Frahm, Peters & Tvedt 2018 — *Chicory Production Guide (NDSU/SBREB)* ([sbreb.org](https://www.sbreb.org/wp-content/uploads/2019/03/Chicory.final_.01302018.pdf))
[^cwalina-2022-poland]: Cwalina-Ambroziak et al. 2022 — *Yield, quality and foliar health of root chicory under nitrogen fertilization* ([czasopisma.up.lublin.pl](https://czasopisma.up.lublin.pl/index.php/asphc/article/download/4518/3264))
[^msu-forage-contrast]: Mississippi State University Extension — *Chicory (Cichorium intybus)* ([extension.msstate.edu](https://extension.msstate.edu/chicory-cichorium-intybus))

---
type: Procedure
title: Establish Jostaberry
description: 'Jostaberry planting and site preparation: generic Ribes WPBR permit and pine-buffer verification, cross-pollination companion pairing, wide 5 x 10-12 ft bush spacing (no cordons), pH 5.5-7.0 organic soil, and fall planting.'
status: draft
sources:
- id: ui_bul855
  title: 'University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West'
  resource: https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf
- id: csu_7005
  title: 'Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries'
  resource: https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/
- id: osu_anr0162
  title: 'Ohio State University CFAES (ANR-0162) — Growing Currants, Gooseberries, and Jostaberries in Ohio'
  resource: https://cfaes.osu.edu/fact-sheet/growing-currants-gooseberries-and-jostaberries-ohio
- id: umass_guide
  title: 'UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries'
  resource: https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries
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
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/jostaberry.md
  claims:
  - id: est-jst-wpbr-permit
    kind: recommendation
    statement: 'Check regional Ribes quarantine rules before planting jostaberry: state laws govern genus Ribes regardless of hybrid breeding, and virulent vCr blister-rust strains can infect jostaberry—keep ~1,000 ft isolation from five-needle white pines where permitted.'
    evidence:
    - source_id: maine_wpbr
      relation: supports
      locator: 'Chapter 1 township and county bans applying to all Ribes species'
    - source_id: ri_wpbr
      relation: supports
      locator: 'Rhode Island permit and 900 ft five-needle pine distance regulations'
    - source_id: nhbugs_wpbr
      relation: supports
      locator: 'Permit-required status for jostaberry under NH division rules'
    - source_id: cornell_cox_2014
      relation: supports
      locator: '1,000 ft white-pine buffer and 2013 vCr jostaberry infection report'
  - id: est-jst-companion-set
    kind: recommendation
    statement: 'Plant two distinct jostaberry cultivars or compatible Ribes/red-and-black forms together rather than relying on an isolated ''Josta'' bush, since solitary ''Josta'' frequently exhibits poor fruit set and ''Jostine'' plus ''Jogranda'' are partially self-sterile.'
    evidence:
    - source_id: ui_bul855
      relation: supports
      locator: '''Josta'' solitary set issues and ''Jostine'' + ''Jogranda'' co-planting guidance'
    - source_id: csu_7005
      relation: supports
      locator: 'Planting red and black jostaberry selections together for reliable pollination'
    - source_id: osu_anr0162
      relation: supports
      locator: 'Early spring bumblebee and hoverfly pollination dynamics'
  - id: est-jst-wide-spacing
    kind: recommendation
    statement: 'Give vigorously spreading jostaberries 5 ft spacing in-row with 10 to 12 ft between rows (or 3.5 to 4.5 x 6 to 8 ft in compact hand-tended home beds) and grow as free-standing bushes rather than rigid cordons.'
    quantity:
      property: in-row-bush-spacing
      unit: ft
      min: 3.5
      max: 5.0
    applicability:
      conditions: 'Commercial/NW rows space 5 x 10-12 ft (UI, OSU); intensive hand-tended beds space 3.5-4.5 x 6-8 ft (CSU)'
    evidence:
    - source_id: ui_bul855
      relation: supports
      locator: '5 x 10-12 ft bush spacing and warning against cordon/trellis training'
    - source_id: osu_anr0162
      relation: supports
      locator: '5 x 10 ft jostaberry row spacing vs smaller currants'
    - source_id: csu_7005
      relation: qualifies
      locator: '3.5-4.5 x 6-8 ft Colorado home-garden dimensions'
  - id: est-jst-soil-prep
    kind: recommendation
    statement: 'Establish jostaberry in well-drained organic loam adjusted to pH 5.5 to 7.0 (>=1,000 ppm Ca and 40 lb compost/100 sq ft), irrigate at soil level without wetting foliage, and fertilize potassium without muriate of potash (KCl).'
    quantity:
      property: target-soil-ph
      unit: pH
      min: 5.5
      max: 7.0
    evidence:
    - source_id: ui_bul855
      relation: supports
      locator: 'pH 5.5-7.0, 1000-5000 ppm Ca, 40 lb compost/100 sq ft, and drip/base irrigation'
    - source_id: csu_7005
      relation: supports
      locator: 'pH 6.0-7.0 soil target and afternoon shade in hot Colorado sites'
    - source_id: umass_guide
      relation: supports
      locator: 'Prohibition on muriate of potash (KCl) and Year-1 blossom removal'
---

# Establish Jostaberry

Establishment workflow for *Ribes × nidigrolaria* linked to the [jostaberry crop profile](../crops/jostaberry.md).

## 1. Quarantine Clearance & White Pine Buffers

<a id="est-jst-wpbr-permit"></a>Never assume hybrid vigor bypasses *Ribes* biosecurity laws. Check state, provincial, and local regulations before purchasing plants:

- **Quarantined zones (`Maine Ch. 1`, `Rhode Island`):** several Maine counties/townships forbid *all Ribes* without exception; Rhode Island closes blister-rust control towns and elsewhere demands a `$50` permit with a **`900 ft` minimum buffer** from `≥1 acre` five-needle pines[^maine_wpbr][^ri_wpbr]. In New Hampshire, `'Jostaberry'` requires an active permit (`retained on the state list after Cr-gene blackcurrants were removed`)[^nhbugs_wpbr].
- **Pine isolation even in permit-free zones (`Ohio 2021`, `NY`, `ID`):** keep bushes **`~1,000 ft` (`300 m`)** clear of valuable white pines because northeastern **`vCr` blister rust races** infected jostaberry in 2013 surveys[^cornell_cox_2014][^osu_anr0162].

## 2. Companion Planting for Pollination & Set

<a id="est-jst-companion-set"></a>Jostaberry's most common field complaint is low berry set on isolated single plants (`cited by UI BUL 855 as a top barrier to commercial popularity`)[^ui_bul855]:

- `'Jostine'` and `'Jogranda'` (`'Jostagranda'` / `'Jostaki'`) are **partially self-sterile** and must be co-planted for pollination (`UI BUL 855`)[^ui_bul855].
- Even `'Josta'` (`widely sold in North America as self-fertile`) sets poorly alone in many plantings; Colorado State and Idaho extensions both advise planting **two distinct jostaberry selections or pairing red and black forms together** alongside early-spring bee habitat (`bumblebees and hoverflies` dominate cool early-bloom pollination)[^ui_bul855][^csu_7005][^osu_anr0162].

## 3. Soil Prep, Shade Exposure & Early Budbreak Timing

<a id="est-jst-soil-prep"></a>1. **Microclimate:** plant in full sun across cool northern, Pacific Northwest, and Great Lakes sites; in hot, high-UV Intermountain or Colorado sites, favor **morning sun with light afternoon shade** (`protecting shallow cool roots with 2–3 in organic mulch`) while avoiding stagnant frost pockets[^csu_7005][^ui_bul855].
2. **Soil test & nutrients:** adjust well-drained fertile loam to **`pH 5.5–7.0`** (`6.0–7.0` CSU) with **`1,000–5,000 ppm` Ca**, `≥100 ppm` P2O5, and `≥150 ppm` K2O (`UI BUL 855`), digging in **`~40 lb` compost/composted manure per `100 sq ft`** before planting[^ui_bul855][^csu_7005]. **Never apply muriate of potash (`potassium chloride`)**; use sulfate of potash (`or sul-po-mag`) if potash is needed[^umass_guide][^ui_bul855].
3. **Weed & sedge eradication:** eliminate creeping quackgrass, Canada thistle, and perimeter **sedges (*Carex*)** 1–3 years prior because jostaberry roots stay shallow near soil surface[^ui_bul855].
4. **Planting timing & pruning at set-out:** plant dormant bare-root bushes in **late autumn** (`ideal because Ribes breaks dormancy extraordinarily early in spring`) or earliest workable spring (`heading ragged tops cleanly and stripping Year-1 blossoms so roots anchor cleanly`)[^ui_bul855][^umass_guide]. Water deeply via drip or base so foliage remains dry[^ui_bul855].

## 4. Wide Bush Spacing (Avoid Cordons)

<a id="est-jst-wide-spacing"></a>Unlike compact cordoned [gooseberries](../crops/gooseberry.md), mature **jostaberry shrubs expand into vigorous `4–6 ft+` broad thornless fountains**[^csu_7005][^ui_bul855]:

- **Give generous room:** space bushes **`5 ft` apart in-row with `10–12 ft` between rows** (`UI BUL 855`, `OSU ANR-0162`: `5 × 10 ft`), tightening only to **`3.5–4.5 × 6–8 ft`** in carefully hand-managed home gardens (`CSU 7.005`)[^ui_bul855][^osu_anr0162][^csu_7005].
- **Train strictly as open bushes—skip cordons & narrow wires:** `UI BUL 855` explicitly warns that excessive vegetative vigor makes training jostaberries to single-stem cordons or tight wire walls impractical compared to gooseberry or redcurrant[^ui_bul855].

[^ui_bul855]: [University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West](https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf).
[^csu_7005]: [Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries](https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/).
[^osu_anr0162]: [Ohio State University CFAES (ANR-0162) — Growing Currants, Gooseberries, and Jostaberries in Ohio](https://cfaes.osu.edu/fact-sheet/growing-currants-gooseberries-and-jostaberries-ohio).
[^umass_guide]: [UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries](https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries).
[^cornell_cox_2014]: [Cornell Fruit Expo (Cox 2014) — White Pine Blister Rust and Ribes Management](http://www.hort.cornell.edu/expo/proceedings/2014/Berries/Currant%20Production%20Cox.pdf).
[^nhbugs_wpbr]: [NHBugs (UNH / NH Dept of Agriculture) — White Pine Blister Rust](https://www.nhbugs.org/damaging-insects-diseases/white-pine-blister-rust).
[^maine_wpbr]: [Maine DACF — White Pine Blister Rust Quarantine Rule (Chapter 1)](https://www.maine.gov/dacf/mfs/forest_health/diseases/white_pine_blister_rust_rule.htm).
[^ri_wpbr]: [Rhode Island DEM — White Pine Blister Rust Regulations (250-RICR-40-10-2)](https://dem.ri.gov/sites/g/files/xkgbur861/files/pubs/regs/regs/agric/pinebls2.pdf).

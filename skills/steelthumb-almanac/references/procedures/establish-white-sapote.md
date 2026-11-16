---
type: Procedure
title: 'Establish and Care for White Sapote (Casimiroa edulis)'
description: >-
  Propagule selection (<3-week seed viability, 'Pike' rootstock grafting, cross-pollination), 25 ft
  wide-root spacing, citrus-style fertility without excessive turf N, and California/Florida canopy
  pruning for Casimiroa edulis.
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/white-sapote.md
  claims:
    - id: establish-white-sapote-grafting-pollination
      kind: recommendation
      statement: >-
        Propagate named cultivars ('Suebelle', 'Dade', 'Pike', 'Wilson', 'Yellow') by warm-season
        shield budding, side grafting, or cleft/slot grafting onto fresh (<3 weeks from fruit)
        vigorous 'Pike' or clean seedlings rather than planting random seed (7-8 yr vs 3-4 yr) or
        stem cuttings, and plant compatible pollinizers when floral sterility or functional
        femaleness causes immature fruit drop.
      quantity:
        property: fresh seed viability planting deadline
        value: 3
        unit: weeks
      evidence:
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.1-2 (Pollination, 3-wk seed window, 7-8 yr seed, warm-season grafting)
        - source_id: morton_white_sapote
          relation: supports
          locator: Sections Pollination & Propagation ('Pike' stock, 3-4 yr, NZ air-layers, cuttings fail)
        - source_id: ctahr_fn49
          relation: supports
          locator: Table 1 (Marks Grafting XX as dominant commercial method)
    - id: establish-white-sapote-site-roots-spacing
      kind: recommendation
      statement: >-
        Locate white sapote in full sun in a cool/dry-rest subtropical microclimate (avoiding
        summer means ~14 °C or flooded ground) >=7.6 m (25 ft) from buildings, pavements, and
        adjacent trees to accommodate aggressive wide lateral roots; plant 3-gal non-rootbound pots
        in wide 3-4x diameter, 3x deep holes (rockland auger/mound where wet) keeping mulch 20-30
        cm off bark and excluding turfgrass 0.6-1.5 m around the trunk.
      quantity:
        property: grass-free trunk buffer minimum radius
        min: 0.6
        max: 1.5
        unit: m
      evidence:
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.2-4 (25 ft spacing, wide lateral roots, rockland/mound planting, mulch)
        - source_id: morton_white_sapote
          relation: supports
          locator: Sections Climate & Soil (SF coastal failure vs SoCal 65 °F, clay/granite/sand)
    - id: establish-white-sapote-fertilizer-water-pruning
      kind: recommendation
      statement: >-
        Apply modest citrus-type fertilizer (6-6-6 or 8-3-9, 113 g scaling to 454 g/app young, then
        1.1-2.3 kg 2-3x/yr mature) alongside Apr-Sept foliar trace sprays and soil Fe only if
        chlorotic, avoiding heavy lawn nitrogen over wide lateral roots and stopping routine
        watering after year 3 except severe drought; head young trees at ~0.9 m (3 ft) or cap
        mature canopies at 3.1-4.6 m (10-15 ft) after harvest without removing lower limbs.
      quantity:
        property: mature canopy height target
        min: 3.1
        max: 4.6
        unit: m
      evidence:
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.3-4 & Table 2 (Fertility, year-4 water taper, turf N hazard, 10-15 ft cap)
        - source_id: morton_white_sapote
          relation: supports
          locator: Section Culture (CA 3-ft heading & citrus fertilization parallel)
sources:
  - id: edis_white_sapote
    resource: https://journals.flvc.org/edis/en/article/download/116115/114292
  - id: morton_white_sapote
    resource: https://hort.purdue.edu/newcrop/morton/white_sapote.html
  - id: ctahr_fn49
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
---

# Establish and Care for White Sapote (*Casimiroa edulis*)

This procedure applies to [White Sapote](../crops/white-sapote.md) (*Casimiroa edulis*, Rutaceae) clonal propagation, site selection for cool-subtropical bloom induction, wide-root clearance, citrus-matched fertility, and structural training.

## 1. Fresh-Seed Rootstocks, Warm-Season Grafting & Pollination Pairing

<a id="establish-white-sapote-grafting-pollination"></a>
1. **Plant rootstock seeds immediately and graft/bud named scions**: White sapote seeds lose viability quickly and must be sown within **`3 weeks`** of fruit extraction[^edis_white_sapote]. Vigorous **`'Pike'`** seedlings are preferred rootstocks; bud (`shield budding`) or graft (`side`, `cleft`, or `slot` graft on top-worked wood) scions from proven sweet, non-bitter cultivars (`'Suebelle'`, `'Dade'`, `'Pike'`, `'Wilson'`, `'Yellow'`) during warm active growth (`3–4 yr` to bear vs `7–8 yr` unbudded seedlings)[^edis_white_sapote][^morton_white_sapote][^ctahr_fn49]. Cuttings are very difficult to root, though commercial New Zealand orchards occasionally use air-layers[^morton_white_sapote]. Keep seedlings and seeds away from children and pets because raw seeds are toxic[^edis_white_sapote][^morton_white_sapote].
2. **Pair cultivars where self-set fails**: Because some selections produce functionally female flowers (aborted stigmas) or sterile/low-viability pollen, include a heavy-pollen companion such as `'Wilson'`, `'Suebelle'`, `'Pike'`, or `'Dade'` rather than relying on a solitary backyard seedling[^edis_white_sapote][^morton_white_sapote].

## 2. Subtropical Microclimate, Soil Drainage & `25 ft` Root Clearance

<a id="establish-white-sapote-site-roots-spacing"></a>
1. **Verify seasonal temperature fit**: Choose full-sun exposures that experience a mild cool or dry resting spell to stimulate flowering, avoiding pockets below `-4 °C` (`24 °F`) for young trees (`-3.3 °C` / `26 °F` mature FL, `-6.7 °C` / `20 °F` CA) as well as persistently cool marine summer zones averaging `~14 °C` (`57–58 °F`, where trees decline as near San Francisco)[^edis_white_sapote][^morton_white_sapote]. Note woolly-leaved *C. tetrameria* selections are less frost-hardy than *C. edulis*[^morton_white_sapote].
2. **Give spreading roots `>=7.6 m` (`25 ft`) clearance**: Inspect `11 L` (`3 gal`, `0.6–1.2 m` tall) container trees and reject taproot-bound stock[^edis_white_sapote]. Dig planting holes `3–4×` pot width and `3×` pot depth in well-drained sand, loam, clay, decomposed granite, or augered limestone rockland—or construct a `0.6–0.9 m` high × `1.2–3.1 m` (`2–3 × 4–10 ft`) soil mound if the water table sits within `~2.1 m` (`7 ft`)—and keep `5–15 cm` wood mulch `20–30 cm` (`8–12 in`) away from bark inside a `0.6–1.5 m` grass-free ring[^edis_white_sapote][^morton_white_sapote].

## 3. Citrus-Parallel Fertility, Water Tapering & Structural Topping

<a id="establish-white-sapote-fertilizer-water-pruning"></a>
1. **Feed like low-demand citrus without over-fertilizing adjacent turf**: Once new growth begins, apply `113 g` (`0.25 lb`) of `6-6-6-2` (`20–30%` organic N) every `6–8 weeks` in year 1 (`rising to 227, 341, 454 g` as young trees expand), then `1.1–2.3 kg` (`2.5–5.0 lb`) `2–3 times/yr` (`6-6-6` or `8-3-9`) on mature trees plus `2–3` warm-season Zn/Mn nutritional sprays (`4–6` on young trees, April–September)[^edis_white_sapote][^morton_white_sapote]. White sapote rarely shows iron deficiency even on rockland, so treat only confirmed green-veined chlorosis (`acid FeSO4` `7–28 g` `2–4×/yr` vs calcareous chelated Fe drench June–September)[^edis_white_sapote]. Do not push nitrogen-heavy turf fertilizers over the extended root zone, which suppresses fruiting[^edis_white_sapote].
2. **Taper water to halt root rot**: Water every other day week 1, `1–2×/wk` months `1–2`, and weekly during `>=5-day` dry periods for years `1–3`; from year `4` onward, water **only during prolonged severe droughts** and disable timed lawn sprinklers near the canopy[^edis_white_sapote].
3. **Train low lateral scaffolds and cap at `3.1–4.6 m` (`10–15 ft`)**: In California practice, head young trees at `0.9 m` (`3 ft`) at planting and pinch long upright whips (`California Culture`); Florida guides encourage lateral branching in years `1–2` and selectively cut tall central/upper limbs back to crotches **immediately after harvest** (`10–15 ft` / `3.1–4.6 m` cap) while sparing lower fruiting skirts[^edis_white_sapote][^morton_white_sapote]. Leave `>9 m` (`30 ft`) overgrown trees to licensed arborists[^edis_white_sapote].

[^edis_white_sapote]: Crane, J.H. & Balerdi, C.F. (Nov 2005), *White Sapote Growing in the Home Landscape*, UF/IFAS Extension HS1054 (HS304), https://journals.flvc.org/edis/en/article/download/116115/114292
[^morton_white_sapote]: Morton, J.F. (1987), *White Sapote*, Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/white_sapote.html
[^ctahr_fn49]: Love, K. et al. (July 2017), *Tropical Fruit Tree Propagation Guide*, UH-CTAHR F_N-49, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf

---
type: Procedure
title: Establishing and Maintaining Black Sapote (Diospyros nigra)
description: >-
  Propagate named female or self-fertile black sapote clones, manage dioecious pollination,
  plant with mounded drainage and freeze protection, irrigate dry spells, fertilize with autumn
  micronutrient chelates, and cap canopy height without sacrificing bearing wood.
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/black-sapote.md
  claims:
    - id: establish-bsapote-floral-sex-clonal-selection
      kind: recommendation
      statement: >-
        Establish black sapote from shield-budded, grafted, or air-layered female or
        self-fertile cultivars ('Merida'/'Reineke', 'Bernicker', 'Mossman', 'Ricks Late') rather
        than seedlings, because seed-grown trees take 5-6 years to bear, yield unpredictable
        fruit, and produce male-only trees (3-7 clustered black-specked tubular flowers) that set
        zero fruit; include a male or bisexual pollinizer where self-incompatible clones are grown.
      quantity:
        property: seedling time to fruiting
        min: 5.0
        max: 6.0
        unit: yr
      applicability:
        conditions: >-
          Rootstock seeds stay viable several months stored dry and germinate in ~30 days for
          nursery understock production.
      evidence:
        - source_id: edis_black_sapote
          relation: supports
          locator: 'HS1055 p.1-3 (Polygamous/dioecious sexing, 3-7 male cluster, shield-budding, 5-6 yr)'
        - source_id: morton_black_sapote
          relation: supports
          locator: 'Sections Pollination & Propagation (Self-incompatibility, ~30 d germ dry seed)'
    - id: establish-bsapote-spacing-mounding-freeze
      kind: recommendation
      statement: >-
        Space trees 7.6-9.1 m (25-30 ft) apart in managed home landscapes—or at least 12 m
        (40 ft) where canopies remain unpruned—in holes 3-4x rootball diameter, planting on a
        0.6-0.9 m (2-3 ft) raised mound where soils stay waterlogged, and protect young trees
        against freezes below -1 °C (30 °F) and mature trees below -2 °C (28 °F).
      quantity:
        property: managed yard spacing
        min: 7.6
        max: 9.1
        unit: m
      applicability:
        conditions: >-
          UF/IFAS HS1055 prints '3-4 ft' beside 0.6-0.9 m mound height in one paragraph; follow
          0.6-0.9 m (2-3 ft) mound elevation where high water tables occur, noting mature Mexican
          and Sicilian microclimates support persistence where deep freezes are absent.
      evidence:
        - source_id: edis_black_sapote
          relation: supports
          locator: 'HS1055 p.2-3 (Spacing 7.6-9.1 m, planting hole/mound, -1/-2 °C thresholds)'
        - source_id: morton_black_sapote
          relation: qualifies
          locator: 'Sections Climate & Planting (12 m unpruned spacing; 1,500-1,800 m; SoCal freeze loss)'
        - source_id: pmc_black_sapote_nsc
          relation: supports
          locator: 'Agroforestry microclimate (1,100 masl, 22 °C, 1,100 mm Michoacán)'
    - id: establish-bsapote-irrigation-and-fertility
      kind: recommendation
      statement: >-
        Maintain dry-season irrigation during establishment and active fruit swell because black
        sapote tolerates temporary stream-bank flooding better than drought stress, and apply
        6-6-6-2 fertilizer scaling from 0.25-0.5 lb (4-6x/yr) in year 1 to 4.0-4.5 lb (2-3x/yr,
        16-18 lb/yr or 1.4-2.3 kg 2-3x/yr) by year 7+, paired with Apr-Sept foliar Zn/Mn/B sprays
        and Jun-Sept soil ferrous sulfate (7-28 g) on acid soils or chelated iron (57-113 g) on
        high-pH limestone.
      quantity:
        property: mature tree granular fertilizer per application
        min: 1.4
        max: 2.3
        unit: kg
      applicability:
        conditions: >-
          Adjust drench/chelate rate to soil pH: acid sands take soil FeSO4 (0.25-1 oz / 7-28 g),
          whereas alkaline calcareous rockland requires soil chelated iron (2-4 oz / 57-113 g).
      evidence:
        - source_id: edis_black_sapote
          relation: supports
          locator: 'HS1055 p.2 & Table 2 (Flood vs drought irrigation; NPK, Zn/Mn/B, and Fe schedules)'
        - source_id: nparks_black_sapote
          relation: supports
          locator: 'NParks 7090 (Moderate drought sensitivity / moisture requirement)'
    - id: establish-bsapote-height-pruning-cap
      kind: recommendation
      statement: >-
        Wait until seasonal frost danger has passed before pruning black sapote, selectively
        capping canopy height at 3.6-4.6 m (12-15 ft) with gentle annual thinning rather than
        severe heading cuts that delay fruiting for one to several seasons, and engage trained
        arborists whenever neglected trees exceed 9.1 m (30 ft).
      quantity:
        property: target managed canopy height
        min: 3.6
        max: 4.6
        unit: m
      applicability:
        conditions: >-
          UF/IFAS observes virtually no major fungal diseases or economic insect pests in Florida
          home plantings; avoid blistering crushed-bark/leaf sap contact during pruning cleanup.
      evidence:
        - source_id: edis_black_sapote
          relation: supports
          locator: 'HS1055 p.4-5 (Post-frost timing, 3.6-4.6 m cap, heavy-pruning yield lag, 9.1 m arborist limit, low pest pressure)'
        - source_id: morton_black_sapote
          relation: supports
          locator: 'Section Toxicity (Crushed bark and foliage cause skin blistering)'
        - source_id: pmc_black_sapote_metabolites
          relation: qualifies
          locator: 'PMC6918230 (Bioactive leaf coumarins/esculetin)'
sources:
  - id: edis_black_sapote
    resource: https://journals.flvc.org/edis/en/article/download/116176/114345
  - id: morton_black_sapote
    resource: https://hort.purdue.edu/newcrop/morton/black_sapote.html
  - id: nparks_black_sapote
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/7/0/7090
  - id: pmc_black_sapote_nsc
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5658181/
  - id: pmc_black_sapote_metabolites
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6918230/
---

# Establishing and Maintaining Black Sapote (*Diospyros nigra*)

This procedure applies to [Black Sapote](../crops/black-sapote.md) (*Diospyros nigra*, Ebenaceae) — a non-latex tropical persimmon whose flowering biology and irrigation demands differ sharply from milky-latex Sapotaceae ([Sapodilla](../crops/sapodilla.md) and [Canistel](../crops/canistel.md)) and drought-hardier Rutaceae ([White Sapote](../crops/white-sapote.md)).

## 1. Verify Cultivar Floral Sex and Propagate Clonally

<a id="establish-bsapote-floral-sex-clonal-selection"></a>
1. **Plant named grafted, shield-budded, or air-layered cultivars** (`'Merida'`/`'Reineke'`, `'Bernicker'`, `'Mossman'`, `'Cocktail'`, `'Maher'`, `'Superb'`, or `'Ricks Late'`) rather than seedlings, which need `5–6 years` to flower, yield variable fruit, and often produce unproductive male trees[^edis_black_sapote][^morton_black_sapote].
2. **Check floral sex if a backyard tree fails to set**: `3–7` clustered fragrant tubular white flowers marked with dark throat specks identify a male tree that will never bear fruit unless topworked or paired with female trees; solitary flowers indicate female or bisexual trees, though self-incompatible clones still require a nearby male or hermaphrodite pollinizer[^edis_black_sapote][^morton_black_sapote].
3. **Nursery rootstock sowing**: dried seeds remain viable for several months and germinate in `~30 days`, providing uniform seedling understock for shield-budding or grafting[^edis_black_sapote][^morton_black_sapote].

## 2. Site Selection, Spacing, and Planting

<a id="establish-bsapote-spacing-mounding-freeze"></a>
1. **Frost ceiling**: Select warm, wind-sheltered exposures; protect young trees before temperatures drop to `-1 °C` (`30 °F`) and mature canopies below `-2 °C` (`28 °F`)[^edis_black_sapote]. Although highlands up to `1,500–1,800 m` in Mexico (`1,100 masl`, `22 °C`, `1,100 mm` rainfall in Taretan) host vigorous trees, unprotected frost hollows kill young stock[^morton_black_sapote][^pmc_black_sapote_nsc].
2. **Spacing and mounding**: Space grafted home trees `7.6–9.1 m` (`25–30 ft`) apart (allowing `>=12 m` / `40 ft` if left unpruned), excavate a hole `3–4x` the container rootball diameter, and plant atop a `0.6–0.9 m` (`2–3 ft`) raised mound in poorly drained or periodically flooded soils (`note`: Florida text mentions `3–4 ft` once alongside `0.6–0.9 m`)[^edis_black_sapote][^morton_black_sapote].

## 3. Watering, Fertilization, and Micronutrient Schedule

<a id="establish-bsapote-irrigation-and-fertility"></a>
1. **Irrigate dry spells**: Unlike coastal drought-hardy sapodilla, black sapote is moderately drought-sensitive despite surviving temporary stream-bank flooding; water regularly through dry periods and fruit fill[^edis_black_sapote][^nparks_black_sapote].
2. **Granular NPK progression (`6-6-6-2`)**:
   - **Years 1–3**: `0.25–0.5 lb` (`~113–227 g`) up to `1–2 lb`, `4–6x/yr` as canopy expands[^edis_black_sapote].
   - **Year 7+**: `4.0–4.5 lb` (`1.4–2.3 kg`, `3–5 lb` guideline range) `2–3x/yr` (`~16–18 lb/yr` total)[^edis_black_sapote].
3. **Warm-season micronutrients (`Apr–Sept`)**: Apply foliar Zn/Mn/B sprays `2–3x` between April and September, and drench soil iron between June and September — **ferrous sulfate (`7–28 g` / `0.25–1 oz`) on acid sands** or **chelated iron (`57–113 g` / `2–4 oz`) on high-pH calcareous soils**[^edis_black_sapote].

## 4. Pruning, Pest Monitoring, and Pruning-Sap Caution

<a id="establish-bsapote-height-pruning-cap"></a>
1. **Prune only after last frost risk ends**, maintaining a pickable `3.6–4.6 m` (`12–15 ft`) canopy via light selective thinning; severe topping delays cropping for one to several seasons, and canopies exceeding `9.1 m` (`30 ft`) warrant trained arborists[^edis_black_sapote].
2. **Low pest pressure and skin protection**: UF/IFAS records no major economic pests or diseases in Florida home gardens, though workers should wash skin and wear gloves when pruning because crushed bark and leaves contain irritant compounds (`esculetin`/coumarins) capable of raising blisters[^edis_black_sapote][^morton_black_sapote][^pmc_black_sapote_metabolites].

[^edis_black_sapote]: UF/IFAS Extension HS1055, *Black Sapote Growing in the Florida Home Landscape*, https://journals.flvc.org/edis/en/article/download/116176/114345
[^morton_black_sapote]: Morton (1987), *Fruits of Warm Climates*: Black Sapote, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/black_sapote.html
[^nparks_black_sapote]: Singapore NParks Flora & Fauna Web, *Diospyros nigra* (7090), https://www.nparks.gov.sg/florafaunaweb/flora/7/0/7090
[^pmc_black_sapote_nsc]: PubMed Central PMC5658181, *Diospyros digyna* non-structural carbohydrates in Taretan Michoacán, https://pmc.ncbi.nlm.nih.gov/articles/PMC5658181/
[^pmc_black_sapote_metabolites]: PubMed Central PMC6918230, Bioactive leaf constituents in *Diospyros digyna*, https://pmc.ncbi.nlm.nih.gov/articles/PMC6918230/

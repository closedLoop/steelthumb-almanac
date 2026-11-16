---
type: Procedure
title: 'Establish, spawn, case, and induce pinning in almond mushroom (Agaricus subrufescens)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/almond-mushroom.md
  claims:
    - id: est-alm-ammonia-free-compost
      kind: recommendation
      statement: 'Prepare commercial Phase I and pasteurized Phase II cereal straw, poultry manure, and gypsum compost until free ammonia disappears before spawning, because Agaricus subrufescens is highly sensitive to residual ammonia; organic high-protein, low-fat supplements (10 g/kg, e.g. Champfood) at spawning raise biological efficiency by 15 percent over non-supplemented compost.'
      quantity:
        property: commercial_supplement_rate
        value: 10
        unit: g/kg_compost
      evidence:
        - source_id: pmc_subrufescens_agronomy
          relation: supports
    - id: est-alm-warm-spawn-run
      kind: recommendation
      statement: 'Inoculate cooled Phase II compost with grain spawn at 15 g/kg fresh weight (1.5 percent) and hold substrate temperatures at 28 degrees C (range 23 to 30 degrees C) for 13 days until colonized.'
      quantity:
        property: commercial_spawn_rate
        value: 15
        unit: g/kg_fresh_compost
      evidence:
        - source_id: pmc_subrufescens_agronomy
          relation: supports
    - id: est-alm-casing-and-ruffling
      kind: recommendation
      statement: 'Top-dress colonized trays with 4 cm of limed peat casing at day 13 after spawning, hold at 28 degrees C for 7 to 8 days until mycelium reaches the surface, deeply hand-ruffle the casing to restore aeration, and drop compost temperature rapidly to 20 degrees C in one day for 4 days before warming back toward 26 to 28 degrees C to initiate primordia 3 days sooner than gradual 2 degrees C/day cooling.'
      quantity:
        property: cold_shock_target_temperature
        value: 20
        unit: degC
      evidence:
        - source_id: pmc_subrufescens_agronomy
          relation: supports
    - id: est-alm-outdoor-bed-construction
      kind: recommendation
      statement: 'For outdoor garden or high-tunnel beds planted in May to early July (2 to 4 months frost-free), construct a 5-inch deep bed (10 lb/sq ft) of moist finished garden compost, spent shiitake blocks, or composted oyster straw passing the 1-to-2-drop squeeze test, bury egg-sized pieces of spawn at 5 percent (1/2 lb/sq ft) on 6 to 8 inch centers, and optionally cap at 60 percent run with 1/2 inch peat buffered with low-magnesium hydrated lime (<1 percent Mg).'
      quantity:
        property: outdoor_bed_depth
        value: 5
        unit: inch
      evidence:
        - source_id: cornell_almond_agaricus
          relation: supports
sources:
  - id: pmc_subrufescens_agronomy
    title: 'PMC7235075: Optimization of cultivation techniques improves the agronomic behavior of Agaricus subrufescens'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7235075/'
  - id: cornell_almond_agaricus
    title: 'Cornell Small Farms: The ABCs of Almond Agaricus Mushrooms'
    resource: 'https://smallfarms.cornell.edu/2019/07/the-abcs-of-almond-agaricus-mushrooms/'
  - id: pmc_cd_bioaccess
    title: 'PMC12846066: Heavy metal accumulation and gastrointestinal bioaccessibility in six cultivated mushrooms'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12846066/'
  - id: pmc_subrufescens_biochem
    title: 'PMC9224743: Biochemical Approaches on Commercial Strains of Agaricus subrufescens Growing under Two Environmental Cultivation Conditions'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9224743/'
---

This establishment procedure covers **[almond mushroom (*Agaricus subrufescens*)](../crops/almond-mushroom.md)** (cultivated basidiomycete fungi fruiting bodies rather than true plants), providing separate pathways for controlled indoor trays and warm-season outdoor/high-tunnel beds.

## Purpose

Establish healthy *A. subrufescens* mycelium without ammonia burn or dry-compost stalling, take advantage of its warm secondary-decomposer vigor, and trigger synchronized pinning through limed peat casing and controlled temperature drops.[^pmc_subrufescens_agronomy][^cornell_almond_agaricus]

## Prerequisites

- **Verified low-cadmium feedstocks:** Because *A. subrufescens* hyperaccumulates cadmium efficiently (`3.84 mg/kg` comparative mean; `3–35 mg/kg DW` literature range), avoid sewage sludge, industrial biosolids, heavy-metal-contaminated roadside straw/soil, or untested polluted manures before building compost beds.[^pmc_cd_bioaccess]
- **Active strain verification:** Expect greater yield and cropping-cycle variation across strains than in *A. bisporus*, because *A. subrufescens* relies largely on wild or local isolates (such as `ABL 99/30` or regional field isolates) without uniform commercial F1 hybrid lines.[^pmc_subrufescens_agronomy][^pmc_subrufescens_biochem]

## Pathway A: Indoor Controlled Compost Trays (`85-day` Commercial Model)

### 1. Composting, Ammonia Clearance & Supplementation
- **Condition thoroughly:** Blend cereal straw (wheat, barley, or rice), poultry/turkey litter, and calcium sulfate gypsum (`CaSO4`), compost `2–3 weeks` (Phase I), pasteurize and condition (Phase II) strictly until **all residual ammonia is gone** (`2.05%` total N, `C/N 20.6:1`, `pH 7.54`, `684 g/kg` moisture worked well in trials; `2.6% N / 16:1` with excess mineral N risks ammonia release that harms *A. subrufescens*).<a id="est-alm-ammonia-free-compost"></a>[^pmc_subrufescens_agronomy]
- **Avoid high-fat additives:** If incorporating delayed-release protein supplements at spawning (`10 g/kg` compost), pick high-nitrogen, **low-crude-fat** formulations (Champfood boosted biological efficiency `+15%` to `60.65 kg/dt` and shortened earliness; crude fat correlated strongly negatively with BE, `r = -1.00`).[^pmc_subrufescens_agronomy]

### 2. Warm Spawning (`13 days`)
- **Mix grain spawn at `1.5%`:** Blend grain spawn into ammonia-free compost at **`15 g/kg` fresh compost weight** and maintain compost cores near **`28 C` (`~82 F`; observed metabolic range `23–30 C`)** for `13 days` until colonized.<a id="est-alm-warm-spawn-run"></a>[^pmc_subrufescens_agronomy]

### 3. Casing, Deep Hand-Ruffling & Primordia Cold Shock
- **Apply `4 cm` peat casing:** On day 13 after spawning, cover beds evenly with `4 cm` of lime-buffered commercial peat casing and keep compost at `28±0.5 C` for `7–8 days` until white hyphae emerge on top.<a id="est-alm-casing-and-ruffling"></a>[^pmc_subrufescens_agronomy]
- **Ruffle deeply at day 8:** Mix the mycelium-bearing casing layer deeply by hand across the full depth (`+21%` higher overall BE across four flushes, notably improving flush 2 and flush 4 via improved O2/CO2 gas diffusion).[^pmc_subrufescens_agronomy]
- **Apply a rapid cold shock one day post-ruffling:** Drop compost temperature sharply from **`28 C` down to `20 C` in 1 day**, hold at `20 C` for `4 days` alongside `20 C` air and fresh-air ventilation (`700 ppm` CO2), then raise compost back toward `26–28 C` while keeping air at `20 C`; rapid induction ended the 4-flush harvest cycle `3 days` earlier than a gradual `2 C/day` step-down while matching yield.[^pmc_subrufescens_agronomy]

## Pathway B: Outdoor Garden & High-Tunnel Beds (`2–4 Months` Frost-Free)

- **Site selection & polyculture shading:** Plant outdoors May through early July in northern temperate climates (or earlier in mild regions / inside high tunnels alongside tomatoes, chard, lettuce, or zucchini that cast humid shade—avoid excessive richness near finicky peppers), ensuring **`2–4 months` frost-free summer heat** (mycelium tolerates light frosts, developing pins do not).[^cornell_almond_agaricus]
- **Construct `5-inch` bed & squeeze-test water:** Build beds `5 inches` deep (`~10 lb compost/sq ft`) using aged garden compost, bagged compost, or composted spent *shiitake* sawdust blocks / *oyster* straw (**do not** rely on unvalidated leaf-only compost); squeeze a handful firmly until just **`1–2 drops`** of water form.<a id="est-alm-outdoor-bed-construction"></a>[^cornell_almond_agaricus]
- **Grid-inoculate at `5%` spawn (`1/2 lb/sq ft`):** Break grain spawn into egg-sized chunks (`15 lb` for a `3 × 10 ft` bed) and bury on `6–8 inch` centers at mixed depths (pause to confirm the clean sweet almond scent of live spawn).[^cornell_almond_agaricus]
- **Mulch wet & optionally case at `60%` colonization:** Cover with wet cardboard and a soaker hose (or daily sprinkling under paper/straw) for `2–3 weeks`; optionally spread `1/2 inch` of hydrated peat casing (`3 lb peat moss + 3 qt water + 1.5 Tbsp low-magnesium <1% Mg hydrated lime`) at `60%` spawn run and mulch again (`7–10 days` extra until hyphal knotting), though outdoor growers often skip casing if rapid fruiting begins.[^cornell_almond_agaricus]

## Follow-up

Once hyphal knots form (`~27–29 days` after commercial casing, or `3–4+ weeks` in warm garden beds), follow [Care, Ammonia & Heavy-Metal Stewardship](../procedures/care-for-almond-mushroom.md) to hold warm compost hydration and manage heavy-metal safety through four flushes.

## Limits

- Do not attempt outdoor establishment during cool spring or autumn weather (`<18–20 C` sustained soil/compost warmth stalls mycelial run and fruiting before frost arrives).[^cornell_almond_agaricus][^pmc_subrufescens_agronomy]
- Unlike *A. bisporus* compost recipes engineered for dense commercial tunnels, garden-bed yields fluctuate widely with rainfall, cardboard moisture discipline, and regional wild/strain vigor.[^cornell_almond_agaricus][^pmc_subrufescens_agronomy]

## Footnotes

[^pmc_subrufescens_agronomy]: Pardo-Giménez et al. (2020) — *Optimization of cultivation techniques improves the agronomic behavior of Agaricus subrufescens*, *Scientific Reports* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC7235075/`).
[^cornell_almond_agaricus]: Mary Ellen Kozak, Cornell Small Farms Program — *The ABC's of Almond Agaricus Mushrooms* (`https://smallfarms.cornell.edu/2019/07/the-abcs-of-almond-agaricus-mushrooms/`).
[^pmc_cd_bioaccess]: Liu et al. (2026) — *Cadmium accumulation and gastrointestinal bioaccessibility in six cultivated mushrooms* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC12846066/`).
[^pmc_subrufescens_biochem]: Almeida et al. (2022) — *Biochemical Approaches on Commercial Strains of Agaricus subrufescens Growing under Two Environmental Cultivation Conditions*, *Foods* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9224743/`).

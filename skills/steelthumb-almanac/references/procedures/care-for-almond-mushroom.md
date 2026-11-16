---
type: Procedure
title: 'Care, environmental control, strain monitoring, and cadmium risk management for almond mushroom'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/almond-mushroom.md
  claims:
    - id: care-alm-warm-cropping-target
      kind: recommendation
      statement: 'During harvest flushes, hold indoor compost warm near 26 degrees C (about 79 degrees F) with air around 20 degrees C and 700 ppm CO2 (noticeably warmer compost heat than button mushroom cropping), while keeping outdoor beds continuously damp to the compost surface under wet cardboard and leafy shade.'
      quantity:
        property: cropping_compost_temperature
        value: 26
        unit: degC
      evidence:
        - source_id: pmc_subrufescens_agronomy
          relation: supports
        - source_id: cornell_almond_agaricus
          relation: qualifies
    - id: care-alm-cadmium-cap-partitioning
      kind: descriptive
      statement: 'Fruiting bodies of Agaricus subrufescens concentrate nearly three times as much cadmium in the cap (7.65 mg/kg) as in the stipe (2.58 mg/kg), and genotypes vary sharply: brown strain J1 suffers high Cd accumulation and a 41.55 percent drop in single-mushroom weight at 8 mg/kg substrate Cd, whereas white strain J77 exhibits lower uptake and higher tolerance.'
      quantity:
        property: cap_to_stipe_cd_ratio_cap_concentration
        value: 7.65
        unit: mg/kg
      evidence:
        - source_id: pmc_cd_bioaccess
          relation: supports
        - source_id: pmc_cd_tolerance
          relation: supports
    - id: care-alm-cd-bioaccessibility-nuance
      kind: descriptive
      statement: 'Although simulated human gastrointestinal bioaccessibility of cadmium from A. subrufescens fruiting bodies measured only 5.73 percent due to cell-wall binding, reported literature levels of 3 to 35 mg/kg dry weight exceed the 2 mg/kg fresh limit, making clean substrate sourcing essential.'
      quantity:
        property: in_vitro_cd_bioaccessibility
        value: 5.73
        unit: percent
      evidence:
        - source_id: pmc_cd_bioaccess
          relation: supports
    - id: care-alm-strain-environment-diagnostics
      kind: descriptive
      statement: 'Diagnose poor flush performance against three recurring causes in A. subrufescens: residual compost ammonia causing sparse/stalled spawn run, unruffled sealed casing limiting flush 2 to 4 gas exchange, and wild-strain variability (lack of commercial F1 hybrids or climate-induced phenolic/sugar shifts).'
      evidence:
        - source_id: pmc_subrufescens_agronomy
          relation: supports
        - source_id: pmc_subrufescens_biochem
          relation: qualifies
sources:
  - id: pmc_subrufescens_agronomy
    title: 'PMC7235075: Optimization of cultivation techniques improves the agronomic behavior of Agaricus subrufescens'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7235075/'
  - id: cornell_almond_agaricus
    title: 'Cornell Small Farms: The ABCs of Almond Agaricus Mushrooms'
    resource: 'https://smallfarms.cornell.edu/2019/07/the-abcs-of-almond-agaricus-mushrooms/'
  - id: pmc_cd_tolerance
    title: 'PMC8060259: Effects of cadmium stress on physiological and nutritional traits of Agaricus brasiliensis J1 and J77'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8060259/'
  - id: pmc_cd_bioaccess
    title: 'PMC12846066: Heavy metal accumulation and gastrointestinal bioaccessibility in six cultivated mushrooms'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12846066/'
  - id: pmc_subrufescens_biochem
    title: 'PMC9224743: Biochemical Approaches on Commercial Strains of Agaricus subrufescens Growing under Two Environmental Cultivation Conditions'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9224743/'
---

This care and stewardship procedure applies to **[almond mushroom (*Agaricus subrufescens*)](../crops/almond-mushroom.md)** (cultivated basidiomycete fungi fruiting bodies rather than true plants).

## Purpose

Maintain warmer post-induction compost conditions than *A. bisporus*, prevent outdoor mulch surface desiccation between rainfall flushes, diagnose wild-strain/ammonia/casing failures early, and enforce raw-material cadmium safeguards.[^pmc_subrufescens_agronomy][^cornell_almond_agaricus][^pmc_cd_bioaccess]

## Prerequisites

- Substrate provenance documentation confirming unpolluted agricultural straw, manure, spent mushroom blocks, and topsoil/peat free of heavy-metal industrial contamination.[^pmc_cd_bioaccess][^pmc_cd_tolerance]
- Functioning temperature probes, ventilation control (to manage `700 ppm` CO2 indoors), or automated soaker hose under cardboard/straw outdoors.[^pmc_subrufescens_agronomy][^cornell_almond_agaricus]

## Steps

### 1. Hold Warm Cropping Environment & Surface Hydration
- **Controlled rooms (`~26 C` compost):** Once pins set after the temporary `20 C` cold shock, keep compost heat near **`26 C` (`~79 F`)** with `20 C` air and **`700 ppm` CO2** to drive productive cropping through four flushes over an `85-day` total cycle (a warmer compost baseline than standard *A. bisporus* beds).<a id="care-alm-warm-cropping-target"></a>[^pmc_subrufescens_agronomy]
- **Outdoor / high-tunnel beds:** Keep compost damp right up to its upper surface using moist cardboard topped by a soaker hose or daily light overhead sprinkling underneath straw mulch; shallow (`<5 in`) outdoor beds dry out fast and miss flushes unless shaded by leafy companion crops (`tomatoes, chard, lettuce, zucchini`).[^cornell_almond_agaricus] Expect intermittent rain- or irrigation-triggered flushes every `2–3 weeks` until freezing temperatures end baby pin formation.[^cornell_almond_agaricus]

### 2. Enforce Heavy-Metal (Cadmium) Input Control
- **Screen substrates, especially for cap-heavy harvest:** Across six cultivated culinary mushrooms, *A. subrufescens* accumulated the highest total cadmium (`3.84 mg/kg` vs `<=1.31 mg/kg` in morel, shiitake, wine cap, cordyceps, and *Lepista*), and published surveys reach `3–35 mg/kg dry weight`—well above `2 mg/kg` regulatory limits when grown on Cd-burdened compost.<a id="care-alm-cd-bioaccessibility-nuance"></a>[^pmc_cd_bioaccess] Even though in vitro gastrointestinal bioaccessibility measured only `5.73%` (`~0.224 mg/kg` acid-soluble fraction), never substitute unverified contaminated soils, coal-ash amendments, or urban runoff manures.[^pmc_cd_bioaccess]
- **Account for cap concentration & strain uptake:** Caps concentrate roughly **3× more cadmium** (`7.65 mg/kg`) than stipes (`2.58 mg/kg`).<a id="care-alm-cadmium-cap-partitioning"></a>[^pmc_cd_bioaccess] Where available, note genotype differences in heavy-metal susceptibility: classic brown umbrella genotypes such as `J1` exhibit strong Cd accumulation and suffer a `41.55%` loss in single-mushroom weight at `8 mg/kg` substrate Cd, whereas white-capped genotypes like `J77` accumulate less Cd and tolerate substrate stress better.[^pmc_cd_tolerance]

### 3. Diagnose Cultivation Stalls & Strain Behavior
Use the checks below when flushes stall or underperform:<a id="care-alm-strain-environment-diagnostics"></a>
- **Slow/patchy colonization + rotten-ammonia odor -> Residual compost NH3:** Unlike aggressive button-mushroom hybrids, *A. subrufescens* tolerates residual ammonia poorly; recheck Phase II conditioning completeness and avoid high mineral nitrogen overloads in Phase I.[^pmc_subrufescens_agronomy]
- **Weak 2nd–4th flush recovery after sealed casing surface -> Unruffled casing / poor gas exchange:** Tightly woven mycelial overlays choke O2/CO2 exchange; incorporate full-depth hand-ruffling 8 days post-casing on commercial beds (boosts overall BE `+21%`).[^pmc_subrufescens_agronomy]
- **Cross-batch yield or bioactive shifts -> Wild-strain / field vs chamber variation:** *A. subrufescens* lacks standardized commercial F1 hybrid seedstock comparable to *A. bisporus* Horst U-strains, so replicate yields fluctuate even under identical inputs; field-grown outdoor crops often accumulate higher organic acids (`20.5–48.0 g/100 g DW`), tocopherols, and phenolics, whereas controlled-chamber crops store higher carbohydrates (`53.4–72.6 g/100 g DW`) and free sugars (`28.8–43.1 g/100 g DW`).[^pmc_subrufescens_agronomy][^pmc_subrufescens_biochem]

## Follow-up

Proceed to [Harvest, Benzaldehyde Flavor & Cooking Safety](../procedures/harvest-almond-mushroom.md) to match veil stage to use and apply agaritine-reducing cooking steps.

## Limits

- Do not assume clean organic certification automatically guarantees zero heavy-metal uptake—naturally Cd-enriched regional soils or mineral phosphate inputs still transfer into *A. subrufescens* mycelium unless clean feedstocks are verified.[^pmc_cd_bioaccess][^pmc_cd_tolerance]

## Footnotes

[^pmc_subrufescens_agronomy]: Pardo-Giménez et al. (2020) — *Optimization of cultivation techniques improves the agronomic behavior of Agaricus subrufescens*, *Scientific Reports* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC7235075/`).
[^cornell_almond_agaricus]: Mary Ellen Kozak, Cornell Small Farms Program — *The ABC's of Almond Agaricus Mushrooms* (`https://smallfarms.cornell.edu/2019/07/the-abcs-of-almond-agaricus-mushrooms/`).
[^pmc_cd_tolerance]: Liu et al. (2021) — *Effects of Cd stress on physiological and agronomic traits of Agaricus brasiliensis J1 and J77*, *Scientific Reports* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8060259/`).
[^pmc_cd_bioaccess]: Liu et al. (2026) — *Cadmium accumulation and gastrointestinal bioaccessibility in six cultivated mushrooms* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC12846066/`).
[^pmc_subrufescens_biochem]: Almeida et al. (2022) — *Biochemical Approaches on Commercial Strains of Agaricus subrufescens Growing under Two Environmental Cultivation Conditions*, *Foods* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9224743/`).

---
type: Procedure
title: Establish land seaweed Salsola
description: Seed storage, direct warm sowing, transplant spacing, freshwater vs moderate saline substrate boundaries, and marine aquaponic acclimation for Salsola komarovii.
status: draft
sources:
- id: johnny_kgi
  title: How to Grow Saltwort From Seed — Johnny's Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/herbs/saltwort/saltwort-key-growing-information.html
- id: johnny_2677
  title: Saltwort Seeds (Okahijiki) — Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/herbs/saltwort/saltwort-herb-seed-2677.html
- id: pfaf_komarovii
  title: Salsola komarovii — Plants For A Future
  resource: https://pfaf.org/user/Plant.aspx?LatinName=Salsola+komarovii
- id: pmc6199896
  title: 'Seed Heteromorphism: An Important Adaptation of Halophytes for Habitat Heterogeneity'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6199896/
- id: pmc10427017
  title: Salinity and nitrogen source affect productivity and nutritional value of edible halophytes
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/
- id: pmc12654821
  title: Shift in Metabolite Profiling and Mineral Composition of Edible Halophytes Cultivated Hydroponically Under Increasing Salinity
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12654821/
- id: pmc9818600
  title: Supplemental C Addressed the pH Conundrum in Sustainable Marine Aquaponic Food Production Systems
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9818600/
- id: fmars_2021
  title: 'Sustainable Marine Aquaponics: Effects of Shrimp to Plant Ratios and C/N Ratios'
  resource: https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2021.771630/pdf
- id: pmc7914791
  title: Physiological Adaptation to Water Salinity in Six Wild Halophytes Suitable for Mediterranean Agriculture
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7914791/
- id: pmc12662059
  title: 'Microgreens: nutritional properties, health benefits, production techniques, and food safety risks'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12662059/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/land-seaweed-salsola.md
  claims:
  - id: lss-establish-freshwater-germination
    kind: recommendation
    statement: Sow cool-stored current-season seed in fresh water rather than brined media, allowing 7 to 14 days for emergence across dimorphic winged seed coats while avoiding 300 to 600 mM germination inhibition.
    quantity:
      property: days_to_germination
      unit: days
      min: 7
      max: 14
    evidence:
    - source_id: johnny_kgi
      relation: supports
    - source_id: pfaf_komarovii
      relation: supports
    - source_id: pmc6199896
      relation: supports
    - source_id: pmc7914791
      relation: supports
    - source_id: pmc9818600
      relation: supports
  - id: lss-direct-seed-and-transplant-spacing
    kind: recommendation
    statement: Direct-seed 3 to 6 mm deep at 1 to 2 seeds per inch in 30 to 46 cm rows during spring through midsummer without thinning, or transplant 7.5 to 10 cm seedlings at 10 to 15 cm in-row spacing.
    quantity:
      property: sowing_depth
      unit: mm
      min: 3
      max: 6
    evidence:
    - source_id: johnny_kgi
      relation: supports
  - id: lss-salinity-and-drainage-ceiling
    kind: recommendation
    statement: Keep root zones freely draining; add 50 to 150 mM NaCl only in aerated hydroponics or fast-draining pots after seedling establishment, and avoid long-cycle waterlogged salinity at or above 200 to 300 mM.
    quantity:
      property: optimal_salinity_range
      unit: mM
      min: 50
      max: 150
    evidence:
    - source_id: pmc10427017
      relation: supports
    - source_id: pmc12654821
      relation: supports
    - source_id: pmc7914791
      relation: qualifies
    - source_id: pfaf_komarovii
      relation: supports
  - id: lss-aquaponic-acclimation-and-ph
    kind: recommendation
    statement: In 15 ppt marine aquaponics, irrigate germinating seedlings with fresh water for 7 days, ramp salinity by 2 to 3 ppt every 48 h, and maintain pH 6.5 (or supplement carbon toward C/N 10 to 15 if pH sits near 7.5).
    quantity:
      property: aquaponic_system_salinity
      unit: ppt
      value: 15
    evidence:
    - source_id: pmc9818600
      relation: supports
    - source_id: fmars_2021
      relation: supports
---

# Establish land seaweed Salsola

This establishment procedure covers seed handling, warm-bed direct seeding, transplanting, and freshwater versus brackish root-zone management for [land seaweed Salsola](../crops/land-seaweed-salsola.md) (*Salsola komarovii* Iljin).

## 1. Seed storage, germination, and salinity-free start

<a id="lss-establish-freshwater-germination"></a>
Source verified *Salsola komarovii* seed (`~7,700 seeds/oz` open-pollinated) and keep overwintered lots cool and dry because viability is short between seasons.[^pfaf_komarovii][^johnny_2677] Like Mediterranean [agretti](../crops/agretti.md), *S. komarovii* exhibits coastal dimorphic fruits (long-winged and short-winged perianths) that stagger emergence across unpredictable shorelines.[^pmc6199896]
- **Irrigate germination media with fresh water:** Germinate at moderate-warm indoor temperatures (`20–24 °C`) for `7–14 days` (`1 week` before salt ramping in foam/soilless plugs). Do not start seed at `300 mM` or `600 mM` NaCl, which drops and severely inhibits radicle emergence.[^johnny_kgi][^pmc7914791][^pmc9818600]
- **Sanitize microgreen setups upstream:** If sowing dedicated `10–15 day` microgreen trays rather than field rows, start with potable water, food-grade sanitized trays, and clean inert or pathogen-free media rather than raw manure amendments because enteric pathogens (*Salmonella*, *E. coli*, *Listeria*) internalize from water or seed beyond the reach of postharvest washes.[^johnny_2677][^pmc12662059]

## 2. Ground beds and container substrate

<a id="lss-direct-seed-and-transplant-spacing"></a>
Site field beds and containers in **full sun to part shade** with light or medium, well-drained mineral soil; unlike wet-marsh *Salicornia*, *S. komarovii* tolerates dry sandy or alkaline beds and only occasional coastal inundation.[^johnny_kgi][^pfaf_komarovii]
- **Direct seeding (preferred for field succession):** From warm spring through midsummer, sow seeds `3–6 mm` (`1/8–1/4 in`) deep at `1–2 seeds/inch` (`~2–3 cm` apart) in rows `30–46 cm` (`12–18 in`) apart. Thinning is unnecessary because crowded stands continue branching cleanly; repeat sowings every few weeks for steady harvest.[^johnny_kgi]
- **Transplanting:** Press seeds lightly into a porous `1:1:1` peat-perlite-vermiculite mix or cell plug and barely cover. Set out seedlings once `7.5–10 cm` (`3–4 in`) tall at `10–15 cm` (`4–6 in`) within rows spaced `46 cm` (`18 in`) apart.[^johnny_kgi][^pmc10427017]

## 3. Managing freshwater, saline hydroponics, and aquaponics

<a id="lss-salinity-and-drainage-ceiling"></a>
Plants establish and stay productive in standard unamended freshwater beds, making deliberate salinization optional rather than mandatory.[^johnny_kgi] When saline irrigation or hydroponics is used to thicken succulence and briny flavor:
- **Aerated DWC hydroponics & drained containers:** Apply `50–150 mM` NaCl only after seedlings pass establishment (`~1–6 weeks`, depending on module size); `100 mM` NaCl stimulated potted biomass in `1:1:1` peat:perlite:vermiculite, and `50–150 mM` DWC (`16 h` at `250 umol m-2 s-1`) held `25–27 g FW` shoots with peak lutein at `0–50 mM` and rising beta-carotene toward `150–200 mM`.[^pmc10427017][^pmc12654821]
- **Prevent stagnant salt buildup:** Never subject potted *S. komarovii* to poorly flushed `>= 200–600 mM` irrigation over multi-month cycles; `161`-day peat-pot trials recorded `1/3` mortality at `200 mM` and a `75%` fresh-weight collapse versus unsalted controls.[^pmc7914791]

<a id="lss-aquaponic-acclimation-and-ph"></a>
For **`15 ppt` marine aquaponics** (for instance whiteleg shrimp NFT or floating DWC):
1. Germinate in foam cubes using fresh water for `7 days` at `20–22 °C`, then raise sea-salt concentration gradually by **`2–3 ppt` every `48 hours`** until reaching `15 ppt`.[^pmc9818600]
2. Maintain circulating water near **`pH 6.5`**, where okahijiki reached highest `4`-week shoot weight (`26.3 ± 8.1 g/plant` and `0.64 ± 0.14 kg/m2` with organic carbon molasses at `C/N = 10`), whereas unamended `pH 7.5` collapsed plant growth (`1.9 ± 1.1 g/plant`, `0.05 ± 0.02 kg/m2`).[^pmc9818600]
3. Keep shrimp-to-plant ratios around **`3:1`** and **`C/N = 15`** when prioritizing balanced dual crop performance, or **`5:1` with `C/N = 15`** when maximizing vegetable shoot mass (`3.6 ± 1.9 g/plant` in 4-week modules).[^fmars_2021]

## Troubleshooting during establishment

| Symptom | Likely cause | Corrective step |
| --- | --- | --- |
| Poor or zero emergence despite `22 °C` warmth | Aged ambient seed past 1 season, sowing deeper than `6 mm`, or `>= 300 mM` salt in germination zone | Re-sow fresh cool-stored seed barely covered with salt-free water[^pfaf_komarovii][^pmc7914791] |
| Stunted yellow seedlings in `15 ppt` marine aquaponics | High alkaline pH (`7.5` without organic carbon) locking out phosphorus and micronutrients | Lower recirculating pH toward `6.5` or dose organic carbon (molasses) to raise `C/N` (`10–15`)[^pmc9818600][^fmars_2021] |
| Basal wilt and plant loss in pots watered with brine | Chronic root-zone salt accumulation above `200 mM` in slow-draining peat substrate | Flush substrate thoroughly with fresh water and restrict routine saline feeds to `<= 100–150 mM`[^pmc10427017][^pmc7914791] |

## Next step

Proceed to [harvest and postharvest handling for land seaweed Salsola](../procedures/harvest-land-seaweed-salsola.md) once young shoots reach harvestable size.

[^johnny_kgi]: [How to Grow Saltwort From Seed — Johnny's Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/saltwort/saltwort-key-growing-information.html).
[^johnny_2677]: [Saltwort Seeds (Okahijiki) — Johnny's Selected Seeds](https://www.johnnyseeds.com/herbs/saltwort/saltwort-herb-seed-2677.html).
[^pfaf_komarovii]: [Salsola komarovii — Plants For A Future](https://pfaf.org/user/Plant.aspx?LatinName=Salsola+komarovii).
[^pmc6199896]: [Seed Heteromorphism: An Important Adaptation of Halophytes for Habitat Heterogeneity](https://pmc.ncbi.nlm.nih.gov/articles/PMC6199896/).
[^pmc10427017]: [Salinity and nitrogen source affect productivity and nutritional value of edible halophytes](https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/).
[^pmc12654821]: [Shift in Metabolite Profiling and Mineral Composition of Edible Halophytes Cultivated Hydroponically Under Increasing Salinity](https://pmc.ncbi.nlm.nih.gov/articles/PMC12654821/).
[^pmc9818600]: [Supplemental C Addressed the pH Conundrum in Sustainable Marine Aquaponic Food Production Systems](https://pmc.ncbi.nlm.nih.gov/articles/PMC9818600/).
[^fmars_2021]: [Sustainable Marine Aquaponics: Effects of Shrimp to Plant Ratios and C/N Ratios](https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2021.771630/pdf).
[^pmc7914791]: [Physiological Adaptation to Water Salinity in Six Wild Halophytes Suitable for Mediterranean Agriculture](https://pmc.ncbi.nlm.nih.gov/articles/PMC7914791/).
[^pmc12662059]: [Microgreens: nutritional properties, health benefits, production techniques, and food safety risks](https://pmc.ncbi.nlm.nih.gov/articles/PMC12662059/).

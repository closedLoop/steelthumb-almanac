---
type: Procedure
title: "Harvest, Humidity-Pack, and Store Rambutan (Nephelium lappaceum)"
status: draft
license: MIT
sources:
  - id: uh_hilo_rambutan
    kind: extension-guide
    title: "UH Hilo PANR: Rambutan Flower Induction & Harvesting (Kawabata et al. 2007)"
    resource: https://hilo.hawaii.edu/panr/writing.php?id=167
  - id: icraf_rambutan
    kind: reference
    title: "ICRAF Agroforestree Database: Nephelium lappaceum Species Monograph"
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Nephelium_lappaceum.PDF
  - id: wur_rambutan_2008
    kind: study
    title: "WUR HORTIN-II Report: Quality of Rambutan — Pre- and Postharvest Physiology and MAP Storage (Knol et al. 2008)"
    resource: https://edepot.wur.nl/162888
  - id: ctahr_fn36
    kind: extension-guide
    title: "UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits (Paull et al. 2014)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
  - id: pmc_melatonin_2022
    kind: study
    title: "Exogenous Melatonin Delays Pericarp Browning and Modulates Phenolic Oxidation in Rambutan (2022)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9251426/
  - id: pmc_rambutan_2022
    kind: study
    title: "Metabolomic Basis of Cold vs Room-Temperature Postharvest Browning in Rambutan 'Baoyan-7' (2022)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8991860/
steelthumb:
  ontology_version: '0.2'
  relations:
    - predicate: applies_to
      target: /crops/rambutan.md
  claims:
    - id: harvest-rambutan-nonclimacteric-maturity
      kind: recommendation
      statement: "Harvest non-climacteric rambutan at 90 percent or full cultivar pericarp color break (16 to 28 days after initial color break; 16 to 20 weeks post-anthesis) combined with soluble-solids tasting, clipping clusters rather than pulling fruit from spinterns."
      quantity:
        property: days_after_color_break
        unit: d
        min: 16
        max: 28
        basis: "WUR HORTIN-II harvest maturity window post color-break matching UH-CTAHR 90% ripe harvest rule"
      evidence:
        - source_id: wur_rambutan_2008
          relation: supports
        - source_id: uh_hilo_rambutan
          relation: supports
        - source_id: ctahr_fn36
          relation: supports
        - source_id: icraf_rambutan
          relation: supports
    - id: harvest-rambutan-dip-and-quarantine-limits
      kind: recommendation
      statement: "Keep postharvest sanitation water dips strictly at or below 48 C for at most 1 minute because hotter treatments (>50 C) accelerate PPO/POD spintern browning, never apply sulfur dioxide to fresh produce in US commerce, and use 250 Gy USDA irradiation only where quarantine mandates."
      quantity:
        property: max_hot_water_dip_temp
        unit: C
        value: 48
        basis: "WUR HORTIN-II upper thermal ceiling (<=1 min) before enzymatic polyphenol oxidase browning surges above 50 C"
      evidence:
        - source_id: wur_rambutan_2008
          relation: supports
        - source_id: pmc_melatonin_2022
          relation: supports
    - id: harvest-rambutan-map-cold-chain
      kind: recommendation
      statement: "Transfer clipped fruit rapidly out of wind and sun into 10 to 15 C and 90 to 95 percent RH inside vented clamshells, 10-lb perforated plastic bags, or PVC/PVDC/LLDPE modified-atmosphere packs targeting 9 to 12 percent CO2 (16 to 20 days shelf life versus 4 to 6 days ambient), staying below 20 percent CO2 to prevent off-flavors and above 5 C to prevent chilling injury."
      quantity:
        property: map_target_co2
        unit: pct
        min: 9
        max: 12
        basis: "WUR HORTIN-II MAP headspace target extending rambutan quality to 16-20 days while preventing >20% CO2 fermentation"
      evidence:
        - source_id: wur_rambutan_2008
          relation: supports
        - source_id: ctahr_fn36
          relation: supports
        - source_id: pmc_rambutan_2022
          relation: qualifies
---

Harvest and spintern-preservation workflow for [Rambutan (*Nephelium lappaceum*)](../crops/rambutan.md).

## 1. Judge On-Tree Color Break & Sugar Maturity

<a id="harvest-rambutan-nonclimacteric-maturity"></a>Because rambutan is **non-climacteric**, immature picked fruit loses moisture without sweetening.[^wur_rambutan_2008]
- Track panicles `16–20 weeks` after full bloom (`105–115 d` from fruit set in SE Asia; `~18–20 wk` for `'Binjai'` in Hawaii) and `16–28 days` after initial pericarp color break.[^icraf_rambutan][^uh_hilo_rambutan][^wur_rambutan_2008]
- Wait for `90%` to full cultivar crimson/yellow-red pericarp coloration and taste random sample arils for soluble solids/acid balance before picking.[^ctahr_fn36][^wur_rambutan_2008]
- Clip panicle stems cleanly into shaded ventilated crates—do not pinch/crush fragile flexible spinterns or leave fruit exposed to drying wind in the field.[^wur_rambutan_2008]

## 2. Field Heat Removal, Safe Dips & Legal Compliance

<a id="harvest-rambutan-dip-and-quarantine-limits"></a>
- Because spinterns hold `50–70` non-closing stomata/`mm²`, keep harvested fruit shaded, wind-sheltered, and humid immediately after clipping; un-protected fruit turns brown in `2–4 days` and spoils within `4–6 days` at ambient temperature.[^wur_rambutan_2008]
- **Thermal ceiling for sanitation dips**: If using a warm-water surface clean/fungal rinse, stay strictly **`<=48 °C` for `<=1 min`** (`35 °C` experimental dips are gentler); temperatures `>50 °C` rupture cells and trigger severe PPO/POD spintern blackening.[^wur_rambutan_2008][^pmc_melatonin_2022]
- **Regulatory boundaries**: Sulfites (`SO2`) are **banned on fresh produce in the United States** (`1986` FDA rule); Hawaii commercial shipments to mainland US use **`250 Gy` USDA irradiation quarantine**.[^wur_rambutan_2008]

## 3. High-Humidity Modified-Atmosphere Storage

<a id="harvest-rambutan-map-cold-chain"></a>
- Pack cooled graded fruit into vented clamshells, perforated `10-lb` clear polyethylene bags, or sealed PVC/PVDC/LLDPE modified-atmosphere films engineered for **`9–12% CO2`** (`16–20 days` marketable life).[^ctahr_fn36][^wur_rambutan_2008]
- Never allow sealed packs to exceed **`>20% CO2`**, which triggers anaerobic off-flavors and darkening.[^wur_rambutan_2008]
- Hold commercial chambers at **`10–15 °C`** (`10 °C` CTAHR benchmark) and **`90–95% RH`**: WUR and CTAHR warn that `<5 °C` causes severe commercial chilling injury/pericarp browning, although controlled experimental metabolomics on cv. `'Baoyan-7'` have tested `5 °C` (`85% RH`) cold-room responses.[^wur_rambutan_2008][^ctahr_fn36][^pmc_rambutan_2022]

[^uh_hilo_rambutan]: [UH Hilo PANR: Rambutan Flower Induction & Harvesting](https://hilo.hawaii.edu/panr/writing.php?id=167)
[^icraf_rambutan]: [ICRAF Agroforestree Database: Nephelium lappaceum](https://apps.worldagroforestry.org/treedb/AFTPDFS/Nephelium_lappaceum.PDF)
[^wur_rambutan_2008]: [WUR HORTIN-II: Quality of Rambutan](https://edepot.wur.nl/162888)
[^ctahr_fn36]: [UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf)
[^pmc_melatonin_2022]: [Exogenous Melatonin Delays Pericarp Browning in Rambutan](https://pmc.ncbi.nlm.nih.gov/articles/PMC9251426/)
[^pmc_rambutan_2022]: [Metabolomic Basis of Cold vs Room-Temp Browning in Rambutan 'Baoyan-7'](https://pmc.ncbi.nlm.nih.gov/articles/PMC8991860/)

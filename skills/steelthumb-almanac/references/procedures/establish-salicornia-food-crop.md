---
type: Procedure
title: Establish Salicornia beds, salinity regimes, and daylength
description: Start ungraded annual Salicornia seed in cool low-salinity media, provide leaching drainage in sandy or hydroponic systems, ramp brackish irrigation after emergence, and manage daylength against early bolting.
status: draft
sources:
- id: pmc4268490
  title: 'Singh et al. (2014) — Salicornia as a crop plant in temperate regions: selection of genetically characterized ecotypes and optimization of their cultivation conditions'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4268490/
- id: pmc9033102
  title: 'Cárdenas-Pérez et al. (2022) — Salicornia europaea L. Functional Traits Indicate Its Optimum Growth'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9033102/
- id: pmc9572425
  title: 'Lyra et al. (2022) — Evaluation of Salicornia bigelovii Germplasm for Food Use in Egypt and the United Arab Emirates'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9572425/
- id: icba-salicornia
  title: ICBA — Salicornia Biosaline Agriculture
  resource: https://www.biosaline.org/projects/salicornia-biosaline-agriculture
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed-morphs-and-germination
    kind: recommendation
    statement: Sow ungraded dimorphic seeds (large and small seeds germinate similarly) under low-salinity moisture (0 to 100 mM NaCl) at spring-like temperatures around 20/10 °C day/night (or 15 °C constant); soil emergence (31 to 37%) lags far behind lab dishes, and seeds inhibited by 400 to 1000 mM salt remain viable and recover 87 to 100% when flushed with freshwater.
    quantity:
      property: germination_salinity_optimum
      min: 0
      max: 100
      unit: mM NaCl
    applicability:
      conditions: Seed-tray or direct-seeded establishment of temperate Salicornia spp.; mirrors higher 48-DAS field emergence at 6.6 dS/m (86–97%) versus 26 dS/m (35–60%) in S. bigelovii.
    evidence:
    - source_id: pmc4268490
      relation: supports
      locator: Results — Seed dimorphism, Recovery, & Table 7
    - source_id: pmc9572425
      relation: supports
      locator: Abstract & Section 2.2 (emergence at 6.6 vs 26 dS/m)
  - id: drainage-and-leaching
    kind: recommendation
    statement: Cultivate in coarse sandy soil or well-drained media with an active leaching fraction (around 30% extra irrigation volume at high water salinity) rather than undrained silt loam under point drippers, because omitting leaching in heavier soil doubled topsoil ECe to 28.2 dS/m even when water was only 6.6 dS/m.
    quantity:
      property: leaching_fraction
      value: 30
      unit: percent
    applicability:
      conditions: Ground beds, raised sand beds, and desert biosaline irrigation of S. bigelovii and temperate Salicornia.
    evidence:
    - source_id: pmc9572425
      relation: supports
      locator: Abstract & Section 2.1 (ICBA UAE vs Mubarak Valley Egypt)
    - source_id: icba-salicornia
      relation: supports
      locator: Agronomy & soil drainage overview
  - id: vegetative-salinity-band
    kind: recommendation
    statement: Once seedlings are established, supply moderate brackish salinity—100 mM NaCl to 257 mM artificial seawater in temperate S. dolichostachya/S. ramosissima beds or 200 to 400 mM NaCl in S. europaea trials—and avoid freshwater-only cultivation (which stunts stem-cortex cell inflation) or hypersaline brine above 513 to 800 mM.
    quantity:
      property: vegetative_salinity_band
      min: 100
      max: 400
      unit: mM NaCl
    applicability:
      conditions: Brackish bed or sand-pot cultivation; adjust lower within this range in hot dry greenhouses or fine soils where salt concentrates rapidly.
    evidence:
    - source_id: pmc4268490
      relation: supports
      locator: Results Table 8 & Table 9; Discussion
    - source_id: pmc9033102
      relation: supports
      locator: Results Section 2.1 & 2.2 (200–400 mM biomass & cortex cells)
  - id: photoperiod-bolt-control
    kind: recommendation
    statement: Keep daylength long during vegetative shoot production—roughly 14 h minimum in spring greenhouses and up to 18 h in winter chambers for northern temperate S. dolichostachya ecotypes, or at least 13.5 h for southern latitudes—to prevent premature flowering that turns shoots tough and terminal spikes seedy.
    quantity:
      property: minimum_vegetative_photoperiod
      min: 13.5
      max: 18
      unit: hours
    applicability:
      conditions: Off-season greenhouse cultivation, indoor lights, and winter/early-spring starts.
    evidence:
    - source_id: pmc4268490
      relation: supports
      locator: Results Table 7 text & Discussion (Critical day length)
  relations:
  - predicate: applies_to
    target: /crops/salicornia-food-crop.md
---

# Establish Salicornia beds, salinity regimes, and daylength

Establish [Salicornia food crop](../crops/salicornia-food-crop.md) beds by separating low-salinity germination from brackish vegetative feeding and building reliable vertical drainage so irrigation salts never crust the root zone.

## Seed germination and sowing

<a id="seed-morphs-and-germination"></a>
Sow ungraded dimorphic seeds (large and small seeds germinate similarly) under low-salinity moisture (0 to 100 mM NaCl) at spring-like temperatures around 20/10 °C day/night (or 15 °C constant); soil emergence (31 to 37%) lags far behind lab dishes, and seeds inhibited by 400 to 1000 mM salt remain viable and recover 87 to 100% when flushed with freshwater.[^pmc4268490] Field emergence of *S. bigelovii* at 48–49 days after sowing similarly drops from 86–97% under 6.6 dS/m water down to 35–60% under 26 dS/m water, favoring lighter initial salt exposure when establishing direct-seeded rows at 0.5 g/m² in 50 cm rows (20 cm plant spacing when thinned).[^pmc9572425]

## Substrate drainage and irrigation salinity

<a id="drainage-and-leaching"></a>
Cultivate in coarse sandy soil or well-drained media with an active leaching fraction (around 30% extra irrigation volume at high water salinity, paired with organic compost at 20 t/ha on pure sand) rather than undrained silt loam under point drippers, because omitting leaching in heavier soil doubled topsoil `ECe` to 28.2 dS/m even when water was only 6.6 dS/m.[^pmc9572425][^icba-salicornia]

<a id="vegetative-salinity-band"></a>
Once seedlings are established, supply moderate brackish salinity—100 mM NaCl to 257 mM artificial seawater in temperate *S. dolichostachya* and *S. ramosissima* beds[^pmc4268490] or 200 to 400 mM NaCl in *S. europaea* trials—and avoid freshwater-only cultivation (which stunts stem-cortex cell inflation and yields poorly) or hypersaline brine above 513 to 800 mM.[^pmc9033102]

## Daylength management

<a id="photoperiod-bolt-control"></a>
Keep daylength long during vegetative shoot production—roughly 14 h minimum in spring greenhouses and up to 18 h in winter chambers for northern temperate *S. dolichostachya* ecotypes, or at least 13.5 h for southern latitudes—to prevent premature flowering that turns shoots tough and terminal spikes seedy.[^pmc4268490]

[^pmc4268490]: [Singh et al. (2014) — Salicornia as a crop plant in temperate regions: selection of genetically characterized ecotypes and optimization of their cultivation conditions](https://pmc.ncbi.nlm.nih.gov/articles/PMC4268490/).
[^pmc9033102]: [Cárdenas-Pérez et al. (2022) — Salicornia europaea L. Functional Traits Indicate Its Optimum Growth](https://pmc.ncbi.nlm.nih.gov/articles/PMC9033102/).
[^pmc9572425]: [Lyra et al. (2022) — Evaluation of Salicornia bigelovii Germplasm for Food Use in Egypt and the United Arab Emirates](https://pmc.ncbi.nlm.nih.gov/articles/PMC9572425/).
[^icba-salicornia]: [ICBA — Salicornia Biosaline Agriculture](https://www.biosaline.org/projects/salicornia-biosaline-agriculture).

---
type: Guide
title: 'Roselle: select purpose, material and regional season'
description: Compare regional evidence before transferring a flowering calendar, irrigation interval or
  production system.
status: draft
sources:
- id: sudan-roselle-2013
  title: Interrelationships between Yield and its Components in some Roselle Genotypes — Ibrahim, Abdalla,
    Ibrahim and El Naim, 2013
  resource: https://pubs.sciepub.com/wjar/1/6/4/
- id: rutgers-roselle
  title: 'FS1298: Roselle Production and Marketing in New Jersey — Ayeni, Sanders, Rysanek and Melendez,
    October 2018'
  resource: https://njaes.rutgers.edu/fs1298/
- id: sare-roselle
  title: 'ONE11-151 final report: Impact of Production System and Cultivar on Yields of Roselle Leaves
    and Calyces — Richard VanVranken, Rutgers Cooperative Extension'
  resource: https://projects.sare.org/project-reports/one11-151/
- id: damazin-roselle-2025
  title: Response of Roselle and Soybean to inter-row spacing — Adlan et al., NJAS
    10(2), 2025
  resource: https://nvuj.nilevalley.edu.sd/index.php/Agr/article/download/242/454/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sudan-trial
    kind: descriptive
    statement: Ibrahim and colleagues studied sixteen roselle lines in heavy cracking clay at the University
      of Khartoum farm in the 1998/99 and 1999/00 seasons.
    applicability:
      conditions: Historical Sudan irrigated field experiment; not a current rainfed extension recommendation.
    evidence:
    - source_id: sudan-roselle-2013
      relation: supports
      locator: Section 2, Materials and Methods
    quantity:
      property: trial_line_count
      unit: line
      value: 16
      basis: Genetic materials in two seasons; not independent sites.
  - id: sudan-water
    kind: descriptive
    statement: The Sudan experiment used irrigation at average intervals of 12–14 days; the two seasons
      received eight and nine irrigations respectively.
    applicability:
      conditions: Historical Shambat heavy-clay trial; water volume unspecified.
    evidence:
    - source_id: sudan-roselle-2013
      relation: supports
      locator: Section 2, Materials and Methods
    quantity:
      property: trial_irrigation_interval
      unit: day
      min: 12
      max: 14
      basis: Observed experimental management, not a recommended schedule.
  - id: nj-late-types
    kind: descriptive
    statement: Rutgers reports that its Indian Red, African Red and African Green types flowered too late
      for mature fruit under New Jersey outdoor conditions.
    applicability:
      conditions: Rutgers 2018 New Jersey leaf-production guidance; H. sabdariffa food types only, excluding
        its H. cannabinus Indian Green branch.
    evidence:
    - source_id: rutgers-roselle
      relation: supports
      locator: Plant Characteristics
  - id: nj-earlier-material
    kind: descriptive
    statement: The SARE project reports outdoor calyx formation by late August or early September in southern
      New Jersey; its 2013 transplanted plots produced calyces but calyx yields were not measured.
    applicability:
      conditions: ONE11-151, Thai Red and Jamaica Cocktail trial context; no guaranteed calyx yield.
    evidence:
    - source_id: sare-roselle
      relation: supports
      locator: Project Information, Summary; Research, 2013 methods and results
  - id: wet-year
    kind: descriptive
    statement: The SARE report records that excessive 2011 rainfall was followed by root rots killing
      most plants in the plastic-mulched bed.
    applicability:
      conditions: Single demonstration-year observation; no universal causal mulch comparison.
    evidence:
    - source_id: sare-roselle
      relation: supports
      locator: Research results and discussion, 2011
  - id: damazin-layout
    kind: descriptive
    statement: Damazin rainfed trials in 2019–2020 compared 60/80 cm rows for sole and
      soybean-intercropped roselle.
    applicability:
      conditions: Damazin Research Farm, Sudan; cultivars unspecified.
    evidence:
    - source_id: damazin-roselle-2025
      relation: supports
      locator: Printed p. 79 / PDF p. 3, Materials and method
  - id: damazin-thinning
    kind: descriptive
    statement: Roselle hills 30 cm apart received 3–4 seeds, thinned to two plants two
      weeks after sowing.
    applicability:
      conditions: Damazin trial management; not a home-garden recommendation.
    evidence:
    - source_id: damazin-roselle-2025
      relation: supports
      locator: Printed p. 79 / PDF p. 3, Materials and method
---

# Roselle: select purpose, material and regional season

<a id="sudan-trial"></a>
Ibrahim and colleagues studied sixteen roselle lines in heavy cracking clay at the University of Khartoum farm in the 1998/99 and 1999/00 seasons.[^sudan-roselle-2013]

<a id="sudan-water"></a>
The Sudan experiment used irrigation at average intervals of 12–14 days; the two seasons received eight and nine irrigations respectively.[^sudan-roselle-2013]

<a id="nj-late-types"></a>
Rutgers reports that its Indian Red, African Red and African Green types flowered too late for mature fruit under New Jersey outdoor conditions.[^rutgers-roselle]

<a id="nj-earlier-material"></a>
The SARE project reports outdoor calyx formation by late August or early September in southern New Jersey; its 2013 transplanted plots produced calyces but calyx yields were not measured.[^sare-roselle]

<a id="wet-year"></a>
The SARE report records that excessive 2011 rainfall was followed by root rots killing most plants in the plastic-mulched bed.[^sare-roselle]

## How these sources change the decision

The Sudan experiment establishes that particular material was studied in an irrigated clay-soil setting. It does not validate transplanting its irrigation interval to rainfed Kordofan, a raised bed in Oakland, or a small pot. Its methods supply no transferable water volume. Its genetic correlations are not a home yield forecast or evidence that a pruning treatment causes higher yield. No cultivar ranking from its result tables is adopted.

The Rutgers and SARE flowering accounts concern different material and conditions; they do not justify either “all roselle needs a heated greenhouse in New Jersey” or “all roselle will mature outdoors there.” Resolve the exact seed source and local season. [Thai Red supplier reports](../cultivars/roselle-thai-red.md) provide further scoped leads, not a universal day-length threshold.

For the wet-year case, later seasons used different trial arrangements. The report found no significant season-total leaf/shoot yield difference between systems in 2012, while its 2014 whole-plant harvest comparison was confounded by woody stems in the weighed material and poor reseeding performance.[^sare-roselle] These limitations prevent treating its favorable summary as unconditional support for plastic mulch or counting all harvested biomass as edible leaves.


## Rainfed Blue Nile evidence

<a id="damazin-layout"></a>
Damazin rainfed trials in **2019–2020** compared **60/80 cm rows** for sole and soybean-intercropped roselle.[^damazin-roselle-2025]

<a id="damazin-thinning"></a>
Roselle hills **30 cm apart** received **3–4 seeds**, thinned to **two plants two weeks after sowing**.[^damazin-roselle-2025]

These are reported experimental operations, not a recommended winning layout. Confirm locally suitable seed, sowing depth, seasonal rain onset, soil inputs and harvest purpose before designing a home plot. Do not transfer the Shambat irrigation schedule to this rainfed setting, or presume that an intercrop benefits calyx production simply because it combines crops.

The [source audit](../sources/roselle-research.md#damazin-audit) retains reporting inconsistencies. No result-table ranking, area-scaled yield or resource-efficiency recommendation is adopted. Resolve the experimental design and result discrepancies with the authors and seek a complete local extension protocol before treating this as a growing route.

## Reach the appropriate task

- [Plant](../procedures/plant-roselle.md): choose the region/material branch, nursery or direct seed, and intended part.
- [Care](../procedures/care-for-roselle.md): investigate stage, water and assessed fertility before reacting to missing flowers.
- [Harvest](../procedures/harvest-roselle.md): distinguish edible leaves, fleshy sepals and mature seed.

Cold-climate calyx feasibility needs flowering and maturity observations before first damaging cold, plus an actual protected-production protocol if required. Greenhouse warming alone does not specify photoperiod, ventilation, irrigation or harvest. No hydroponic/aquaponic/aeroponic route is established by these soil trials. [Crop entry point](../crops/roselle.md) · [Source inspection](../sources/roselle-research.md).


[^sudan-roselle-2013]: [Interrelationships between Yield and its Components in some Roselle Genotypes — Ibrahim, Abdalla, Ibrahim and El Naim, 2013](https://pubs.sciepub.com/wjar/1/6/4/).
[^rutgers-roselle]: [FS1298: Roselle Production and Marketing in New Jersey — Ayeni, Sanders, Rysanek and Melendez, October 2018](https://njaes.rutgers.edu/fs1298/).
[^sare-roselle]: [ONE11-151 final report: Impact of Production System and Cultivar on Yields of Roselle Leaves and Calyces — Richard VanVranken, Rutgers Cooperative Extension](https://projects.sare.org/project-reports/one11-151/).

[^damazin-roselle-2025]: [Adlan et al., original full paper](https://nvuj.nilevalley.edu.sd/index.php/Agr/article/download/242/454/), printed p. 79.

For historical Sudanese seed names and food purposes, see [material context](roselle-sudan-material-and-food-context.md). These labels are not automatically the genetic lines used in the trials above.

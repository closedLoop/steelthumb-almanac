---
type: Procedure
title: 'Establish Pineapple: Propagule Curing, Acidic Mounds, and Planting'
description: 'How to prepare and cure pineapple crowns, slips, hapas, or suckers, amend coarse sharply drained acidic beds or containers, and set propagules without inducing basal heart rot.'
status: draft
sources:
- id: ctahr_fn7
  title: 'Pineapple Cultivation in Hawaii (UH-CTAHR F&N-7)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-7.pdf'
- id: ctahr_pd106
  title: 'Heart and Root Rots of Pineapple (UH-CTAHR PD-106)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-106.pdf'
- id: uf_pineapple
  title: 'Pineapple - UF/IFAS Gardening Solutions'
  resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/pineapple/'
- id: morton_pineapple
  title: 'Fruits of Warm Climates: Pineapple (Julia F. Morton)'
  resource: 'https://hort.purdue.edu/newcrop/morton/pineapple.html'
- id: tnau_pineapple
  title: 'Horticulture :: Fruits :: Pineapple (TNAU Agritech Portal)'
  resource: 'https://agritech.tnau.ac.in/horticulture/horti_fruits_pineapple.html'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/pineapple.md
  claims:
  - id: select-and-cure-propagules
    kind: recommendation
    statement: 'Remove sugary basal fruit flesh from crowns and strip lower leaves 2 to 3 cm up the stem to expose pre-formed root initials, then air-dry crowns, slips, hapas, or suckers in shaded dry airflow for 7 to 14 days (minimum 1 to 2 days in dry backyard setups) to callus wounds and prevent butt rot.'
    applicability:
      conditions: 'Warm humid or tropical planting sites prior to soil contact'
    quantity:
      property: curing_duration
      min: 7
      max: 14
      unit: d
    evidence:
    - source_id: ctahr_fn7
      relation: supports
      locator: 'Planting Material and Preparation (drying 1-2 weeks)'
    - source_id: uf_pineapple
      relation: qualifies
      locator: 'Planting and Care (1-2 day home drying minimum)'
  - id: build-acidic-drained-bed
    kind: recommendation
    statement: 'Site pineapples in full sun on porous sandy loam or 15-30 cm raised mounds/terraces with target pH 4.5 to 5.5 (using raised beds or 3 to 7 gallon containers where native soil stays wet or exceeds pH 7.0) to limit Pythium and Phytophthora zoospore infection.'
    applicability:
      conditions: 'Mineral soils or high-rainfall sites (>1,000 mm/yr)'
    quantity:
      property: container_volume
      min: 3
      max: 7
      unit: gal
    evidence:
    - source_id: ctahr_fn7
      relation: supports
      locator: 'Site Selection and Soil Preparation (pH 4.5-5.5, well-drained)'
    - source_id: ctahr_pd106
      relation: supports
      locator: 'Management Practices: Site selection and Cropping systems, pp. 5-6'
    - source_id: uf_pineapple
      relation: supports
      locator: 'Planting and Care (3-7 gallon pots)'
  - id: planting-depth-and-spacing
    kind: recommendation
    statement: 'Plant cured crowns about 5 cm (2 in) deep and larger slips or suckers (300-350 g) 9 to 10 cm (3.5-4 in) deep—keeping soil completely out of the central leaf whorl to prevent heart rot—spaced 30 cm within double rows (60 cm between paired rows, 90 cm between beds) or 1 to 3 ft (30-90 cm) in gardens.'
    applicability:
      conditions: 'Field double-row beds or home landscape'
    quantity:
      property: crown_planting_depth
      value: 5
      unit: cm
    evidence:
    - source_id: morton_pineapple
      relation: supports
      locator: 'Propagation and Planting (2 in crowns, 3.5-4 in slips/suckers)'
    - source_id: tnau_pineapple
      relation: supports
      locator: 'Spacing and Planting (300-350 g suckers/slips; 90/60/30 cm)'
    - source_id: ctahr_fn7
      relation: supports
      locator: 'Planting (avoiding soil inside apical heart)'
    - source_id: uf_pineapple
      relation: supports
      locator: 'Planting and Care (1-3 ft garden spacing)'
  - id: mulch-and-iron-nutrition
    kind: recommendation
    statement: 'Mulch beds to suppress weeds and conserve moisture without covering the lower leaf axils, water weekly only during prolonged dry spells, and apply balanced foliar zinc/iron sprays if alkaline soil induces chlorosis or crookneck twisting.'
    applicability:
      conditions: 'Post-establishment vegetative growth up to floral induction'
    evidence:
    - source_id: uf_pineapple
      relation: supports
      locator: 'Planting and Care (weekly sandy watering, mulch)'
    - source_id: tnau_pineapple
      relation: supports
      locator: 'Manures and fertilizers & Aftercultivation (Zn/Fe sprays)'
    - source_id: morton_pineapple
      relation: supports
      locator: 'Culture and Deficiencies (crookneck zinc disorder)'
---

# Establish Pineapple: Propagule Curing, Acidic Mounds, and Planting

This establishment procedure covers preparing and curing vegetative propagules, constructing sharp-drained acidic beds or containers, and planting [pineapple](../crops/pineapple.md) without trapping soil or free water inside the central leaf whorl.

## Step 1: Select, Trim, and Cure Propagules

1. <a id="select-and-cure-propagules"></a>Choose vigorous vegetative planting stock sorted by size so plants mature uniformly: **suckers** (fastest, 12–16 months to harvest), **hapas** or **slips** (~300–350 g, ~18 months), or fruit-top **crowns** (~18–24+ months)[^ctahr_fn7][^tnau_pineapple].
2. On market crowns, slice or twist away any remaining sugary fruit flesh cleanly so sugars do not fuel *Thielaviopsis* basal rot, and strip 2–3 cm of lower leaves to expose the brown pre-formed root initials[^ctahr_fn7][^uf_pineapple].
3. Lay trimmed crowns, slips, hapas, or suckers cut-end up or sideways in dry, shaded ventilation for **7 to 14 days** (at least **1 to 2 days** in dry, warm backyard settings) until cut tissue forms a dry callus before soil contact[^ctahr_fn7][^uf_pineapple]. Never plant propagules showing soft rot or dark water-soaked stem lesions[^ctahr_pd106].

## Step 2: Prepare Acidic, Sharp-Drained Mounds or Containers

1. <a id="build-acidic-drained-bed"></a>Pick a full-sun, frost-free site above 28 °F (-2.2 °C) where surface water drains rapidly; where rainfall is heavy or native loam compacts, form **15–30 cm raised beds or ridges** (or terrace slopes) because *Pythium* and *Phytophthora* zoospores require free soil water to swim to roots[^ctahr_pd106][^uf_pineapple].
2. Test soil pH ahead of planting and target **pH 4.5 to 5.5**, which sharply slows water-mold root rot and keeps iron soluble; avoid soils above pH 7.0 or limestone rockland without acidifying organic amendments and chelated iron/zinc care[^ctahr_fn7][^ctahr_pd106][^morton_pineapple].
3. For patios or cold-winter zones, fill **3 to 7 gallon containers** with coarse, fast-draining potting mix (larger containers support larger leaf rosettes and heavier fruit) and relocate indoors before temperatures fall below freezing[^uf_pineapple].

## Step 3: Set Depth, Keep the Heart Clean, and Manage Early Care

1. <a id="planting-depth-and-spacing"></a>Plant cured **crowns ~5 cm (2 in)** deep and heavier **slips or suckers ~9–10 cm (3.5–4 in)** deep (firm soil gently around the lower stem base, never mounding soil or mulch into the central growing heart, where trapped moisture and soil splash trigger *Phytophthora* heart rot)[^morton_pineapple][^ctahr_fn7][^ctahr_pd106].
2. Space double-row commercial beds at **90 cm between bed centers**, **60 cm between twin rows** (or ~38 cm in Hawai'i high-density beds), and **30 cm within rows** staggered diagonally; space backyard plants **30 to 90 cm (1 to 3 ft)** apart for safe access and airflow[^tnau_pineapple][^ctahr_fn7][^uf_pineapple].
3. <a id="mulch-and-iron-nutrition"></a>Keep surface mulch clear of the central rosette, water deeply about once a week only during prolonged dry spells (pineapples tolerate drought far better than wet feet), and correct early pale leaf striping or twisted central leaves with foliar **iron (Fe) and zinc (Zn)** sulfate sprays[^uf_pineapple][^tnau_pineapple][^morton_pineapple].

[^ctahr_fn7]: [Pineapple Cultivation in Hawaii (UH-CTAHR F&N-7)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-7.pdf)
[^ctahr_pd106]: [Heart and Root Rots of Pineapple (UH-CTAHR PD-106)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-106.pdf)
[^uf_pineapple]: [Pineapple - UF/IFAS Gardening Solutions](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/pineapple/)
[^morton_pineapple]: [Fruits of Warm Climates: Pineapple (Julia F. Morton)](https://hort.purdue.edu/newcrop/morton/pineapple.html)
[^tnau_pineapple]: [Horticulture :: Fruits :: Pineapple (TNAU Agritech Portal)](https://agritech.tnau.ac.in/horticulture/horti_fruits_pineapple.html)

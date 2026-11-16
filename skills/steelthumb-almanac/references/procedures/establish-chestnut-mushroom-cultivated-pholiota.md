---
type: Procedure
title: Establish and Colonize Chestnut Mushroom (Pholiota adiposa)
status: draft
sources:
  - id: lou_2025_pmc
    title: 'Lou et al. (2025) — Pholiota adiposa mycelial growth temperature, pH, and substrate sterilization'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12111476/
  - id: spore_genetics_chestnut
    title: 'Spore Genetics — Chestnut Mushroom Grain, Sawdust Block, and Cold-Shock Protocol'
    resource: https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/
  - id: outgrow_chestnut
    title: 'Out-Grow — Supplemented Hardwood Sawdust Block Protocol for Pholiota adiposa'
    resource: https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa
  - id: field_forest_pholiota
    title: 'Field & Forest Products — Outdoor Log & Sterilized Block Overview for Chestnut Mushrooms'
    resource: https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/
  - id: north_spore_chestnut
    title: 'North Spore — Chestnut Mushroom Outdoor Log Trenching & Block Establishment'
    resource: https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/chestnut-mushroom-cultivated-pholiota.md
  claims:
    - id: establish-pholiota-substrate
      kind: recommendation
      statement: >-
        Prepare indoor hardwood blocks with ~70% hardwood sawdust/pellets, 20%
        wheat bran, and 10% soy/cottonseed hulls plus gypsum hydrated to 60-65%
        moisture (pH ~6.0), pack in 0.2-micron filter-patch bags, and pressure-sterilize
        at 15 PSI (121 C) for 120-150 minutes before cooling completely overnight.
      quantity:
        property: substrate_sterilization_time
        min: 120
        max: 150
        unit: min
      evidence:
        - source_id: lou_2025_pmc
          relation: supports
          locator: '121 C for 2 h, pH 6.0 cottonseed/sawdust/bran mixture'
        - source_id: spore_genetics_chestnut
          relation: supports
          locator: '70/20/10 hardwood mix, 15 PSI for 2-2.5 h'
        - source_id: outgrow_chestnut
          relation: supports
          locator: '60-65% moisture squeeze test and full cooling'
    - id: establish-pholiota-colonization-maturation
      kind: recommendation
      statement: >-
        Inoculate cooled blocks with 10-15% grain spawn outdoors/home (or 2% in
        clean research labs), incubate sealed in dark/dim air at 23-25 C (73-77 F)
        for 4-6 weeks without breaking and shaking bulk blocks, and hold an
        additional 7-14 day maturation rest after external white-to-cream
        coverage.
      quantity:
        property: block_maturation_days
        min: 7
        max: 14
        unit: d
      evidence:
        - source_id: spore_genetics_chestnut
          relation: supports
          locator: '10-15% spawn rate, 73-77 F 4-6 wk + 7-14 d maturation, no bulk break-and-shake'
        - source_id: lou_2025_pmc
          relation: supports
          locator: '25 C mycelial optimum vs 35 C heat injury'
    - id: establish-pholiota-logs
      kind: recommendation
      statement: >-
        For outdoor wood production, inoculate freshly cut hardwood or two-needle
        pine bolts with plug or sawdust spawn via drill-and-fill or totem
        stacking, allow 6-12 months of shaded spawn run, and trench or bed bolts
        to roughly half their diameter in moist ground for fall fruiting.
      quantity:
        property: log_incubation_months
        min: 6
        max: 12
        unit: month
      evidence:
        - source_id: north_spore_chestnut
          relation: supports
          locator: '6-12 mo colonization then trenching half-diameter deep'
        - source_id: field_forest_pholiota
          relation: supports
          locator: 'Wide hardwood/2-needled pine host range, drill/fill or totem'
---

# Establish and Colonize Chestnut Mushroom (*Pholiota adiposa*)

This procedure covers substrate formulation, sterile inoculation, block maturation, and outdoor log setup for [cultivated chestnut mushroom (*Pholiota adiposa*)](../crops/chestnut-mushroom-cultivated-pholiota.md) (fungi fruiting bodies rather than true plants, unrelated to brown *Agaricus* cremini).

## 1. Formulate and pressure-sterilize indoor sawdust blocks

<a id="establish-pholiota-substrate"></a>Because *Pholiota adiposa* is slower than oyster mycelium, unsterilized supplemented wood quickly molds [^spore_genetics_chestnut]. Always pressure-sterilize indoor mixes:

- **Home & craft blend:** 70% non-aromatic hardwood sawdust or fuel pellets (oak, maple, mixed broadleaf; skip cedar/aromatic resinous chips indoors), 20% wheat bran, 10% soybean or cottonseed hulls, and ~1% gypsum hydrated to **60–65% moisture** (~pH 6.0; a firm handful holds shape with only 1–2 drops dripping) [^lou_2025_pmc] [^spore_genetics_chestnut] [^outgrow_chestnut].
- **Research cottonseed blend:** 60% cottonseed hulls, 18% hardwood sawdust, 15% wheat bran, 5% corn flour, 1% gypsum, and 1% lime at ~65% moisture [^spore_genetics_chestnut].
- **Sterilization:** Load 2–2.3 kg (~5 lb) per 0.2-micron filter-patch bag, seal above headspace, pressure-sterilize at **15 PSI (121 °C) for 120–150 minutes** (2–2.5 hours so dense centers reach sterility), let pressure vent naturally, and cool completely overnight [^lou_2025_pmc] [^spore_genetics_chestnut].

## 2. Spawn, colonize, and mature the block

<a id="establish-pholiota-colonization-maturation"></a>Inside a clean flow hood or still-air box:

1. Use 10–15% fully colonized rye/millet/wheat grain spawn by wet block weight in home runs (2% suits ultra-clean lab autoclaves) [^spore_genetics_chestnut]; do not over-wet grain jars/bags when initially injecting liquid culture (1–2 cc/qt jar or 2–4 cc/2 lb grain bag) [^spore_genetics_chestnut].
2. Mix kernels evenly throughout the cooled block, shape into an upright cylinder, re-seal cleanly, and incubate in dark/dim air at **23–25 °C (73–77 °F)** [^lou_2025_pmc] [^spore_genetics_chestnut]. Never allow incubation rooms to climb near 35 °C, which damages hyphal membranes and stalls primordia [^lou_2025_pmc].
3. **Do not break and shake fruiting blocks** once inoculated—disturbing bound blocks causes air voids, side-pinning, and delays [^spore_genetics_chestnut]. Expect slightly fine-to-cottony white-cream mycelium turning faintly yellow/amber in mature sections over **4–6 weeks** [^spore_genetics_chestnut].
4. Hold fully coated blocks sealed for an extra **7–14 days of maturation** so the center finishes digesting substrate before cold shock [^spore_genetics_chestnut].

## 3. Outdoor log drill-and-fill or totem option

<a id="establish-pholiota-logs"></a>Outdoors, *Pholiota* accepts both hardwoods and two-needle pines using plug or sawdust spawn via drill-and-fill bolts or stacked totem logs [^field_forest_pholiota]. Keep inoculated logs shaded and evenly moist for **6–12 months**, then trench bolts horizontally into soil to half their diameter before cool fall weather to boost hydration and fruiting [^north_spore_chestnut].

## Sources

[^lou_2025_pmc]: Lou et al. (2025), *PMC12111476* — [https://pmc.ncbi.nlm.nih.gov/articles/PMC12111476/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12111476/)
[^spore_genetics_chestnut]: Spore Genetics, *How to Cultivate Chestnut Mushrooms at Home* — [https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/](https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/)
[^outgrow_chestnut]: Out-Grow, *How to Grow Chestnut Mushrooms (Pholiota adiposa)* — [https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa](https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa)
[^field_forest_pholiota]: Field & Forest Products, *Edible Pholiota Mushrooms: Chestnut and Nameko* — [https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/](https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/)
[^north_spore_chestnut]: North Spore, *Species Spotlight: Chestnut Mushroom* — [https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut](https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut)

---
type: Procedure
title: "Establish, Thin, and Induce Flowering in Longan (Dimocarpus longan)"
status: draft
license: MIT
sources:
  - id: uf_fc49_longan
    kind: extension-guide
    title: "UF/IFAS Extension FC49: Longan Growing in the Florida Home Landscape (Crane et al. 2005)"
    resource: https://journals.flvc.org/edis/en/article/download/139385/144423
  - id: morton_longan
    kind: reference
    title: "Morton (1987) Fruits of Warm Climates: Longan (Dimocarpus longan)"
    resource: https://www.hort.purdue.edu/newcrop/morton/longan.html
  - id: fao_longan_prop
    kind: reference
    title: "FAO: Longan Production in Asia — Chapter 8.6: Propagation"
    resource: https://www.fao.org/4/X6908E/x6908e0a.htm
  - id: fao_longan_plant
    kind: reference
    title: "FAO: Longan Production in Asia — Chapter 8.7: Planting"
    resource: https://www.fao.org/4/X6908E/x6908e0b.htm
  - id: fao_longan_mgmt
    kind: reference
    title: "FAO: Longan Production in Asia — Chapter 8.8: Field Management"
    resource: https://www.fao.org/4/X6908E/x6908e0c.htm
  - id: ctahr_fn49
    kind: extension-guide
    title: "UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide (Love, Bowen, and Fleming 2017)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: fshs_tabora_2006
    kind: study
    title: "Tabora & Atienza (2006) Wedge Grafting of Tropical Fruit Trees at Different Maturity Stages"
    resource: https://journals.flvc.org/fshs/en/article/download/86066/82982/0
  - id: pmc_huang_kclo3
    kind: study
    title: "Physiological and molecular basis of potassium chlorate-induced flowering in longan (Huang et al. 2021)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8215610/
steelthumb:
  ontology_version: '0.2'
  relations:
    - predicate: applies_to
      target: /crops/longan.md
  claims:
    - id: establish-longan-airlayer-and-grafting
      kind: recommendation
      statement: "Propagate commercial longan during April to August by air-layering (marcotting) for 10 to 12 weeks until white roots fill the wrap, or by side-veneer/wedge/approach grafting onto same-cultivar seedlings where deep taproot anchorage or incompatibility avoidance ('Chuliang') is required."
      quantity:
        property: airlayer_rooting_duration
        unit: wk
        min: 10
        max: 12
        basis: "UF/IFAS FC49 Florida Apr-Aug marcot rooting window (2-4 months in Asian FAO production)"
      evidence:
        - source_id: uf_fc49_longan
          relation: supports
        - source_id: fao_longan_prop
          relation: supports
        - source_id: fshs_tabora_2006
          relation: supports
        - source_id: ctahr_fn49
          relation: supports
    - id: establish-longan-orchard-spacing
      kind: recommendation
      statement: "Space standard longan trees 6.7 to 7.6 m from home structures or other trees (6x6 m to 12x12 m in standard orchards, up to 1,500 to 1,800 trees/ha for pruned dwarf 'Shixia' plantings) in weathered 60x60x60 cm holes above standing water tables."
      quantity:
        property: home_tree_spacing
        unit: m
        min: 6.7
        max: 7.6
        basis: "UF/IFAS FC49 home landscape minimum clearance from buildings, wires, and other trees"
      evidence:
        - source_id: uf_fc49_longan
          relation: supports
        - source_id: fao_longan_plant
          relation: supports
    - id: establish-longan-nitrogen-cutoff-and-chelation
      kind: recommendation
      statement: "Apply granular fertilizer through spring and summer only, cease nitrogen after August in subtropical blocks so shoots enter winter chill dormant, and supplement South Florida calcareous soils with June to September chelated iron drenches plus foliar Mn/Zn/B/Mo/Mg."
      evidence:
        - source_id: uf_fc49_longan
          relation: supports
    - id: establish-longan-kclo3-timing-threshold
      kind: recommendation
      statement: "If applying potassium chlorate (KClO3) for tropical or off-season floral induction, treat only when terminal shoot leaves are mature dark green and exceed 60 days old, maintain slightly moist soil for 15 days after soil drenching, and halt pruning or fertilization until bloom."
      quantity:
        property: min_flush_leaf_age_kclo3
        unit: d
        value: 60
        basis: "Huang et al. (2021) minimum terminal leaf maturity for high-efficiency KClO3 induction without flush failure"
      evidence:
        - source_id: pmc_huang_kclo3
          relation: supports
        - source_id: fao_longan_mgmt
          relation: supports
    - id: establish-longan-panicle-fruit-thinning
      kind: recommendation
      statement: "Thin heavy-setting longan panicles—especially 'Kohala' and 'Diamond River' clusters exceeding 150 fruit—by removing the distal 1/2 to 2/3 of each fruit cluster when berries reach 6 to 12 mm diameter, and top mature trees post-harvest at 3.1 to 4.6 m."
      quantity:
        property: thinning_fruit_diameter
        unit: mm
        min: 6
        max: 12
        basis: "UF/IFAS FC49 pea-stage thinning window for 1/2-2/3 distal panicle removal"
      evidence:
        - source_id: uf_fc49_longan
          relation: supports
        - source_id: fao_longan_mgmt
          relation: supports
---

Establishment and canopy management for [Longan (*Dimocarpus longan*)](../crops/longan.md).

## 1. Propagate Clonal Air-Layers or Grafted Rootstocks

<a id="establish-longan-airlayer-and-grafting"></a>Do not plant seedling trees for fruit orchards—they delay bearing `6–8 years` and segregate unpredictably; sow fresh seeds (`<=2 cm` deep within days of extraction) *only* for rootstock liners.[^morton_longan][^fao_longan_prop]

- **Air-layering (marcotting)**: During `April–August`, girdle a `1.3–2.5 cm` wide bark ring down to clean cambium on a `1.3–2.5 cm` hardwood shoot, wait or treat with IBA, wrap in moist sphagnum peat sealed inside heavy polyethylene/foil, and sever after `10–12 weeks` (`2–4 mo` in Asia; `80–90%` strike) once white roots turn tan-brown.[^uf_fc49_longan][^fao_longan_prop] Pot into shade, mist until hardened through 1–2 flushes, and stake against windthrow since marcots lack a taproot.[^fao_longan_prop][^ctahr_fn49]
- **Grafting for anchor & compatibility**: When wind anchorage or rootstock uniformity is needed, use `8 mm` side-veneer, cleft, approach, or patch-budding onto same-cultivar seedling rootstocks (`85%` in Asian patch budding; `100%` wedge-grafting success on 3rd-flush Hawaii seedlings).[^uf_fc49_longan][^fao_longan_prop][^fshs_tabora_2006] Avoid grafting `'Chuliang'` onto unrelated rootstocks (`36%` incompatibility).[^fao_longan_prop]

## 2. Site Preparation & Planting

<a id="establish-longan-orchard-spacing"></a>Dig `60×60×60 cm` pits `>=2 weeks` before planting in Asia (`3–4×` rootball diameter without fertilizer in bottom in Florida) in full sun outside flood-prone lows, spacing `6.7–7.6 m` from buildings in home gardens or `6×6 m` to `12×12 m` in standard orchards (`1,500–1,800 trees/ha` only for intensively pruned dwarf `'Shixia'`).[^uf_fc49_longan][^fao_longan_plant] Set the rootball slightly above surrounding grade (`<=` pot surface soil depth), backfill firmly without fertilizing the hole, water immediately, and lay organic mulch `20–30 cm` clear of the trunk.[^uf_fc49_longan][^fao_longan_plant]

## 3. Structural Pruning, Nutrition & Floral Induction

- **Young canopy & height cap**: Head young trees around `1.2 m` to build `3–4` wide scaffolds (`24–32` fruiting sub-branches); strip any flower panicles during years `1–4` in high-density Asian plantings so frame growth completes before fruiting.[^fao_longan_mgmt] After harvest on bearing trees, remove dead/crossing twigs and maintain home trees at `3.1–4.6 m` (`10–15 ft`) by selective heading cuts.[^uf_fc49_longan][^fao_longan_mgmt]
- <a id="establish-longan-nitrogen-cutoff-and-chelation"></a>**Subtropical fertilization cutoff**: Wait until first post-plant new growth begins, apply light NPK+Mg splits (`4–6` times yr 1 -> `2–3` times mature), and **cease nitrogen after August** in cool-winter subtropics so fall flushes mature quiescent prior to `<15 °C` winter induction.[^uf_fc49_longan] On high-pH limestone (`pH >7`), apply soil-drench chelated `Fe-EDDHA` (`Jun–Sep`) plus foliar `Mn/Zn/B/Mo/Mg` (`Apr–Sep`).[^uf_fc49_longan]
- <a id="establish-longan-kclo3-timing-threshold"></a>**Tropical / off-season $KClO_3$ protocol**: Where winter chill is insufficient, treat trees with potassium chlorate **only after terminal leaves exceed `60 days` of age** and turn deep glossy green (immature flushes fail and burn).[^pmc_huang_kclo3] Use cultivar-calibrated rates—`8 g/m²` canopy area for `'Daw'` vs `1–4 g/m²` for `'Chompoo'` (`0.5–2 kg/tree` in a `15–20 cm` circular drip-line trench or `0.5–3 g/L` foliar spray), keep soil slightly moist for `15 days` post-application, and pause all pruning/fertilizing until panicles emerge.[^fao_longan_mgmt][^pmc_huang_kclo3] Overdosing triggers oxidative leaf chlorosis and abscission.[^pmc_huang_kclo3]

## 4. Panicle & Berry Thinning (Prevent Small Fruit & Limb Split)

<a id="establish-longan-panicle-fruit-thinning"></a>Left unthinned, heavy-bearing cultivars such as `'Kohala'` and `'Diamond River'` pack `>150` fruit per panicle, yielding marble-sized sour fruit, snapping scaffolds, and deepening alternate bearing.[^uf_fc49_longan][^fao_longan_mgmt]
- In high-set Asian practice, thin `~40%` of emerging flower spikes at `10–12 cm` length and `~30%` of young fruitlets at pea stage (`12–15 mm`).[^fao_longan_mgmt]
- Under Florida extension protocol, once berries reach `6–12 mm`, snip off the **distal `1/2–2/3` of heavy panicles** so remaining fruit size above `>=32 mm`.[^uf_fc49_longan]

[^uf_fc49_longan]: [UF/IFAS Extension FC49: Longan Growing in the Florida Home Landscape](https://journals.flvc.org/edis/en/article/download/139385/144423)
[^morton_longan]: [Morton (1987) Fruits of Warm Climates: Longan](https://www.hort.purdue.edu/newcrop/morton/longan.html)
[^fao_longan_prop]: [FAO Longan Production in Asia — Ch. 8.6 Propagation](https://www.fao.org/4/X6908E/x6908e0a.htm)
[^fao_longan_plant]: [FAO Longan Production in Asia — Ch. 8.7 Planting](https://www.fao.org/4/X6908E/x6908e0b.htm)
[^fao_longan_mgmt]: [FAO Longan Production in Asia — Ch. 8.8 Field Management](https://www.fao.org/4/X6908E/x6908e0c.htm)
[^ctahr_fn49]: [UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf)
[^fshs_tabora_2006]: [Tabora & Atienza (2006) Wedge Grafting of Tropical Fruit Trees](https://journals.flvc.org/fshs/en/article/download/86066/82982/0)
[^pmc_huang_kclo3]: [Huang et al. (2021) KClO3-Induced Flowering in Longan](https://pmc.ncbi.nlm.nih.gov/articles/PMC8215610/)

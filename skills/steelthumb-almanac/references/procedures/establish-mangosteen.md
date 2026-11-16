---
type: Procedure
title: "Propagate, Shade, and Establish Mangosteen (Garcinia mangostana)"
status: draft
license: MIT
sources:
  - id: morton_mangosteen
    kind: reference
    title: "Morton (1987) Fruits of Warm Climates: Mangosteen (Garcinia mangostana)"
    resource: https://www.hort.purdue.edu/newcrop/morton/mangosteen.html
  - id: icraf_mangosteen
    kind: reference
    title: "ICRAF Agroforestree Database: Garcinia mangostana Species Monograph"
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Garcinia_mangostana.PDF
  - id: ecocrop_mangosteen
    kind: dataset
    title: "FAO EcoCrop Monograph: Garcinia mangostana (Crop ID 1122)"
    resource: https://ecocrop.apps.fao.org/ecocrop/srv/en/cropView?id=1122
  - id: fshs_campbell_1966
    kind: study
    title: "Growing the Mangosteen in Southern Florida (Campbell 1966, Proc. Fla. State Hort. Soc.)"
    resource: https://journals.flvc.org/fshs/en/article/download/100453/96408/0
  - id: ctahr_fn49
    kind: extension-guide
    title: "UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide (Love, Bowen, and Fleming 2017)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: fshs_tabora_2006
    kind: study
    title: "Tabora & Atienza (2006) Wedge Grafting of Tropical Fruit Trees"
    resource: https://journals.flvc.org/fshs/en/article/download/86066/82982/0
  - id: pmc_seed_2018
    kind: study
    title: "Recalcitrant Seed Development and Desiccation Sensitivity in Garcinia mangostana (2018)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6199813/
  - id: pmc_tfd_2019
    kind: study
    title: "Translucent Flesh Disorder Associated with Water Fluctuation and Calcium/Boron Nutrition in Mangosteen (Matra et al. 2019)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6641209/
steelthumb:
  ontology_version: '0.2'
  relations:
    - predicate: applies_to
      target: /crops/mangosteen.md
  claims:
    - id: establish-mangosteen-seed-and-grafting
      kind: recommendation
      statement: "Select plump (>1 g) apomictic seeds, pre-soak 24 hours, and sow within 5 days of extraction (storing at most 1 to 3 months in damp charcoal/peat at 20 C and never at 10 C); alternatively wedge-graft onto third-flush seedlings or approach-graft onto Garcinia xanthochymus while retaining dual root systems on marginal soils."
      quantity:
        property: seed_presoak_duration
        unit: h
        value: 24
        basis: "Morton (1987) 24-hour water soak accelerating germination (20-43 days) in fresh plump apomictic seeds"
      evidence:
        - source_id: morton_mangosteen
          relation: supports
        - source_id: pmc_seed_2018
          relation: supports
        - source_id: ctahr_fn49
          relation: supports
        - source_id: fshs_tabora_2006
          relation: supports
        - source_id: fshs_campbell_1966
          relation: supports
    - id: establish-mangosteen-taproot-pit-and-shade
      kind: recommendation
      statement: "Transplant potted seedlings intact before they exceed 60 cm height (~2 years to reach 30 cm) into pre-weathered 1.2x1.2x1.3 m organic-enriched pits spaced 10.7 to 12 m apart, shelter permanently from wind, and maintain partial overhead shade for 3 to 5 years."
      quantity:
        property: max_transplant_height
        unit: cm
        value: 60
        basis: "Morton (1987) and ICRAF upper seedling height ceiling (2 ft) before delicate taproot disturbance causes lethal shock"
      evidence:
        - source_id: morton_mangosteen
          relation: supports
        - source_id: icraf_mangosteen
          relation: supports
        - source_id: ecocrop_mangosteen
          relation: supports
    - id: establish-mangosteen-nutrition-and-water
      kind: recommendation
      statement: "Mulch up to 40 cm thick clear of the trunk, feed juvenile and bearing trees with dilute organic fertilizers rather than high-salt synthetic chemicals, maintain steady soil moisture during fruit development (avoiding dry-then-flood shocks 7 to 9 weeks post-bloom), and apply foliar Ca and B sprays to lower translucent flesh disorder."
      quantity:
        property: organic_mulch_depth
        unit: cm
        value: 40
        basis: "Morton (1987) heavy orchard grass/organic mulch depth protecting shallow root systems and soil moisture"
      evidence:
        - source_id: morton_mangosteen
          relation: supports
        - source_id: fshs_campbell_1966
          relation: supports
        - source_id: pmc_tfd_2019
          relation: supports
---

Nursery propagation, early shading, rootstock grafting, and irrigation management for [Mangosteen (*Garcinia mangostana*)](../crops/mangosteen.md).

## 1. Handle Apomictic Recalcitrant Seeds & Rootstocks

<a id="establish-mangosteen-seed-and-grafting"></a>Because cultivated mangosteen sets true-to-type clonal embryos apomictically, large plump seeds (`>1 g`) remain the standard clonal propagule alongside specialty grafting.[^ctahr_fn49][^morton_mangosteen]
- **Urgent seed sowing**: Clean only large heavy seeds (`>1 g`), soak `24 hours` in clean water, and sow immediately (`<=5 days` dry extraction limit; expect emergence in `20–43 days`).[^morton_mangosteen] If shipping scion seeds, leave whole inside ripe fruit (`3–5 wk`) or pack in moist peat/charcoal strictly around **`20 °C`** (`1–3 mo` limit)—**never refrigerate seed at `<=10 °C`** or viability collapses.[^morton_mangosteen][^pmc_seed_2018]
- **Container depth & specialty grafting**: Sow directly into deep shaded nursery pots (`1:1` peat-sand or rich acidic organic mix) because taproots elongate downward with scant lateral hairs.[^morton_mangosteen][^fshs_campbell_1966] Where speed or soil resilience is needed, use `100%`-take third-flush wedge grafting onto *G. mangostana* stocks, or **approach-graft onto *Garcinia xanthochymus* (*G. tinctoria*)** maintaining both root systems (`G. xanthochymus` + original scion root) on sandy or marginal soils per Campbell (1966).[^fshs_tabora_2006][^fshs_campbell_1966]

## 2. Weathered Planting Pits, `<=60 cm` Ceiling & `3–5 yr` Shade

<a id="establish-mangosteen-taproot-pit-and-shade"></a>
- Select wind-sheltered, well-drained acidic soil (`>=1.8 m` drained depth, free of salt, limestone, and stagnant water).[^morton_mangosteen][^ecocrop_mangosteen]
- Excavate `1.2×1.2×1.3 m` pits spaced **`10.7–12 m`** apart (`35–40 ft`), blend topsoil with `45–90 kg` composted manure + organic amendment, and let pits weather at least `1 month` before planting.[^morton_mangosteen]
- Transplant trees with **100% intact soil balls before stems exceed `60 cm` (`2 ft`) height** (`~2 years` in pots to hit `30 cm`); older bare-rooted or rootbound stock rarely recovers.[^morton_mangosteen][^icraf_mangosteen]
- Erect **partial shade** (woven palm fronds, shade frames, or interplanted bananas) over every young plant for the first **`3–5 years`** alongside living windbreaks.[^morton_mangosteen][^icraf_mangosteen][^ecocrop_mangosteen]

## 3. Low-Salt Feeding, Deep Mulch & Steady Moisture

<a id="establish-mangosteen-nutrition-and-water"></a>
- **Organic, low-salt nutrition**: Maintain organic mulch (up to `40 cm` deep kept clear of the bark collar) and avoid soluble high-salt chemical fertilizers on young roots; use slow-release organic feeds and foliar `Ca + B` sprays where TFD (*nue-kaew*) appears.[^morton_mangosteen][^fshs_campbell_1966][^pmc_tfd_2019]
- **Gentle dry trigger, zero flood-drought swings**: Once trees reach bearing maturity (`8–15 yr`, sometimes `5–8 yr` in hot wet tropics or `up to 20 yr` on cool margins), allow only a brief light dry rest to cue bloom, then resume steady even moisture (`~7–9 wk` post-bloom moisture spikes burst aril cells into TFD and gamboge oozing).[^morton_mangosteen][^ecocrop_mangosteen][^pmc_tfd_2019]

[^morton_mangosteen]: [Morton (1987) Fruits of Warm Climates: Mangosteen](https://www.hort.purdue.edu/newcrop/morton/mangosteen.html)
[^icraf_mangosteen]: [ICRAF Agroforestree Database: Garcinia mangostana](https://apps.worldagroforestry.org/treedb/AFTPDFS/Garcinia_mangostana.PDF)
[^ecocrop_mangosteen]: [FAO EcoCrop: Garcinia mangostana](https://ecocrop.apps.fao.org/ecocrop/srv/en/cropView?id=1122)
[^fshs_campbell_1966]: [Campbell (1966) Growing the Mangosteen in Southern Florida](https://journals.flvc.org/fshs/en/article/download/100453/96408/0)
[^ctahr_fn49]: [UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf)
[^fshs_tabora_2006]: [Tabora & Atienza (2006) Wedge Grafting of Tropical Fruit Trees](https://journals.flvc.org/fshs/en/article/download/86066/82982/0)
[^pmc_seed_2018]: [Recalcitrant Seed Development in Garcinia mangostana](https://pmc.ncbi.nlm.nih.gov/articles/PMC6199813/)
[^pmc_tfd_2019]: [Matra et al. (2019) Water Regime & Ca/B in Mangosteen Translucent Flesh Disorder](https://pmc.ncbi.nlm.nih.gov/articles/PMC6641209/)

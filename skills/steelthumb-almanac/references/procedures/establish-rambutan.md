---
type: Procedure
title: "Propagate, Establish, Prune, and Water-Induce Rambutan (Nephelium lappaceum)"
status: draft
license: MIT
sources:
  - id: morton_rambutan
    kind: reference
    title: "Morton (1987) Fruits of Warm Climates: Rambutan (Nephelium lappaceum)"
    resource: https://www.hort.purdue.edu/newcrop/morton/rambutan.html
  - id: icraf_rambutan
    kind: reference
    title: "ICRAF Agroforestree Database: Nephelium lappaceum Species Monograph"
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Nephelium_lappaceum.PDF
  - id: uh_hilo_rambutan
    kind: extension-guide
    title: "UH Hilo PANR: Rambutan Flower Induction & Harvesting (Kawabata et al. 2007)"
    resource: https://hilo.hawaii.edu/panr/writing.php?id=167
  - id: ctahr_fn49
    kind: extension-guide
    title: "UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide (Love et al. 2017)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: fshs_tabora_2006
    kind: study
    title: "Tabora & Atienza (2006) Wedge Grafting of Tropical Fruit Trees"
    resource: https://journals.flvc.org/fshs/en/article/download/86066/82982/0
  - id: ctahr_pd86
    kind: extension-guide
    title: "UH-CTAHR PD-86: Corky Bark Disease of Rambutan (Combs et al. 2012)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-86.pdf
steelthumb:
  ontology_version: '0.2'
  relations:
    - predicate: applies_to
      target: /crops/rambutan.md
  claims:
    - id: establish-rambutan-budding-grafting
      kind: recommendation
      statement: "Multiply rambutan clones via patch budding (82 to 83.6 percent take, fruiting in 2.5 to 3 years) or wedge grafting onto 8-to-9-month third-flush seedling rootstocks (85 to 95 percent success) sown immediately from washed fresh seed (never dried below 36 percent moisture), rather than marcotting."
      quantity:
        property: wedge_graft_rootstock_age
        unit: mo
        min: 8
        max: 9
        basis: "Tabora & Atienza (2006) third-flush seedling age yielding 85-95% rambutan wedge-graft take"
      evidence:
        - source_id: morton_rambutan
          relation: supports
        - source_id: icraf_rambutan
          relation: supports
        - source_id: ctahr_fn49
          relation: supports
        - source_id: fshs_tabora_2006
          relation: supports
    - id: establish-rambutan-layout-and-wind-orientation
      kind: recommendation
      statement: "Space grafted orchard trees 10 to 13 m apart on acidic (pH 5.0 to 6.5) well-drained ground, orient rows parallel to prevailing winds to speed bark drying against Dolabra canker, never intercrop with lychee or pulasan, and prohibit glyphosate near the canopy drip line."
      quantity:
        property: orchard_tree_spacing
        unit: m
        min: 10
        max: 13
        basis: "Morton (10-12 m) and ICRAF (10-13 m) mature grafted rambutan canopy spacing"
      evidence:
        - source_id: morton_rambutan
          relation: supports
        - source_id: icraf_rambutan
          relation: supports
        - source_id: ctahr_pd86
          relation: supports
    - id: establish-rambutan-prune-and-stress-induce
      kind: recommendation
      statement: "Head back fruited terminal twigs immediately after harvest to promote new shoots for the next cycle, prune only during dry weather using 10 percent bleach tool sanitation, and induce uniform panicles on mature flushes via 2 to 4 weeks of water stress (until leaf margins curl) ended by a 10 mm irrigation pulse."
      quantity:
        property: induction_dry_stress_window
        unit: wk
        min: 2
        max: 4
        basis: "UH Hilo water-deficit window preceding 10 mm irrigation break for uniform rambutan panicles"
      evidence:
        - source_id: icraf_rambutan
          relation: supports
        - source_id: uh_hilo_rambutan
          relation: supports
        - source_id: ctahr_pd86
          relation: supports
---

Propagation, establishment, canopy training, and floral-induction irrigation for [Rambutan (*Nephelium lappaceum*)](../crops/rambutan.md).

## 1. Raise Rootstocks Immediately & Graft or Bud Clones

<a id="establish-rambutan-budding-grafting"></a>Because air-layered rambutan often dies during nursery potting and unbudded seedlings segregate to `~67%` male trees, graft or patch-bud named hermaphroditic clones onto fresh-seed rootstocks.[^morton_rambutan][^ctahr_fn49]

- **Sow recalcitrant seed within 2 days**: Wash cleaned seeds free of aril and sow promptly in shaded nursery beds (`36%` moisture fresh seeds drop to `50–65%` viability in `1 week` and `0%` after `8 h` sun or `13%` desiccation).[^morton_rambutan][^icraf_rambutan]
- **Wedge graft or patch bud**: Forkert/patch bud selected scions (`82–83.6%` take, bearing in `2.5–3 yr`) or wedge graft onto vigorous `8–9 month` third-flush rootstocks (`85–95%` success when scion wood and stock maturity match).[^morton_rambutan][^fshs_tabora_2006] Pair `100%`-female `'Seematjan'` blocks with `1` male tree per `15–20` female trees; single-block plantings suit `'Maharlika'` or `'Seenjonja'`.[^morton_rambutan]

## 2. Site Preparation, Spacing & Weed Safety

<a id="establish-rambutan-layout-and-wind-orientation"></a>
- Plant in deep, well-drained acid loam (`pH 5.0–6.5`) in humid frost-free (`>22 °C` mean) districts with permanent wind shelter nearby.[^icraf_rambutan][^uh_hilo_rambutan]
- Space final canopies **`10–13 m` apart** (`10–12 m` classic range) and orient orchard rows **parallel to prevailing breezes** so wet bark dries fast and resists *Dolabra nepheliae* corky bark.[^morton_rambutan][^icraf_rambutan][^ctahr_pd86]
- **Never intercrop rambutan with lychee or pulasan** (alternate *Dolabra* hosts).[^ctahr_pd86]
- Provide early temporary shade for newly set transplants, maintain thick mulch pulled clear of the root flare, and **prohibit glyphosate sprays anywhere near the drip line** because shallow rambutan roots suffer severe uptake toxicity.[^icraf_rambutan]

## 3. Canopy Training, Tool Sanitation & Moisture-Stress Induction

<a id="establish-rambutan-prune-and-stress-induce"></a>
- **Open-center & post-harvest tipping**: Train young trees to a low open-center framework; immediately after picking each crop, prune dead/crossing wood and head back fruited terminal twigs so they push `~4` new shoots (roughly `22%` flower the following cycle).[^icraf_rambutan]
- **Disease-safe pruning**: Prune strictly during dry weather, disinfest shears and saws with **`10%` household bleach** between trees, and favor tolerant clones (`'Gula Batu'`) in *Dolabra*-endemic wet zones.[^ctahr_pd86]
- **Water-stress panicle induction**: Once post-harvest terminal flushes fully mature and harden in deep green, withhold irrigation for **`2–4 weeks` until leaf margins slightly curl**, then deliver a single **`10 mm` irrigation break** to synchronize uniform inflorescence emergence.[^uh_hilo_rambutan] Resume regular moisture once panicles and fruit set develop.[^uh_hilo_rambutan]

[^morton_rambutan]: [Morton (1987) Fruits of Warm Climates: Rambutan](https://www.hort.purdue.edu/newcrop/morton/rambutan.html)
[^icraf_rambutan]: [ICRAF Agroforestree Database: Nephelium lappaceum](https://apps.worldagroforestry.org/treedb/AFTPDFS/Nephelium_lappaceum.PDF)
[^uh_hilo_rambutan]: [UH Hilo PANR: Rambutan Flower Induction & Harvesting](https://hilo.hawaii.edu/panr/writing.php?id=167)
[^ctahr_fn49]: [UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf)
[^fshs_tabora_2006]: [Tabora & Atienza (2006) Wedge Grafting of Tropical Fruit Trees](https://journals.flvc.org/fshs/en/article/download/86066/82982/0)
[^ctahr_pd86]: [UH-CTAHR PD-86: Corky Bark Disease of Rambutan](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-86.pdf)

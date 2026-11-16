---
type: Procedure
title: 'Harvest, diagnose, dry, and roast yaupon holly'
description: Inspect yaupon foliar pests vs. drought stress, cap canopy harvest at one-third, compare year-round leaf picking against spring biochemical peaks, exclude 100% of poisonous berries, and air-dry green or roast roasted tea leaves.
status: draft
sources:
- id: usda-pg-yaupon
  title: USDA-NRCS Plant Guide — Yaupon (Ilex vomitoria Ait.)
  resource: https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_ilvo.pdf
- id: ncsu-yaupon
  title: NC State Extension Gardener Plant Toolbox — Ilex vomitoria
  resource: https://plants.ces.ncsu.edu/plants/ilex-vomitoria/
- id: uf-yaupon-tea
  title: UF/IFAS Gardening Solutions — Yaupon Holly Tea
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/yaupon-holly-tea/
- id: uf-eny2054
  title: UF/IFAS EDIS ENY-2054 — Yaupon Holly Culture and Pest Management for Tea Production and Ornamental Use
  resource: https://journals.flvc.org/edis/en/article/download/121727/127435
- id: clemson-holly
  title: Clemson HGIC 2055 — Holly Diseases and Insect Pests in South Carolina
  resource: https://hgic.clemson.edu/factsheet/holly-diseases-insect-pests/
- id: sha-2025-yaupon
  title: Sha et al. (2025) — Seasonal variation of active ingredients and nutrients in Ilex vomitoria
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12251768/
- id: biorxiv-2025-yaupon
  title: bioRxiv preprint (2025) — Leaf stage and roasting shape methylxanthine levels, chlorogenic acid, and overall metabolic profile of Ilex vomitoria leaf extracts
  resource: https://www.biorxiv.org/content/10.1101/2025.09.29.679294v1.full
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: investigate
    kind: recommendation
    statement: Distinguish drought injury (stiff, dull, browning dropping foliage) from spring leaf galls formed by yaupon psyllid (Gyropsylla ilecis, Feb–Mar oviposition), winding blotch tunnels of holly leafminer (Phytomyza vomitoriae), spring/fall southern red mite bronzing confirmed by shaking twigs over white paper, black tar spot (Macroderma curtisii) fallen-leaf carryover, or root-knot/stunt/ring nematodes—noting yaupon tolerates Phytophthora and black root rot (Thielaviopsis basicola) unlike Japanese holly.
    applicability:
      conditions: Pre-harvest inspection on tea-producing and landscape shrubs; omit non-food landscape miticides on edible blocks.
    evidence:
    - source_id: uf-eny2054
      relation: supports
      locator: Irrigation / Insect and Pest Management
    - source_id: clemson-holly
      relation: supports
      locator: Tar Spot / Southern Red Mite / Leafminers / Resistant Varieties
    - source_id: ncsu-yaupon
      relation: supports
      locator: Resistance
  - id: canopy-harvest-limit
    kind: recommendation
    statement: Harvest by stripping leaves directly from attached twigs (preserving framework so foliage recovers within about a week) or by selectively snapping shoots, taking no more than one-third of the shrub canopy at a time.
    applicability:
      conditions: Sustainable multi-pass foliage harvesting on established shrubs.
    evidence:
    - source_id: uf-yaupon-tea
      relation: supports
      locator: Harvesting
  - id: spring-flush-timing
    kind: descriptive
    statement: Although home extension guidance permits pruning or picking leaves any time the shrub flushes, seasonal biochemical analysis demonstrates spring leaves carry peak caffeine (2,982.30 ug/g vs. 932.03 ug/g in autumn), catechins (1,083.84 vs. 215.31 ug/g in summer), flavonoids, polyphenols, and free amino acids—and young shoot-tip nodes (1–2) hold higher methylxanthines than woody mature stems—whereas summer leaves peak in saponins.
    applicability:
      conditions: Contrasting opportunistic year-round pruning harvest against phytochemical optimization in spring flushes.
    evidence:
    - source_id: uf-yaupon-tea
      relation: qualifies
      locator: Harvesting
    - source_id: sha-2025-yaupon
      relation: supports
      locator: Seasonal metabolite profiling
    - source_id: biorxiv-2025-yaupon
      relation: supports
      locator: Results / Leaf stage methylxanthines (preprint)
  - id: berry-removal-washing
    kind: recommendation
    statement: Immediately after harvest, sort through foliage to remove and discard 100% of berries (which are poisonous), stiff stems, leaf galls, and debris before rinsing the clean leaves lightly in water.
    applicability:
      conditions: Mandatory food-safety sorting on fruiting female plants or mixed wild/garden harvests.
    evidence:
    - source_id: uf-yaupon-tea
      relation: supports
      locator: Emerging Industry / Processing
    - source_id: uf-eny2054
      relation: supports
      locator: Harvesting and Processing
    - source_id: usda-pg-yaupon
      relation: supports
      locator: Caution
  - id: drying-and-roasting
    kind: recommendation
    statement: Air- or sun-dry sorted leaves until crisp (about 4% moisture in experimental drying) to make clean green yaupon tea—optionally grinding and finishing in a low-temperature oven—or dry-roast crisp leaves in a hot dry pan/pot or oven (140 degC for 50 min in controlled greenhouse trials) to develop dark malty-coffee Maillard aromatics without lowering caffeine; note yaupon lacks tannins so extended or three-pass steeping stays non-bitter while caffeine extracts mainly on the first steep.
    quantity:
      property: experimental_roast_temperature
      value: 140
      unit: degC
    applicability:
      conditions: Home/small-batch green dehydration vs. controlled oven or dry-skillet roasting (140 degC benchmark from preprint trials).
    evidence:
    - source_id: uf-yaupon-tea
      relation: supports
      locator: Emerging Industry / Making Tea
    - source_id: uf-eny2054
      relation: supports
      locator: Harvesting and Processing
    - source_id: biorxiv-2025-yaupon
      relation: supports
      locator: Methods 2.2 / Roasting profile (preprint)
  relations:
  - predicate: applies_to
    target: /crops/yaupon-holly.md
---

# Harvest, diagnose, dry, and roast yaupon holly

Inspect foliage health on established [yaupon holly](../crops/yaupon-holly.md) before harvesting leaves for green or roasted infusions, keeping toxic drupes strictly out of the tea batch.

## Diagnostics and leaf-health checks

<a id="investigate"></a>
Before harvesting or fertilizing declining shrubs, diagnose the primary stress: dull, stiff, browning, dropping foliage points to severe drought rather than starvation.[^uf-eny2054] On spring growth, distinguish folded shoot galls caused by yaupon psyllid (*Gyropsylla ilecis*, from Feb–Mar eggs) from internal winding blotch tunnels of holly leafminers (*Phytomyza vomitoriae*), autumn black leaf spots of tar spot (*Macroderma curtisii*, reduced by clearing fallen leaves), and spring/autumn bronzing by southern red mites (*Oligonychus ilicis*, confirmed by shaking twigs over white paper to reveal tiny moving red specks).[^uf-eny2054][^clemson-holly] Because *I. vomitoria* tolerates *Phytophthora* and black root rot (*Thielaviopsis basicola*), chronic unthrifty stunting warrants checking nematode pressure or drainage rather than treating with ornamental landscape fungicides/miticides prohibited on tea crops.[^ncsu-yaupon][^clemson-holly][^uf-eny2054]

## Harvest window, sorting, and curing

<a id="canopy-harvest-limit"></a>
Strip clean leaves directly from attached branches—allowing new growth to rebound within roughly a week—or trim young stems without removing more than one-third of the total shrub canopy per harvest.[^uf-yaupon-tea]

<a id="spring-flush-timing"></a>
While home extension instructions allow opportunistic leaf picking year-round,[^uf-yaupon-tea] seasonal profiling demonstrates that spring flushes (especially terminal shoot nodes 1–2 compared with woody-stem leaves in preprint clonal work) maximize caffeine (`2,982.30 ug/g` spring vs. `932.03 ug/g` autumn), catechins (`1,083.84` vs. `215.31 ug/g` summer), flavonoids, polyphenols, and free amino acids, whereas summer foliage peaks in saponins.[^sha-2025-yaupon][^biorxiv-2025-yaupon]

<a id="berry-removal-washing"></a>
Sort every basket thoroughly to discard **100% of berries** (poisonous to humans), woody twigs, insect galls, and dirt, then give leaves a light rinse and drain.[^uf-yaupon-tea][^uf-eny2054][^usda-pg-yaupon]

<a id="drying-and-roasting"></a>
Spread rinsed leaves to air- or sun-dry over several days (reaching roughly 4% moisture in dry-bench trials) for crisp green yaupon tea, optionally grinding and finishing briefly at low oven heat.[^uf-yaupon-tea][^biorxiv-2025-yaupon] To brew rich amber-brown roasted yaupon with malty/coffee aromatics, toast dried leaves in a hot dry skillet or roast in a **140 °C** oven for 50 minutes (preprint benchmark, which leaves caffeine concentration intact while generating Maillard volatiles).[^uf-eny2054][^biorxiv-2025-yaupon] Because yaupon leaves lack tannins, extended steeping and up to three re-steeps avoid bitterness—though most caffeine extracts in the first steep.[^uf-yaupon-tea]

[^usda-pg-yaupon]: [USDA-NRCS Plant Guide — Yaupon (Ilex vomitoria Ait.)](https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_ilvo.pdf).
[^ncsu-yaupon]: [NC State Extension Gardener Plant Toolbox — Ilex vomitoria](https://plants.ces.ncsu.edu/plants/ilex-vomitoria/).
[^uf-yaupon-tea]: [UF/IFAS Gardening Solutions — Yaupon Holly Tea](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/yaupon-holly-tea/).
[^uf-eny2054]: [UF/IFAS EDIS ENY-2054 — Yaupon Holly Culture and Pest Management for Tea Production and Ornamental Use](https://journals.flvc.org/edis/en/article/download/121727/127435).
[^clemson-holly]: [Clemson HGIC 2055 — Holly Diseases and Insect Pests in South Carolina](https://hgic.clemson.edu/factsheet/holly-diseases-insect-pests/).
[^sha-2025-yaupon]: [Sha et al. (2025) — Seasonal variation of active ingredients and nutrients in Ilex vomitoria](https://pmc.ncbi.nlm.nih.gov/articles/PMC12251768/).
[^biorxiv-2025-yaupon]: [bioRxiv preprint (2025) — Leaf stage and roasting shape methylxanthine levels, chlorogenic acid, and overall metabolic profile of Ilex vomitoria leaf extracts](https://www.biorxiv.org/content/10.1101/2025.09.29.679294v1.full).

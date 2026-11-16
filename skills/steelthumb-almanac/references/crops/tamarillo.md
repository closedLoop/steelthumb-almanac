---
type: Crop
title: Tamarillo
status: draft
scientific_name: Solanum betaceum
common_names:
  - Tree tomato
  - Tomate de arbol
aliases:
  - Solanum betaceum Cav.
  - Cyphomandra betacea (Cav.) Sendtn.
sources:
  - id: grin_tamarillo
    title: 'USDA GRIN-Global: Solanum betaceum Cav.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=100825
  - id: rhs_tamarillo
    title: 'Royal Horticultural Society (RHS): Solanum betaceum'
    resource: https://www.rhs.org.uk/plants/300972/solanum-betaceum-f/details
  - id: morton_1987_tamarillo
    title: 'Morton, J. 1987. Tree Tomato (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/tree_tomato.html
  - id: rnzih_tamarillo
    title: 'RNZIH Plant Doctor (Blanchon, D.): Growing Tamarillos'
    resource: https://www.rnzih.org.nz/Plant_Doctor/Growing_tamarillos.htm
  - id: icraf_tamarillo
    title: 'World Agroforestry (ICRAF): Cyphomandra betacea (Uganda Monograph)'
    resource: https://apps.worldagroforestry.org/usefultrees/pdflib/Cyphomandra_betacea_UGA.pdf
  - id: jaramillo_2011_tamarillo
    title: 'Jaramillo et al. 2011. Detection of a complex of viruses in tamarillo orchards in Colombia (Trop. Plant Pathol. 36:150-159)'
    resource: https://www.scielo.br/j/tpp/a/9JJyKjHww54Xhn5fVJRpBGb/?lang=en
  - id: rhs_tomato_viruses
    title: 'Royal Horticultural Society (RHS): Tomato Viruses'
    resource: https://www.rhs.org.uk/disease/tomato-viruses
  - id: ucipm_prune_nematodes
    title: 'UC IPM: Dagger and Root-Knot Nematodes (Xiphinema and Meloidogyne)'
    resource: https://ipm.ucanr.edu/agriculture/prune/nematodes/
  - id: ucipm_nematodes
    title: 'UC IPM Floriculture & Ornamental Nurseries: Nematodes'
    resource: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  taxon: Solanum betaceum Cav. (Solanaceae)
  crops_group: fruit-and-nut
  claims:
    - id: tamarillo-fast-subtropical-tree
      kind: descriptive
      statement: 'Tamarillo (Solanum betaceum, formerly Cyphomandra betacea) is a fast-growing, brittle-wooded, shallow-rooted subtropical Andean tree reaching 3 to 5.5 m (up to 8 m in sheltered sites) that fruits in 1.5 to 2 years and declines after 5 to 6 years.'
      quantity:
        property: typical_productive_lifespan
        min: 5
        max: 6
        unit: year
        basis: typical commercial and garden orchard longevity before replacement (up to 11-12 yr exceptional)
      evidence:
        - source_id: grin_tamarillo
          relation: supports
          locator: 'Taxonomy and distribution'
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Description / Harvesting and Yield'
        - source_id: rnzih_tamarillo
          relation: supports
          locator: 'Lifespan'
        - source_id: rhs_tamarillo
          relation: supports
          locator: 'Ultimate size'
    - id: tamarillo-frost-wind-drainage
      kind: descriptive
      statement: 'Tamarillo requires cool frost-free subtropical air (ideally above 10 C, killed back at -2.2 C / 28 F), strong wind shelter to prevent uprooting of its shallow brittle crown, and rapid root drainage because standing water kills it within days.'
      quantity:
        property: frost_damage_temperature
        value: -2.2
        unit: C
        basis: twig defoliation and young plant death threshold (28 F)
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Climate / Soil'
        - source_id: rnzih_tamarillo
          relation: supports
          locator: 'Site and wet feet'
        - source_id: icraf_tamarillo
          relation: supports
          locator: 'Ecology'
    - id: tamarillo-annual-heading-new-wood
      kind: recommendation
      statement: 'Prune tamarillo trees annually by heading back shoots that have already borne fruit, because blossoms and fruit develop on new current-season growth.'
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Culture / Pruning'
        - source_id: rnzih_tamarillo
          relation: supports
          locator: 'Pruning'
    - id: tamarillo-solanaceae-viral-complex
      kind: descriptive
      statement: 'Tamarillo orchards frequently collapse under mixed Solanaceae viral infections (Potyvirus/PVY, TaMV, CMV, PLRV, ToMV, ToRSV, TSWV, Arabis mosaic) vectored by aphids, thrips, tools, and Xiphinema dagger nematodes, with cross-infection proven against potato crops.'
      evidence:
        - source_id: jaramillo_2011_tamarillo
          relation: supports
          locator: 'Results / Discussion'
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Pests and Diseases'
        - source_id: rnzih_tamarillo
          relation: supports
          locator: 'Pests and diseases'
        - source_id: ucipm_prune_nematodes
          relation: supports
          locator: 'Vector biology'
    - id: tamarillo-bitter-skin-peel
      kind: recommendation
      statement: 'Always remove the tough, bitter outer skin before eating or cooking tamarillo—typically by scalding whole fruits in boiling water for 4 minutes—and note that juice permanently stains wooden boards and porous surfaces.'
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Food Uses'
---

## Overview

Tamarillo (*Solanum betaceum* Cav., syn. *Cyphomandra betacea* (Cav.) Sendtn., family Solanaceae), widely known as tree tomato or *tomate de arbol*, is a subtropical Andean small tree grown for tangy, egg-shaped orange, red, or purple-red fruits[^grin_tamarillo][^morton_1987_tamarillo]. <a id="tamarillo-fast-subtropical-tree"></a>Unlike slow orchard hardwoods, it grows rapidly to `3–5.5 m` (occasionally `4–8 m`), begins fruiting in `1.5–2 years`, bears heavily around years `3–4` (`20–30 kg/tree`), and commonly wears out after `5–6 years` (though well-tended trees occasionally last `11–12 years`)[^morton_1987_tamarillo][^rnzih_tamarillo][^rhs_tamarillo][^icraf_tamarillo].

Two traits define everyday tamarillo growing: **architectural fragility** and **Solanaceae virus/nematode vulnerability**. <a id="tamarillo-frost-wind-drainage"></a>Shallow feeder roots, brittle wood, and large soft leaves make trees vulnerable to windthrow, frost (`-2.2 C` / `28 F` kills twigs and first-year plants), and suffocating `"wet feet"` within days of waterlogging[^morton_1987_tamarillo][^rnzih_tamarillo]. Simultaneously, aphids, thrips, mechanical propagation, and dagger/root-knot nematodes carry debilitating tomato and potato viruses (*Potyvirus* `PVY`/`TaMV`, `CMV`, `PLRV`, `ToRSV`, `"bootlace"`) that routinely cut Andean and subtropical orchard life short[^jaramillo_2011_tamarillo][^morton_1987_tamarillo].

## Quick Reference

| Aspect | Summary | Notes |
| --- | --- | --- |
| Material | *Solanum betaceum* Cav. (Solanaceae); fast shallow-rooted brittle tree (`3–5.5 m`, `1.5–2 yr` to bear, `5–6 yr` practical life)[^grin_tamarillo][^morton_1987_tamarillo][^rnzih_tamarillo] | Seedlings grow tall upright (`1.5–1.8 m` before branching); `45–75 cm` woody cuttings stay lower and bushier[^morton_1987_tamarillo] |
| Site, Soil & pH | Cool frost-free subtropical air (`>10 C` best; `-2.2 C` / `28 F` damages twigs and kills 1st-yr plants); `1,000–2,000 m` tropical highlands; **wind shelter mandatory**; deep rapid drainage[^morton_1987_tamarillo][^icraf_tamarillo][^rnzih_tamarillo] | Standing water for even a few days kills trees ("wet feet")[^morton_1987_tamarillo][^rnzih_tamarillo] |
| Planting & Propagules | `1.2–1.5 m` India; `0.8 x 2.0 m` thinned rows; New Zealand paired rows `2.5–3.0 m` (`4.25 m` alley) or `5 m` on rich soil (`1.5–1.8 x 2.5–3.0 m` windy sites); ~`100,000` seeds/kg or virus-free cuttings[^morton_1987_tamarillo][^icraf_tamarillo] | Isolate from potatoes, tomatoes, and nepovirus (`Xiphinema`) ground[^jaramillo_2011_tamarillo][^ucipm_prune_nematodes] |
| Care, Training & Sanitation | Head seedlings at `0.9–1.2 m` (`3–4 ft`) Year 1; **annual heading pruning** removes fruited wood so flowers set on **new shoots**; thick mulch + summer irrigation; ZERO deep hoeing near shallow roots[^morton_1987_tamarillo][^rnzih_tamarillo] | Spring pruning yields autumn/winter fruit; autumn pruning shifts crop to summer/early fall[^morton_1987_tamarillo] |
| Diagnostics / Investigate | Wilting/rot on flat wet ground or salt breeze browning -> "wet feet" or wind-burn mimicking frost[^rnzih_tamarillo]; leaf mosaic/blisters, vein outgrowths, narrowed "bootlace" straps, or hard fruit pulp w/ purple blotches -> viral complex (`TaMV`, `PVY`, `CMV`, `PLRV`, `ToRSV`)[^jaramillo_2011_tamarillo][^morton_1987_tamarillo]; white leaf flour -> *Erysiphe*/*Oidium* powdery mildew[^morton_1987_tamarillo][^rnzih_tamarillo]; root galls/decline -> *Meloidogyne* or *Xiphinema* nematodes[^jaramillo_2011_tamarillo][^ucipm_prune_nematodes] | Inspect base soil and never cultivate around feeder roots; rogue multi-virus trees promptly[^rhs_tomato_viruses] |
| Harvest & Postharvest / Prep | `1.5–2 yr` from planting: clip oval red/orange fruit with short stem (`~1.3 cm` / `1/2 in`) before splitting/rot; harvest staggered by pruning timing[^morton_1987_tamarillo] | **Pour boiling water over fruit for `4 min`** and peel from stem end; strain flat bitter seeds if desired[^morton_1987_tamarillo] |
| Safety / Toxins / Lookalikes | Tough skin is disagreeable and bitter; juice leaves indelible dark stains on wooden cutting boards and hands[^morton_1987_tamarillo]; unripe green *Solanum* fruits/foliage are inedible | Use glass, stone, or stainless boards when halving or scooping peeled fruit[^morton_1987_tamarillo] |
| Sources & Gaps | `9` verified HTTP-`200` sources (USDA GRIN, RHS x2, Purdue Morton, RNZIH, ICRAF Uganda, *Trop. Plant Pathol.* 2011, UC IPM x2) | Open gaps: quantitative orchard nitrogen/potassium rates by tree age and validated field `TaMV`-free tissue-culture micropropagation guidelines for home nurseries |

## Key Management Decisions

- **Shelter from wind and waterlogging before anything else:** Pre-establish windbreaks around young blocks and mound or slope heavy sites before setting trees—wind-rocked shallow roots snap feeder connections and cold salt winds produce bronzed scorch resembling frost[^morton_1987_tamarillo][^rnzih_tamarillo]. On rich sites with poor subsurface percolation, tamarillo succumbs rapidly to collar and root rots[^morton_1987_tamarillo][^rnzih_tamarillo].
- **Seedlings vs. cuttings and annual new-wood pruning:** <a id="tamarillo-annual-heading-new-wood"></a>Choose propagation material to fit exposure: seedlings grow `1.5–1.8 m` (`5–6 ft`) before branching naturally unless headed back to `0.9–1.2 m` (`3–4 ft`) in Year 1, whereas straight `45–75 cm` (`18–30 in`, `1–2.5 cm` thick) `1–2`-year woody cuttings branch close to the ground in wind-tolerant compact domes—provided mother stock is strictly virus-free[^morton_1987_tamarillo][^rnzih_tamarillo]. Annually cut back shoots that already carried a crop because flowers form exclusively on new wood, timing the cut to steer harvest between cool-season and warm-season windows[^morton_1987_tamarillo].
- **Defending against the Solanaceae virus and nematode complex:** <a id="tamarillo-solanaceae-viral-complex"></a>Molecular testing across Colombian Andean orchards found `59` of `60` symptomatic trees virus-infected—often by 3–4 viruses at once (`Potyvirus` 52/60, `CMV` 29/60, `PLRV` 29/60, `ToMV` 8/60, `ToRSV` 5/60)—with tamarillo `PLRV` and `PVYNTN` strains sharing `>96–97%` sequence identity with **potato** isolates[^jaramillo_2011_tamarillo]. Together with New Zealand `Tamarillo Mosaic Virus` (`TaMV`), `"bootlace"` virus, `Arabis mosaic` (vectored by *Xiphinema diversicaudatum*), and root-knot nematodes (*Meloidogyne* spp.), field hygiene requires planting clean seed-grown or indexed stock well away from potato/tomato blocks, testing `4–24 in` (`10–60 cm`) moist soil profiles for dagger/root-knot nematodes before orchard planting, controlling green aphids/thrips, disinfecting shears (`Virkon S`), and rogueing mottled trees[^jaramillo_2011_tamarillo][^morton_1987_tamarillo][^rhs_tomato_viruses][^ucipm_prune_nematodes].
- **Peeling the bitter skin safely:** <a id="tamarillo-bitter-skin-peel"></a>Tamarillo skins are tough, acrid, and unpalatable raw or cooked; scald whole fruits in **boiling water for `4 minutes`**, peel cleanly from the stem end downward, work on non-porous trays (as crimson-orange juice stains wood permanently), and strain or scoop out hard/bitter flat seeds if blending purées[^morton_1987_tamarillo].

## Procedures in This Collection

1. [Establish and Sheltered-Train Tamarillo](../procedures/establish-tamarillo.md) — Windbreak setup, drainage and pre-plant nematode checks (`Xiphinema`/`Meloidogyne`), seed vs `45–75 cm` cutting architecture, regional spacings (`1.2–5.0 m`), and Year 1 heading.
2. [Prune, Mulch, and Defend Tamarillo Against Viruses](../procedures/care-for-tamarillo.md) — Annual new-wood heading cuts (staggered spring/autumn timing), strict zero-tillage root mulching, powdery mildew/*Sclerotinia*/anthracnose/*Alternaria* notes, and Solanaceae aphid/virus/nematode isolation.
3. [Harvest, Scald-Peel, and Prepare Tamarillo](../procedures/harvest-tamarillo.md) — Clipping fruit with stems, `5–12` year tree life & yield expectations, `4`-minute boiling-water skin removal, indelible stain hygiene, and culinary cooking/puree prep.

See [Tamarillo Research Notes](../sources/tamarillo-research.md) for source inventories, Andean viral epidemiology details, and regional spacing divergence.

[^grin_tamarillo]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=100825
[^rhs_tamarillo]: https://www.rhs.org.uk/plants/300972/solanum-betaceum-f/details
[^morton_1987_tamarillo]: https://hort.purdue.edu/newcrop/morton/tree_tomato.html
[^rnzih_tamarillo]: https://www.rnzih.org.nz/Plant_Doctor/Growing_tamarillos.htm
[^icraf_tamarillo]: https://apps.worldagroforestry.org/usefultrees/pdflib/Cyphomandra_betacea_UGA.pdf
[^jaramillo_2011_tamarillo]: https://www.scielo.br/j/tpp/a/9JJyKjHww54Xhn5fVJRpBGb/?lang=en
[^rhs_tomato_viruses]: https://www.rhs.org.uk/disease/tomato-viruses
[^ucipm_prune_nematodes]: https://ipm.ucanr.edu/agriculture/prune/nematodes/
[^ucipm_nematodes]: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/

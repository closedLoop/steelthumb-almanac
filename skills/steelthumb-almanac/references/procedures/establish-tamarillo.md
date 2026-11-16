---
type: Procedure
title: Establish and Sheltered-Train Tamarillo
status: draft
sources:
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
  - id: ucipm_prune_nematodes
    title: 'UC IPM: Dagger and Root-Knot Nematodes (Xiphinema and Meloidogyne)'
    resource: https://ipm.ucanr.edu/agriculture/prune/nematodes/
  - id: ucipm_nematodes
    title: 'UC IPM Floriculture & Ornamental Nurseries: Nematodes'
    resource: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/tamarillo.md
  claims:
    - id: tamarillo-windbreak-drainage-site
      kind: recommendation
      statement: 'Establish permanent or nurse windbreaks before planting tamarillo and choose deeply permeable slopes or raised mounds, since frost below -2.2 C (28 F) kills young plants and waterlogged wet feet kills trees within days.'
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Climate / Soil / Culture'
        - source_id: rnzih_tamarillo
          relation: supports
          locator: 'Position / Wet feet'
    - id: tamarillo-preplant-nematode-distance
      kind: recommendation
      statement: 'Sample moist 10 to 60 cm (4 to 24 in) subsoil for dagger (Xiphinema) and root-knot (Meloidogyne) nematodes before planting orchard stock, plant into pasteurized nursery media, and isolate new blocks from potato and tomato plantings.'
      quantity:
        property: nematode_soil_sample_depth
        min: 10
        max: 60
        unit: cm
        basis: moist feeder-root sampling zone (4-24 in)
      evidence:
        - source_id: ucipm_prune_nematodes
          relation: supports
          locator: 'Monitoring and Sampling'
        - source_id: ucipm_nematodes
          relation: supports
          locator: 'Media and sanitation'
        - source_id: jaramillo_2011_tamarillo
          relation: supports
          locator: 'Discussion (potato-tamarillo cross-infection)'
    - id: tamarillo-seed-vs-cutting-architecture
      kind: descriptive
      statement: 'Seedlings (~100,000 seeds/kg) develop tall upright single trunks 1.5 to 1.8 m high before branching unless headed at 0.9 to 1.2 m (3 to 4 ft) in Year 1, whereas straight 45 to 75 cm (18 to 30 in) 1-to-2-year cuttings grow lower and bushier for windy sites—provided donor trees are strictly virus-free.'
      quantity:
        property: cutting_length
        min: 45
        max: 75
        unit: cm
        basis: straight leafless hardwood/semi-hardwood stem cutting length
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Propagation / Pruning'
        - source_id: icraf_tamarillo
          relation: supports
          locator: 'Germplasm management'
        - source_id: rnzih_tamarillo
          relation: supports
          locator: 'Propagation viral caveat'
    - id: tamarillo-regional-spacing
      kind: recommendation
      statement: 'Match planting spacing to site vigor and exposure rather than using one global distance: 1.2 to 1.5 m in Indian plantings, 0.8 x 2.0 m close temporary seedling rows, 1.5 to 1.8 x 2.5 to 3.0 m in windy exposed gardens, and up to 2.5 to 3.0 m inside paired New Zealand rows (4.25 m alleys) or 5 m square on rich soils.'
      quantity:
        property: tree_spacing_within_row
        min: 1.2
        max: 5.0
        unit: m
        basis: span from dense Indian/windy blocks to wide rich New Zealand orchards
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Culture'
---

Site setup, propagation choice, and first-year canopy shaping for [Tamarillo](../crops/tamarillo.md).

## Site Preparation and Prerequisites

1. **Secure wind shelter and rapid drainage first:** <a id="tamarillo-windbreak-drainage-site"></a>Do not set tender trees into open windy ridges or flat clay pockets. Brittle branches snap in gales, cold salt wind causes frost-like leaf bronzing, frost at `-2.2 C` (`28 F`) kills first-year trees outright, and `"wet feet"` (standing water for even a few days) rots the root crown[^morton_1987_tamarillo][^rnzih_tamarillo]. Build windbreak hedges/fencing ahead of planting and berm heavy soils generously.
2. **Isolate from Solanaceae and screen nematodes:** <a id="tamarillo-preplant-nematode-distance"></a>Locate tamarillo blocks away from potatoes and tomatoes to block aphid-borne `PVY` and `PLRV` cross-infection[^jaramillo_2011_tamarillo]. Before planting perennial beds on former orchard or vegetable land, sample moist subsoil at `10–60 cm` (`4–24 in`) depth for root-knot (*Meloidogyne*) and nepovirus-vectoring dagger (*Xiphinema*) nematodes, start transplants in pasteurized media on raised benches, and avoid tailwater runoff between blocks[^ucipm_prune_nematodes][^ucipm_nematodes].

## Propagation and Planting Steps

1. **Choose clean seed vs. low-branched cuttings:**
   - **Seed propagation (~`100,000` seeds/kg):** Preferred when virus freedom is essential because potyviruses (`TaMV`/`PVY`) do not pass as readily through cleaned seed as through infected vegetative shoots (unlike `ToMV` seed-coat risks)[^icraf_tamarillo][^jaramillo_2011_tamarillo]. Chilling cleaned washed seed lightly in a freezer before sowing boosts germination speed[^morton_1987_tamarillo].
   - **Cutting propagation:** <a id="tamarillo-seed-vs-cutting-architecture"></a>Take `45–75 cm` (`18–30 in`) straight, leafless `1–2`-year stems (`1–2.5 cm` / `0.5–1 in` thick) ONLY from vigorous trees guaranteed free of mosaic virus, as virus symptoms carry straight into every cutting[^morton_1987_tamarillo][^rnzih_tamarillo]. Cuttings produce low-branching compact bushes suited to windy plots, whereas seedlings make single trunks `1.5–1.8 m` tall before branching[^morton_1987_tamarillo].
2. **Plant at region-appropriate spacing:** <a id="tamarillo-regional-spacing"></a>Wait until all frost threat ends and air temperatures reliably stay above `10 C` (`50 F`), then set trees without disturbing rootballs into fertile permeable soil (`1.2–1.5 m` in compact Indian culture; `0.8 x 2.0 m` if thinning alternate seedlings later; `1.5–1.8 x 2.5–3.0 m` in windy gardens for mutual shelter; `2.5–3.0 m` in paired New Zealand orchard rows separated by `4.25 m` [`14 ft`] vehicle alleys, or up to `5.0 m` [`16.5 ft`] on very fertile loam)[^morton_1987_tamarillo].
3. **Stake seedlings and perform Year 1 heading:** Drive sturdy stakes early without spearing shallow spreading roots. Once seed-grown whips reach `0.9–1.2 m` (`3–4 ft`) height in Year 1, cut back the terminal tip cleanly to force lower lateral scaffolding instead of waiting for natural `1.5–1.8 m` forks[^morton_1987_tamarillo].
4. **Apply deep organic mulch—never dig around roots:** Lay thick weed-suppressing mulch over the shallow feeder mat and keep new plantings evenly watered without saturation[^rnzih_tamarillo][^morton_1987_tamarillo].

## Verification

- Windbreaks buffer prevailing gusts so staked young whips remain upright without bark rubbing or leaf bronzing.
- Year 1 headed seedlings branch cleanly around `0.9–1.2 m` height with zero wet-soil yellowing or foliar mosaic.

[^morton_1987_tamarillo]: https://hort.purdue.edu/newcrop/morton/tree_tomato.html
[^rnzih_tamarillo]: https://www.rnzih.org.nz/Plant_Doctor/Growing_tamarillos.htm
[^icraf_tamarillo]: https://apps.worldagroforestry.org/usefultrees/pdflib/Cyphomandra_betacea_UGA.pdf
[^jaramillo_2011_tamarillo]: https://www.scielo.br/j/tpp/a/9JJyKjHww54Xhn5fVJRpBGb/?lang=en
[^ucipm_prune_nematodes]: https://ipm.ucanr.edu/agriculture/prune/nematodes/
[^ucipm_nematodes]: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/

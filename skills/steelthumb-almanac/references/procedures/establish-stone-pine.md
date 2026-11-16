---
title: 'Establish and Manage Stone Pine Stands'
type: Procedure
status: draft
summary: 'Orchard and agroforestry establishment guide for Pinus pinea covering Zone 8-10 siting on drained sandy/granitic soils, grafted elite clones vs. seedlings, wide sunlit spacing (6x6 to 10x10 m), trunk training, and 3-year cone cohort / Dry Cone Syndrome scouting.'
tags:
  - establishment
  - stone-pine
  - grafting
  - spacing
  - dry-cone-syndrome
sources:
  - id: uf_enh631
    title: 'Pinus pinea: Italian Stone Pine (ENH-631)'
    resource: 'https://journals.flvc.org/edis/en/article/download/142625/147828/297765'
    publisher: University of Florida IFAS Extension
  - id: ncsu_pinea
    title: 'Pinus pinea (Italian Stone Pine)'
    resource: 'https://plants.ces.ncsu.edu/plants/pinus-pinea/'
    publisher: NC State Extension Gardener Plant Toolbox
  - id: conifers_pinea
    title: 'Pinus pinea (pinheiro manso) description'
    resource: 'https://www.conifers.org/pi/Pinus_pinea.php'
    publisher: The Gymnosperm Database
  - id: ciheam_phenology
    title: 'Reproductive phenology of Pinus pinea'
    resource: 'https://om.ciheam.org/ressources/om/pdf/a122/00007243.pdf'
    publisher: CIHEAM Options Mediterraneennes A 122
    year: 2017
  - id: ciheam_clones
    title: 'Selection and identification of Spanish elite clones for Mediterranean pine nut as orchard crop'
    resource: 'https://om.ciheam.org/om/pdf/a122/00007244.pdf'
    publisher: CIHEAM Options Mediterraneennes A 122
    year: 2017
  - id: oppla_clones
    title: 'Registered elite clones for cone production in grafted stone pine orchard plantations'
    resource: 'https://connectingnature.oppla.eu/casestudy/19849'
    publisher: Connecting Nature / INIA
  - id: fao_kozak05
    title: 'Management of Villagers Owned Stone Pine Plantations in Kozac Region (Results)'
    resource: 'https://www.fao.org/4/j4821e/j4821e05.htm'
    publisher: Food and Agriculture Organization of the United Nations (FAO)
    year: 2004
  - id: iforest_dcs
    title: 'Decline in commercial pine nut and kernel yield in Mediterranean stone pine (Pinus pinea L.) in Spain'
    resource: 'https://iforest.sisef.org/contents/?id=ifor3180-013'
    publisher: iForest - Biogeosciences and Forestry
    year: 2020
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/stone-pine.md
  claims:
    - id: establish-stone-pine-grafted-vs-seedling
      kind: recommendation
      statement: 'For dedicated pine nut production rather than long-term forestry or ornament, plant nursery-grafted or topworked elite Pinus pinea clones spanning multiple genotypes to bypass the multi-decade seedling juvenile phase and gain +10 to 30% cone yield.'
      quantity:
        property: elite_clone_cone_yield_gain
        min: 10
        max: 30
        unit: percent
      evidence:
        - source_id: ciheam_clones
          relation: supports
        - source_id: oppla_clones
          relation: supports
    - id: establish-stone-pine-sunlit-spacing
      kind: recommendation
      statement: 'Space nut-oriented stone pine plantings at 6 x 6 m to 10 x 10 m (or progressively thin dense 3 x 3 m stands) in full sun on deep well-drained sandy, granitic, or rocky soils to sustain broad illuminated crowns needed for flower bud induction.'
      quantity:
        property: orchard_tree_spacing
        min: 6
        max: 10
        unit: m
      evidence:
        - source_id: fao_kozak05
          relation: supports
        - source_id: uf_enh631
          relation: supports
    - id: establish-stone-pine-climate-and-drainage
      kind: recommendation
      statement: 'Site stone pine in USDA Zones 8 to 10 (with protected Zone 7b exposure) where winters provide mild chilling without severe sub-10 F freezes and soils never waterlog, avoiding persistently warm humid coastal or summer-wet clay sites.'
      evidence:
        - source_id: conifers_pinea
          relation: supports
        - source_id: ncsu_pinea
          relation: supports
        - source_id: fao_kozak05
          relation: qualifies
          note: 'Notes low cone fill / empty seeds in excessively warm frost-free Antalya coastal winters vs higher Aegean Kozak plateau'
    - id: establish-stone-pine-cohort-and-pest-scouting
      kind: recommendation
      statement: 'Inspect crowns in spring (April-May pollen shed and Year 1 female receptivity), late summer, and autumn for Year 1-2 conelet abortion and cone boring pests (Dioryctria mendacella, Pissodes validirostris, and Leptoglossus occidentalis).'
      evidence:
        - source_id: ciheam_phenology
          relation: supports
        - source_id: iforest_dcs
          relation: supports
---

# Establish and Manage Stone Pine Stands

This procedure applies to [Stone Pine (*Pinus pinea*)](../crops/stone-pine.md) planted as edible nut orchards, agroforestry stands, or specimen trees in mild Mediterranean-type climates.

## 1. Site & Climate Verification

1. **Match Zone 8–10 winter cold & drainage:** <a id="establish-stone-pine-climate-and-drainage"></a>Choose full-sun sites (`>= 6 h` direct sun) with deep sandy, gravelly, or decomposed granite loam (`pH` slightly acid to neutral, up to mid-7s) where winter rains drain freely[^uf_enh631][^ncsu_pinea][^fao_kozak05]. Cold limit sits around **`-12.1 to -6.7 °C` (`10–20 °F`, Zone 8)** (`7a` experiences winter foliage browning)[^conifers_pinea][^uf_enh631]. Conversely, excessively hot, humid summer climates invite *Diplodia pinea* and red-band needle blight[^ncsu_pinea], while overly warm frost-free coastal flats can produce empty cones[^fao_kozak05]. (For cold continental plateaus in Zones `4–7`, plant *Pinus edulis* instead.)
2. **Respect wind exposure:** Provide wind-firm deep root space; container-grown pines with circling roots suffer severe windthrow once tall broad umbrella canopies catch winter gales[^ncsu_pinea][^uf_enh631].

## 2. Select Grafted Clones vs. Seedlings

1. **Use grafted nursery trees for early nut cropping:** <a id="establish-stone-pine-grafted-vs-seedling"></a>Wild or seedling plantations commonly take **`15–25+ years`** to yield commercial cone volumes[^oppla_clones][^fao_kozak05]. Planting nursery-grafted elite scion clones (`10–30%` documented yield gain in Spanish trials) or in-situ topworking vigorous young rootstocks in coastal mild climates induces conelet bearing within **just a few years**[^ciheam_clones][^oppla_clones].
2. **Interplant multiple genotypes:** Mix the widest practical diversity of certified clones across each block and label tree genotypes carefully to ensure synchronous pollen release (`M2`) overlapping Year-1 female receptivity (`F2`) and regional adaptability[^oppla_clones][^ciheam_phenology]. Note international quarantine restrictions on exporting pine vegetative scions from pine-wood nematode zones[^oppla_clones].

## 3. Space Wide for Full Umbrella Crowns

1. **Avoid timber-density crowding:** <a id="establish-stone-pine-sunlit-spacing"></a>Do **not** plant nut-bearing stone pines at tight `3 × 3 m` forestry spacing, which forces tall bare stems, delays sexual maturity, and shades out fruiting shoots (`> 70%` canopy closure cuts yields drastically)[^fao_kozak05]. Space nut orchards at **`6 × 6 m` to `10 × 10 m` (`~20–33 ft`)**, or selectively thin overgrown young stands early so direct sun hits the outer umbrella periphery[^fao_kozak05].
2. **Establish clean root zones:** Eliminate competing weeds/grass and goat or livestock browsing around young seedlings/grafts during establishment years; avoid root-rot-prone poorly drained pockets[^uf_enh631][^fao_kozak05].
3. **Prune cleanly for trunk access:** Gradually remove unproductive shaded lower limbs during dry dormant periods to shape a clean trunk clearance (`suitable if mechanical trunk shakers will later be used`), avoiding late heavy summer pruning that depresses cone induction[^fao_kozak05]. Note that rainfall and weed suppression during Year-3 cone expansion boost average cone weight and seed fill[^iforest_dcs].

## 4. Scout the Three Overlapping Cone Cohorts

1. **Track annual phenology (`Year 1 / 2 / 3` simultaneously):** <a id="establish-stone-pine-cohort-and-pest-scouting"></a>Every spring (`April–May`), verify yellow pollen cloud release (`M2`) and bright yellow-green receptive female conelets (`F2`) on high sunlit branches alongside marble-sized Year-2 quiescent conelets (`F4`) and swelling Year-3 cones (`F5–F6`)[^ciheam_phenology].
2. **Monitor cone pests and Dry Cone Syndrome:** Check green cones in summer for resin-gummy entrance holes of pine cone moth (*Dioryctria mendacella*) or cone weevil (*Pissodes validirostris*), and monitor high-summer dry-spell conelet drop and subsamples of autumn-cracked seeds for empty/withered kernels driven by the western conifer seed bug (*Leptoglossus occidentalis*)[^iforest_dcs].

[^uf_enh631]: UF/IFAS Extension ENH-631: <https://journals.flvc.org/edis/en/article/download/142625/147828/297765>
[^ncsu_pinea]: NC State Extension Plant Toolbox *Pinus pinea*: <https://plants.ces.ncsu.edu/plants/pinus-pinea/>
[^conifers_pinea]: Gymnosperm Database *Pinus pinea*: <https://www.conifers.org/pi/Pinus_pinea.php>
[^ciheam_phenology]: Valdiviesso et al. (2017), CIHEAM Options Méditerranéennes A 122:63–68: <https://om.ciheam.org/ressources/om/pdf/a122/00007243.pdf>
[^ciheam_clones]: Mutke et al. (2017), CIHEAM Options Méditerranéennes A 122:71–75: <https://om.ciheam.org/om/pdf/a122/00007244.pdf>
[^oppla_clones]: Connecting Nature / INIA Clonal Orchards Case Study: <https://connectingnature.oppla.eu/casestudy/19849>
[^fao_kozak05]: FAO Kozak Stone Pine Study Results: <https://www.fao.org/4/j4821e/j4821e05.htm>
[^iforest_dcs]: iForest 13:251–260 (2020), Spanish Pine Nut Yield Decline: <https://iforest.sisef.org/contents/?id=ifor3180-013>

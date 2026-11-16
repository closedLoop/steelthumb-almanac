---
type: Procedure
title: 'Establish Nopal Pads: Callused Cladode Rooting, Dense 80 x 40 cm Beds, Shrub Height Cap, and Nitrogen Management'
description: 'How to cure mother Opuntia ficus-indica cladodes for root-primordia readiness, plant dense Milpa Alta vegetable beds with east-west face orientation, cap bush height at 1-1.5 m, and feed nitrogen without burning young pads.'
status: draft
sources:
- id: ucanr_ofi
  title: 'Prickly Pear Cactus Production - UC Small Farms Network'
  resource: 'https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus'
- id: ua_arb_ofi
  title: 'Opuntia ficus-indica Profile - University of Arizona Campus Arboretum'
  resource: 'https://apps.cals.arizona.edu/arboretum/taxon.aspx?id=891'
- id: fao_2001_cult
  title: 'Cactus (Opuntia spp.) as Forage - Propagation & Milpa Alta Cultivation (FAO Paper 169)'
  resource: 'https://www.fao.org/4/y2808e/y2808e0g.htm'
- id: scielo_nopal
  title: 'Production, Harvest, and Postharvest Rot of Milpa Alta Nopalitos (SciELO 2017)'
  resource: 'https://www.scielo.org.mx/scielo.php?script=sci_arttext&pid=S2007-09342017000501087&lng=es&nrm=iso&tlng=en'
- id: fao_2017
  title: 'Crop Ecology, Cultivation and Uses of Cactus Pear (FAO / ICARDA 2017)'
  resource: 'https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/nopal-pads.md
  claims:
  - id: npad-est-callus-rooting
    kind: recommendation
    statement: 'Stand mature spineless mother cladodes (>=6 mo old) upright in dry shade 10-14 days until callused (wound cells differentiate in 48 h, root primordia follow by 2 weeks), plant 1-2 in deep with wide faces aligned east-west, anchor firmly, and withhold water ~1 month until new roots strike.'
    applicability:
      conditions: 'Establishing vegetable nopalito blocks in raised sand or sandy loam (pH 4.5-8.5)'
    quantity:
      property: dry_establishment_rest
      unit: d
      min: 28
      max: 35
    evidence:
    - source_id: ucanr_ofi
      relation: supports
      locator: '1-2 wk callus, 1 in deep east-west, rock support, ~1 mo no water'
    - source_id: fao_2001_cult
      relation: supports
      locator: '48 h cell differentiation, 2 wk root primordia, 6-12 mo dry-shade viability'
    - source_id: ua_arb_ofi
      relation: supports
      locator: '10-14 d curing, 1-2 in depth, mounding on wet/saline sites'
  - id: npad-est-dense-bed-spacing
    kind: recommendation
    statement: 'Space vegetable nopalito beds tightly at 30-40 cm in-row by 80-100 cm between rows (15,000-40,000 plants/ha in open fields, or 20-30 x 30-40 cm inside winter micro-tunnels) and train plants as compact bushes <=1.0-1.5 m tall with balanced permanent pads (SAI ~4.0) for fast tender sprouting.'
    applicability:
      conditions: 'Dedicated leaf-stem vegetable production distinct from wide tuna orchards'
    quantity:
      property: within_row_plant_spacing
      unit: cm
      min: 30
      max: 40
    evidence:
    - source_id: scielo_nopal
      relation: supports
      locator: '30-40 x 80-100 cm open field (15k-40k/ha, 1-1.5 m) vs 120k-160k micro-tunnels'
    - source_id: fao_2001_cult
      relation: supports
      locator: '80 x 40 cm Milpa Alta (~40,000/ha), <1.5 m bush height, SAI 4.0 reserve'
    - source_id: fao_2017
      relation: supports
      locator: 'Spineless cv Milpa Alta and 20-30 x 30-40 cm protected tunnel layout'
  - id: npad-est-nitrogen-without-burn
    kind: recommendation
    statement: 'Supply moderate nitrogen or composted manure after early rains/warm-up (contrasting with zero-N prickly-pear fruit schedules) plus potassium replenishment via soil drip rather than overhead spraying, while avoiding excessive uncomposted salts that burn cladodes and speed harvested pad oxidation.'
    applicability:
      conditions: 'Sustaining 4-6 multi-flush tender pad harvests per year'
    evidence:
    - source_id: ucanr_ofi
      relation: supports
      locator: 'Nitrogen feeding pushes pads vs 0-10-0/0-10-10 for flowers/fruit'
    - source_id: ua_arb_ofi
      relation: supports
      locator: 'Composted manure for nopal pads'
    - source_id: fao_2017
      relation: supports
      locator: 'Rainy-season/drip feeding, K removal replacement, excess fertilizer burning/oxidation hazard'
---
This procedure guides cladode callusing, dense bed layout, nitrogen management, and canopy framing for vegetable [nopal pads](../crops/nopal-pads.md) (*Opuntia ficus-indica* nopalitos).

## 1. Callus Mother Cladodes & Orient Rows East–West

- <a id="npad-est-callus-rooting"></a>**Prepare & dry-root mother pads:** Source true-to-type spineless vegetable cultivars (`'Milpa Alta'`, `'Burbank Spineless'`, or clean *inermis* lines) at least `6 months` mature (unplanted mature cladodes even survive **`6–12 months`** stored dry in cool shade).[^fao_2001_cult][^fao_2017][^ucanr_ofi]
  1. Stand fresh cut pads **upright in cool airy shade for `10–14 days`**—suberized scar cells form in **`48 hours`**, and latent root primordia awaken around **`2 weeks`**.[^fao_2001_cult][^ua_arb_ofi][^ucanr_ofi]
  2. Set cured bases **only `1–2 inches` (`2.5–5 cm`) deep** in raised, sharp-draining sand/sandy loam (`pH 4.5–8.5`), tilting wide faces **east–west** (`narrow edges facing noon sun`) and steadying with stones or firmed dry ridges.[^ucanr_ofi][^ua_arb_ofi][^fao_2017]
  3. **Withhold all irrigation for ~1 month (`28–35 days`)** until swollen roots grip and top areoles break crisp new green nopalito buds.[^ucanr_ofi]

## 2. Space High-Density Beds & Train Compact 1–1.5 m Bushes

- <a id="npad-est-dense-bed-spacing"></a>**Dense bed spacing (vs. wide fruit orchards):** Vegetable production packs rows tightly to capture light over a short **`1–1.5 m` reachable canopy** rather than wide **`4–6 m`** tuna hedgerows:[^scielo_nopal][^fao_2001_cult]
  - **Open field / kitchen garden beds:** Space pads **`30–40 cm` apart along rows `80–100 cm` apart** (`~15,000–40,000` plants/ha; yielding `30–80 t/ha` outdoors).[^scielo_nopal][^fao_2001_cult]
  - **Frost-buffered winter micro-tunnels:** Tighten inside protected plastic frames to **`20–30 cm` × `30–40 cm`** where winter frost cuts tender supply (`end of Oct–March`).[^fao_2017][^scielo_nopal]
- **Canopy architecture:** Allow a permanent sturdy framework of `2–3` upright mature cladode tiers capped cleanly **`<= 1.0–1.5 m`** tall so roughly a **Stem Area Index (`SAI`) of `~4.0`** remains photosynthetic; never harvest all sprouts down to bare trunks.[^fao_2001_cult][^scielo_nopal]

## 3. Feed Nitrogen Carefully & Drip-Irrigate the Root Zone

- <a id="npad-est-nitrogen-without-burn"></a>**Foliage nutrition balance:** Where fruit-only [prickly pear](../crops/prickly-pear.md) skips nitrogen, tender nopalitos demand **moderate nitrogen or well-aged composted manure** plus ample potassium replacement (`nopalitos export heavy K and Ca`) timed with spring warmth/rains.[^ucanr_ofi][^ua_arb_ofi][^fao_2017]
- **Avoid fertilizer burn & wet foliage:** Excess raw manure or concentrated nitrogen triggers marginal **cladode scorching** and causes freshly sliced pads to darken/oxidize fast in storage; deliver moisture cleanly through **soil drip lines** (`~5,340 m3/ha` high efficiency in FAO benchmarks) rather than wetting sprouts overhead.[^fao_2017]

[^ucanr_ofi]: UC Small Farms Network, *Prickly Pear Cactus Production* (`https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus`).
[^ua_arb_ofi]: University of Arizona Campus Arboretum, *Opuntia ficus-indica* (`https://apps.cals.arizona.edu/arboretum/taxon.aspx?id=891`).
[^fao_2001_cult]: FAO Plant Production and Protection Paper 169, *Cactus (Opuntia spp.) as Forage — Ch. Cultivation & Milpa Alta System* (`https://www.fao.org/4/y2808e/y2808e0g.htm`).
[^scielo_nopal]: *Characterization of Nopalito Production and Postharvest Losses in Milpa Alta*, SciELO Mexico (2017) (`https://www.scielo.org.mx/scielo.php?script=sci_arttext&pid=S2007-09342017000501087&lng=es&nrm=iso&tlng=en`).
[^fao_2017]: P. Inglese et al. (eds.), *Crop Ecology, Cultivation and Uses of Cactus Pear*, FAO/ICARDA (2017) (`https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content`).

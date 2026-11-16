---
type: Procedure
title: 'Establish Prickly Pear Orchards: Cured Cladode Mounding, East-West Orientation, Zero-N Fruit Feeding, and Scozzolatura'
description: 'How to cure mature Opuntia ficus-indica cladode cuttings, plant on raised arid ridges oriented east-west, space fruit hedgerows for sunlight and pruning height <=1.8 m, feed 0-10-0/0-10-10 without nitrogen excess, and use Sicilian scozzolatura to shift harvests.'
status: draft
sources:
- id: ucanr_ofi
  title: 'Prickly Pear Cactus Production - UC Small Farms Network'
  resource: 'https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus'
- id: ua_arb_ofi
  title: 'Opuntia ficus-indica Profile - University of Arizona Campus Arboretum'
  resource: 'https://apps.cals.arizona.edu/arboretum/taxon.aspx?id=891'
- id: fao_2017
  title: 'Crop Ecology, Cultivation and Uses of Cactus Pear (FAO / ICARDA 2017)'
  resource: 'https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content'
- id: icraf_ofi
  title: 'Opuntia ficus-indica - World Agroforestry (ICRAF) Agroforestree Database 4.0'
  resource: 'https://apps.worldagroforestry.org/treedb/AFTPDFS/Opuntia_ficus-indica.PDF'
- id: tropfor_ofi
  title: 'Opuntia ficus-indica Datasheet - Tropical Forages'
  resource: 'https://tropicalforages.info/text/entities_app/opuntia_ficusindica.htm'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/prickly-pear.md
  claims:
  - id: pp-est-cure-and-mound
    kind: recommendation
    statement: 'Cut firm mature cladodes at least 6 months old, stand upright in cool dry shade for 10-14 days (longer in cool damp air) until basal wounds dry to a tight callus, plant only 1-2 inches deep on raised sandy/rocky ridges (<15-20% clay) with broad pad surfaces facing east-west, anchor with stones, and withhold irrigation for ~1 month.'
    applicability:
      conditions: 'Field and home dryland orchard establishment from vegetative cuttings'
    quantity:
      property: planting_burial_depth
      unit: in
      min: 1
      max: 2
    evidence:
    - source_id: ucanr_ofi
      relation: supports
      locator: '6 mo cladodes, 1-2 wk callus, 1 in depth, east-west face, rock brace, 1 mo unwatered'
    - source_id: ua_arb_ofi
      relation: supports
      locator: '10-14 d cure, 1-2 in deep, raised ridge boosting survival 45% to 61%'
    - source_id: tropfor_ofi
      relation: supports
      locator: 'Well-drained soil (<15-20% clay)'
  - id: pp-est-orchard-spacing-height
    kind: recommendation
    statement: 'Space fruiting cactus pear hedgerows 4-6 m between rows and 1.5-4 m within rows (or 5-7 x 1-2 m for mechanized farms, keeping a >=1.8 m clear lane), prune canopy height to <=1.8 m so pickers reach tunas without ladders, and avoid overhead sprinkling onto aerial cladodes.'
    applicability:
      conditions: 'Commercial and small-acreage tuna orchards'
    quantity:
      property: max_pruned_canopy_height
      unit: m
      value: 1.8
    evidence:
    - source_id: fao_2017
      relation: supports
      locator: '4-6 x 1.5-4 m (CA/IL/AR), 1.8 m aisle clearance, <=1.8 m tree height limit'
    - source_id: icraf_ofi
      relation: supports
      locator: '5-7 x 1-2 m mechanized orchard density and no aerial wetting rule'
  - id: pp-est-zero-n-and-scozzolatura
    kind: recommendation
    statement: 'Apply phosphorus/potassium fruit fertilizer without nitrogen (0-10-0 or 0-10-10 in late winter) instead of nitrogen-rich manure to promote floral buds over vegetative pads, and optionally practice Sicilian scozzolatura by stripping the spring flower flush along with excess new cladodes (retaining <=25%) plus 2-3 targeted 50-80 mm irrigations to produce larger autumn-ripening tunas.'
    applicability:
      conditions: 'Established flowering orchards (1-2 yr from cuttings) targeting sweet high-grade fruit'
    quantity:
      property: retained_spring_cladode_limit
      unit: percent
      value: 25
    evidence:
    - source_id: ucanr_ofi
      relation: supports
      locator: '0-10-0 / 0-10-10 no-nitrogen rule for tuna flowers vs pad vigor'
    - source_id: ua_arb_ofi
      relation: supports
      locator: '0-10-0 late winter fruit feeding vs manure inhibiting fruiting'
    - source_id: fao_2017
      relation: supports
      locator: 'Scozzolatura flower/pad flush removal (<=25% kept) + 50-80 mm FDP irrigations'
---
This procedure covers dryland cladode curing, east–west ridge planting, orchard canopy geometry, fruit-focused nutrition, and optional Sicilian *scozzolatura* crop timing for [prickly pear](../crops/prickly-pear.md) (*Opuntia ficus-indica* grown for sweet tunas).

## 1. Harvest, Callus & Orient Cladode Cuttings (10–14 Days)

- <a id="pp-est-cure-and-mound"></a>**Select & cure cuttings cleanly:** Cut mature, healthy, **6+ month-old pads** flush at the basal constriction from productive *inermis* or fruit-selected mother clones using clean blades and thick leather gloves.[^ucanr_ofi][^icraf_ofi] Stand cuttings **upright in cool dry shade for `10–14 days`** (`longer in humid coastal weather`; wound suberization begins within `48 h`, but shallow tissue needs full corking to seal against soil rot).[^ua_arb_ofi][^ucanr_ofi][^fao_2017] Where fungus history exists, a brief traditional Bordeaux dip before curing reduces basal rot.[^ucanr_ofi]
- **Build sharp-draining ridges (`< 15–20%` clay) & orient faces:** Never sink cacti into compacted wet silt or ponded clay; raised ridges boost survival from **`45%` to `61%`** even under mild saline water tables.[^tropfor_ofi][^ua_arb_ofi]
  1. Plant cured bases only **`1–2 inches` (`2.5–5 cm`) deep** in a `1:1` native soil and coarse sand/pumice bed, bracing pads securely with surface stones for `2–3 months` until fibrous shallow roots spread (`to 8 ft` laterally).[^ucanr_ofi][^ua_arb_ofi]
  2. **Face broad pad surfaces east and west** (`narrow slim edges pointing north–south`) so fierce noon sun strikes only the thin edge rather than blistering an entire broad face.[^ucanr_ofi][^ua_arb_ofi]
  3. **Withhold water for ~1 month** after setting (`do not irrigate unrooted pads`); once new pad buds swell, water deeply only every `2–4 weeks` (`1–2×/mo`) when surrounding soil dries completely and older pads begin slight wrinkling.[^ucanr_ofi][^ua_arb_ofi] Cuttings bear first fruit in **`1–2 years`** (versus `3–4 years` for slow, variable seed).[^ua_arb_ofi]

## 2. Space Fruiting Hedgerows & Cap Canopy Height (<= 1.8 m)

- <a id="pp-est-orchard-spacing-height"></a>**Fruit spacing vs. high-density vegetable pads:** Wide sun exposure maximizes floral buds on 1–2 year-old terminal pads (`zero shade tolerance`).[^tropfor_ofi] Space backyard/small-farm hedgerows **`1.5–4 m` within rows `4–6 m` apart** (or **`5–7 m × 1–2 m`** on mechanized farms), keeping an open **`1.8 m` equipment/harvester lane** cleanly free of drooping spines.[^fao_2017][^icraf_ofi]
- **Structural pruning & dry-canopy watering:** Train upright short trunks (`low-profile globe or hedgerow`) and prune excess crossing or interior pads annually so **canopy height stays `<= 1.8 m`** for safe ladderless glove-and-tong harvest.[^fao_2017] Always drip- or furrow-irrigate soil zones (`never wet aerial pads overhead`) to avoid bacterial soft rot and fungal spots.[^icraf_ofi]

## 3. Fertilize Without Nitrogen & Optional *Scozzolatura* Reflowering

- <a id="pp-est-zero-n-and-scozzolatura"></a>**Skip nitrogen for tunas:** Unlike leafy vegetable [nopal-pads](../crops/nopal-pads.md), heavy nitrogen or fresh manure pushes soft vegetative sprouts while **suppressing flowering** and inviting cochineal/rot.[^ucanr_ofi][^ua_arb_ofi] Side-dress low rates of **`0-10-0` or `0-10-10`** in late winter only when fertility is genuinely exhausted.[^ucanr_ofi][^ua_arb_ofi]
- **Sicilian *scozzolatura* (for mild irrigated climates):** To shift summer fruit into larger, cleaner, higher-value **autumn tunas**, knock off the spring flower flush cleanly at bloom together with new spring vegetative pads (`keep at most 25% of spring cladodes` to prevent biennial bearing), then supply **2–3 targeted `50–80 mm` (`~60–100 mm`) irrigations** across reflowering and fruit fill.[^fao_2017]

[^ucanr_ofi]: UC Small Farms Network, *Prickly Pear Cactus Production* (`https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus`).
[^ua_arb_ofi]: University of Arizona Campus Arboretum, *Opuntia ficus-indica* (`https://apps.cals.arizona.edu/arboretum/taxon.aspx?id=891`).
[^fao_2017]: P. Inglese et al. (eds.), *Crop Ecology, Cultivation and Uses of Cactus Pear*, FAO/ICARDA (2017) (`https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content`).
[^icraf_ofi]: World Agroforestry (ICRAF) Agroforestree Database 4.0, *Opuntia ficus-indica* (`https://apps.worldagroforestry.org/treedb/AFTPDFS/Opuntia_ficus-indica.PDF`).
[^tropfor_ofi]: Tropical Forages, *Opuntia ficus-indica* (`https://tropicalforages.info/text/entities_app/opuntia_ficusindica.htm`).

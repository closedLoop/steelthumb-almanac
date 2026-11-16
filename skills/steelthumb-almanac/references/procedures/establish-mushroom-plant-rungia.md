---
title: 'Establish mushroom plant (Rungia klossii) from stem cuttings'
type: Procedure
status: draft
description: Site preparation, partial-shade balancing, humus-rich well-drained bed prep, and stem-cutting establishment for Rungia klossii in frost-free beds or protected containers.
sources:
- id: prosea_rungia
  title: 'Rungia klossii (PROSEA)'
  author: Pl@ntUse / PROSEA
  year: 2016
  type: reference-compendium
  resource: 'https://plantuse.plantnet-project.org/en/Rungia_klossii_(PROSEA)'
- id: nparks_rungia
  title: 'Rungia klossii S.Moore (Mushroom Plant)'
  author: Singapore National Parks Board (NParks)
  year: 2024
  type: government-botanical-database
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/8/0/8069'
- id: pfaf_rungia
  title: Rungia klossii Mushroom Plant Database Profile
  author: Plants For A Future (PFAF)
  year: 2024
  type: horticultural-database
  resource: 'https://pfaf.org/user/Plant.aspx?LatinName=Rungia+klossii'
- id: green_harvest
  title: Mushroom Plant Growing Information
  author: Green Harvest Organic Gardening Supplies
  year: 2024
  type: nursery-guide
  resource: 'https://greenharvest.com.au/blogs/growing-information/mushroom-plant-growing-information'
- id: rhs_rungia
  title: Rungia klossii plant details
  author: Royal Horticultural Society (RHS)
  year: 2024
  type: horticultural-database
  resource: 'https://www.rhs.org.uk/plants/367605/rungia-klossii/details'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/mushroom-plant-rungia.md
  claims:
  - id: claim-rungia-cutting-dimensions
    kind: recommendation
    statement: 'Propagate Rungia klossii vegetatively using soft to semi-hardwood stem cuttings 15 to 20 cm long (stripping leaves from the lower half and burying bottom nodes halfway in moist well-drained soil), or ~25 cm clumps where pre-rooted nodes exist.'
    quantity:
      property: stem_cutting_length
      min: 15
      max: 20
      unit: cm
    evidence:
    - source_id: prosea_rungia
      relation: supports
      locator: 'Agronomy: 15-20 cm semi-hardwood cuttings'
    - source_id: green_harvest
      relation: supports
      locator: 'Planting Details: 15-20 cm cuttings, strip bottom half, bury half'
    - source_id: pfaf_rungia
      relation: qualifies
      locator: 'Plant Propagation: ~25 cm cuttings planted in clumps'
  - id: claim-rungia-spacing-layouts
    kind: recommendation
    statement: 'Plant either single cuttings at 50 x 50 cm spacing (20,000 plants/ha) in clean-weeded pure beds or clusters of 3 to 4 cuttings per hole spaced 60 cm apart to speed edible ground-cover closure.'
    quantity:
      property: plant_spacing
      min: 50
      max: 60
      unit: cm
    evidence:
    - source_id: prosea_rungia
      relation: supports
      locator: 'Agronomy: 50 x 50 cm pure stands (20,000 plants/ha)'
    - source_id: green_harvest
      relation: supports
      locator: 'Planting Details: 3-4 cuttings per hole at 60 cm spacing'
  - id: claim-rungia-early-growth-caveat
    kind: descriptive
    statement: 'Early establishment speed diverges between climates: PNG highlands trials note slow growth over the first few months (requiring diligent weeding until canopy fill), whereas humid tropical Singapore gardens rate Rungia klossii growth as fast.'
    evidence:
    - source_id: prosea_rungia
      relation: supports
      locator: 'Botany & Agronomy: slow initial growth, heavy weeding needed'
    - source_id: nparks_rungia
      relation: contradicts
      locator: 'Plant Care: Fast growth rate in Singapore'
  - id: claim-rungia-mulch-boost
    kind: recommendation
    statement: 'Apply an organic surface mulch (such as decomposed coffee pulp or leaf mold) around rooted stations while keeping the immediate stem collar free of wet packing to conserve rootzone moisture and substantially lift shoot yield.'
    evidence:
    - source_id: prosea_rungia
      relation: supports
      locator: 'Agronomy: coffee pulp mulch increases yields considerably'
    - source_id: green_harvest
      relation: supports
      locator: 'Plant Description: rich moist loam without waterlogging'
---

# Establish mushroom plant (*Rungia klossii*) from stem cuttings

This procedure applies to [Mushroom plant (Rungia klossii)](../crops/mushroom-plant-rungia.md). Unlike saprophytic oyster or button fungi grown on pasteurized straw or grain spawn, *Rungia klossii* is a terrestrial Acanthaceae flowering herb established directly into living, aerated soil beds or containers from healthy vegetative shoots.

## 1. Site selection & climate protection

- **Light regime**: Choose dappled light or morning-sun / afternoon semi-shade in warm subtropical and lowland regions (`nparks_rungia`, `green_harvest`), or full sun where summer afternoon heat stays mild (`12–17 °C` preferred daytime average; tolerates `12–29 °C`) (`pfaf_rungia`).
- **Cold boundary**: Transplant outdoors during the wet season in tropics or after spring frost risk clears in temperate zones[^green_harvest]. In cool-temperate regions where temperatures drop below `5 °C` (`rhs_rungia`), maintain stock plants in `20–30 cm` containers of porous potting loam moved under frost-free glass for winter.

## 2. Bed preparation & drainage

- **Texture & drainage**: Incorporate composted bark, leaf mold, or aged manure into friable loam to reach high organic fertility while keeping subsoil freely drained—raised beds `15–20 cm` high prevent winter/monsoon **waterlogging**, which rapidly rots crowns[^green_harvest][^nparks_rungia].
- **Soil pH**: Target mildly acidic to neutral soil (`pH 5.5–6.2` preferred; `5.0–7.0` acceptable)[^pfaf_rungia][^nparks_rungia]. Avoid heavy unamended clay or stagnant basins[^green_harvest]. (Note UK conservatory practice reports broad tolerance when drainage is sharp[^rhs_rungia].)

## 3. Propagule preparation & planting

<a id="claim-rungia-cutting-dimensions"></a>
- **Select cuttings**: Harvest healthy, turgid soft-to-semi-hardwood vegetative tips `15–20 cm` long (`up to ~25 cm` if older stems already carry adventitious nodal roots) from vigorous, disease-free mother plants[^prosea_rungia][^green_harvest][^pfaf_rungia]. Strip all leaves cleanly off the **lower half** of each stem so buried nodes do not rot underground[^green_harvest].
- **Planting depth**: Bury the defoliated lower `7–10 cm` (`half the cutting length`) into moist, pre-watered soil and firm gently around nodes[^green_harvest]. No synthetic rooting hormone is normally needed under warm humid conditions (`pfaf_rungia`: stems root readily at nodes)[^pfaf_rungia].

<a id="claim-rungia-spacing-layouts"></a>
- **Two spacing patterns**:
  - *Single-plant market rows (PNG pure-stand pattern)*: Space individual cuttings `50 × 50 cm` apart (`~20,000 plants/ha`) for uniform shoot-tip harvesting[^prosea_rungia].
  - *Clump ground-cover pattern (garden/nursery method)*: Bundle `3–4 cuttings` into each planting hole at `60 cm` spacing so clumps knit rapidly into a dense edible ground cover[^green_harvest].
  - *Polyculture companion spacing*: Interplant under tall open canopies or alongside sweet-potato ridges and *Setaria palmifolia* clumps where partial shade moderates leaf tenderness[^prosea_rungia].

## 4. First-90-day care, mulching & weeding

<a id="claim-rungia-early-growth-caveat"></a>
- **Weed vigilantly at first**: Expect establishment speed to reflect climate—in cool highlands *Rungia* spreads slowly over the first few months and easily loses out to grasses unless hand-weeded cleanly (`prosea_rungia`), whereas humid tropical semi-shade stimulates brisk shoot extension (`nparks_rungia`)[^prosea_rungia][^nparks_rungia].
- **Moisture without saturation**: Water consistently while roots form (`800–1,200 mm` annual rain equivalent) without keeping the rootzone saturated; let excess storm water percolate freely[^pfaf_rungia][^green_harvest].

<a id="claim-rungia-mulch-boost"></a>
- **Mulch once rooted**: Spread a `3–5 cm` blanket of decomposed organic mulch—PNG trials specifically document substantial yield increases from **coffee pulp mulch**—leaving a `2–3 cm` breathable collar around stem bases to deter crown dampness and slug shelter[^prosea_rungia].

[^prosea_rungia]: Pl@ntUse / PROSEA (2016), *Rungia klossii (PROSEA)*, https://plantuse.plantnet-project.org/en/Rungia_klossii_(PROSEA)
[^nparks_rungia]: Singapore National Parks Board (NParks) Flora&FaunaWeb (2024), *Rungia klossii S.Moore*, https://www.nparks.gov.sg/florafaunaweb/flora/8/0/8069
[^pfaf_rungia]: Plants For A Future (PFAF) (2024), *Rungia klossii — Mushroom Plant*, https://pfaf.org/user/Plant.aspx?LatinName=Rungia+klossii
[^green_harvest]: Green Harvest (2024), *Mushroom Plant Growing Information*, https://greenharvest.com.au/blogs/growing-information/mushroom-plant-growing-information
[^rhs_rungia]: Royal Horticultural Society (RHS) (2024), *Rungia klossii plant details*, https://www.rhs.org.uk/plants/367605/rungia-klossii/details

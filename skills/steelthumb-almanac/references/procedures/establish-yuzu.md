---
type: Procedure
title: Establish and Maintain Yuzu
description: Propagating, siting, planting, container-managing, and pruning thorny cold-hardy Citrus × junos trees for freeze resilience and clean fruiting wood.
status: draft
sources:
- id: uga-b804
  title: Citrus Fruit for Southern and Coastal Georgia (Bulletin 804) — UGA Cooperative Extension
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: uga-b1589
  title: Freeze Injury and Protection Practices in Georgia Citrus (Bulletin 1589) — UGA Cooperative Extension
  resource: https://fieldreport.caes.uga.edu/publications/B1589/freeze-injury-and-protection-in-georgia-citrus/
- id: kim-2019-yuzu
  title: Agrometeorological Analysis on the Freeze Damage Occurrence of Yuzu Trees in Goheung, Jeonnam Province in 2018 — Kim, Koh, & Kim (2019)
  resource: https://www.online-rpd.org/upload/pdf/RPD-2019-25-2-71.pdf
- id: ucr-yuzu
  title: Yuzu ichandrin (papeda hybrid), CRC 1216 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc1216
- id: rhs-citrus
  title: Citrus Grow Your Own — Royal Horticultural Society
  resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
- id: ucipm-phytophthora-root
  title: Citrus Phytophthora Root Rot — UC IPM Pest Management Guidelines
  resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
- id: ucipm-gummosis
  title: Citrus Phytophthora Gummosis — UC IPM Pest Management Guidelines
  resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/
- id: ucipm-leafminer
  title: Citrus Leafminer — UC IPM Pest Management Guidelines
  resource: https://ipm.ucanr.edu/agriculture/citrus/citrus-leafminer/
- id: uf-hlb
  title: Citrus Greening FAQ — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
- id: ucr-prop
  title: Citrus Propagation — UCR Citrus Variety Collection (O. J. Bier)
  resource: https://mg.ucr.edu/Citrus_Propagation.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/yuzu.md
  claims:
  - id: certified-stock-selection
    kind: recommendation
    statement: 'Establish yuzu from certified disease-free grafted nursery stock on trifoliate or trifoliate-hybrid rootstock rather than uncertified cuttings or seeds, avoiding long thorny juvenility and HLB/tristeza transmission.'
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Rootstocks and Selecting and Planting Trees
    - source_id: ucr-prop
      relation: supports
      locator: Seed and Budwood Selection (pp. 5, 16, 22)
  - id: soil-and-drainage
    kind: recommendation
    statement: 'Site in-ground yuzu on well-drained soil adjusted to pH 6.0–7.0 with good cold-air drainage, avoiding low frost pockets and saturated basins that foster Phytophthora root rot and gummosis.'
    quantity:
      property: soil_ph_target
      unit: pH
      min: 6.0
      max: 7.0
      basis: Georgia extension mineral soil target for outdoor citrus
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Soils and Site Selection
    - source_id: ucipm-phytophthora-root
      relation: supports
      locator: Symptoms and Comments
  - id: planting-depth-and-union
    kind: recommendation
    statement: 'Plant citrus with the top lateral roots flush with surrounding soil, keep the graft union well clear of soil, and maintain a 12-inch weed-free, mulch-free ring around the trunk.'
    quantity:
      property: trunk_mulch_clearance
      unit: in
      value: 12
      basis: radial clearance from trunk bark
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Selecting and Planting Trees and Weeds
    - source_id: ucipm-gummosis
      relation: supports
      locator: Prevention and Cultural Management
  - id: tree-spacing-and-scaffolds
    kind: recommendation
    statement: 'Space standard-rooted yuzu 8–15 ft apart (6–10 ft for dwarfing rootstocks like Flying Dragon) and establish scaffold branches above 18–20 inches to elevate fruiting limbs clear of soil splash and wind-driven cold.'
    quantity:
      property: in_ground_tree_spacing
      unit: ft
      min: 8
      max: 15
      basis: standard grafted citrus row spacing in UGA Bulletin 804
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Planting Spacing and Pruning
  - id: dormant-fertilizer-cutoff
    kind: recommendation
    statement: 'Stop nitrogen fertilization from August 1 through February 15 in cold-margin regions so yuzu hardens under falling autumn temperatures below 50 °F without tender winter flush.'
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Fertilization
    - source_id: uga-b1589
      relation: supports
      locator: Acclimation and Cultural Practices
  - id: thorny-canopy-and-suckers
    kind: recommendation
    statement: 'Protect hands and eyes around 5 mm axillary yuzu spines while pruning dead, crossing, or inward thorny twigs after spring bloom/set, removing all trifoliate rootstock suckers below the graft union, and sanitizing blades between trees.'
    evidence:
    - source_id: ucr-yuzu
      relation: supports
      locator: Notes and observations (11/2009, TJS)
    - source_id: rhs-citrus
      relation: supports
      locator: Pruning and training
    - source_id: ucr-prop
      relation: supports
      locator: Sanitation (p. 22)
  - id: active-freeze-protection
    kind: recommendation
    statement: 'In freeze-prone sites below -8 °C to -10 °C, run microsprinklers continuously at >=10 gal/hour/tree aimed at the graft union from before freezing until thaw, avoiding moisture-trapping organic mulch mounds against the bark.'
    quantity:
      property: microsprinkler_flow_rate
      unit: gal_per_hour_per_tree
      value: 10
      basis: minimum continuous freeze-protection discharge rate per tree
    evidence:
    - source_id: uga-b1589
      relation: supports
      locator: Microsprinkler Irrigation and Trunk Wraps
    - source_id: kim-2019-yuzu
      relation: supports
      locator: Introduction (young -8 °C vs mature -10 °C thresholds)
  - id: post-freeze-wait-and-prune
    kind: recommendation
    statement: 'Do not prune or heavily fertilize freeze-injured yuzu immediately after winter cold; scrape outer bark to test green vs brown cambium, let dead leaves shed, and cut into live green wood only after spring growth reveals the true dieback line.'
    evidence:
    - source_id: uga-b1589
      relation: supports
      locator: Freeze Damage and Recovery sections
    - source_id: ucipm-leafminer
      relation: supports
      locator: Cultural Control (late-season flush avoidance)
---

# Establish and Maintain Yuzu

Procedure for establishing and managing [yuzu](../crops/yuzu.md) (*Citrus × junos*) trees in-ground in cool subtropical/warm-temperate zones (`~USDA 8b–10`, or sheltered `8a` pockets) and in movable containers in colder climates.

## Purpose

Establish grafted yuzu on cold-hardy, disease-tolerant rootstocks that compress seedling juvenility, minimize foot rot, protect the graft union during radiative or advective freezes, and manage rigid thorny limbs without provoking cold-tender late-season flush.

## Prerequisites

- Verify local citrus quarantine and nursery certification requirements before sourcing plant material; never move backyard scions or citrus seed out of quarantine areas.[^uga-b804]
- Prepare heavy leather gauntlets, eye protection, sharp bypass loppers/secateurs, and `1:9` household bleach-to-water (or approved disinfectant) for tool sanitation between trees.[^ucr-prop]
- Choose rootstock matching your climate and footprint: *Poncirus trifoliata* ('Rubidoux', 'Rich 16-6', dwarf 'Flying Dragon') or USDA/citrange hybrids (`US-812`, `US-942`, `Carrizo`, `C-35`) for cold acclimation; note that yuzu also tolerates container life in free-draining peat-free citrus potting medium (e.g., loam compost mixed with grit/coarse bark).[^uga-b804][^ucr-yuzu][^rhs-citrus]

## Steps

1. <a id="certified-stock-selection"></a>**Source certified grafted trees:** Buy labelled, pathogen-tested grafted trees rather than growing seed. Citrus seedlings stay juvenile and heavily spined for `>10 years` and delay fruiting, whereas grafted nursery trees carry clean budwood onto size- and cold-regulating rootstocks.[^uga-b804][^ucr-prop]
2. <a id="soil-and-drainage"></a>**Site for air and water drainage:** Plant on elevated ground or gently sloping terrain (rows oriented along slopes so cold air drains out) with full sun (`>=6–8 h`) and a windbreak to block dry winter northwest gusts—never place trees in low frost pockets or wind-blocked bottomland.[^uga-b804][^uga-b1589] Confirm good percolation (`pH 6.0–7.0` outdoors) so saturated soil cannot trigger *Phytophthora* root rot.[^uga-b804][^ucipm-phytophthora-root]
3. <a id="planting-depth-and-union"></a>**Set planting depth and clear trunk base:** Set the root ball so top lateral roots sit level with surrounding soil—never sunken in a watering basin—keeping the graft union well above grade and **maintaining a `12 in` (`30 cm`) bare, mulch-free ring** around the trunk to stop crown moisture and *Phytophthora* gummosis.[^uga-b804][^ucipm-gummosis]
4. <a id="tree-spacing-and-scaffolds"></a>**Space and build elevated scaffolds:** Space standard-rooted yuzu `8–15 ft` (`2.4–4.6 m`) apart or `6–10 ft` (`1.8–3.0 m`) on dwarfing rootstocks (`Flying Dragon`), and train primary scaffolds at `18–20 in` (`45–50 cm`) above soil so lower fruiting wood clears mud splash and microsprinkler patterns.[^uga-b804]
5. <a id="dormant-fertilizer-cutoff"></a>**Manage nutrition, water, and late-summer cutoff:** Irrigate young trees deeply during dry stretches (drought-stressed yuzu suffers heightened cold injury) while letting top potting soil dry slightly between waterings in containers; use collected rainwater where tap water is hard to prevent lime-induced chlorosis.[^kim-2019-yuzu][^rhs-citrus] In ground, split balanced citrus fertilizer through spring/early summer and **stop fertilizing from August 1 through February 15** so autumn cooling (`<50 °F`) induces cellular sugar accumulation and winter quiescence.[^uga-b804][^uga-b1589]
6. <a id="thorny-canopy-and-suckers"></a>**Manage thorny limbs, suckers, and leafminer flush:** Yuzu carries **axillary spines up to `5 mm`** on rigid upright branches.[^ucr-yuzu] Rub out or flush-cut trifoliate rootstock suckers originating below the graft union (distinguishable by 3-foliate leaves vs yuzu's broad winged petiole) immediately.[^rhs-citrus][^ucr-yuzu] After spring bloom/set, thin rubbing interior branches and overly exposed inward thorns to prevent fruit skin puncture during windstorms, disinfecting blades with `1:9` bleach between trees.[^ucr-prop] Leave minor citrus leafminer mines on flush intact rather than stripping leaves or applying late summer fertilizer that fuels susceptible new growth.[^ucipm-leafminer]
7. <a id="active-freeze-protection"></a>**Execute winter cold protection before temperatures drop:** Keep row middles mown and weed-free so daytime soil radiates stored heat at night.[^uga-b1589] Ahead of forecasted freezes near `-8 °C` (`17.6 °F`, young trees) to `-10 °C` (`14 °F`, mature trees)—or sudden post-warmth spring drops toward `0 °C`—wrap lower trunks/graft unions (avoiding damp straw/mulch mounds against the bark) or run `90°–180°` microsprinklers on the windward (`NW`) side within `12 in` of the trunk at **`>=10 gal/hour/tree`** continuously from before `32 °F` until ice melts cleanly.[^uga-b1589][^kim-2019-yuzu] Bring containerized trees indoors before freezing into a bright `~10 °C` (`50 °F`) conservatory/porch and dial back winter watering.[^rhs-citrus]

## Follow-up

<a id="post-freeze-wait-and-prune"></a>
- **Post-freeze recovery protocol:** Wait for several days post-thaw to see if brown/blackened leaves drop cleanly (retained dead leaves often indicate killed subtending wood). Check woody survival by lightly scraping outer bark for **green** live cambium vs **tan/brown** dead tissue; **delay corrective pruning and reduced spring fertilization until active spring growth defines the true dieback margin**, then cut back into live green wood above healthy buds.[^uga-b1589]
- **Symptom checks:** Inspect feeder roots if canopy thins mysteriously (*Phytophthora* rot strips outer cortex cleanly off central stele) and compare any yellowing leaves for symmetry (*HLB* asymmetrical blotchy mottle vs symmetric zinc/iron deficiency).[^ucipm-phytophthora-root][^uf-hlb]

## Limits

- Dormant hardiness of `-10 °C` assumes gradual autumn acclimation under healthy hydration and dormant fertility; unhardened early November cold or March–April de-acclimation freezes damage yuzu at much warmer temperatures (even near `0 °C`).[^kim-2019-yuzu][^uga-b1589]
- Specific orchard yield per tree and spacing adjustments under dwarfing `Flying Dragon` vs `Yuzu` seedling rootstocks vary by regional rainfall and soil depth and are not standardized in a single cross-regional trial.

[^uga-b804]: [UGA Cooperative Extension Bulletin 804 — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/)
[^uga-b1589]: [UGA Cooperative Extension Bulletin 1589 — Freeze Injury and Protection Practices in Georgia Citrus](https://fieldreport.caes.uga.edu/publications/B1589/freeze-injury-and-protection-in-georgia-citrus/)
[^kim-2019-yuzu]: [Kim, Koh, & Kim (2019) — Freeze Damage Occurrence of Yuzu Trees in Goheung](https://www.online-rpd.org/upload/pdf/RPD-2019-25-2-71.pdf)
[^ucr-yuzu]: [UCR Givaudan Citrus Variety Collection — Yuzu CRC 1216](https://citrusvariety.ucr.edu/crc1216)
[^rhs-citrus]: [RHS — Citrus: Grow Your Own](https://www.rhs.org.uk/fruit/citrus/grow-your-own)
[^ucipm-phytophthora-root]: [UC IPM — Citrus Phytophthora Root Rot](https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/)
[^ucipm-gummosis]: [UC IPM — Citrus Phytophthora Gummosis](https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/)
[^ucipm-leafminer]: [UC IPM — Citrus Leafminer](https://ipm.ucanr.edu/agriculture/citrus/citrus-leafminer/)
[^uf-hlb]: [UF/IFAS Gardening Solutions — Citrus Greening FAQ](https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/)
[^ucr-prop]: [O. J. Bier, UCR — Citrus Propagation](https://mg.ucr.edu/Citrus_Propagation.pdf)

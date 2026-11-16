---
type: Procedure
title: Establish and Maintain Sudachi
description: Siting, spacing, grafting-stock care, thorny dense-canopy thinning, and cold-margin protection for compact Citrus × sudachi trees.
status: draft
sources:
- id: ucr-sudachi
  title: Sudachi ichandrin (papeda hybrid), CRC 3471 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3471
- id: uga-b804
  title: Citrus Fruit for Southern and Coastal Georgia (Bulletin 804) — UGA Cooperative Extension
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: uga-b1589
  title: Freeze Injury and Protection Practices in Georgia Citrus (Bulletin 1589) — UGA Cooperative Extension
  resource: https://fieldreport.caes.uga.edu/publications/B1589/freeze-injury-and-protection-in-georgia-citrus/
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
    target: /crops/sudachi.md
  claims:
  - id: certified-stock-selection
    kind: recommendation
    statement: 'Establish sudachi from certified pathogen-free trees grafted onto Carrizo/C-35 citrange or trifoliate rootstocks rather than seedlings, bypassing thorny juvenility and preventing HLB/canker movement.'
    evidence:
    - source_id: ucr-sudachi
      relation: supports
      locator: Rootstocks of accession and CCPP Availability
    - source_id: uga-b804
      relation: supports
      locator: Rootstocks and Selecting and Planting Trees
    - source_id: ucr-prop
      relation: supports
      locator: Seed and Budwood Selection (pp. 5, 16)
  - id: site-soil-drainage
    kind: recommendation
    statement: 'Plant sudachi in full sun on well-drained soil (pH 6.0–7.0 outdoors) with sloped cold-air drainage and a north/west windbreak, avoiding standing water despite sudachi scion tolerance to gummosis.'
    quantity:
      property: soil_ph_target
      unit: pH
      min: 6.0
      max: 7.0
      basis: Georgia extension mineral soil pH guideline for outdoor citrus
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Soils and Site Selection
    - source_id: ucipm-phytophthora-root
      relation: supports
      locator: Symptoms and Management
    - source_id: ucr-sudachi
      relation: qualifies
      locator: 1963 WPB note (good canker and gummosis resistance)
  - id: planting-depth-spacing
    kind: recommendation
    statement: 'Space compact grafted sudachi 6–10 ft apart, set top lateral roots flush with grade with graft union clear above soil, and keep weeds and mulch 12 inches away from the trunk.'
    quantity:
      property: compact_tree_spacing
      unit: ft
      min: 6
      max: 10
      basis: compact citrus orchard spacing in UGA Bulletin 804 aligned to ~8 ft UCR mature height
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Planting Spacing, Selecting and Planting Trees, and Weeds
    - source_id: ucr-sudachi
      relation: supports
      locator: Notes and observations (~8 ft at 26 years)
    - source_id: ucipm-gummosis
      relation: supports
      locator: Prevention and Cultural Management
  - id: fertility-acclimation-cutoff
    kind: recommendation
    statement: 'Water steadily during summer fruit sizing while keeping potting mixes well-drained with rainwater where tap water is hard, and halt nitrogen fertilizing from August 1 through February 15 outdoors.'
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Fertilization and Watering
    - source_id: rhs-citrus
      relation: supports
      locator: Watering and feeding
    - source_id: uga-b1589
      relation: supports
      locator: Acclimation and Cultural Practices
  - id: pruning-thorny-wood
    kind: recommendation
    statement: 'Wearing gloves and eye protection around 5 mm axillary spines, thin crowded inner shoots after spring bloom/set using 1:9 bleach-sanitized blades, prune off persistent winter fruit mummies, and strip rootstock suckers below the graft union.'
    evidence:
    - source_id: ucr-sudachi
      relation: supports
      locator: Notes (dense canopy, 5 mm spines, 2/26/1988 mummies)
    - source_id: rhs-citrus
      relation: supports
      locator: Pruning and training
    - source_id: ucr-prop
      relation: supports
      locator: Sanitation (p. 22)
  - id: cold-margin-microsprinklers
    kind: recommendation
    statement: 'Because cultivar-specific sudachi freeze thresholds remain unverified, protect exposed graft unions in cold-margin sites with trunk wraps (not organic mulch mounds) or continuous >=10 gal/h/tree microsprinklers before freezing, and move potted trees to ~10 °C indoor shelter.'
    quantity:
      property: container_overwinter_min_temp
      unit: degC
      value: 10
      basis: RHS cool-winter bright shelter minimum for potted fruiting citrus
    evidence:
    - source_id: uga-b1589
      relation: supports
      locator: Microsprinkler Irrigation and Trunk Wraps
    - source_id: rhs-citrus
      relation: supports
      locator: Overwintering
  - id: freeze-check-diagnostics
    kind: recommendation
    statement: 'Inspect suspected HLB trees for asymmetrical blotchy mottle and aborted-seed fruit, avoid stripping leafminer-damaged flush, and verify any cold dieback by bark-scraping for green cambium while delaying freeze pruning until spring growth.'
    evidence:
    - source_id: uf-hlb
      relation: supports
      locator: What are the symptoms of HLB infection?
    - source_id: ucipm-leafminer
      relation: supports
      locator: Cultural Control
    - source_id: uga-b1589
      relation: supports
      locator: Freeze Damage and Recovery sections
---

# Establish and Maintain Sudachi

Procedure for siting, planting, training, and protecting [sudachi](../crops/sudachi.md) (*Citrus × sudachi*) trees in warm-temperate/subtropical ground plantings or movable containers.

## Purpose

Use sudachi's naturally compact stature (`~8 ft` grafted at maturity) and canker/gummosis resilience cleanly while keeping dense, spiny branches open enough for safe late-summer green picking and avoiding cold-tender autumn growth flushes.

## Prerequisites

- Obtain certified pathogen-free grafted trees or clean CCPP-equivalent budwood; never transport uncertified cuttings or citrus seed across quarantine zones.[^uga-b804][^ucr-sudachi]
- Equip gauntlet gloves, eye protection, sharp bypass snips, and `1:9` bleach-water sanitizer for pruning dense, thorny interior shoots.[^ucr-prop]
- Choose rootstock: `Carrizo`/`C-35` citrange (validated clean compatibility at 26 years on CRC 3471) or cold-hardy *Poncirus trifoliata* ('Rubidoux', 'Rich 16-6', 'Flying Dragon') / `US-812` / `US-942`; note W. P. Bitters observed slow growth and possible dwarfing behavior on sudachi scions.[^ucr-sudachi][^uga-b804]

## Steps

1. <a id="certified-stock-selection"></a>**Choose certified grafted trees:** Select grafted nursery stock rather than seedlings. Although sudachi seed is polyembryonic, seed-started citrus trees go through a multi-year thorny juvenile period before blooming.[^ucr-sudachi][^ucr-prop]
2. <a id="site-soil-drainage"></a>**Prepare frost- and water-draining site:** Place in-ground trees on sloped, full-sun sites away from enclosed frost pockets and shielded from cold winter winds; maintain `pH 6.0–7.0` in well-aerated soil.[^uga-b804] Even though sudachi shows good gummosis resistance, never sink trees in wet clay basins vulnerable to *Phytophthora* root rot.[^ucr-sudachi][^ucipm-phytophthora-root]
3. <a id="planting-depth-spacing"></a>**Space and set planting depth:** Space compact sudachi trees **`6–10 ft` (`1.8–3.0 m`)** apart (with scaffolds trained above `18–20 in`), plant top lateral roots flush with the surrounding grade, keep the graft union elevated above soil splash, and clear weeds/mulch in a **`12 in` (`30 cm`)** trunk collar.[^uga-b804][^ucr-sudachi][^ucipm-gummosis] For containers, plant in gritty, peat-free free-draining citrus compost (terracotta pots stabilize heavy canopies).[^rhs-citrus]
4. <a id="fertility-acclimation-cutoff"></a>**Schedule summer water and autumn fertility cutoff:** Keep moisture steady during June–August fruit enlargement without saturating pots (use rainwater if tap water is calcareous to prevent leaf chlorosis).[^rhs-citrus] Apply citrus fertilizer only in active spring/summer growth and **cease nitrogen fertilization from August 1 to February 15** outdoors so cooling weather below `50 °F` triggers winter quiescence.[^uga-b804][^uga-b1589]
5. <a id="pruning-thorny-wood"></a>**Manage dense thorny canopy, mummies, and suckers:** Wear puncture-resistant gloves and eye protection around **`5 mm` axillary spines** in sudachi's tightly branched interior.[^ucr-sudachi] After spring bloom/set, selectively thin crossing inner twigs and remove persistent brown "mummy" fruits left from prior seasons (sudachi fruit clings indefinitely if unpicked), wiping blades with `1:9` bleach between trees.[^ucr-sudachi][^ucr-prop][^rhs-citrus] Flush-cut any vigorous trifoliate suckers arising below the graft union.[^rhs-citrus] Do not pull citrus leafminer-curled leaves off young trees or fertilize late summer to force replacement flush.[^ucipm-leafminer]
6. <a id="cold-margin-microsprinklers"></a>**Protect against winter freezes conservatively:** Because verified experimental freeze minima specifically for *C. × sudachi* are lacking, treat marginal outdoor Zone 8 trees as frost-sensitive relative to dormant yuzu: clear row middles of tall grass for daytime soil warming, install clean trunk wraps (never damp mulch mounds against graft unions), or run `>=10 gal/hour/tree` microsprinklers on the `NW` trunk/graft side continuously before `32 °F` until thaw.[^uga-b1589] Overwinter containers indoors above `~10 °C` (`50 °F`) in good light with reduced watering.[^rhs-citrus]

## Follow-up

<a id="freeze-check-diagnostics"></a>
- **Freeze triage:** After winter cold, let damaged foliage shed and check bark by scraping gently for green (alive) vs tan/brown (dead) cambium; **wait until late spring flush exposes exact dieback margins before pruning into green wood** and reducing early nitrogen rates proportionally to canopy loss.[^uga-b1589]
- **HLB / disease vigilance:** Examine any yellowing foliage on overcast days for **asymmetrical blotchy mottle**, vein corking, or small lopsided fruit; consult your local Extension office immediately rather than trying home remedies.[^uf-hlb]

## Limits

- Direct cultivar-specific lethal temperature limits (`°C`) for *Citrus × sudachi* compared side-by-side against *Citrus × junos* were not documented in our verified literature; frost-exposure practices follow UGA cold-hardy citrus guidelines as a conservative analog.
- Container pot-up intervals and indoor pollination success vary with indoor winter humidity and light intensity and require grower observation.

[^ucr-sudachi]: [UCR Givaudan Citrus Variety Collection — Sudachi CRC 3471](https://citrusvariety.ucr.edu/crc3471)
[^uga-b804]: [UGA Cooperative Extension Bulletin 804 — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/)
[^uga-b1589]: [UGA Cooperative Extension Bulletin 1589 — Freeze Injury and Protection Practices in Georgia Citrus](https://fieldreport.caes.uga.edu/publications/B1589/freeze-injury-and-protection-in-georgia-citrus/)
[^rhs-citrus]: [RHS — Citrus: Grow Your Own](https://www.rhs.org.uk/fruit/citrus/grow-your-own)
[^ucipm-phytophthora-root]: [UC IPM — Citrus Phytophthora Root Rot](https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/)
[^ucipm-gummosis]: [UC IPM — Citrus Phytophthora Gummosis](https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/)
[^ucipm-leafminer]: [UC IPM — Citrus Leafminer](https://ipm.ucanr.edu/agriculture/citrus/citrus-leafminer/)
[^uf-hlb]: [UF/IFAS Gardening Solutions — Citrus Greening FAQ](https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/)
[^ucr-prop]: [O. J. Bier, UCR — Citrus Propagation](https://mg.ucr.edu/Citrus_Propagation.pdf)

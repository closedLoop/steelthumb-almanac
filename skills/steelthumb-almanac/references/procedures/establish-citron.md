---
type: Procedure
title: Establish, Overwinter, and Maintain Citron
description: Selecting certified or own-root ritual Citrus medica stock, overwintering containers vs frost-free siting, staking heavy limbs, trimming stout thorns, and scouting bud mite.
status: draft
sources:
- id: morton-citron
  title: Citron (Citrus medica L.) — J. Morton (1987), Fruits of Warm Climates, Purdue NewCROP
  resource: https://hort.purdue.edu/newcrop/morton/citron.html
- id: ucr-etrog
  title: Etrog citron, CRC 3891 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3891
- id: ucr-diamante
  title: Diamante citron, CRC 3523 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3523
- id: umn-indoor
  title: Growing citrus indoors — University of Minnesota Extension (D. L. Brown, 2026)
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
- id: rhs-citrus
  title: Citrus Grow Your Own — Royal Horticultural Society
  resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
- id: uga-b804
  title: Citrus Fruit for Southern and Coastal Georgia (Bulletin 804) — UGA Cooperative Extension
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: ucipm-bud-mite
  title: Citrus Bud Mite — UC IPM Pest Management Guidelines
  resource: https://ipm.ucanr.edu/agriculture/citrus/citrus-bud-mite/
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
    target: /crops/citron.md
  claims:
  - id: stock-and-lineage-choice
    kind: recommendation
    statement: 'Source certified disease-free citron from cuttings or compatible rootstocks for culinary/container use (avoiding rough lemon gummosis vulnerability and noting scion overgrowth), while restricting Sukkot Etrog production strictly to verified un-grafted seed/cutting lineage.'
    evidence:
    - source_id: ucr-etrog
      relation: supports
      locator: Growing etrogs in California
    - source_id: morton-citron
      relation: supports
      locator: Propagation (deep-planted 2–4 yr cuttings and rootstock caution)
    - source_id: ucr-diamante
      relation: supports
      locator: Rootstock of accession (C. macrophylla, Yuma Ponderosa lemon)
  - id: frost-and-container-shelter
    kind: recommendation
    statement: 'Site permanent outdoor citron only in frost-free Zone 10–11 microclimates shielded from heat, drought, and <28 °F freezes; elsewhere grow in containers overwintered indoors near 65 °F day / 55–60 °F night (or >=10–13 °C glasshouse) with 1-week shade transitions.'
    quantity:
      property: indoor_day_temperature_target
      unit: degF
      value: 65
      basis: UMN indoor citrus daytime target (dropping 5–10 °F at night)
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Varieties (mid-to-high 20s °F kill/severe injury)
    - source_id: morton-citron
      relation: supports
      locator: Climate
    - source_id: umn-indoor
      relation: supports
      locator: Growing and caring for your citrus plants
    - source_id: rhs-citrus
      relation: supports
      locator: Overwintering (10–13 °C fruiting conservatory range)
  - id: planting-and-staking
    kind: recommendation
    statement: 'Plant outdoor trees flush with surrounding soil keeping mulch 12 inches off the trunk, or plant potted citrons in acidic 1:1:1 or peat-free gritty citrus mix, keeping spring-summer feeding inside April–September and shaking indoor blossoms to set fruit.'
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Selecting and Planting Trees and Weeds
    - source_id: umn-indoor
      relation: supports
      locator: Potting mix, fertilizer, and pollination
    - source_id: ucipm-gummosis
      relation: supports
      locator: Prevention and Cultural Management
  - id: stake-and-trim-spines
    kind: recommendation
    statement: 'Keep citron pruned low after spring flush with 1:9 bleach-sanitized shears while wearing heavy gloves and eye gear, prop heavy fruit-laden branches, trim stout interfering spines to stop wind-rub scarring, and pull rootstock suckers on budded trees.'
    evidence:
    - source_id: morton-citron
      relation: supports
      locator: Culture (low pruning, branch propping, spine trimming)
    - source_id: rhs-citrus
      relation: supports
      locator: Pruning and training
    - source_id: ucr-prop
      relation: supports
      locator: Sanitation (p. 22)
  - id: bud-mite-and-hlb-checks
    kind: recommendation
    statement: 'Inspect new angular green twig buds (20× lens) and under green fruit buttons from mid-spring to autumn for citrus bud mite distortions, leave minor leafminer curl unstripped, and report asymmetrical HLB blotchy mottle to Extension.'
    evidence:
    - source_id: ucipm-bud-mite
      relation: supports
      locator: Damage and Management monitoring steps
    - source_id: ucipm-leafminer
      relation: supports
      locator: Cultural Control
    - source_id: uf-hlb
      relation: supports
      locator: What are the symptoms of HLB infection?
---

# Establish, Overwinter, and Maintain Citron

Procedure for establishing, container-overwintering, staking, and pruning thorny, frost-tender [citron](../crops/citron.md) (*Citrus medica* L.).

## Purpose

Avoid the cold-injury failures and severe fruit scarring common to true citron by separating frost-tender *C. medica* requirements from hardy *ichandarin* citrus, matching own-root vs grafted propagation to end use, propping brittle overloaded limbs, and catching bud-mite or HLB issues early.

## Prerequisites

- Confirm cultivar purpose and regional quarantine clearance before ordering trees or cuttings (`Diamante` / `Corsican` / `Buddha's Hand` for culinary/ornamental growing vs strictly **un-grafted certified seed/cutting stock** if producing Jewish Sukkot ritual *etrog*).[^ucr-etrog][^uga-b804]
- Prepare heavy leather gauntlets and safety glasses around *C. medica*'s large stout axillary spines, sharp pruners sanitized with `1:9` bleach-water between trees, sturdy wooden/bamboo branch props for fruit-bearing limbs, and a `20×` hand lens for bud-mite scouting.[^morton-citron][^ucr-prop][^ucipm-bud-mite]
- For non-tropical climates (`Zones <10`), prepare a sturdy movable pot (`1:1:1` sterile potting soil, perlite/vermiculite, and acidifying peat—or peat-free loam + grit/bark—inside a weighted terracotta container) plus a bright indoor sunroom or conservatory (`>=10–13 °C` minimum night, ideally `~65 °F` day / `55–60 °F` night).[^umn-indoor][^rhs-citrus]

## Steps

1. <a id="stock-and-lineage-choice"></a>**Choose clean, goal-matched propagation stock:**
   - **Culinary or container trees:** Purchase certified disease-free budded plants (UCR holds accessions on `Yuma Ponderosa lemon`, `C. macrophylla`, and `citremon`) or root semi-hardwood/2–4-year stem cuttings (planted deeply without stripping leaves in warm propagating beds).[^morton-citron][^ucr-diamante][^umn-indoor] Avoid `rough lemon` rootstock because of heightened gummosis vulnerability, and watch graft unions closely since vigorous citron scions tend to overgrow narrower rootstocks.[^morton-citron]
   - **Ritual *Etrog* trees:** Source **un-grafted own-root plants grown from seed or cuttings of verified un-grafted parent trees**; fruit from grafted plants or budwood descended from grafted stock is invalid for strict Sukkot observance.[^ucr-etrog]
2. <a id="frost-and-container-shelter"></a>**Match siting or seasonal indoor transitions to *C. medica*'s extreme tenderness:**
   - **Outdoors (frost-free `Zones 10–11` only):** Select a sunny, wind-sheltered, perfectly drained pocket (`pH 6.0–7.0`). Because *C. medica* delays winter dormancy and suffers wood kill in the mid-to-high 20s °F (`~-2` to `-4 °C`) as well as scorching under extreme drought/heat, protect exposed sites from cold drafts and dry winds.[^uga-b804][^morton-citron]
   - **Containers (`Zones <=9`):** Move potted citron outdoors after frost danger passes, **acclimating for several days in north-side or tree shade before full direct sun**. In autumn before nights cool near frost, shade-acclimate for **`~1 week`** before moving indoors to avoid severe leaf drop (`~65 °F` days, `5–10 °F` cooler nights, or cool `10–13 °C` glasshouse).[^umn-indoor][^rhs-citrus]
3. <a id="planting-and-staking"></a>**Set crown depth, water cleanly, and feed spring–summer only:** Set outdoor trees with top lateral roots level with soil surface and keep **all mulch and weeds `12 in` clear of the trunk** (especially critical on own-rooted cuttings lacking *Phytophthora*-resistant rootstocks).[^uga-b804][^ucipm-gummosis] Water potted trees thoroughly when top soil dries slightly (using rainwater where tap water is hard to prevent chlorosis), flush back winter watering indoors, apply acid-formulated half-strength citrus fertilizer only from **April through August/September**, and **gently flick or shake open indoor flowers** to set fruit without bees.[^umn-indoor][^rhs-citrus]
4. <a id="stake-and-trim-spines"></a>**Keep trees low, prop burdened limbs, and trim scarring thorns:** Prune citron shrubs low (`8–15 ft` ceiling) after spring bloom/set, removing crossing/overlong shoots with `1:9` bleach-sanitized blades.[^morton-citron][^ucr-prop] As fruits swell, **prop heavy lower branches cleanly off damp soil** and **clip back sharp stout spines directly adjacent to developing fruits** so wind sway cannot scratch/puncture rinds.[^morton-citron] On grafted plants, strip any rootstock suckers arising below the union promptly.[^rhs-citrus]
5. <a id="bud-mite-and-hlb-checks"></a>**Scout high-impact citron pests and viral/bacterial disorders:**
   - **Citrus bud mite & mites:** From mid-spring through autumn, inspect angular green twig buds (dissecting or checking under a `20×` lens) and lift green fruit buttons (`1.25–2 in` fruit) if shooting growth rosettes or flowers/fruit twist grotesquely; wash indoor leaves (top and underside) regularly against scale, whitefly, and spider mites, remembering oil sprays pose phytotoxicity risks on green-stage rind/hot weather.[^ucipm-bud-mite][^umn-indoor]
   - **HLB & leafminer:** Do not strip leafminer-curled flush or force late-summer tender growth; inspect yellow leaves in diffuse/overcast light for **asymmetrical blotchy mottle**, lopsided fruit, or aborted seeds (suspect **HLB** -> call Extension immediately).[^ucipm-leafminer][^uf-hlb]

## Follow-up

- Inspect graft-union ridges on budded trees for scion-overgrowth girdling or basal *Phytophthora* bark gumming; keep organic soil/mulch scraped away from the crown.[^morton-citron][^ucipm-gummosis]
- Remove over-sized aged fruits that would otherwise remain attached for years and snap branches.[^morton-citron]

## Limits

- Quantitative cultivar-by-cultivar freeze-death curves (`°C`) within *C. medica* (e.g., comparing `'Diamante'`, `'Corsican'`, `'Etrog'`, and `'Buddha’s Hand'`) are not established side-by-side; treat all morphotypes as frost-intolerant below `~30 °F` (`-1 °C`) until protected indoors.
- Bud-mite feeding thresholds are not economically established up to high infestation percentages; confirm bud damage physically before spraying oil near hot periods or preharvest.[^ucipm-bud-mite]

[^morton-citron]: [Morton (1987) — Citron (Citrus medica L.), Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/citron.html)
[^ucr-etrog]: [UCR Givaudan Citrus Variety Collection — Etrog citron CRC 3891](https://citrusvariety.ucr.edu/crc3891)
[^ucr-diamante]: [UCR Givaudan Citrus Variety Collection — Diamante citron CRC 3523](https://citrusvariety.ucr.edu/crc3523)
[^umn-indoor]: [University of Minnesota Extension — Growing citrus indoors](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors)
[^rhs-citrus]: [RHS — Citrus: Grow Your Own](https://www.rhs.org.uk/fruit/citrus/grow-your-own)
[^uga-b804]: [UGA Cooperative Extension Bulletin 804 — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/)
[^ucipm-bud-mite]: [UC IPM Pest Management Guidelines — Citrus Bud Mite](https://ipm.ucanr.edu/agriculture/citrus/citrus-bud-mite/)
[^ucipm-gummosis]: [UC IPM Pest Management Guidelines — Citrus Phytophthora Gummosis](https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/)
[^ucipm-leafminer]: [UC IPM Pest Management Guidelines — Citrus Leafminer](https://ipm.ucanr.edu/agriculture/citrus/citrus-leafminer/)
[^uf-hlb]: [UF/IFAS Gardening Solutions — Citrus Greening FAQ](https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/)
[^ucr-prop]: [O. J. Bier, UCR — Citrus Propagation](https://mg.ucr.edu/Citrus_Propagation.pdf)

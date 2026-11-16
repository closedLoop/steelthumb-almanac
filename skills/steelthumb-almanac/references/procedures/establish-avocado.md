---
type: Procedure
title: "Establish, mound, and protect avocado trees"
description: "Pair Type A and Type B cultivars, select Phytophthora-tolerant or calcareous-adapted rootstocks, build elevated mounds with gypsum and coarse mulch, irrigate without saturating shallow feeder roots, fertilize without salt burn, and protect trees from freeze and sunburn."
status: draft
sources:
  - id: uf-mg213
    title: "UF/IFAS Extension (MG213 / CIR1034) — Avocado Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG213/pdf
  - id: ucr-flowering
    title: "UC Riverside Avocado Variety Collection — Avocado Flowering Basics"
    resource: https://avocado.ucr.edu/avocado-flowering-basics
  - id: ucr-flowering-fig4
    title: "UC Riverside Avocado Variety Collection — Avocado Flowering Basics Figure 4"
    resource: https://avocado.ucr.edu/avocado-flowering-basics/figure-04
  - id: uc-ipm-root-rot
    title: "UC IPM — Phytophthora Root Rot of Avocado"
    resource: https://ipm.ucanr.edu/agriculture/avocado/phytophthora-root-rot/
  - id: uc-ipm-culture
    title: "UC IPM — Cultural Tips for Growing Avocado"
    resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-avocado/
  - id: ucanr-plant-pdf
    title: "UC Master Gardeners of Orange County — Avocado Tree: How to Plant"
    resource: https://ucanr.edu/sites/default/files/2025-03/Avocado_Tree_How_to_Plant.pdf
  - id: ucanr-303453
    title: "UCCE San Diego / Bender — Phytophthora Root Rot of Avocado Management"
    resource: https://ucanr.edu/sites/default/files/2019-05/303453.pdf
  - id: ucanr-169687
    title: "UCCE San Diego / Bender — Avocado Tree Planting"
    resource: https://ucanr.edu/sites/default/files/2013-07/169687.pdf
  - id: morton-avocado
    title: "Purdue NewCROP / Morton (1987) — Avocado (Persea americana)"
    resource: https://hort.purdue.edu/newcrop/morton/avocado_ars.html
steelthumb:
  ontology_version: "0.2"
  license: MIT
  claims:
    - id: certified-stock-and-pairs
      kind: recommendation
      statement: "Start exclusively with certified Phytophthora-free and ASBVd-tested grafted nursery trees on site-matched rootstocks (clonal Dusa, Zentmyer, Uzi, Latas, or Duke 7 where root rot threatens; West Indian seedlings on calcareous high-pH or saline soils), and interplant complementary Type A and Type B cultivars within 1–4 tree rows where cool springs restrict floral phase overlap."
      applicability:
        conditions: "In warm coastal California, single Hass trees set modest fruit on warm overlap days, yet nearby Type B pollinizers (Fuerte, Bacon, Zutano, Ettinger, Sharwil) improve set under cool bloom; in Florida, pair Type A (Simmonds, Waldin, Lula, Choquette) with Type B (Donnie/Pollock/Booth 8/Monroe/Brogdon/Brookslate — note Donnie is A, Pollock/Monroe/Booth 8 are B per Table 2)."
      evidence:
        - source_id: uc-ipm-root-rot
          relation: supports
          locator: "Rootstocks / Nursery Stock Sanitation"
        - source_id: ucr-flowering
          relation: supports
          locator: "Table 1 / Do We Need Pollinators"
        - source_id: ucr-flowering-fig4
          relation: supports
          locator: "Type A vs Type B Timing"
        - source_id: uf-mg213
          relation: supports
          locator: "Pollination / Table 2 / Propagation"
    - id: site-spacing-and-mounding
      kind: recommendation
      statement: "Choose full-sun, wind-sheltered ground with water table at least 3 ft deep and target soil pH 6.0–6.5 (higher on natural limestone), space trees 23–30+ ft apart (closer only with disciplined topping/hedging), and plant 1 inch proud of grade on an elevated berm or mound (1–2 ft high by 3–5 ft wide on heavy clay; 2–3 ft by 4–10 ft on sandy high-water-table ground) without burying the root collar or amending the backfill hole heavily."
      quantity:
        property: clay_berm_height
        min: 1
        max: 2
        unit: ft
      applicability:
        conditions: "Never leave pot-soil interfaces dry or drop tender roots into impermeable clay basins that pond rainfall."
      evidence:
        - source_id: ucanr-plant-pdf
          relation: supports
          locator: "Site Selection / Planting on a Mound"
        - source_id: uf-mg213
          relation: supports
          locator: "Site Selection / Spacing / Planting"
        - source_id: uc-ipm-culture
          relation: supports
          locator: "Planting"
        - source_id: ucanr-169687
          relation: supports
          locator: "Hole Preparation and Planting"
        - source_id: morton-avocado
          relation: supports
          locator: "Soil / Spacing"
    - id: gypsum-coarse-mulch-irrigation
      kind: recommendation
      statement: "Incorporate 10–25 lb of agricultural gypsum per tree under a 4–6 inch layer of coarse woody mulch pulled several inches clear of the trunk collar, whitewash exposed young bark with 50:50 white interior latex paint and water to prevent sunburn, and irrigate deeply on the outer feeder-root zone (~2 inches per week in peak summer or as top soil dries) without puddling or wetting the trunk."
      quantity:
        property: coarse_mulch_depth
        min: 4
        max: 6
        unit: in
      applicability:
        conditions: "Soluble calcium from gypsum interferes with Phytophthora cinnamomi sporangium formation and zoospore motility while coarse high-C:N wood chips encourage suppressive microbial activity and reduce surface moisture loss."
      evidence:
        - source_id: uc-ipm-root-rot
          relation: supports
          locator: "Gypsum / Mulch"
        - source_id: ucanr-303453
          relation: supports
          locator: "Gypsum / Mulch / Irrigation"
        - source_id: uc-ipm-culture
          relation: supports
          locator: "Irrigating / Mulch / Sunburn"
        - source_id: ucanr-plant-pdf
          relation: supports
          locator: "Watering / Mulching"
    - id: balanced-fertility-and-canopy-cap
      kind: recommendation
      statement: "Feed mineral/sandy-soil trees modest split nitrogen plus zinc (ramping from 1 tbsp urea three times in Year 1 up to ~1 lb actual N/yr by Year 5 in California, or 6-6-6-2 shifting toward 8-3-9-2 plus soil-drenched EDDHA chelated iron on alkaline Florida limestone), avoid high nitrogen applications during bloom, and prune selectively after harvest to cap backyard canopy height at 10–15 ft for spray and harvest access."
      quantity:
        property: yard_canopy_height_cap
        min: 10
        max: 15
        unit: ft
      applicability:
        conditions: "Protect young trees at first-year frost warnings, especially West Indian scions injured near 28–32 °F."
      evidence:
        - source_id: uc-ipm-culture
          relation: supports
          locator: "Fertilizing / Training and Pruning"
        - source_id: uf-mg213
          relation: supports
          locator: "Fertilizer / Table 4 / Pruning / Cold Protection"
        - source_id: morton-avocado
          relation: supports
          locator: "Spacing / Culture"
  relations:
    - predicate: applies_to
      target: /crops/avocado.md
---

# Establish, mound, and protect avocado trees

Build a well-aerated root zone, pair complementary Type A and Type B cultivars, and protect young and bearing [avocado](../crops/avocado.md) trees from *Phytophthora cinnamomi*, salt burn, sunburn, and freezes.

## Selecting clean trees and pairing Type A and Type B partners

<a id="certified-stock-and-pairs"></a>
1. **Procure certified pathogen-free clonal trees:** Insist on nursery stock grown under heat-treated seed (`120–122 °F` for `30 min`) and Phytophthora-free sanitation, ideally grafted onto root-rot-tolerant clonal rootstocks (`'Dusa'`, `'Zentmyer'`, `'Uzi'`, `'Latas'`, or `'Duke 7'`) on clay or suspect soils, or **West Indian** rootstocks on alkaline/calcareous or saline sites.[^uc-ipm-root-rot][^morton-avocado] Avoid trees propagated from backyard scions unless tested free of avocado sunblotch viroid (ASBVd).[^uc-ipm-root-rot]
2. **Match Type A + B bloom clocks:** Each flower opens female first and male second (`Type A`: female Day 1 morning, male Day 2 afternoon — `'Hass'`, `'Reed'`, `'Lamb Hass'`, `'Pinkerton'`, `'Gwen'`, `'Simmonds'`, `'Waldin'`, `'Lula'`, `'Choquette'`; `Type B`: female Day 1 afternoon, male Day 2 morning — `'Fuerte'`, `'Bacon'`, `'Zutano'`, `'Ettinger'`, `'Sharwil'`, `'Pollock'`, `'Booth 8'`, `'Monroe'`, `'Brogdon'`, `'Brookslate'`).[^ucr-flowering][^ucr-flowering-fig4][^uf-mg213] Place at least one compatible opposite-type pollinizer within `1–4` tree rows for foraging honeybees (`~1–4` tree radius), especially in cooler spring zones.[^ucr-flowering]

## Site drainage, spacing, and elevated mounding

<a id="site-spacing-and-mounding"></a>
1. **Verify internal drainage before digging:** Select a sunny, wind-sheltered slope (thermal air drainage helps protect frost-sensitive races; Mexican `24–28 °F`, Guatemalan `26–30 °F`, West Indian `28–32 °F`) where the seasonal water table sits `>=3 ft` below grade with no shallow hardpan.[^uf-mg213][^morton-avocado]
2. **Space for mature canopy spread:** Plant standard orchard/yard trees `23–30+ ft` apart (`25–35 ft` in deep fertile soil), reserving `12–15 ft` high-density spacing only where annual height control will be maintained.[^uf-mg213][^morton-avocado]
3. **Plant 1 in proud on a structural mound:** On heavy clay or flatwoods sand, construct a gentle berm or mound (`1–2 ft` high × `3–5 ft` across on clay per UCCE Orange County; `2–3 ft` high × `4–10 ft` across on Florida high-water-table sands) rather than excavating a deep teacup basin.[^ucanr-plant-pdf][^uf-mg213] Dig a hole no deeper than the root ball and roughly twice as wide without heavy organic backfill inside the hole, set the root ball `1 in` high, and backfill cleanly with native soil.[^uc-ipm-culture][^ucanr-169687][^ucanr-plant-pdf]

## Gypsum, coarse mulch, irrigation, and trunk protection

<a id="gypsum-coarse-mulch-irrigation"></a>
1. **Apply gypsum and coarse mulch:** Spread `10–25 lb` of agricultural gypsum (`CaSO4`) around each tree root zone (up to `25 lb/tree` in UCCE root-rot programs) and cover with `4–6 in` of coarse woody yard-waste mulch pulled well clear of the trunk collar so water never traps against basal bark; soluble calcium suppresses *Phytophthora cinnamomi* zoospore discharge and motility while coarse mulch feeds antagonistic microbes.[^uc-ipm-root-rot][^ucanr-303453][^ucanr-plant-pdf]
2. **Paint exposed young bark:** Coat exposed green trunk and scaffold wood with `50:50` white interior water-based latex paint and water to prevent bark cracking and sunburn until foliage self-shades.[^uc-ipm-culture]
3. **Irrigate the feeder roots deeply:** Avocado feeder roots sit densely in the upper soil layers. Apply deep irrigation off the trunk—about `2 in/week` equivalent in warm dry summer weather, checking soil at `4–6 in` depth so intervals keep soil moist yet aerobic rather than waterlogged—and lease young trees off frequent spot-watering once established.[^uc-ipm-culture][^ucanr-303453][^ucanr-plant-pdf]

## Split fertility, zinc/iron correction, and size pruning

<a id="balanced-fertility-and-canopy-cap"></a>
1. **Feed lightly and ramp carefully:** Avoid burning sensitive surface roots with high salt loads. In California mineral soils, feed roughly `1 tbsp` nitrogen source three times during Year 1, ramping gradually to `~1 lb` actual nitrogen per year by Year 5+ plus foliar or soil-applied zinc when mottled small-leaf symptoms appear.[^uc-ipm-culture] In Florida sandy/limestone soils, split complete balanced mixes (`6-6-6-2` shifting to `8-3-9-2` on bearing trees) `4–6` times annually during warm growth and apply chelated iron (`FeEDDHA 138`) as a root drench `2–4` times yearly to prevent alkaline lime chlorosis.[^uf-mg213] Avoid pushing heavy nitrogen flush right through peak bloom.[^morton-avocado]
2. **Cap canopy height at 10–15 ft:** Pinch or selectively head upright shoots after harvest to maintain an accessible `10–15 ft` bearing dome in home gardens, remembering that severe bare-limb topping exposes bark to fatal sunburn unless whitewashed immediately.[^uf-mg213][^uc-ipm-culture]

[^uf-mg213]: [UF/IFAS Extension (MG213 / CIR1034) — Avocado Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG213/pdf).
[^ucr-flowering]: [UC Riverside Avocado Variety Collection — Avocado Flowering Basics](https://avocado.ucr.edu/avocado-flowering-basics).
[^ucr-flowering-fig4]: [UC Riverside Avocado Variety Collection — Avocado Flowering Basics Figure 4](https://avocado.ucr.edu/avocado-flowering-basics/figure-04).
[^uc-ipm-root-rot]: [UC IPM — Phytophthora Root Rot of Avocado](https://ipm.ucanr.edu/agriculture/avocado/phytophthora-root-rot/).
[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Avocado](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-avocado/).
[^ucanr-plant-pdf]: [UC Master Gardeners of Orange County — Avocado Tree: How to Plant](https://ucanr.edu/sites/default/files/2025-03/Avocado_Tree_How_to_Plant.pdf).
[^ucanr-303453]: [UCCE San Diego / Bender — Phytophthora Root Rot of Avocado Management](https://ucanr.edu/sites/default/files/2019-05/303453.pdf).
[^ucanr-169687]: [UCCE San Diego / Bender — Avocado Tree Planting](https://ucanr.edu/sites/default/files/2013-07/169687.pdf).
[^morton-avocado]: [Purdue NewCROP / Morton (1987) — Avocado (Persea americana)](https://hort.purdue.edu/newcrop/morton/avocado_ars.html).

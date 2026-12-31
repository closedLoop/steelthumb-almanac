---
type: Procedure
title: 'Establish amaranth microgreens: warm germination and damping-off prevention'
status: draft
sources:
- id: sdsu-microgreens
  title: Growing Microgreens at Home (South Dakota State University Extension)
  resource: https://extension.sdstate.edu/growing-microgreens-home
- id: psu-damping-off
  title: Damping-Off (Penn State Extension Plant Pathology)
  resource: https://extension.psu.edu/damping-off
- id: lsu-microgreens
  title: 'Microgreens: Small Plants, Big Flavors (LSU AgCenter)'
  resource: https://www.lsuagcenter.com/articles/page1625257098667
- id: umd-microgreens
  title: Growing Microgreens and Baby Greens Indoors (University of Maryland Extension)
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: johnny-prod
  title: 'Micro Greens Production: Growing From Seed (Johnny''s Selected Seeds)'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: johnny-garnet-2247
  title: 'Amaranth, Garnet Red Organic Microgreen Seed (Johnny''s Selected Seeds 2247MG)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-garnet-red-organic-microgreen-seed-2247MG.html
- id: digioia-2023
  title: 'Yield performance, mineral profile, and nitrate content in a selection of seventeen microgreen species (Di Gioia et al., 2023)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
- id: kyriacou-2019
  title: 'Genotype-Specific Modulatory Effects of Select Spectral Bandwidths on the Nutritive and Phytochemical Composition of Microgreens (Kyriacou et al., 2019)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
- id: bucky-2024
  title: 'Blue LED spectrum boosts betalains and phenols in Amaranthus tricolor Red Aztec microgreens (Bucky et al., 2024)'
  resource: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
- id: souza-2025
  title: 'Seeding density and electrical conductivity for Amaranthus cruentus cv. Asteca microgreens (Souza et al., 2025)'
  resource: https://revista.lapprudes.net/RM/en/article/download/1573/1451
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/amaranth-microgreens.md
  claims:
  - id: establish-amaranth-untreated-dry-seed
    kind: recommendation
    statement: Use untreated or certified organic food-safe seed and broadcast dry without pre-soaking, targeting about 7.5 g per standard 1020 tray (7.5 to 8.0 seeds/cm2, or 67 to 70 g/m2 in Asteca trials).
    applicability:
      conditions: Standard 10x20-inch indoor propagation flats or equivalent hydroponic mats.
    quantity:
      property: seeding_rate
      unit: seeds/cm2
      min: 7.5
      max: 8.0
    evidence:
    - source_id: sdsu-microgreens
      relation: supports
      locator: Seed selection warning against fungicide/insecticide-treated packet seed
    - source_id: johnny-garnet-2247
      relation: supports
      locator: Trial rate 7.5 g per 1020 tray, unsoaked
    - source_id: digioia-2023
      relation: supports
      locator: Garnet red 7.5 seeds/cm2 seeding density
    - source_id: kyriacou-2019
      relation: supports
      locator: Red garnet 8 seeds/cm2 seeding density
    - source_id: souza-2025
      relation: qualifies
      locator: Optimal Asteca density 67 g/m2 (at 2.0 dS/m) to 70 g/m2 (at 1.0 dS/m)
  - id: establish-amaranth-warm-bed-light-mist
    kind: recommendation
    statement: Pre-wet sterile fine coir-vermiculite (such as 75:25) or peat mix evenly before sowing, warm the root zone to 70 to 75 °F (or 25 °C in controlled rooms), cover lightly without compressing mud, and use only light surface misting until emergence at 2 to 3.5 days.
    applicability:
      conditions: Pre-emergence phase in indoor trays prior to root anchoring.
    quantity:
      property: germination_window
      unit: d
      min: 2.0
      max: 3.5
    evidence:
    - source_id: bucky-2024
      relation: supports
      locator: 75:25 coir-vermiculite mix, 2 d dark cover at 25 °C
    - source_id: johnny-garnet-2247
      relation: supports
      locator: 3.5 day average germination period
    - source_id: psu-damping-off
      relation: supports
      locator: 70 to 75 °F bottom heat and strict avoidance of oversaturated germination surfaces
    - source_id: umd-microgreens
      relation: supports
      locator: Surface sowing and gentle misting to settle fine seed without burying
  - id: establish-amaranth-early-un-dome-bottom-water
    kind: recommendation
    statement: Remove humidity domes or blackout lids 1 to 2 days after germination (about 2 days dark total in chamber setups), switch immediately to gentle bottom-watering or sub-root irrigation, and run horizontal fans to prevent Pythium damping-off.
    applicability:
      conditions: Emerged magenta hypocotyls past radicle anchoring in humid or indoor environments.
    quantity:
      property: dome_removal_after_germ
      unit: d
      min: 1
      max: 2
    evidence:
    - source_id: lsu-microgreens
      relation: supports
      locator: Uncover trays 1 to 2 days post-germination and bottom-water onward
    - source_id: bucky-2024
      relation: supports
      locator: Uncover after 2 d dark period under controlled humidity 70 to 75% RH
    - source_id: kyriacou-2019
      relation: supports
      locator: Wash-bottle sub-root watering to keep fragile stems dry
    - source_id: johnny-prod
      relation: supports
      locator: Continuous airflow and bottom hydration once roots establish
  - id: establish-amaranth-light-and-ec
    kind: recommendation
    statement: After uncovering, provide bright cool LED lighting (with elevated blue fraction where deeper betalain color is desired) and supply 1.0 to 1.8 dS/m dilute nutrient solution on inert coir or foam beds, while plain clean water suffices on nutrient-amended peat mixes.
    applicability:
      conditions: Post-blackout canopy growth phase on either unfertilized inert media or pre-charged peat substrates.
    quantity:
      property: solution_ec_inert
      unit: dS/m
      min: 1.0
      max: 1.8
    evidence:
    - source_id: bucky-2024
      relation: supports
      locator: EC 1.7 to 1.8 dS/m fertigation and higher blue LED spectrum effect
    - source_id: souza-2025
      relation: supports
      locator: Optimal Asteca EC 1.0 to 2.0 dS/m on phenolic foam
    - source_id: johnny-prod
      relation: qualifies
      locator: Pre-moistened peat/coir tray mix grown with clean water in short-cycle production
---
This procedure establishes [amaranth microgreens](../crops/amaranth-microgreens.md) inside [indoor microgreen trays](../systems/indoor-microgreen-trays.md) with explicit thermal and moisture controls designed to prevent *Pythium* damping-off, aligned with hygienic water handling in the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md).[^psu-damping-off][^johnny-prod]

<a id="establish-amaranth-untreated-dry-seed"></a>
1. **Verify clean, untreated seed and measure dry seeding weight**: Use only untreated or organic seed labeled for microgreens or edible greens—never chemically treated garden seed—and avoid pre-soaking, which makes fine *Amaranthus* seed glue into suffocating clumps.[^sdsu-microgreens][^johnny-garnet-2247] Weigh roughly 7.5 g of seed per 1020 tray (or target 7.5 to 8.0 seeds/cm2 in 'Garnet Red'; 67 to 70 g/m2 in 'Asteca' trays) for a uniform single-layer carpet without double-stacked mounds.[^johnny-garnet-2247][^digioia-2023][^kyriacou-2019][^souza-2025]

<a id="establish-amaranth-warm-bed-light-mist"></a>
2. **Prepare a warm, pre-moistened fine bed and mist gently to anchor seed**: Sanitize trays thoroughly, fill evenly with fine peat/compost mix, 75:25 coir:vermiculite, or clean hydroponic foam, and moisten evenly to field capacity before scattering seed (leaving no standing puddles).[^psu-damping-off][^bucky-2024][^souza-2025] Scatter dry seed evenly across the surface without deep soil burial, mist lightly once to seat seeds against damp fibers, apply a loose breathable blackout cover (avoiding heavy stacked bricks that compact wet fine seed into mud), and hold the seed zone at 70 to 75 °F (or 25 °C in chambers) during the 2 to 3.5 day emergence window.[^umd-microgreens][^psu-damping-off][^bucky-2024][^johnny-garnet-2247] Do not re-mist repeatedly unless the upper 1 to 2 mm visibly dries out; cold, saturated surface film (`<68 °F`) triggers rapid damping-off losses.[^psu-damping-off]

<a id="establish-amaranth-early-un-dome-bottom-water"></a>
3. **Uncover promptly, switch to gentle bottom watering, and maximize airflow**: Once tiny magenta hooks and radicles anchor (usually day 2 in warm chambers or within 1 to 2 days after visible germination in room-temp flats), remove humidity domes or lids immediately rather than pushing prolonged tall blackout.[^bucky-2024][^lsu-microgreens] Transition at once to shallow bottom-watering pulses (draining unabsorbed reservoir water promptly) or careful sub-root wash-bottle irrigation below the canopy, and aim gentle continuous horizontal fan airflow across tray edges so hypocotyl collars stay dry.[^lsu-microgreens][^kyriacou-2019][^johnny-prod]

<a id="establish-amaranth-light-and-ec"></a>
4. **Supply strong light and match EC to substrate**: Position grow LEDs closely enough to sustain upright crimson hypocotyls without overheating stems (increasing blue spectrum fraction deepens betalain reds in *A. tricolor* 'Red Aztec').[^bucky-2024] On inert foam or low-nutrient coir:vermiculite, deliver dilute balanced nutrient solution around 1.0 to 1.8 dS/m via bottom pulses; the nitrate content of a harvested crop cannot be inferred from using water alone on an enriched mix; see the [assay scope note](../sources/amaranth-microgreens-research.md#assay-scope).[^bucky-2024][^souza-2025][^johnny-prod]

[^sdsu-microgreens]: South Dakota State University Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^psu-damping-off]: Penn State Extension Plant Pathology, *Damping-Off*: https://extension.psu.edu/damping-off
[^lsu-microgreens]: LSU AgCenter, *Microgreens: Small Plants, Big Flavors*: https://www.lsuagcenter.com/articles/page1625257098667
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-garnet-2247]: Johnny's Selected Seeds, *Amaranth, Garnet Red Organic Microgreen Seed (2247MG)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-garnet-red-organic-microgreen-seed-2247MG.html
[^digioia-2023]: Di Gioia et al. (2023), *Frontiers in Plant Science* 14:1220691: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
[^kyriacou-2019]: Kyriacou et al. (2019), *Frontiers in Plant Science* 10:1501: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
[^bucky-2024]: Bucky et al. (2024), *Frontiers in Nutrition* 11:1386988: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
[^souza-2025]: Souza et al. (2025), *Revista de la Facultad de Agronomia* / Lapprudes Amaranthus cruentus 'Asteca': https://revista.lapprudes.net/RM/en/article/download/1573/1451

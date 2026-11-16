---
type: Procedure
title: 'Establish mizuna microgreens: unsoaked seeding, short blackout, and airflow hygiene'
status: draft
sources:
- id: sdsu-microgreens
  title: Growing Microgreens at Home (South Dakota State University Extension)
  resource: https://extension.sdstate.edu/growing-microgreens-home
- id: umd-microgreens
  title: Growing Microgreens and Baby Greens Indoors (University of Maryland Extension)
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: psu-microgreens
  title: Growing Microgreens (Penn State Extension)
  resource: https://extension.psu.edu/growing-microgreens
- id: psu-damping-off
  title: Damping-Off (Penn State Extension Plant Pathology)
  resource: https://extension.psu.edu/damping-off
- id: lsu-microgreens
  title: 'Microgreens: Small Plants, Big Flavors (LSU AgCenter)'
  resource: https://www.lsuagcenter.com/articles/page1625257098667
- id: johnny-prod
  title: 'Micro Greens Production: Growing From Seed (Johnny''s Selected Seeds)'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: johnny-mizuna-2883
  title: 'Mizuna Organic Microgreen Seed (Johnny''s Selected Seeds 2883MG)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-organic-microgreen-seed-2883MG.html
- id: kyriacou-2021
  title: 'Developmental Stage and Genotype Shape Bioactive Phytochemicals in Microgreens (Kyriacou et al., 2021)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
- id: najera-2024
  title: 'Agro-industrial compost ratios modify yield and nitrate compliance in Mizuna Red Empire F1 microgreens (Najera et al., 2024)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10901005
- id: pmc-8781578
  title: 'Continuous 24 h LED illumination effects on mizuna microgreens (PMC8781578, 2022)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8781578
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/mizuna-microgreens.md
  claims:
  - id: establish-mizuna-dry-density
    kind: recommendation
    statement: Sow untreated dry mizuna seed directly without pre-soaking at about 9.5 to 15 g per 1020/12x20 tray (or roughly 3 to 7 seeds/cm2 depending on seed count and budget) on pre-moistened clean media.
    applicability:
      conditions: Standard indoor 1020/12x20 propagation trays or hydroponic capillary mats.
    quantity:
      property: tray_seeding_rate
      unit: g/tray
      min: 9.5
      max: 15
    evidence:
    - source_id: sdsu-microgreens
      relation: supports
      locator: Untreated or organic edible microgreen seed selection
    - source_id: johnny-mizuna-2883
      relation: supports
      locator: 9.5 g per 1020 tray trial rate, unsoaked
    - source_id: psu-microgreens
      relation: supports
      locator: 10 to 15 g seed rate per 12x20-inch tray
    - source_id: kyriacou-2021
      relation: qualifies
      locator: Dense controlled-environment planting at 70,000 seeds/m2 (7 seeds/cm2)
  - id: establish-mizuna-substrate-nitrate-cap
    kind: recommendation
    statement: Use clean peat-perlite/coir mix or cap compost inclusion at 50:50 agro-compost:peat, avoiding >=75% rich compost or heavy soluble nitrogen feeds so rapid growth stays well under regulatory shoot nitrate ceilings.
    applicability:
      conditions: Organic compost blends and fertigated peat/mat setups for nitrate-accumulating Brassica rapa.
    quantity:
      property: safe_compost_cap
      unit: '%'
      value: 50
    evidence:
    - source_id: najera-2024
      relation: supports
      locator: 50:50 agro-compost:peat compliant 15-35% below EU nitrate limit vs 75:25 exceeding limit by 30%
    - source_id: johnny-prod
      relation: qualifies
      locator: Plain water cultivation in balanced tray soil mixes
  - id: establish-mizuna-short-blackout-airflow
    kind: recommendation
    statement: Hold trays covered in dark for a short 2 to 3 day window around 70 to 75 °F (23 to 24 °C), then lift domes within 1 to 2 days after emergence, switch to bottom watering, and maintain steady fan airflow to avoid high-humidity damping-off.
    applicability:
      conditions: Rapidly germinating brassica canopy transition from blackout to lighted shelf.
    quantity:
      property: blackout_days
      unit: d
      min: 2
      max: 3
    evidence:
    - source_id: kyriacou-2021
      relation: supports
      locator: 2 day dark 24 °C germination prior to LED lighting
    - source_id: najera-2024
      relation: supports
      locator: 2 day dark incubation at 23 °C
    - source_id: umd-microgreens
      relation: supports
      locator: Roughly 36 h brassica germination at 72 °F
    - source_id: lsu-microgreens
      relation: supports
      locator: Dome removal 1 to 2 d after germination and bottom watering
    - source_id: psu-damping-off
      relation: supports
      locator: Moisture management and horizontal airflow to prevent stem rot
  - id: establish-mizuna-light-schedule
    kind: recommendation
    statement: Once uncovered, place shoots under ~300 PPFD LEDs for 16 h/day (or up to continuous 24 h LED illumination when maximizing 12 DAS fresh weight and antioxidants without leaf injury).
    applicability:
      conditions: Post-blackout indoor shelf lighting at moderate temperature (~18 to 24 °C).
    quantity:
      property: photoperiod_range
      unit: h
      min: 16
      max: 24
    evidence:
    - source_id: kyriacou-2021
      relation: supports
      locator: 300 PPFD at 24/18 °C day/night cycle
    - source_id: pmc-8781578
      relation: supports
      locator: 24 h continuous LED increased biomass and antioxidant content without photodamage
---
This procedure establishes fast, crisp [mizuna microgreens](../crops/mizuna-microgreens.md) inside [indoor microgreen trays](../systems/indoor-microgreen-trays.md) while preventing trapped-humidity damping-off and excess nitrate buildup, following clean-water sanitation from the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md).[^johnny-prod][^psu-damping-off]

<a id="establish-mizuna-dry-density"></a>
1. **Broadcast untreated dry seed cleanly without pre-soaking**: Choose untreated or organic culinary-grade seed and skip any pre-soak—moist *Brassica rapa* seeds clump together and spread patchily.[^sdsu-microgreens][^umd-microgreens] Evenly broadcast roughly 9.5 g of seed per 1020 tray (matching Johnny's trial benchmark) or 10 to 15 g across a slightly larger 12x20-inch tray; commercial hydroponic chambers go denser up to 7 seeds/cm2 when strong fan airflow is guaranteed.[^johnny-mizuna-2883][^psu-microgreens][^kyriacou-2021]

<a id="establish-mizuna-substrate-nitrate-cap"></a>
2. **Match substrate fertility to mizuna's high nitrate uptake**: Pre-wet sterile peat/coir tray media evenly to damp sponge moisture before sowing. If blending organic compost for yield vigor, cap compost at 50:50 compost:peat—which tripled yield smoothly below EU nitrate limits in Najera et al.—rather than 75% compost or heavy nitrogen feeds that push shoot nitrate excessively high.[^najera-2024][^johnny-prod]

<a id="establish-mizuna-short-blackout-airflow"></a>
3. **Use a short blackout and un-dome quickly with strong airflow**: Mist the dry seed surface once lightly to ensure fiber contact, cover with an opaque tray or breathable dome at 70 to 75 °F (23 to 24 °C), and expect radicle cracks within 36 hours to 3 days.[^umd-microgreens][^kyriacou-2021][^johnny-mizuna-2883] End blackout after just 2 to 3 days (and never hold humidity domes beyond 1 to 2 days past emergence), transition at once to shallow bottom watering so hypocotyl bases dry between pulses, and run continuous gentle air movement across the dense green carpet to prevent *Pythium* collapse.[^kyriacou-2021][^najera-2024][^lsu-microgreens][^psu-damping-off]

<a id="establish-mizuna-light-schedule"></a>
4. **Open under crisp bright LEDs**: Illuminate at ~300 PPFD for 16 h/day (or 24 h continuous LED photoperiods in climate-controlled shelves where maximizing 12-day fresh mass and phenolic antioxidants without leaf burn is desired).[^kyriacou-2021][^pmc-8781578] Verify white fuzzy taproot hairs near radicles disappear when lightly misted before misdiagnosing healthy roots as mold.[^lsu-microgreens]

[^sdsu-microgreens]: South Dakota State University Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-damping-off]: Penn State Extension Plant Pathology, *Damping-Off*: https://extension.psu.edu/damping-off
[^lsu-microgreens]: LSU AgCenter, *Microgreens: Small Plants, Big Flavors*: https://www.lsuagcenter.com/articles/page1625257098667
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-mizuna-2883]: Johnny's Selected Seeds, *Mizuna Organic Microgreen Seed (2883MG)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-organic-microgreen-seed-2883MG.html
[^kyriacou-2021]: Kyriacou et al. (2021), *Foods* 10(5):1032 (PMC8151805): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
[^najera-2024]: Najera et al. (2024), *Red Empire F1 compost-peat study* (PMC10901005): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10901005
[^pmc-8781578]: Continuous 24 h LED illumination on *Brassica rapa* var. *nipposinica* microgreens (2022, PMC8781578): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8781578

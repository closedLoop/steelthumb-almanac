---
type: Procedure
title: 'Establish komatsuna microgreens: unsoaked seeding, rapid uniform emergence, and hydroponic transition'
status: draft
sources:
- id: sdsu-microgreens
  title: Growing Microgreens at Home (South Dakota State University Extension)
  resource: https://extension.sdstate.edu/growing-microgreens-home
- id: takii-komatsuna
  title: Komatsuna Cultivation Manual (Takii Seed)
  resource: https://www.takii.co.jp/tsk/manual/komatsuna.html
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
- id: kyriacou-2021
  title: Kyriacou et al. (2021) — Ontogenetic Variation in the Mineral, Phytochemical and Yield Attributes
    of Brassicaceous Microgreens
  resource: https://www.mdpi.com/2304-8158/10/5/1032
- id: saito-goto-2023
  title: Komatsuna F1 Kuroba Pino Green nutrient transition timing (Saito & Goto, 2023)
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1111338/pdf
- id: johnny-prod
  title: 'Micro Greens Production: Growing From Seed (Johnny''s Selected Seeds)'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/komatsuna-microgreens.md
  claims:
  - id: establish-komatsuna-unsoaked-broadcast
    kind: recommendation
    statement: Sow untreated dry komatsuna seed evenly without pre-soaking on pre-moistened peat/coir
      trays or hydroponic mats at typical brassica rates (~10 to 15 g per 12x20 tray, or up to 70,000
      seeds/m2 in aerated vertical chambers).
    applicability:
      conditions: Uniform indoor canopy establishment avoiding slick mucilage clumping.
    quantity:
      property: tray_seeding_rate
      unit: g/tray
      min: 10
      max: 15
    evidence:
    - source_id: sdsu-microgreens
      relation: supports
      locator: Untreated edible microgreen seed selection
    - source_id: umd-microgreens
      relation: supports
      locator: Unsoaked direct surface broadcast for Brassica microgreens
    - source_id: psu-microgreens
      relation: qualifies
      locator: Brassicas benchmark 10 to 15 g per 12x20-inch tray
    - source_id: kyriacou-2021
      relation: qualifies
      locator: Dense controlled-environment planting at 70,000 seeds/m2
  - id: establish-komatsuna-warm-germ-uncover
    kind: recommendation
    statement: Germinate covered in dark at 20 to 25 °C (68 to 77 °F) for 1 to 3 days until radicles
      anchor uniformly, then remove humidity domes within 1 to 2 days post-emergence, switch to bottom
      watering, and supply brisk horizontal fan airflow.
    applicability:
      conditions: Pre-emergence through cotyledon hook straightening in trays or mats.
    quantity:
      property: optimal_germ_temp_c
      unit: °C
      min: 20
      max: 25
    evidence:
    - source_id: takii-komatsuna
      relation: supports
      locator: Optimum germination 20 to 25 °C reaching emergence in 2 to 3 days
    - source_id: kyriacou-2021
      relation: supports
      locator: 2 day dark 24 °C germination prior to 300 PPFD light phase
    - source_id: lsu-microgreens
      relation: supports
      locator: Lift domes 1 to 2 d after germination and transition to bottom hydration
    - source_id: psu-damping-off
      relation: supports
      locator: Air movement and controlled surface wetness to avoid stem rot
  - id: establish-komatsuna-day7-nutrient-shift
    kind: recommendation
    statement: In inert polyurethane or capillary mats, irrigate with clean water through 6 DAS and introduce
      complete nutrient solution (EC 1.50 to 1.67 dS/m, pH 5.5 to 6.5; or quarter-strength EC 0.4 dS/m)
      from day 7 onward if pushing past cotyledon stage toward true leaves, while fertile peat/compost
      trays perform well on clean potable water alone.
    applicability:
      conditions: Inert soilless mats vs nutrient-buffered organic soil mixes.
    quantity:
      property: inert_mat_ec_day7
      unit: dS/m
      min: 1.5
      max: 1.67
    evidence:
    - source_id: saito-goto-2023
      relation: supports
      locator: Tap water 1 to 6 DAS followed by EC 1.50 to 1.67 dS/m, pH 5.5 to 6.5 from 7 DAS
    - source_id: kyriacou-2021
      relation: qualifies
      locator: 1/4-strength Hoagland EC 0.4 dS/m regime supporting 2.95 kg/m2 at 12 DAS
    - source_id: johnny-prod
      relation: qualifies
      locator: Peat/coir mixes generally irrigated with clean potable water alone
---
This procedure establishes an even, upright stand of [komatsuna microgreens](../crops/komatsuna-microgreens.md) inside [indoor microgreen trays](../systems/indoor-microgreen-trays.md), aligning seed placement, prompt dome lift, and inert-mat nutrient transition with hygiene rules in the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md).[^johnny-prod][^psu-damping-off]

<a id="establish-komatsuna-unsoaked-broadcast"></a>
1. **Broadcast untreated dry seed evenly without soaking**: Source untreated or organic seed and skip any pre-soak so round seed glides cleanly from the shaker without clumping.[^sdsu-microgreens][^umd-microgreens] Evenly scatter ~10 to 15 g of dry seed across a pre-moistened 12x20 tray (or scale up to `70,000 seeds/m2` only inside actively ventilated LED racks); level distribution now prevents uneven canopy shading later.[^psu-microgreens][^kyriacou-2021]

<a id="establish-komatsuna-warm-germ-uncover"></a>
2. **Germinate at 20 to 25 °C and lift covers promptly with steady airflow**: Mist once lightly to anchor seed coats onto wet peat/coir or clean capillary mats, cover for 1 to 3 days at 20 to 25 °C (`~70 to 75 °F`) where Takii reports rapid 2 to 3 day emergence (`1 DAS` radicle transfer in Chiba mat protocols).[^takii-komatsuna][^saito-goto-2023] Lift humidity domes or blackout trays within 1 to 2 days after visible emergence (typically 2 d dark total), place trays under bright light (`~300 PPFD` at `24/18 °C`), switch immediately to bottom watering, and run continuous gentle airflow so dense hypocotyl collars dry between pulses.[^kyriacou-2021][^lsu-microgreens][^psu-damping-off]

<a id="establish-komatsuna-day7-nutrient-shift"></a>
3. **Time water-to-nutrient transition to substrate type**: Keep organically fertile peat/coir tray mixes on clean potable water through harvest.[^johnny-prod] On inert polyurethane or foam mats, supply plain clean water for days 1 to 6 after sowing, then introduce dilute pH-adjusted nutrient solution (`pH 5.5–6.5`; either mild `EC 0.4 dS/m` quarter-strength Hoagland or complete hydroponic `EC 1.50–1.67 dS/m` from `7 DAS` onward per Chiba 'F1 Kuroba Pino Green' schedules) if growing out to first-true-leaf expansion.[^saito-goto-2023][^kyriacou-2021]

[^sdsu-microgreens]: South Dakota State University Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^takii-komatsuna]: Takii Seed, *Komatsuna Cultivation Manual*: https://www.takii.co.jp/tsk/manual/komatsuna.html
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-damping-off]: Penn State Extension Plant Pathology, *Damping-Off*: https://extension.psu.edu/damping-off
[^lsu-microgreens]: LSU AgCenter, *Microgreens: Small Plants, Big Flavors*: https://www.lsuagcenter.com/articles/page1625257098667
[^kyriacou-2021]: [Kyriacou et al. (2021) — Ontogenetic Variation in the Mineral, Phytochemical and Yield Attributes of Brassicaceous Microgreens](https://www.mdpi.com/2304-8158/10/5/1032).
[^saito-goto-2023]: Saito & Goto (2023), *Frontiers in Plant Science* 14:1111338: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1111338/pdf
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf

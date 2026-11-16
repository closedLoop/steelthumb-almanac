---
type: Procedure
title: 'Pollinate Dragon Fruit: Long-Day Bud Timing, Self-Incompatible Clones, and Night Hand Pollination'
description: 'How to track 25-35 day dragon fruit flower bud emergence, distinguish self-fertile Selenicereus undatus/megalanthus lines from self-incompatible red-fleshed S. costaricensis clones, and hand cross-pollinate between 7 PM and dawn.'
status: draft
sources:
- id: ctahr_fn9
  title: 'Pitaya (Dragon Fruit, Strawberry Pear) (UH-CTAHR F&N-9)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-9.pdf'
- id: frontiers_df_2026
  title: 'Phenological and agronomic behavior of dragon fruit under concrete post training (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1901632/full'
- id: frontiers_med_2026
  title: 'Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full'
- id: fshs_106060
  title: 'Postharvest Storage Temperature and Coating Effects on Fruit Quality of Red-fleshed Pitaya (Proc. Fla. State Hort. Soc. 129:190-194)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/106060/101712'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/dragon-fruit.md
  claims:
  - id: df-bud-photoperiod-timing
    kind: descriptive
    statement: 'Flower buds initiate on mature sunlit hanging pitaya cladodes primarily under long-day photoperiods (12-14 h) and take 25-35 days from visible emergence at the areoles to nocturnal opening.'
    applicability:
      conditions: 'Bearing umbrella-trained cladodes'
    quantity:
      property: bud_to_anthesis_duration
      unit: d
      min: 25
      max: 35
    evidence:
    - source_id: frontiers_df_2026
      relation: supports
      locator: 'Bud emergence to anthesis phenology (25-35 days under 12-14 h days)'
  - id: df-self-fertile-vs-sterile-clones
    kind: descriptive
    statement: 'Yellow pitahaya (S. megalanthus) and many white-fleshed S. undatus selections (such as cv. Vietnam White) are self-fertile, whereas many red/purple-fleshed selections (H. costaricensis / H. polyrhizus lines) are self-incompatible and drop unpollinated flowers without cross-compatible pollen.'
    applicability:
      conditions: 'Cultivar block design and orchard pairing'
    evidence:
    - source_id: frontiers_df_2026
      relation: supports
      locator: 'Vietnam White self-compatibility vs. red-fleshed self-incompatibility'
    - source_id: frontiers_med_2026
      relation: supports
      locator: 'Section 4.6 (S. undatus/megalanthus self-fertility vs. cross-pollinated size gains)'
    - source_id: fshs_106060
      relation: qualifies
      locator: 'Red-fleshed Hylocereus costaricensis cultivar notes'
  - id: df-night-hand-pollination-protocol
    kind: recommendation
    statement: 'Because dragon fruit flowers open around 6:40-7:00 PM, begin wilting near 2:00 AM, and close by dawn while daytime honeybees poorly transfer viable pollen, hand cross-pollinate between roughly 8:00 PM and dawn by brushing compatible pollen directly onto the sticky multi-lobed stigma.'
    applicability:
      conditions: 'Self-incompatible clones or gardens lacking nocturnal hawkmoths/bats'
    evidence:
    - source_id: ctahr_fn9
      relation: supports
      locator: 'Nocturnal bloom schedule (6:40 PM open, 2:00 AM wilt) and manual brush pollination'
    - source_id: frontiers_med_2026
      relation: supports
      locator: 'Section 4.6 (ineffectiveness of Apis mellifera and fruit weight boost from cross-pollination)'
---
This procedure explains floral phenology, self-fertility differences across pitaya species, and nighttime hand cross-pollination for [dragon fruit](../crops/dragon-fruit.md).

## 1. Track Long-Day Bud Development (25–35 Days)

- <a id="df-bud-photoperiod-timing"></a>**Photoperiod & bud pace:** Mature arching cladodes exposed around the upper umbrella initiate creamy-green flower buds along rib areoles predominantly when daylength reaches **12–14 hours** (`warm late spring through early autumn`).[^frontiers_df_2026] Once visible, buds elongate into large trumpet blossoms ready for nocturnal anthesis in **25–35 days**, letting growers schedule night pollination checks on the exact evening the elongated cream-white outer tepals loosen.[^frontiers_df_2026][^ctahr_fn9]

## 2. Pair Cultivars by Compatibility Class

- <a id="df-self-fertile-vs-sterile-clones"></a>**Know which lines set alone vs. abort:**
  - **Self-fertile cultivars:** *Selenicereus megalanthus* (yellow pitahaya) and many commercial *S. undatus* cultivars (such as `'Vietnam White'` / `'Vietnam #1'`) usually set fruit with their own pollen, although **cross-pollination still measurably increases individual fruit weight**.[^frontiers_df_2026][^frontiers_med_2026]
  - **Self-incompatible cultivars:** Many deep red- and magenta-fleshed lines (*S. costaricensis* / *H. polyrhizus* ancestry) fail completely or abort marble-sized ovaries unless pollinated by a **genetically compatible second cultivar blooming the same night**.[^frontiers_df_2026][^frontiers_med_2026][^fshs_106060] Always interplant at least two cross-compatible cultivars with overlapping bloom waves in mixed rows or adjacent umbrella posts.[^ctahr_fn9][^frontiers_df_2026]

## 3. Hand Cross-Pollinate at Night (8:00 PM to Dawn)

- <a id="df-night-hand-pollination-protocol"></a>**Why nighttime action is essential:** Dragon fruit flowers unfurl around **6:40–7:00 PM**, release abundant powdery yellow pollen across hundreds of stamens, begin wilting near **2:00 AM**, and collapse closed shortly after sunrise.[^ctahr_fn9] In field and garden regions lacking heavy nocturnal moths or bats, early-morning honeybees (`Apis mellifera`) harvest residual pollen inefficiently and miss peak stigma receptivity, cutting set and fruit weight.[^frontiers_med_2026]
- **Step-by-step night pollination:**
  1. Walk posts after dusk (**~8:00–11:00 PM**, or before early dawn if blooms remain fresh) carrying a clean dry small cup/petri dish and soft artist brush or clean swab.[^ctahr_fn9]
  2. Tap anthers from a **compatible donor cultivar** over the cup to collect fresh yellow pollen (or dab directly from detached donor anthers). If only donor blooms opened earlier in the week, cold-stored dry pollen in sealed chilled vials provides emergency cross-pollen.[^ctahr_fn9]
  3. Dust pollen generously onto every **multi-lobed star stigma** projecting cleanly above the stamens on target flowers; cover pollinated blossoms or protect against heavy night downpours that wash grains off stigmas.[^ctahr_fn9]
  4. Verify fruit set 5–7 days later: successful pollination keeps the swollen green ovary firm while wilted petals dry, whereas unpollinated ovaries turn yellow and abscise cleanly.[^ctahr_fn9]

[^ctahr_fn9]: F. Zee, C.-R. Yen, and M. Nishina, *Pitaya (Dragon Fruit, Strawberry Pear)* (UH-CTAHR Fruits & Nuts F&N-9, 2004) (`https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-9.pdf`).
[^frontiers_df_2026]: Campos-Ruiz et al., *Frontiers in Plant Science* 17:1901632 (2026) (`https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1901632/full`).
[^frontiers_med_2026]: *Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps* (*Frontiers in Plant Science*, 2026) (`https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full`).
[^fshs_106060]: M. Razali et al., *Postharvest Storage Temperature and Coating Effects on Fruit Quality of Red-fleshed Pitaya (Hylocereus costarricenses)* (*Proc. Fla. State Hort. Soc.* 129:190-194, 2016) (`https://journals.flvc.org/fshs/en/article/download/106060/101712`).

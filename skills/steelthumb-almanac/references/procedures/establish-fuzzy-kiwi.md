---
type: Procedure
title: 'Establish and Trellis Fuzzy Kiwi (Actinidia deliciosa and Actinidia chinensis)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/fuzzy-kiwi.md
  claims:
    - id: est-fk-tbar-pergola-load
      kind: recommendation
      statement: >-
        Build an engineered T-bar trellis (~1.8 m tall with 10-15 cm treated posts set 0.6-0.9 m
        deep every 4.6-6.1 m, braced 1.5-1.8 m cross-arms, and 12-gauge high-tensile wire anchored
        to >=15 cm angled end posts) or a 1.8 m pergola; favor T-bar structures where maximizing
        across-row honeybee pollination and canopy light takes priority over backyard shade.
      quantity:
        property: trellis_height
        unit: m
        value: 1.8
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: rhs-kiwi
          relation: qualifies
    - id: est-fk-male-female-bees
      kind: recommendation
      statement: >-
        Match male and female flowering timing within species ('Hayward' with standard A. deliciosa
        males; 'AU Fitzgerald' with 'AU Arthur'; 'AU Golden Dragon' with 'CK3'/'Meteor'; 'AU Gulf
        Coast Gold' with 'AU Golden Tiger') at 1 male per 6 to 10 females evenly distributed across
        the block, and place 3 to 4 honeybee hives per acre once 10% of female blooms open.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: auburn-kiwi-flyer
          relation: supports
        - source_id: brantley-2016
          relation: supports
    - id: est-fk-trunk-split-protection
      kind: recommendation
      statement: >-
        Protect young fuzzy kiwi trunks from fatal cold-injury splitting during fluctuating warm-to-cold
        autumn and winter spells by wrapping stems with insulating white trunk wraps over the first
        2 to 3 winters and keeping micro-sprinkler frost protection ready during autumn ripening and
        spring shoot emergence.
      evidence:
        - source_id: osu-pnw507
          relation: supports
    - id: est-fk-drainage-fertilizer-burn
      kind: recommendation
      statement: >-
        Plant vines in well-drained pH 5.5-6.0 soil (on 30 cm / 1 ft raised berms in heavier soils)
        free of >3-day standing water, never band dry nitrogen against young roots, and supply potassium
        only from non-chloride sources rather than KCl (muriate of potash).
      quantity:
        property: raised_bed_height
        unit: m
        value: 0.3
      evidence:
        - source_id: osu-pnw507
          relation: supports
sources:
  - id: osu-pnw507
    title: 'Growing Kiwifruit (PNW 507)'
    resource: 'https://ir.library.oregonstate.edu/downloads/0p096724p'
  - id: auburn-kiwi-flyer
    title: 'Auburn University Green and Golden Kiwifruit Cultivars Release Flyer'
    resource: 'https://cws.auburn.edu/shared/files?id=159&filename=Gold-Green-Kiwi-Fruit-Cultivars-IAC-Flyer.pdf'
  - id: brantley-2016
    title: 'Brantley, A.K. (2016). Effective Pollination Period and Influence of Crop Load Management on AU Kiwifruit Cultivars (MS Thesis, Auburn University)'
    resource: 'https://auetd.auburn.edu/bitstream/handle/10415/5058/Ashley%20Brantley%20thesis.pdf?sequence=2&isAllowed=y'
  - id: rhs-kiwi
    title: 'How to grow kiwi fruit — Royal Horticultural Society'
    resource: 'https://www.rhs.org.uk/fruit/kiwi/grow-your-own'
---

Establishing [fuzzy kiwi](../crops/fuzzy-kiwi.md) (*Actinidia deliciosa* and *A. chinensis*) requires matching cultivar chill and frost-free season to climate, building permanent structural support before canopy weight develops, and designing synchronized male-female pollination corridors.

## Site drainage, climate matching, and wind shelter

1. **Confirm frost-free and chill fit:** Site `'Hayward'` only where at least **225 to 240 frost-free days** occur and winter dormancy stays safely above -12 °C (10 °F); choose Auburn low-chill selections (`'AU Fitzgerald'`, `'AU Golden Dragon'`, `'AU Gulf Coast Gold'`) where chill totals run **700 to 800 hours** (Zones 8–9).[^osu-pnw507][^auburn-kiwi-flyer]
2. **Prevent waterlogging and salt injury:** <a id="est-fk-drainage-fertilizer-burn"></a>Adjust soil pH toward **5.5 to 6.0** (growth drops off above pH 7.2) and build **30 cm (1 ft) tall × 0.9–1.2 m wide raised berms** on heavier soils so standing water never persists past 3 days and invite *Phytophthora* root rot.[^osu-pnw507] Avoid potassium chloride (KCl) completely due to severe chloride toxicity.[^osu-pnw507]
3. **Shield tender spring shoots from wind:** Erect perimeter windbreaks or shelter walls on exposed sites because wind-whipped young shoots snap easily at the cordon attachment point.[^osu-pnw507][^rhs-kiwi]

## Heavy-duty T-bar and pergola installation

<a id="est-fk-tbar-pergola-load"></a>Install permanent posts, anchors, and high-tensile wires before vigorous vines climb:
- **Winged / standard T-bar trellis:** Set 10 to 15 cm (4 to 6 in) pressure-treated posts (2.4–2.7 m long) 0.6 to 0.9 m (2 to 3 ft) deep at 4.6 to 6.1 m (15 to 20 ft) in-row intervals (~1.8 m / 6 ft clear height). Anchor >=15 cm (6+ in) end posts with deep deadmen or brace assemblies, attach 1.5 to 1.8 m (5 to 6 ft) wide 2×6 cross-arms, and tension **12-gauge high-tensile galvanized wire** with in-line strainers.[^osu-pnw507]
- **Overhead pergola or warm sheltered wall:** A ~1.8 m (6 ft) pergola using perpendicular wires spaced 0.3 to 0.9 m (1 to 3 ft) apart works in small gardens or against sunny walls, but takes up to 7 years to fill completely, encourages bee traffic strictly along individual rows rather than overhead cross-links, and quickly shades lower spurs if summer cuts fall behind.[^osu-pnw507][^rhs-kiwi]

## Planting, synchronized male:female layout, and bee management

1. **Spacing:** Plant dormant vines at roughly **4.6 × 4.6 m (~15 × 15 ft)** in standard commercial orchards (compact gardens or sheltered walls can adjust spacing provided fruiting cordons remain well separated).[^osu-pnw507][^rhs-kiwi]
2. **Pollinizer matching and ratio:** <a id="est-fk-male-female-bees"></a>Interplant **1 male per 6 to 10 females** (evenly dispersed throughout rows so every female lies near a male) using synchronous cultivars: standard *A. deliciosa* males for `'Hayward'`, `'AU Arthur'` for `'AU Fitzgerald'`, `'CK3'`/`'Meteor'` for `'AU Golden Dragon'`, and `'AU Golden Tiger'` for `'AU Sunshine'` / `'AU Gulf Coast Gold'`.[^osu-pnw507][^auburn-kiwi-flyer]
3. **Honeybee saturation at bloom:** Because kiwi flowers lack nectar and rely on heavy insect transfer or wind/artificial pollination, move **3 to 4 strong honeybee hives per acre** into the block once **10% of female flowers open**, knowing peak seed count and weight result from pollination during days 1 to 3 after anthesis (effective pollination drops off past 4 to 6 DAA).[^osu-pnw507][^brantley-2016]

## Young trunk training and cold-split protection

1. **Establish one clean trunk:** Stake each newly planted vine, train one strong vertical shoot straight up to the center wire (without twisting around the stake), and pinch just above the wire to initiate two opposing bilateral cordons along the center wire.[^osu-pnw507]
2. **Wrap trunks against fluctuating freezes:** <a id="est-fk-trunk-split-protection"></a>Because young fuzzy kiwi trunks are far more prone to bark splitting during warm-to-cold autumn/winter temperature swings than *A. arguta*, wrap trunks with white corrugated wraps or foam sleeves during the first 2 to 3 winters and install micro-sprinklers or wind machines if spring/autumn radiation frosts occur.[^osu-pnw507]
3. **Gentle fertilization:** Keep shallow cultivation away from feeder roots and apply small, widely scattered split nitrogen applications once growth starts—never band dry fertilizer against trunks.[^osu-pnw507]

[^osu-pnw507]: Strike, B.C. (2005). Growing Kiwifruit (PNW 507). Oregon State University Extension. https://ir.library.oregonstate.edu/downloads/0p096724p
[^auburn-kiwi-flyer]: Auburn University Horticulture. Gold and Green Kiwi Fruit Cultivars. https://cws.auburn.edu/shared/files?id=159&filename=Gold-Green-Kiwi-Fruit-Cultivars-IAC-Flyer.pdf
[^brantley-2016]: Brantley, A.K. (2016). Effective Pollination Period and Influence of Crop Load Management on AU Kiwifruit Cultivars. Auburn University MS Thesis. https://auetd.auburn.edu/bitstream/handle/10415/5058/Ashley%20Brantley%20thesis.pdf?sequence=2&isAllowed=y
[^rhs-kiwi]: Royal Horticultural Society. How to grow kiwi fruit. https://www.rhs.org.uk/fruit/kiwi/grow-your-own

---
type: Procedure
title: 'Prune Fuzzy Kiwi (Actinidia deliciosa and Actinidia chinensis)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/fuzzy-kiwi.md
  claims:
    - id: prn-fk-dormant-spur-2to4buds
      kind: recommendation
      statement: >-
        Dormant-prune female fuzzy kiwifruit in December to January (well before late-winter sap
        bleed) by removing ~70% of the previous season wood and cutting fruiting laterals back
        to 2 to 4 buds beyond the last fruit or flower scar, spacing replacement canes 20 to 30 cm
        (8 to 12 in) apart along permanent bilateral cordons.
      quantity:
        property: retained_fruiting_lateral_buds
        unit: count
        min: 2
        max: 4
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: rhs-kiwi
          relation: supports
    - id: prn-fk-summer-shade-balance
      kind: recommendation
      statement: >-
        During summer, remove trunk suckers and vertical watersprouts and tip fruiting shoots
        4 to 6 leaves past the last fruit while leaving enough upper foliage over developing fruit
        to prevent sunburn; prune male pollinizers lightly in winter and heavily right after June
        bloom.
      quantity:
        property: leaves_beyond_last_fruit
        unit: count
        min: 4
        max: 6
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: rhs-kiwi
          relation: supports
    - id: prn-fk-thinning-cultivar-nuance
      kind: descriptive
      statement: >-
        Lateral bud or lateral fruit thinning ('king' flower retention only) failed to improve
        marketable yield or fruit quality in Auburn trials of 'AU Golden Sunshine' and 'AU Golden
        Dragon', showing that crop-load thinning benefits vary by cultivar rather than being
        universally required in Actinidia chinensis.
      applicability:
        conditions:
          - cultivar_AU_Golden_Sunshine
          - cultivar_AU_Golden_Dragon
      evidence:
        - source_id: brantley-2016
          relation: supports
sources:
  - id: osu-pnw507
    title: 'Growing Kiwifruit (PNW 507)'
    resource: 'https://ir.library.oregonstate.edu/downloads/0p096724p'
  - id: rhs-kiwi
    title: 'How to grow kiwi fruit — Royal Horticultural Society'
    resource: 'https://www.rhs.org.uk/fruit/kiwi/grow-your-own'
  - id: brantley-2016
    title: 'Brantley, A.K. (2016). Effective Pollination Period and Influence of Crop Load Management on AU Kiwifruit Cultivars (MS Thesis, Auburn University)'
    resource: 'https://auetd.auburn.edu/bitstream/handle/10415/5058/Ashley%20Brantley%20thesis.pdf?sequence=2&isAllowed=y'
---

Correct pruning of [fuzzy kiwi](../crops/fuzzy-kiwi.md) (*Actinidia deliciosa* / *A. chinensis*) relies on tight winter spur/cane renewal before sap bleeding begins, balanced summer canopy airflow, and cultivar-aware crop-load management.

## Winter dormant spur pruning (December–January)

1. **Prune before sap flow:** Complete dormant cuts in **December to January** (mild-winter regions) before late-winter root pressure causes profuse clear sap bleeding from fresh wounds.[^osu-pnw507][^rhs-kiwi]
2. **Select 1-year fruiting wood:** <a id="prn-fk-dormant-spur-2to4buds"></a>Because fruit forms on current-season shoots arising from basal buds on 1-year-old wood, remove spent fruiting canes back to vigorous new 1-year replacement shoots emerging near the bilateral cordon, removing roughly **70% of prior growth** annually.[^osu-pnw507]
3. **Cut fruiting laterals tightly (2–4 buds vs. *A. arguta*):** Unlike *A. arguta* (8–12 buds), head back retained *A. deliciosa* fruiting laterals tightly to **2 to 4 buds beyond the last flower or fruit scar** and space canes **20 to 30 cm (8 to 12 in) apart** along both sides of the cordon, tying them securely onto outer trellis wires.[^osu-pnw507][^rhs-kiwi]

## Male pollinizer timing

- **Winter:** Trim only broken, dead, or crisscrossing male canes shading adjacent female fruiting wires.[^osu-pnw507]
- **Immediately after bloom:** Perform main structural pruning on males right after spring flowering completes, cutting spent flowering wood back near the cordon so compact new shoots mature for next spring's pollen crop.[^osu-pnw507]

## Summer control, sunburn balance, and lateral thinning check

1. **Rub suckers early:** Strip low trunk shoots and vigorous upright watersprouts continuously before they lignify and choke the center wire.[^osu-pnw507]
2. **Summer heading with sun protection:** <a id="prn-fk-summer-shade-balance"></a>Tip-prune overly long shoots **4 to 6 leaves past the last fruit**, stopping summer cuts early enough to avoid stimulating cold-tender autumn growth while keeping a dappled leaf umbrella over fruits to prevent direct-sun scorching.[^osu-pnw507][^rhs-kiwi]
3. **Crop-load thinning nuance:** <a id="prn-fk-thinning-cultivar-nuance"></a>Although selective removal of small/lateral fruit is practiced on heavy-setting `'Hayward'` blocks to maintain commercial size, Auburn multi-year trials on `'AU Golden Sunshine'` and `'AU Golden Dragon'` found that removing lateral buds or lateral fruitlets (leaving only terminal "king" fruit) produced **no statistically significant increase** in marketable yield or fruit quality—confirm cultivar response before committing hand-thinning labor.[^brantley-2016]

[^osu-pnw507]: Strike, B.C. (2005). Growing Kiwifruit (PNW 507). Oregon State University Extension. https://ir.library.oregonstate.edu/downloads/0p096724p
[^rhs-kiwi]: Royal Horticultural Society. How to grow kiwi fruit. https://www.rhs.org.uk/fruit/kiwi/grow-your-own
[^brantley-2016]: Brantley, A.K. (2016). Effective Pollination Period and Influence of Crop Load Management on AU Kiwifruit Cultivars. Auburn University MS Thesis. https://auetd.auburn.edu/bitstream/handle/10415/5058/Ashley%20Brantley%20thesis.pdf?sequence=2&isAllowed=y

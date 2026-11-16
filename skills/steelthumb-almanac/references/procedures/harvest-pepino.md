---
type: Procedure
title: Harvest and Prepare Pepino Fruit
status: draft
sources:
  - id: ucanr_slo_pepino
    title: 'UC ANR Master Gardeners San Luis Obispo: Pepino Dulce'
    resource: https://ucanr.edu/blog/uc-master-gardeners-diggin-it-slo/article/pepino-dulce
  - id: pfaf_pepino
    title: 'Plants For A Future (PFAF): Solanum muricatum'
    resource: https://pfaf.org/user/plant.aspx?latinname=Solanum+muricatum
  - id: nparks_pepino
    title: 'NParks Singapore Flora & Fauna Web: Solanum muricatum'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/4/7/4736
  - id: rhs_pepino
    title: 'Royal Horticultural Society (RHS): Solanum muricatum'
    resource: https://www.rhs.org.uk/plants/125512/solanum-muricatum-f/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/pepino.md
  claims:
    - id: pepino-bearing-window
      kind: descriptive
      statement: 'Established cuttings typically produce harvestable pepino fruits 4 to 6 months after planting, reaching roughly 110 to 450 g (0.25 to 1 lb) depending on cultivar and fruit load.'
      quantity:
        property: planting_to_harvest_duration
        min: 4
        max: 6
        unit: month
        basis: rooted cutting to ripe fruit window
      evidence:
        - source_id: ucanr_slo_pepino
          relation: supports
          locator: 'Bearing and fruit size'
    - id: pepino-color-maturity-cue
      kind: recommendation
      statement: 'Harvest pepino once background skin shifts from green to golden or creamy yellow with purple streaks and slight give, ideally slightly before becoming dead ripe for cleaner eating quality and handling.'
      evidence:
        - source_id: ucanr_slo_pepino
          relation: supports
          locator: 'Harvest cues'
        - source_id: pfaf_pepino
          relation: supports
          locator: 'Edible Uses'
        - source_id: rhs_pepino
          relation: supports
          locator: 'Appearance'
    - id: pepino-skin-peeling-preparation
      kind: recommendation
      statement: 'Taste-test a thin sliver of skin per cultivar and peel before serving raw when the skin carries an unpleasant or slightly bitter note; avoid unripe green fruits.'
      evidence:
        - source_id: pfaf_pepino
          relation: supports
          locator: 'Edible Uses'
        - source_id: nparks_pepino
          relation: supports
          locator: 'Ethnobotanical Uses'
---

Harvest timing, gentle handling, and table preparation for [Pepino](../crops/pepino.md).

## Harvest Readiness Cues

- <a id="pepino-bearing-window"></a>From spring planting of rooted cuttings, first ripe fruit generally appears in `4 to 6 months`, averaging `110–450 g` (`0.25–1 lb`) each[^ucanr_slo_pepino].
- <a id="pepino-color-maturity-cue"></a>**Primary maturity cue:** Wait until green chlorophyll fades and skin turns uniform creamy-yellow or golden-yellow overlaid with purple streaks/stripes and slight aromatic softness near the stem[^ucanr_slo_pepino][^rhs_pepino]. Picking slightly before dead-ripe softness reduces bruising and improves texture compared with over-soft fruit held too long on the bush[^pfaf_pepino].

## Steps

1. **Sanitize shears and pick with short stems:** Cut fruits cleanly rather than twisting them off damaged shoots, disinfecting blades if any neighboring Solanaceae show mottled skin or leaf viral symptoms[^ucanr_slo_pepino].
2. **Cull cracked, marbled, or green fruit:** Set aside green unripe fruit (substandard raw quality and green *Solanum* tissue) and discard or isolate marbled, sunken-lesion fruit from suspect viral plants rather than saving seeds or cuttings from them.
3. **Hold briefly in cool storage:** Pepino skins bruise easily; store sound fruit in single shallow layers at cool indoor/cellar temperatures and finish ripening firm yellow fruit for `2–4` days out of direct sun if needed[^pfaf_pepino].
4. **Wash, peel if bitter, and slice:** <a id="pepino-skin-peeling-preparation"></a>Rinse fruits dry, halve lengthwise, scoop out small pale central seeds if desired, and peel away the outer skin whenever a cultivar exhibits an unpleasant or astringent peel flavor—leaving sweet, juicy pale-yellow flesh (`~35 mg` vitamin C per `100 g`) resembling honeydew melon and cucumber for fresh eating, fruit salads, or chilled drinks[^pfaf_pepino][^nparks_pepino].

## Quality Checks

- Ripe pulp tastes sweet, juicy, and melon-cucumber aromatic with zero grassy/unripe Solanaceae bitterness.
- Fruit skin shows no depressed watery anthracnose craters or viral marbling.

[^ucanr_slo_pepino]: https://ucanr.edu/blog/uc-master-gardeners-diggin-it-slo/article/pepino-dulce
[^pfaf_pepino]: https://pfaf.org/user/plant.aspx?latinname=Solanum+muricatum
[^nparks_pepino]: https://www.nparks.gov.sg/florafaunaweb/flora/4/7/4736
[^rhs_pepino]: https://www.rhs.org.uk/plants/125512/solanum-muricatum-f/details

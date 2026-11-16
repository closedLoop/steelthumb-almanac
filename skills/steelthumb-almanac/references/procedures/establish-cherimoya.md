---
type: Procedure
title: 'Establish and Prune Cherimoya (Annona cherimola)'
description: 'Orchard siting, frost-free coastal or highland establishment, winter irrigation dormancy, two-scaffold open-vase training, and spring leaf-drop heading cuts for cherimoya.'
status: draft
sources:
  - id: ucanr-cherimoya
    title: 'UC ANR Cooperative Extension Ventura County: Cherimoya'
    resource: https://ucanr.edu/county/cooperative-extension-ventura-county/cherimoya
  - id: icraf-cherimola
    title: 'ICRAF Agroforestree Database 4.0: Annona cherimola'
    resource: https://apps.worldagroforestry.org/treedb2/AFTPDFS/Annona_cherimola.PDF
  - id: morton-cherimoya
    title: 'Morton (1987) Fruits of Warm Climates: Cherimoya'
    resource: https://hort.purdue.edu/newcrop/morton/cherimoya.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/cherimoya.md
  claims:
    - id: cherimoya-spacing-training
      kind: recommendation
      statement: 'Space grafted cherimoya trees 6.1 to 7.6 m (20 to 25 ft) apart on standard orchards or closer with dwarfing/heading training, and train early to two wide-angled scaffolds (~60 degrees) so low interior limbs stay reachable for hand pollination.'
      applicability:
        conditions: 'Young grafted trees established in full sun protected from desiccating winds.'
      quantity:
        property: standard_tree_spacing
        unit: m
        min: 6.1
        max: 7.6
      evidence:
        - source_id: ucanr-cherimoya
          relation: supports
          locator: 'Planting distance (20-25 ft) and 2-scaffold 60-degree training'
        - source_id: morton-cherimoya
          relation: supports
          locator: 'Orchard spacing and wind protection notes'
    - id: cherimoya-frost-threshold
      kind: descriptive
      statement: 'Protect young cherimoya trees from freezes below -3 degrees C (approximately 26 degrees F on mature wood, matching lemon cold tolerance) and avoid sites with standing winter water or prior Armillaria/Verticillium hosts.'
      applicability:
        conditions: 'Subtropical winter slopes and coastal thermal belts below ~600 m (2,000 ft) in temperate margins.'
      quantity:
        property: young_tree_freeze_limit
        unit: degC
        value: -3
      evidence:
        - source_id: icraf-cherimola
          relation: supports
          locator: 'Absolute minimum temperature (-3 C) for young trees'
        - source_id: ucanr-cherimoya
          relation: supports
          locator: 'Mature 26 F freeze threshold and Armillaria/Verticillium caution'
    - id: cherimoya-winter-dormancy-irrigation
      kind: recommendation
      statement: 'Withhold irrigation for a roughly 4-month cool dormant winter period to cue synchronized spring leaf drop and bloom, then resume deep even moisture through flowering and fruit swell.'
      applicability:
        conditions: 'Mediterranean and dry-winter subtropical climates after harvest completes.'
      quantity:
        property: winter_dry_dormancy_duration
        unit: months
        value: 4
      evidence:
        - source_id: icraf-cherimola
          relation: supports
          locator: '4-month dormant winter irrigation pause before flowering'
        - source_id: ucanr-cherimoya
          relation: supports
          locator: 'Summer irrigation consistency and winter dormancy'
    - id: cherimoya-spring-heading-vs-moderate
      kind: recommendation
      statement: 'Prune immediately prior to spring budbreak/leaf drop to avoid sunburning exposed bark and cutting off emerging sub-petiolar buds; UC ANR coastal practice heads back roughly two-thirds of vigorous prior-season shoots to force low fruiting wood, whereas ICRAF favors more moderate winter cleanup on lower/shaded trunks.'
      applicability:
        conditions: 'Mature bearing canopies conditioned by local coastal vigor vs highland growth rate.'
      evidence:
        - source_id: ucanr-cherimoya
          relation: supports
          locator: 'Severe 2/3 shoot heading before spring leaf drop'
        - source_id: icraf-cherimola
          relation: qualifies
          locator: 'Moderate winter lower-branch thinning and clean-trunk training'
---
# Establish and Prune Cherimoya

Apply these establishment, irrigation, and pruning steps to [Cherimoya](../crops/cherimoya.md) planted in coastal subtropical belts or frost-free 1,200–2,500 m highlands.

<a id="cherimoya-frost-threshold"></a>
## 1. Site Selection, Soil Drainage, and Frost Limits

1. Choose slopes with good air drainage and wind protection; cherimoya tolerates brief coastal freezes near **-3 °C (26 °F on mature trees)**, similar to lemon, while hot desiccating inland winds drop blossoms and crack fruit.[^ucanr-cherimoya][^icraf-cherimola]
2. Confirm porous sandy loam or decomposed granite (optimal pH **6.5–7.6**, tolerated **5.0–8.0**) free of waterlogging, former *Armillaria* oak-root fungus sites, or *Verticillium*-susceptible tomato/stone-fruit histories.[^icraf-cherimola][^ucanr-cherimoya]
3. Plant grafted cultivars (which bear in **3.5–5 years**, outperforming variable seedlings) at the start of warm spring weather, setting the graft union well above grade.[^icraf-cherimola][^ucanr-cherimoya]

<a id="cherimoya-spacing-training"></a>
## 2. Spacing and Early Scaffold Architecture

1. Space standard trees **6.1–7.6 m (20–25 ft)** apart; tighter spacing (**3.6–4.5 m / 12–15 ft**) requires disciplined annual heading back so shade never suppresses lower blooms.[^ucanr-cherimoya][^morton-cherimoya]
2. Select **two strong main scaffolds** emerging around a **60° crotch angle** to resist splitting under heavy fruit weight and keep flower clusters within comfortable reach for hand pollination.[^ucanr-cherimoya]
3. Exclude trunk-climbing ants with sticky barriers so beneficial rove/trash beetles (*Staphylinidae*) or sap beetles remain undisturbed inside flowers while scale/mealybugs lose ant protection.[^ucanr-cherimoya]

<a id="cherimoya-winter-dormancy-irrigation"></a>
## 3. Dormant Irrigation Pause and Fertilization

1. **Withhold supplemental irrigation for up to ~4 months** during cool winter dormancy in dry-winter climates to let trees rest cleanly before spring leaf drop and bloom, avoiding soggy cold roots.[^icraf-cherimola]
2. Resume uniform deep watering from spring budbreak through autumn fruit sizing; uneven drought-flood swings cause small hard fruit or premature drop.[^ucanr-cherimoya][^morton-cherimoya]
3. Supply light balanced nutrition plus **calcium** (identified as the earliest sand-culture deficiency in *A. cherimola*) alongside zinc/magnesium where sandy soils test low.[^icraf-cherimola][^ucanr-cherimoya]

<a id="cherimoya-spring-heading-vs-moderate"></a>
## 4. Late-Winter / Spring-Drop Pruning

Wait until existing leaves begin yellowing and dropping cleanly before budbreak so new shoots emerge quickly without baking exposed upper bark — remembering that cherimoya flower buds hide **beneath the swollen leaf petiole base** (`sub-petiolar buds`):[^ucanr-cherimoya][^morton-cherimoya]
- **Intensive coastal vigor (California UCANR protocol):** Head back up to **two-thirds of prior season's vigorous shoot length** just before spring leaf drop to keep fruiting wood compact within reach of hand-pollination brushes.[^ucanr-cherimoya]
- **Moderate highland vigor (ICRAF practice):** Favor lighter dormant thinning of dead, crossing, or shaded interior limbs above a clean single trunk without aggressive annual heading where cool elevation already checks shoot elongation.[^icraf-cherimola]

## References

[^ucanr-cherimoya]: UC ANR Cooperative Extension Ventura County — Cherimoya (https://ucanr.edu/county/cooperative-extension-ventura-county/cherimoya)
[^icraf-cherimola]: ICRAF Agroforestree Database 4.0 — *Annona cherimola* (https://apps.worldagroforestry.org/treedb2/AFTPDFS/Annona_cherimola.PDF)
[^morton-cherimoya]: Morton (1987), *Fruits of Warm Climates* — Cherimoya (https://hort.purdue.edu/newcrop/morton/cherimoya.html)

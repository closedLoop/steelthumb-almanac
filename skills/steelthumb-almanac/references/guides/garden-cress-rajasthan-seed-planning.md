---
type: Guide
title: 'Garden cress: Rajasthan seed-crop planning'
description: Field-method details and unresolved decisions for a seed purpose, keeping potentially overlapping
  reports and their endpoints distinct.
status: draft
sources:
- id: sharma-cress2023
  title: Nupur Sharma — Effect of Irrigation Scheduling and Level of Nitrogen on Chandrasur, IJECC 13(1),
    117–123 (2023)
  resource: https://www.journalijecc.com/index.php/IJECC/article/download/1641/3267/2907
- id: sharma-cress2026
  title: Nupur Sharma, Ankita, Versha Gupta, Vinod K. Yadav and Anju Bijarnia — Effect of irrigation scheduling
    and nitrogen fertilization on physiological growth indices of Chandrasur, Annals of Agricultural Research
    47(1), 45–51 (2026)
  resource: https://epubs.icar.org.in/index.php/AAR/article/download/179727/66450/531092
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: trial-context
    kind: descriptive
    statement: The papers concern garden cress (Chandrasur) at Sawai Madhopur during the same two rabi
      seasons.
    applicability:
      conditions: Field seed-crop research at KVK Sawai Madhopur, Rajasthan, rabi 2018–19 and 2019–20;
        unnamed garden-cress stock. Experimental methods, not a household recommendation.
    evidence:
    - source_id: sharma-cress2023
      relation: supports
      locator: Materials and methods, p.118; compare Sharma et al. 2026, p.46
    - source_id: sharma-cress2026
      relation: supports
      locator: Materials and methods, p.46
  - id: rows
    kind: descriptive
    statement: The later methods report rows 30 cm apart.
    applicability:
      conditions: Field seed-crop research at KVK Sawai Madhopur, Rajasthan, rabi 2018–19 and 2019–20;
        unnamed garden-cress stock. Experimental methods, not a household recommendation.
    evidence:
    - source_id: sharma-cress2026
      relation: supports
      locator: Materials and methods, p.46
    quantity:
      property: row_spacing
      value: 30
      unit: cm
      basis: Between rows in the field experiment; not sowing depth.
  - id: plants
    kind: descriptive
    statement: Within-row plant spacing was maintained at 10 cm.
    applicability:
      conditions: Field seed-crop research at KVK Sawai Madhopur, Rajasthan, rabi 2018–19 and 2019–20;
        unnamed garden-cress stock. Experimental methods, not a household recommendation.
    evidence:
    - source_id: sharma-cress2026
      relation: supports
      locator: Materials and methods, p.46
    quantity:
      property: within_row_spacing
      value: 10
      unit: cm
      basis: Maintained plant spacing; thinning method and initial seed density unspecified.
  - id: water-depth
    kind: descriptive
    statement: The reported irrigation application depth was 5 cm.
    applicability:
      conditions: Field seed-crop research at KVK Sawai Madhopur, Rajasthan, rabi 2018–19 and 2019–20;
        unnamed garden-cress stock. Experimental methods, not a household recommendation.
    evidence:
    - source_id: sharma-cress2026
      relation: supports
      locator: Materials and methods, p.46
    quantity:
      property: irrigation_application_depth
      value: 5
      unit: cm
      basis: Water applied to the experimental field; not rooting depth, pond depth or a household watering
        trigger.
  - id: collection
    kind: descriptive
    statement: The later methods describe manual crop harvest.
    applicability:
      conditions: Field seed-crop research at KVK Sawai Madhopur, Rajasthan, rabi 2018–19 and 2019–20;
        unnamed garden-cress stock. Experimental methods, not a household recommendation.
    evidence:
    - source_id: sharma-cress2026
      relation: supports
      locator: Materials and methods, p.46
---

# Plan a Rajasthan garden-cress seed crop

Use this reference to assess a field-seed branch of [garden cress](../crops/garden-cress.md), separately from salad-leaf picking or microgreens. It is a methods comparison, not a complete sow-to-food procedure. Obtain identified culinary planting stock and locally suitable establishment, nutrient and harvest instructions before planting for seed. Neither paper identifies a named selection in the inspected methods; do not assign the leaf collection's Wrinkled Crinkled Crumpled identity to this experiment.

## What the methods supply

<a id="trial-context"></a>
The papers concern garden cress (Chandrasur) at Sawai Madhopur during the same two rabi seasons.[^sharma-cress2023][^sharma-cress2026]

The shared site, seasons and lead author make independence unestablished. Treat these as potentially overlapping reports, not two independent regional confirmations. Keep each publication attached to its own claims; the later methods should not silently fill every omission in the earlier paper.

<a id="rows"></a>
The later methods report rows 30 cm apart.[^sharma-cress2026]

<a id="plants"></a>
Within-row plant spacing was maintained at 10 cm.[^sharma-cress2026]

These are maintained field positions, not an instruction to drop one seed at each position. Ask for sowing depth, seed rate, thinning timing and establishment-water details. Do not import a salad-leaf harvest density or invent a pot size from the field geometry.

<a id="water-depth"></a>
The reported irrigation application depth was 5 cm.[^sharma-cress2026]

An application depth alone does not choose when to irrigate a different soil or how much a container should receive. Obtain actual wetted area, delivery uniformity, infiltration/drainage and local scheduling advice before adapting it. The historical treatment calendars are not crop-water triggers. Matching a nominal depth does not reproduce a trial's moisture regime.

<a id="collection"></a>
The later methods describe manual crop harvest.[^sharma-cress2026]

“Manual” leaves readiness, cutting versus pulling, threshing, cleaning and storage acceptance unresolved. Obtain a regional seed-harvest demonstration and matched food-seed processing guidance. Analytical sample drying is not a food-preservation endpoint. Continue using the separate [leaf-picking task](../procedures/harvest-garden-cress-leaves.md) only for its stated leaf purpose.

## Do not choose inputs from a headline

Read the [source comparison](../sources/garden-cress-rajasthan-research.md) before using treatment rankings. A main-effect average does not identify the performance of a particular irrigation–nitrogen combination. Vegetative growth and harvested seed yield are different endpoints. Neither the greatest reported mean nor a non-significant difference establishes a universal optimum or practical equivalence.

For uneven establishment, first record where gaps occur relative to seed placement, wetting and drainage; check the lot's germination information and compare affected and unaffected positions. These are editorial investigation prompts, not a diagnosis established by the trial. Seek local crop advice before changing fertilizer because plants appear small. Record whether the suspected placement or wetting problem persists after a justified correction.

| Decision still needed | Evidence to obtain |
| --- | --- |
| Suitable stock and local sowing window | Identified seed supplier and regional seed-crop guidance; do not transfer a historical trial season unchanged |
| Establishment | Seed depth/rate, thinning and pre-treatment irrigation records from the investigators or a complete regional package |
| Nutrition | Soil-test interpretation, actual nutrient targets and fertilizer labels; clarify phosphorus dose and nitrogen accounting |
| Harvest and food use | Seed-maturity cues, physical collection/threshing, cleaning, drying acceptance and storage guidance for culinary seed |
| Pot, protected or soilless route | A matched complete method; the field comparison supplies none |

No medicinal recommendation, edible-yield forecast or reported household success is inferred from these papers.


[^sharma-cress2023]: [Nupur Sharma — Effect of Irrigation Scheduling and Level of Nitrogen on Chandrasur, IJECC 13(1), 117–123 (2023)](https://www.journalijecc.com/index.php/IJECC/article/download/1641/3267/2907).
[^sharma-cress2026]: [Nupur Sharma, Ankita, Versha Gupta, Vinod K. Yadav and Anju Bijarnia — Effect of irrigation scheduling and nitrogen fertilization on physiological growth indices of Chandrasur, Annals of Agricultural Research 47(1), 45–51 (2026)](https://epubs.icar.org.in/index.php/AAR/article/download/179727/66450/531092).

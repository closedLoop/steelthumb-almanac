---
type: Procedure
title: Grow nameko with plug spawn on outdoor logs
description: Supplier-scoped inoculation, moisture care and harvest with log-size and identification limits.
status: draft
sources:
- id: ff-nameko
  title: Field & Forest Products — How to Grow Nameko Mushrooms on Logs; revision unspecified
  resource: https://fieldforest.net/how-to-grow-nameko-mushrooms-on-logs/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wood
    kind: recommendation
    statement: Use healthy dormant-cut logs; rest them at least two weeks, shaded and sheltered, above
      soil and leaf litter.
    applicability:
      conditions: Field & Forest nameko plug-spawn outdoor log route; climate transfer and independent
        performance untested.
    evidence:
    - source_id: ff-nameko
      relation: supports
      locator: Step 1
    quantity:
      property: minimum_log_rest
      unit: week
      value: 2
      basis: Elapsed after cutting before inoculation
  - id: wood-choice
    kind: recommendation
    statement: The supplier lists sugar maple, cherry, sweet gum and ironwood as preferred log choices.
    applicability:
      conditions: Field & Forest nameko plug-spawn outdoor log route; climate transfer and independent
        performance untested.
    evidence:
    - source_id: ff-nameko
      relation: supports
      locator: At a glance
  - id: drill
    kind: recommendation
    statement: Drill one-inch-deep holes around the log in staggered rows.
    applicability:
      conditions: Field & Forest nameko plug-spawn outdoor log route; climate transfer and independent
        performance untested.
    evidence:
    - source_id: ff-nameko
      relation: supports
      locator: Step 2 and inoculation diagram
    quantity:
      property: hole_depth
      unit: in
      value: 1
      basis: Depth into log for supplier plug route
  - id: pattern
    kind: recommendation
    statement: The diagram spaces holes six inches along a row and rows two inches apart.
    applicability:
      conditions: Field & Forest nameko plug-spawn outdoor log route; climate transfer and independent
        performance untested.
    evidence:
    - source_id: ff-nameko
      relation: supports
      locator: Inoculation diagram
    quantity:
      property: within_row_hole_spacing
      unit: in
      value: 6
      basis: Along log axis; row separation is two inches
  - id: fill
    kind: recommendation
    statement: Tap one plug flush into each hole and seal each opening completely with plug wax.
    applicability:
      conditions: Field & Forest nameko plug-spawn outdoor log route; climate transfer and independent
        performance untested.
    evidence:
    - source_id: ff-nameko
      relation: supports
      locator: Step 3
    quantity:
      property: plugs_per_hole
      unit: plug
      value: 1
      basis: Supplier plug spawn, not sawdust volume
  - id: incubate
    kind: recommendation
    statement: After inoculation, lay logs side by side on shaded ground, sheltered from sun and wind
      but exposed to rain.
    applicability:
      conditions: Field & Forest nameko plug-spawn outdoor log route; climate transfer and independent
        performance untested.
    evidence:
    - source_id: ff-nameko
      relation: supports
      locator: Step 4
  - id: water
    kind: recommendation
    statement: Aim for one inch of rain weekly; supplement dry weather with a sprinkler.
    applicability:
      conditions: Field & Forest nameko plug-spawn outdoor log route; climate transfer and independent
        performance untested.
    evidence:
    - source_id: ff-nameko
      relation: supports
      locator: Step 4
    quantity:
      property: weekly_rainfall_guidance
      unit: in/week
      value: 1
      basis: Supplier outdoor log guidance, not water per log or nutrient solution
  - id: season
    kind: recommendation
    statement: Watch for fruiting in fall a full year after inoculation, especially after heavy rain around
      50°F daytime temperatures.
    applicability:
      conditions: Field & Forest nameko plug-spawn outdoor log route; climate transfer and independent
        performance untested.
    evidence:
    - source_id: ff-nameko
      relation: supports
      locator: Step 5
    quantity:
      property: fruiting_daytime_temperature_context
      unit: degF
      value: 50
      basis: Approximate outdoor weather context, not chamber setpoint
  - id: harvest
    kind: recommendation
    statement: Raise fruiting logs clear of litter; grasp young clusters at their base and twist them
      off as caps start separating from stems.
    applicability:
      conditions: Field & Forest nameko plug-spawn outdoor log route; climate transfer and independent
        performance untested.
    evidence:
    - source_id: ff-nameko
      relation: supports
      locator: Step 5
  relations:
  - predicate: applies_to
    target: ../crops/nameko.md
---

# Grow nameko with plug spawn on outdoor logs

## Prepare material and tools

Start with labeled [nameko](../crops/nameko.md) plugs, identified suitable untreated wood, a drill with depth stop, hammer and the supplier's finger-applied plug wax. Obtain current tool/plug compatibility instructions. The source pairs 8.5 mm with 5/16 inch as plug-bit alternatives; these are not exact conversions. Match the actual plug product rather than assuming interchangeability.

Log sizes differ within the source: its diagram shows 3–4 inch diameter, step 1 allows 3–8 inches, and the overview calls 4–6 ideal. All show 36–40 inch length. For a first attempt, use the illustrated 3–4 inch branch of the instructions; larger logs need supplier confirmation of layout. This is a disclosed editorial choice within the source, not an optimum. The approximate total hole count in the source is not a quota; lay out the stated pattern for the actual circumference.

## Establish

<a id="wood"></a>
Use healthy dormant-cut logs; rest them at least two weeks, shaded and sheltered, above soil and leaf litter.[^ff-nameko]

<a id="wood-choice"></a>
The supplier lists sugar maple, cherry, sweet gum and ironwood as preferred log choices.[^ff-nameko]

<a id="drill"></a>
Drill one-inch-deep holes around the log in staggered rows.[^ff-nameko]

<a id="pattern"></a>
The diagram spaces holes six inches along a row and rows two inches apart.[^ff-nameko]

<a id="fill"></a>
Tap one plug flush into each hole and seal each opening completely with plug wax.[^ff-nameko]

Editorial sequence: label the log with wood identity, cutting date and spawn lot, mark the staggered rows, drill with the depth stop, then fill and seal. Use the wax product's handling instructions. This route selects ready-to-apply plug wax and does not supply a heated-wax procedure or sawdust-spawn technique.

## Maintain and harvest

<a id="incubate"></a>
After inoculation, lay logs side by side on shaded ground, sheltered from sun and wind but exposed to rain.[^ff-nameko]

<a id="water"></a>
Aim for one inch of rain weekly; supplement dry weather with a sprinkler.[^ff-nameko]

<a id="season"></a>
Watch for fruiting in fall a full year after inoculation, especially after heavy rain around 50°F daytime temperatures.[^ff-nameko]

<a id="harvest"></a>
Raise fruiting logs clear of litter; grasp young clusters at their base and twist them off as caps start separating from stems.[^ff-nameko]

Confirm that each harvested cluster is the cultivated target with reliable supplier or trained identification assistance; an inoculated log is not proof that every fruit body belongs to the purchased culture. This page is a cultivation task, not a wild-mushroom identification or food-preparation guide.

Kinokkusu’s separate [Japanese long-log guidance](../guides/nameko-japanese-log-management.md#movement) warns against moving logs during fruiting. The raising instruction above belongs to this Field & Forest route; resolve handling with the actual spawn supplier rather than silently mixing methods.

## Investigate and record

If no fruit appears, compare inoculation age and seasonal weather with the monitoring cue before assuming failure. Record wood species, resting interval, shade/wind exposure and rainfall/irrigation. Ask the supplier to assess whether drying, unsuitable wood, spawn condition or competition needs investigation. These are editorial questions, not a diagnosis or a tested rescue. Do not transfer forced-soaking schedules from shiitake without nameko evidence.

Keep photographs and actual harvest dates/weights separate from expected timing. The source supplies no guaranteed yield, log-moisture test, precise irrigation duration or full contamination decision tree. A local growing trial is needed before scaling. [Source inspection and limits](../sources/nameko-research.md).


[^ff-nameko]: [Field & Forest Products — How to Grow Nameko Mushrooms on Logs; revision unspecified](https://fieldforest.net/how-to-grow-nameko-mushrooms-on-logs/).

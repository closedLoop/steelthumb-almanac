---
type: Guide
title: 'Nameko long logs: Japanese seasonal management'
description: Kinokkusu incubation and harvest decisions, with cross-supplier differences retained.
status: draft
sources:
- id: kinokkusu-nameko
  title: Kinokkusu — なめこの自然栽培・原木栽培法(長木); revision unspecified
  resource: https://www.kinokkusu.co.jp/saibai/sa-g-name.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a well-drained, relatively bright site with some airflow and humidity; avoid completely
      dark, persistently damp sites.
    applicability:
      conditions: Kinokkusu Japanese long-log nameko guidance; supplier strains and seasonal outdoor context,
        not the Field & Forest inoculation protocol or all climates.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Section 5, 伏込み場の選定
  - id: stages
    kind: recommendation
    statement: Keep inoculated logs in humid temporary incubation until plugs establish, then place them
      in the main growing site at the rainy season.
    applicability:
      conditions: Kinokkusu Japanese long-log nameko guidance; supplier strains and seasonal outdoor context,
        not the Field & Forest inoculation protocol or all climates.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Sections 4–5
  - id: airflow
    kind: recommendation
    statement: In warm lowland sites, clear weeds and turn logs to improve airflow and avoid stuffy conditions.
    applicability:
      conditions: Kinokkusu Japanese long-log nameko guidance; supplier strains and seasonal outdoor context,
        not the Field & Forest inoculation protocol or all climates.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Section 6
  - id: before-fruiting
    kind: recommendation
    statement: Lift logs that have sunk into soil or accumulated litter before the fruiting period.
    applicability:
      conditions: Kinokkusu Japanese long-log nameko guidance; supplier strains and seasonal outdoor context,
        not the Field & Forest inoculation protocol or all climates.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Section 6
  - id: delay
    kind: recommendation
    statement: Small early crops may occur near plugs, but substantial production is expected after two
      summers have elapsed.
    applicability:
      conditions: Kinokkusu Japanese long-log nameko guidance; supplier strains and seasonal outdoor context,
        not the Field & Forest inoculation protocol or all climates.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Section 7
    quantity:
      property: summers_before_substantial_fruiting
      unit: summer
      value: 2
      basis: Season count after inoculation; not a guaranteed yield or two calendar years
  - id: harvest-stage
    kind: recommendation
    statement: Harvest whole clusters while caps remain closed, when many caps are about 10–15 mm across.
    applicability:
      conditions: Kinokkusu Japanese long-log nameko guidance; supplier strains and seasonal outdoor context,
        not the Field & Forest inoculation protocol or all climates.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Section 8
    quantity:
      property: cap_diameter_at_harvest
      unit: mm
      min: 10
      max: 15
      basis: Approximate diameter of many caps in cluster, not stem length
  - id: movement
    kind: recommendation
    statement: Avoid moving logs during fruiting because development may stop.
    applicability:
      conditions: Kinokkusu Japanese long-log nameko guidance; supplier strains and seasonal outdoor context,
        not the Field & Forest inoculation protocol or all climates.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Section 8
---

# Nameko long logs: Japanese seasonal management

## Select a whole method

For [cultivated nameko](../crops/nameko.md), keep spawn supplier, strain, log dimensions, wood identity and inoculation date together. This guide explains Kinokkusu's outdoor long-log management; its seasonal triggers are Japanese supplier context, not a calendar for every region. Use the [log and plug planning guide](nameko-japanese-log-planning.md) for material and tool distinctions; a complete inoculation instruction is still required.

## Establish the site and track stages

<a id="site"></a>
Choose a well-drained, relatively bright site with some airflow and humidity; avoid completely dark, persistently damp sites.[^kinokkusu-nameko]

<a id="stages"></a>
Keep inoculated logs in humid temporary incubation until plugs establish, then place them in the main growing site at the rainy season.[^kinokkusu-nameko]

<a id="airflow"></a>
In warm lowland sites, clear weeds and turn logs to improve airflow and avoid stuffy conditions.[^kinokkusu-nameko]

<a id="before-fruiting"></a>
Lift logs that have sunk into soil or accumulated litter before the fruiting period.[^kinokkusu-nameko]

Editorial field check: inspect whether logs have sunk or become covered before fruiting is expected, and resolve their position then. Record weather, airflow and log condition separately; a damp site and a log with adequate internal moisture are not interchangeable measurements. Exact watering duration and log-moisture testing remain unspecified. Ask the spawn supplier for strain-appropriate monitoring where the local rainy season or winter pattern differs.

## Expectation and picking decisions

<a id="delay"></a>
Small early crops may occur near plugs, but substantial production is expected after two summers have elapsed.[^kinokkusu-nameko]

<a id="harvest-stage"></a>
Harvest whole clusters while caps remain closed, when many caps are about 10–15 mm across.[^kinokkusu-nameko]

<a id="movement"></a>
Avoid moving logs during fruiting because development may stop.[^kinokkusu-nameko]

The [Field & Forest plug-log task](../procedures/grow-nameko-on-logs.md) describes a different fruiting expectation and raising fruiting logs away from litter. These are separate source directions. Do not combine its inoculation and handling sequence with Kinokkusu's timing and call the mixture validated. For an existing planting, follow the actual spawn supplier's method and resolve the handling conflict before moving fruiting logs.

If fruiting is absent, distinguish an immature planting from an older planting under unsuitable seasonal conditions; then review wood, establishment history, moisture and competition with the supplier. These are editorial investigation questions, not diagnostic proof. Record whether fruiting resumes and any actual intervention separately. Closed caps and size guide harvest timing only; they do not authenticate an unknown mushroom. Obtain reliable identification for unexpected fruit bodies.

Kinokkusu specifies a cluster harvest stage but the inspected passage does not teach the detachment technique. The Field & Forest twist-off action is not presented here as tested with Kinokkusu stock. Obtain the supplier's practical harvesting demonstration before treating this as a complete Japanese growing route. [Inspection notes](../sources/nameko-japanese-research.md).


[^kinokkusu-nameko]: [Kinokkusu — なめこの自然栽培・原木栽培法(長木); revision unspecified](https://www.kinokkusu.co.jp/saibai/sa-g-name.html).

A separate [Fukushima long-log harvest task](../procedures/harvest-nameko-fukushima.md) supplies gentle hand detachment with bark protection, but uses a later cap-opening cue. It does not resolve the missing Kinokkusu-specific demonstration or authorize changing this guide’s harvest stage.

---
type: Procedure
title: Prepare sterile empty jars for a recipe
description: Washing, boiling-water preparation and altitude adjustment, distinct from processing
  filled jars.
status: draft
sources:
- id: nchfp-jars-lids
  title: NCHFP — Recommended Jars and Lids, USDA 2015 adaptation
  resource: https://nchfp.uga.edu/how/can/general-information/recommended-jars-and-lids/
- id: nchfp-sterile-jars
  title: NCHFP — Sterilization of Empty Jars, page reviewed 2 February 2017; USDA 2015 adaptation
  resource: https://nchfp.uga.edu/how/can/general-information/sterilization-of-empty-jars/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wash
    kind: recommendation
    statement: Wash empty jars with hot water and detergent and rinse thoroughly, or wash them in
      a dishwasher.
    applicability:
      conditions: Empty home-preserving jars when the selected recipe requires sterile jars; jar
        preparation only, not processing of filled food jars.
    evidence:
    - source_id: nchfp-jars-lids
      relation: supports
      locator: Jar Cleaning
  - id: water-cover
    kind: recommendation
    statement: Stand jars upright on a canner rack and fill jars and canner with hot, nonboiling
      water to one inch above the jar tops.
    applicability:
      conditions: Empty home-preserving jars when the selected recipe requires sterile jars; jar
        preparation only, not processing of filled food jars.
    evidence:
    - source_id: nchfp-sterile-jars
      relation: supports
      locator: Sterilization paragraph
    quantity:
      property: water_above_empty_jar_tops
      unit: in
      value: 1
      basis: Water cover over jar tops during empty-jar preparation.
  - id: base-boil
    kind: recommendation
    statement: At elevations below 1,000 feet, boil the empty jars for 10 minutes.
    applicability:
      conditions: Empty home-preserving jars when the selected recipe requires sterile jars; jar
        preparation only, not processing of filled food jars.
    evidence:
    - source_id: nchfp-sterile-jars
      relation: supports
      locator: Sterilization paragraph
    quantity:
      property: empty_jar_base_boiling_time
      unit: min
      value: 10
      basis: Only below 1,000 ft elevation; higher elevations require adjustment.
  - id: altitude
    kind: recommendation
    statement: At higher elevations, add one minute of boiling for each additional 1,000 feet of
      elevation.
    applicability:
      conditions: Empty home-preserving jars when the selected recipe requires sterile jars; jar
        preparation only, not processing of filled food jars.
    evidence:
    - source_id: nchfp-sterile-jars
      relation: supports
      locator: Sterilization paragraph
  - id: drain
    kind: recommendation
    statement: Remove and drain the hot sterilized jars one at a time.
    applicability:
      conditions: Empty home-preserving jars when the selected recipe requires sterile jars; jar
        preparation only, not processing of filled food jars.
    evidence:
    - source_id: nchfp-sterile-jars
      relation: supports
      locator: Sterilization paragraph
---

# Prepare sterile empty jars for a recipe

Use this task only when a specific food procedure calls for sterile empty jars, such as [refrigerated horseradish sauce](prepare-refrigerated-horseradish-sauce.md). Have suitable intact canning jars, their lids, a boiling-water canner with rack, jar-handling equipment, timer and your location’s elevation. Follow the lid manufacturer’s preparation directions; jar boiling is not automatically a lid instruction.[^nchfp-jars-lids]

<a id="wash"></a>
Wash empty jars with hot water and detergent and rinse thoroughly, or wash them in a dishwasher.[^nchfp-jars-lids]

Washing is not sterilization.[^nchfp-jars-lids] Check jar condition and arrange safe handling of hot glass before proceeding. Replace unsuitable or damaged jars rather than improvising with containers not intended for this use.

<a id="water-cover"></a>
Stand jars upright on a canner rack and fill jars and canner with hot, nonboiling water to one inch above the jar tops.[^nchfp-sterile-jars]

<a id="base-boil"></a>
At elevations below 1,000 feet, boil the empty jars for 10 minutes.[^nchfp-sterile-jars]

<a id="altitude"></a>
At higher elevations, add one minute of boiling for each additional 1,000 feet of elevation.[^nchfp-sterile-jars]

<a id="drain"></a>
Remove and drain the hot sterilized jars one at a time.[^nchfp-sterile-jars]

Start timing the boiling stage after boiling begins. Determine the altitude-adjusted time before heating; if elevation or the source’s interval boundary is uncertain, confirm it with the linked NCHFP guidance or local preservation service. Do not default an unknown elevation to the low-elevation time.

Fill according to the selected recipe, keeping interiors and rims clean during handling. If preparation is interrupted or jar cleanliness is compromised, repeat the appropriate preparation before use rather than assuming a completed timer guarantees later cleanliness. Record the elevation and time used if troubleshooting.

This task ends at prepared empty jars. It supplies no processing time for filled jars and no permission for room-temperature storage. In the horseradish sauce route, filled jars go into refrigeration. [Evidence scope](../sources/horseradish-harvest-food-research.md).


[^nchfp-jars-lids]: [NCHFP — Recommended Jars and Lids, USDA 2015 adaptation](https://nchfp.uga.edu/how/can/general-information/recommended-jars-and-lids/).

[^nchfp-sterile-jars]: [NCHFP — Sterilization of Empty Jars, page reviewed 2 February 2017; USDA 2015 adaptation](https://nchfp.uga.edu/how/can/general-information/sterilization-of-empty-jars/).

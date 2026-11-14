---
type: Procedure
title: Harvest Chinese water chestnut by hand
description: Sample maturity, recover corms from a backyard plot or sand container, wash and inspect.
status: draft
sources:
- id: rirdc2001
  title: Kleinhenz, Lodge and Midmore — A Grower’s Guide to Cultivating Chinese Waterchestnut in Australia
    (February 2001)
  resource: https://agrifutures.com.au/wp-content/uploads/publications/00-166.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sample
    kind: recommendation
    statement: After stems dry, inspect a corm sample weekly for maturity.
    applicability:
      conditions: February 2001 Australian RIRDC manual, Eleocharis dulcis; scoped backyard harvest or
        sand-container method, not a current commercial certification.
    evidence:
    - source_id: rirdc2001
      relation: supports
      locator: Section 2.11, printed p. 28
    quantity:
      property: maturity_sampling_interval
      unit: week
      value: 1
      basis: After stem drying; sample size and sampling pattern unspecified.
  - id: maturity
    kind: recommendation
    statement: The manual identifies harvest readiness as reddish-burgundy to dark-brown-black corms,
      with fewer than 10% remaining white.
    applicability:
      conditions: February 2001 Australian RIRDC manual, Eleocharis dulcis; scoped backyard harvest or
        sand-container method, not a current commercial certification.
    evidence:
    - source_id: rirdc2001
      relation: supports
      locator: Section 2.11, printed p. 28
    quantity:
      property: white_corm_fraction_threshold
      unit: '%'
      value: 10
      basis: Strictly less than; source maturity criterion, not a food-safety threshold.
  - id: implements
    kind: recommendation
    statement: Use a garden fork or spade and a sieving screen for small backyard harvests.
    applicability:
      conditions: February 2001 Australian RIRDC manual, Eleocharis dulcis; scoped backyard harvest or
        sand-container method, not a current commercial certification.
    evidence:
    - source_id: rirdc2001
      relation: supports
      locator: Section 2.12.1, printed p. 29
  - id: wash
    kind: recommendation
    statement: Wash corms in clean water during or shortly after harvest to remove soil and expose damage.
    applicability:
      conditions: February 2001 Australian RIRDC manual, Eleocharis dulcis; scoped backyard harvest or
        sand-container method, not a current commercial certification.
    evidence:
    - source_id: rirdc2001
      relation: supports
      locator: Section 2.13.1, printed p. 30
  - id: grade
    kind: recommendation
    statement: Discard damaged corms before grading the sound ones.
    applicability:
      conditions: February 2001 Australian RIRDC manual, Eleocharis dulcis; scoped backyard harvest or
        sand-container method, not a current commercial certification.
    evidence:
    - source_id: rirdc2001
      relation: supports
      locator: Section 2.13, printed p. 30
  - id: sand-harvest
    kind: recommendation
    statement: For sand containers, drain or stop irrigation after most stems die in autumn; wash away
      the medium and separate corms from roots and rhizomes.
    applicability:
      conditions: February 2001 Australian RIRDC manual, Eleocharis dulcis; scoped backyard harvest or
        sand-container method, not a current commercial certification.
    evidence:
    - source_id: rirdc2001
      relation: supports
      locator: Section 2.14.3, printed p. 32
  relations:
  - predicate: applies_to
    target: /crops/chinese-water-chestnut.md
  - predicate: applies_to
    target: /systems/water-chestnut-sand-containers.md
---

# Harvest Chinese water chestnut by hand

## Inputs and scope

For an established crop of identified [Chinese water chestnut](../crops/chinese-water-chestnut.md). Have access to the substrate, hand tools, a screen, clean washing water and containers for recovered corms. A lined vessel also needs a plan for accessing the medium without damaging its liner. The manual describes tools but does not specify tine insertion distance, screen aperture or sample size; choose these for the actual vessel and corms rather than treating an invented dimension as evidence.

## Check readiness

<a id="sample"></a>
After stems dry, inspect a corm sample weekly for maturity.[^rirdc2001]

<a id="maturity"></a>
The manual identifies harvest readiness as reddish-burgundy to dark-brown-black corms, with fewer than 10% remaining white.[^rirdc2001]

Editorial interpretation: inspect corms rather than treating brown foliage alone as proof. Record the sampled count, color classes and crop location. A tiny or selective sample cannot establish the manual's percentage across a crop. If stock identity or maturity remains uncertain, obtain local advice before committing the whole harvest. Do not taste raw corms to assess readiness.

## Recover, clean and inspect

<a id="implements"></a>
Use a garden fork or spade and a sieving screen for small backyard harvests.[^rirdc2001]

<a id="wash"></a>
Wash corms in clean water during or shortly after harvest to remove soil and expose damage.[^rirdc2001]

<a id="grade"></a>
Discard damaged corms before grading the sound ones.[^rirdc2001]

Editorial execution: loosen the substrate in accessible sections, screen it and collect exposed corms. Work gently and inspect early recoveries for cuts or bruising; if damage appears, adjust tool access and handling before continuing. The source supplies the tool combination and washing/inspection principles; this sequence makes those principles usable without claiming a tested insertion pattern or labor rate.

For the separate [sand-container system](../systems/water-chestnut-sand-containers.md):

<a id="sand-harvest"></a>
For sand containers, drain or stop irrigation after most stems die in autumn; wash away the medium and separate corms from roots and rhizomes.[^rirdc2001]

## Follow up

Record recovered corm mass and rejected damage separately. Neither dark skin nor external cleanliness establishes food safety. Continue with the crop's [cooking qualification](../crops/chinese-water-chestnut.md#cook); a complete storage or preservation method is outside this task. No chemical dip or raw-tasting instruction is adopted from historical material.

This gives a physical continuation for the [Australian seasonal route](grow-water-chestnut-australia.md). Combining that supplier's timing with this manual's recovery method is an editorial synthesis; inspect actual maturity rather than assuming the elapsed draining interval guarantees it. It is an alternative to the [Singapore stem-pulling action](grow-harvest-water-chestnut-singapore.md#harvest), not evidence that pulling works in every substrate.


[^rirdc2001]: [Kleinhenz, Lodge and Midmore — A Grower’s Guide to Cultivating Chinese Waterchestnut in Australia (February 2001)](https://agrifutures.com.au/wp-content/uploads/publications/00-166.pdf).

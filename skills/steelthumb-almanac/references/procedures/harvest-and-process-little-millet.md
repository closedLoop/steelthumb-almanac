---
type: Procedure
title: Assess harvest and processing of little millet
description: Attributed cutting and separation methods with maturity and processing decisions still incomplete.
status: draft
sources:
- id: iimr-little
  title: Little Millet, Extension Folder 3 — Ronanki, Sangappa, Ganapathy and Tonapi, ICAR-IIMR, undated
  resource: https://www.millets.res.in/technologies/brochures/Little_Millet_Brochure.pdf
- id: dhan-pht
  title: Survey of Post-harvest Technology and Constraints Faced by Women Farmers — DHAN Foundation and
    RESMISA partners, 6 October 2011
  resource: https://dhan.org/smallmillets/docs/report/PHT_final_report.pdf
- id: dhan-processing
  title: Small millets processing — DHAN Foundation, undated
  resource: https://dhan.org/small-millets/small-millets-processing.php
- id: dhan-final-2018
  title: Final Technical Report, Scaling up Small Millet Post-harvest and Nutritious Food Products — M.
    Karthikeyan and Vijaya Raghavan, 27 April 2018
  resource: https://www.dhan.org/smallmillets2/file/reports/report4.pdf
- id: iimr-gap2019
  title: Manual on Good Agricultural Practices in Millets — ICAR-IIMR, 2019
  resource: https://www.millets.res.in/pub/2019/GAP_manual.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ripe
    kind: recommendation
    statement: The ICAR brochure calls for physiologically mature earheads before harvest.
    applicability:
      conditions: ICAR-IIMR Indian little-millet field guidance; Extension Folder 3, undated.
    evidence:
    - source_id: iimr-little
      relation: supports
      locator: PDF page 1, Harvesting
  - id: cut
    kind: descriptive
    statement: Surveyed farmers cut short-duration plants with sickles; long-duration types were harvested
      as panicles.
    applicability:
      conditions: DHAN 2011 survey, Jawadhu Hills, Semiliguda and Dumbriguda; reported practices, not
        validated household processing.
    evidence:
    - source_id: dhan-pht
      relation: supports
      locator: Section 3.2, printed p. 18, Harvesting
  - id: thresh
    kind: descriptive
    statement: The survey records stick-threshing followed by basket winnowing.
    applicability:
      conditions: DHAN 2011 survey, Jawadhu Hills, Semiliguda and Dumbriguda; reported practices, not
        validated household processing.
    evidence:
    - source_id: dhan-pht
      relation: supports
      locator: Section 3.2, printed p. 19, Threshing
  - id: dehull
    kind: descriptive
    statement: Dehusking used wooden mortar-and-pestle pounding, wooden dehuskers, or both.
    applicability:
      conditions: DHAN 2011 survey, Jawadhu Hills, Semiliguda and Dumbriguda; reported practices, not
        validated household processing.
    evidence:
    - source_id: dhan-pht
      relation: supports
      locator: Section 3.2, printed p. 19, Storage and processing
  - id: rain-loss
    kind: descriptive
    statement: Farmers reported harvest rain causing field sprouting and delays increasing grain shedding.
    applicability:
      conditions: DHAN 2011 survey, Jawadhu Hills, Semiliguda and Dumbriguda; reported practices, not
        validated household processing.
    evidence:
    - source_id: dhan-pht
      relation: supports
      locator: Section 3.2, printed p. 18, Harvesting
  - id: prototype-readiness
    kind: descriptive
    statement: DHAN’s web summary describes the hand-operated rubber-roller prototype as ready for transfer
      and scaling in India.
    applicability:
      conditions: Undated project summary; historical development status, not current product availability.
    evidence:
    - source_id: dhan-processing
      relation: supports
      locator: Section 2.4, Development of new rubber roller dehuller prototypes by McGill
  - id: prototype-tested
    kind: descriptive
    statement: The final report describes testing the hand-operated prototype with little, foxtail and
      kodo millets.
    applicability:
      conditions: DHAN/McGill final report submitted April 2018; Subhash Palaniswamy MSc prototype, not
        every household huller.
    evidence:
    - source_id: dhan-final-2018
      relation: supports
      locator: Printed p. 40, Hand operated huller
  - id: prototype-capacity
    kind: descriptive
    statement: The final report gives maximum prototype capacity as 300–350 g/hour and calls it too low
      for commercialization.
    applicability:
      conditions: 2018 hand-operated prototype report; range is not a species-specific throughput guarantee.
    evidence:
    - source_id: dhan-final-2018
      relation: supports
      locator: Printed p. 40, Hand operated huller
    quantity:
      property: reported_prototype_capacity
      unit: g/hour
      min: 300
      max: 350
      basis: Reported maximum capacity of the historical hand-operated prototype; not a recommended processing
        rate.
  - id: ripe-fraction
    kind: recommendation
    statement: The 2019 manual advises harvest when about two-thirds of little-millet seeds are ripe.
    applicability:
      conditions: ICAR-IIMR 2019 Indian field manual, little-millet table; cultivar and sampling method
        unspecified, not a globally validated maturity test.
    evidence:
    - source_id: iimr-gap2019
      relation: supports
      locator: Printed p. 26 / PDF p. 34, Little millet, first Maturity Indices row
    quantity:
      property: ripe_seed_fraction
      unit: fraction
      value: 0.6666666666666666
      basis: Approximate source fraction; sample size and ripeness test unspecified.
  - id: panicle-color
    kind: descriptive
    statement: The same table gives browning or straw color extending more than 80% from the panicle tip
      as a maturity cue.
    applicability:
      conditions: ICAR-IIMR 2019 Indian field manual, little-millet table; cultivar and sampling method
        unspecified, not a globally validated maturity test.
    evidence:
    - source_id: iimr-gap2019
      relation: supports
      locator: Printed p. 26 / PDF p. 34, Little millet, second Maturity Indices row
    quantity:
      property: panicle_color_threshold
      unit: '%'
      value: 80
      basis: Strictly greater than threshold, extending from panicle tip; not percentage of panicles in
        the field.
  - id: maturity-uniformity
    kind: descriptive
    statement: The table describes upper seeds shedding before later panicles mature, but also says almost
      all panicles mature together.
    applicability:
      conditions: ICAR-IIMR 2019 Indian field manual, little-millet table; cultivar and sampling method
        unspecified, not a globally validated maturity test.
    evidence:
    - source_id: iimr-gap2019
      relation: supports
      locator: Printed p. 26 / PDF p. 34, Little millet, both Maturity Indices rows
  relations:
  - predicate: applies_to
    target: /crops/little-millet.md
---

# Assess harvest and processing of little millet

## Resolve readiness before cutting

Retain cultivar identity and short- versus long-duration type for [little millet](../crops/little-millet.md). Review the regional cues below with the seed supplier or local grower: a regional month or generic number of days is insufficient.

<a id="ripe"></a>
The ICAR brochure calls for physiologically mature earheads before harvest.[^iimr-little]

<a id="cut"></a>
Surveyed farmers cut short-duration plants with sickles; long-duration types were harvested as panicles.[^dhan-pht]

The brochure does not explain how a novice should confirm physiological maturity. The 2019 manual below adds little-millet cues, but cultivar interpretation remains a blocking decision; another millet’s color or moisture cue is not a substitute. Once maturity and the local cutting route are confirmed, arrange suitable cutting tools and clean collection containers. Retain lot identity and separate visibly affected heads for advice. The field survey describes practice; it does not validate the same technique for every cultivar.

## Regional maturity cues and their limits

<a id="ripe-fraction"></a>
The 2019 manual advises harvest when about two-thirds of little-millet seeds are ripe.[^iimr-gap2019]

<a id="panicle-color"></a>
The same table gives browning or straw color extending more than 80% from the panicle tip as a maturity cue.[^iimr-gap2019]

<a id="maturity-uniformity"></a>
The table describes upper seeds shedding before later panicles mature, but also says almost all panicles mature together.[^iimr-gap2019]

These are different measures: ripe seeds versus color progression within a panicle. The source supplies no sampling scheme or demonstrated equivalence. Its uneven-maturity warning also limits reliance on the final uniformity statement. As an editorial observation plan, inspect upper and lower seeds and earlier and later panicles separately; retain dated photographs and seed-lot identity. Ask the local seed producer which cue fits that cultivar and how to recognize a ripe seed. Do not wait for every seed to match a single color or convert the panicle threshold into a percentage of plants. This narrows the missing readiness decision without resolving cultivar applicability or drying/storage moisture.

## Separate grain and address hulls

<a id="thresh"></a>
The survey records stick-threshing followed by basket winnowing.[^dhan-pht]

<a id="dehull"></a>
Dehusking used wooden mortar-and-pestle pounding, wooden dehuskers, or both.[^dhan-pht]

<a id="rain-loss"></a>
Farmers reported harvest rain causing field sprouting and delays increasing grain shedding.[^dhan-pht]

Threshing separates grain from panicles; dehusking is a later operation. Before using these manual options, obtain a demonstration and equipment-specific directions from an experienced processor. Use clean collection material as a handling adaptation; the historical report's road/soil threshing and animal trampling are not adopted. Check a small batch for grain left in heads, grain lost with chaff and hulls remaining after dehusking. No tool force, airflow, screen aperture or dehulling endpoint is supplied.

## Check the actual processing equipment

<a id="prototype-readiness"></a>
DHAN’s web summary describes the hand-operated rubber-roller prototype as ready for transfer and scaling in India.[^dhan-processing]

<a id="prototype-tested"></a>
The final report describes testing the hand-operated prototype with little, foxtail and kodo millets.[^dhan-final-2018]

<a id="prototype-capacity"></a>
The final report gives maximum prototype capacity as 300–350 g/hour and calls it too low for commercialization.[^dhan-final-2018]

These accounts do not establish that a suitable household machine is currently available. Their differing readiness statements remain unresolved; do not treat dehulling efficiency as throughput or substitute kilograms for the report’s grams. Before committing a harvest to a processor, request the actual model’s directions and a demonstration with the intended little-millet lot. Record feed condition, time, remaining hulled grain, broken kernels and losses as an editorial evaluation plan. No performance threshold or machine adjustment is prescribed here. Equipment selection and a demonstrated dehulling endpoint remain open.

Arrange a protected drying area and a calibrated little-millet moisture method before harvest. Reported drying days and long storage histories do not establish a safe measured storage endpoint. Rain-damaged or sprouted material needs separate quality advice; no salvage or food-preservation protocol is given. The survey's participants and processing difficulties are credited in [source notes](../sources/little-millet-research.md).


[^iimr-little]: [Little Millet, Extension Folder 3 — Ronanki, Sangappa, Ganapathy and Tonapi, ICAR-IIMR, undated](https://www.millets.res.in/technologies/brochures/Little_Millet_Brochure.pdf).
[^dhan-pht]: [Survey of Post-harvest Technology and Constraints Faced by Women Farmers — DHAN Foundation and RESMISA partners, 6 October 2011](https://dhan.org/smallmillets/docs/report/PHT_final_report.pdf).

[^dhan-processing]: [Small millets processing — DHAN Foundation, undated](https://dhan.org/small-millets/small-millets-processing.php).

[^dhan-final-2018]: [Final Technical Report, Scaling up Small Millet Post-harvest and Nutritious Food Products — M. Karthikeyan and Vijaya Raghavan, 27 April 2018](https://www.dhan.org/smallmillets2/file/reports/report4.pdf).

[^iimr-gap2019]: [Manual on Good Agricultural Practices in Millets — ICAR-IIMR, 2019](https://www.millets.res.in/pub/2019/GAP_manual.pdf).

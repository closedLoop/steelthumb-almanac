---
type: Source
title: 'Home hydroponic lettuce: inspected sources and method boundaries'
description: Source-scoped aerated DWC guidance and unresolved transfer questions.
status: draft
sources:
- id: cornell-home-hydro
  title: A Guide to Home Hydroponics for Leafy Greens — Ryan Ronzoni and Neil Mattson (May 2020)
  resource: https://cpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/8/8824/files/2020/05/Guide-To-Home-Hydroponics-For-Leafy-Greens.pdf
- id: umn-small-hydro
  title: Small-scale hydroponics — University of Minnesota Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/small-scale-hydroponics
- id: osu-hydro-ec-ph
  title: Electrical Conductivity and pH Guide for Hydroponics — Bruce Dunn and Hardeep Singh (2017), HLA-6722
  resource: https://extension.okstate.edu/fact-sheets/electrical-conductivity-and-ph-guide-for-hydroponics
- id: kratky-2009
  title: Three non-circulating hydroponic methods for growing lettuce — B.A. Kratky (2009)
  resource: https://www.ctahr.hawaii.edu/hawaii/downloads/three_non-circulating_hydroponic_methods_for_growing_lettuce.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: osu-lettuce-target
    kind: descriptive
    statement: OSU Table 2 lists hydroponic lettuce at EC 1.2–1.8 mS/cm and pH 6.0–7.0.
    applicability:
      conditions: Reported source guidance for comparison; not interchangeable settings for the aerated
        home route.
    evidence:
    - source_id: osu-hydro-ec-ph
      relation: supports
      locator: Table 2, Lettuce row
    quantity:
      property: reported_lettuce_ec
      unit: mS/cm
      min: 1.2
      max: 1.8
      basis: OSU comparison table, not the adopted Cornell recipe; stage/system not further specified.
  - id: osu-monitoring
    kind: descriptive
    statement: OSU recommends checking solution pH and EC daily, at the same time of day.
    applicability:
      conditions: Reported source guidance for comparison; not interchangeable settings for the aerated
        home route.
    evidence:
    - source_id: osu-hydro-ec-ph
      relation: supports
      locator: Important Points, items 2–3
    quantity:
      property: reported_solution_check_interval
      unit: day
      value: 1
      basis: OSU general hydroponic advice; differs from Cornell home DWC cadence.
  - id: passive-air-roots
    kind: descriptive
    statement: Kratky’s passive method lets the solution level fall to create a moist root air space and
      warns against raising solution into established air roots.
    applicability:
      conditions: Reported source guidance for comparison; not interchangeable settings for the aerated
        home route.
    evidence:
    - source_id: kratky-2009
      relation: supports
      locator: PDF pp. 2–3, Model growing system
---

# Home hydroponic lettuce: inspected sources and method boundaries

Inspected 2026-09-27. This collection adds an aerated deep-water route to the existing leaf-lettuce hub. It does not convert every greenhouse or water-growing arrangement into one interchangeable system.

## Inspected sources

- Ronzoni and Mattson, *A Guide to Home Hydroponics for Leafy Greens*, May 2020, © Ryan Ronzoni 2020: downloaded the publisher-hosted PDF after the web reader rejected its size. Inspected title/contents, printed pp. 3–4, 8, 19–26, 39–52 and 69–79 as relevant to light, mixing, seedling stage, DWC assembly, mechanical checks and disorders. Printed page 1 is PDF page 8. Experimental tables and figures and their underlying raw observations were not analyzed; no quantitative performance comparison or fresh-weight claim is imported. The guide used head lettuce in experiments as a leafy-green proxy; extending the home setup to loose-leaf picking is an explicit editorial combination.[^cornell-home-hydro]
- UMN Extension, *Small-scale hydroponics*, current page, revision date not established: inspected basic components, passive/active aeration, selection, seed cubes, nutrients, maintenance, disease and harvest/hygiene sections. NFT orientation was read but does not establish a finished NFT route. The leaf-cutting and between-crop sanitation guidance supplements Cornell.[^umn-small-hydro]
- Dunn and Singh, OSU HLA-6722, April 2017: inspected water analysis, EC meaning, Table 2 lettuce row, EC/pH management and monitoring/change-out sections. This is a comparison source, not the adopted nutrient recipe.[^osu-hydro-ec-ph]
- Kratky, 2009, *Acta Horticulturae* 843:65–72, author-hosted eight-page paper: inspected model growing system, bottle, tank, float-support and other-considerations text. The no-pump method establishes a moist air space as solution declines. It is different from the continuously aerated home DWC route. Referenced earlier experiments were not independently inspected.[^kratky-2009]


## Source-specific comparison claims

<a id="osu-lettuce-target"></a>
OSU Table 2 lists hydroponic lettuce at EC 1.2–1.8 mS/cm and pH 6.0–7.0.[^osu-hydro-ec-ph]

<a id="osu-monitoring"></a>
OSU recommends checking solution pH and EC daily, at the same time of day.[^osu-hydro-ec-ph]

<a id="passive-air-roots"></a>
Kratky’s passive method lets the solution level fall to create a moist root air space and warns against raising solution into established air roots.[^kratky-2009]

## Preserve the differences

Cornell specifies pH 5.5–6.0 for its home leafy-green solution, while OSU’s Table 2 lists lettuce at pH 6.0–7.0 and EC 1.2–1.8 mS/cm. Cornell’s DWC guide suggests pH/EC checks once or twice weekly; OSU calls for daily measurements. UMN’s general home advice is less frequent. These targets and intervals are not averaged. The procedure names Cornell’s home route and calls for immediate investigation of abnormal observations. A chosen nutrient product and source-water chemistry remain necessary inputs; the table’s EC range does not define a complete fertilizer composition.

OSU’s prose conversion between µS/cm and mS/cm is reversed; Cornell explicitly equates 1.8 mS/cm with 1800 µS/cm. Do not propagate the OSU conversion sentence. Its table heading also renders imperfectly in HTML. No EC conversion or table setting is used as an unqualified mixed-source dosing prescription.

Kratky’s passive method warns against raising the solution level into established air roots; aerated DWC maintenance includes replenishment. The systems therefore need distinct procedures. His historical good-water/rainwater discussion is not a potable-water or raw-leaf food-safety protocol. This collection does not add fish, pesticides or other mosquito treatments to a nutrient reservoir.

Cornell’s organic-fertilizer microbial carry-over discussion is outside this conventional-fertilizer route. For this route, UMN’s cleaning/sanitizing between plantings is retained. A reused organic solution and a cleaned new crop are different operating choices, not one blended instruction. UMN’s generic bleach volume is not reproduced without product concentration and label context.

## Limits and next sources

The failed UH VC-1 link returned 404; no claim rests on that artifact. Cornell’s linked commercial lettuce handbook, underlying oxygen/temperature experiments, current nutrient-product labels and regional production trials were not inspected in this pass. Obtain them for pump sizing, source-water corrections, cultivar-specific thermal targets and climate-controlled scaling. Root discoloration is an observation requiring diagnosis, not a pathogen identification test. No cost superiority, resource-saving percentage, yield promise or garden outcome is asserted.

Original summaries are MIT. Source publications and images retain their rights; no figures, photographs or full passages are redistributed.


[^cornell-home-hydro]: [A Guide to Home Hydroponics for Leafy Greens — Ryan Ronzoni and Neil Mattson (May 2020)](https://cpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/8/8824/files/2020/05/Guide-To-Home-Hydroponics-For-Leafy-Greens.pdf).
[^umn-small-hydro]: [Small-scale hydroponics — University of Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/small-scale-hydroponics).
[^osu-hydro-ec-ph]: [Electrical Conductivity and pH Guide for Hydroponics — Bruce Dunn and Hardeep Singh (2017), HLA-6722](https://extension.okstate.edu/fact-sheets/electrical-conductivity-and-ph-guide-for-hydroponics).
[^kratky-2009]: [Three non-circulating hydroponic methods for growing lettuce — B.A. Kratky (2009)](https://www.ctahr.hawaii.edu/hawaii/downloads/three_non-circulating_hydroponic_methods_for_growing_lettuce.pdf).

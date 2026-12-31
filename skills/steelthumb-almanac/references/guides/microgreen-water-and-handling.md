---
type: Guide
title: Microgreen water and handling decisions
description: Production water checks and the distinction between packaging and immediate-use washing.
status: draft
sources:
- id: psu-microgreen-safety
  title: Penn State — Ensuring Food Safety in Microgreens Production (Stoltzfus and Fronk; updated 29
    July 2025)
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: purdue-microgreen-foodlink
  title: Purdue Extension FoodLink — Microgreens (undated)
  resource: https://extension.purdue.edu/foodlink/food.php?food=microgreens
- id: lsu-home-microgreens
  title: 'LSU AgCenter — Microgreens: A Guide to Growing Microgreens for the Home Gardener (2 July 2021)'
  resource: https://www.lsuagcenter.com/articles/page1625257098667
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water-quality
    kind: descriptive
    statement: Penn State specifies E. coli-free water for soaking, rinsing, irrigation and harvest washing.
    applicability:
      conditions: General microgreen production guidance from Penn State; crop-specific application is
        an editorial transfer, not a tested intervention result or legal compliance determination.
    evidence:
    - source_id: psu-microgreen-safety
      relation: supports
      locator: Water Quality
  - id: private-water
    kind: recommendation
    statement: Stop using private-source water with detectable E. coli until consistently effective treatment
      is established.
    applicability:
      conditions: General microgreen production guidance from Penn State; crop-specific application is
        an editorial transfer, not a tested intervention result or legal compliance determination.
    evidence:
    - source_id: psu-microgreen-safety
      relation: supports
      locator: Water Quality, private well/spring paragraph
  - id: hose-contact
    kind: recommendation
    statement: Keep irrigation hoses and nozzles off the ground.
    applicability:
      conditions: General microgreen production guidance from Penn State; crop-specific application is
        an editorial transfer, not a tested intervention result or legal compliance determination.
    evidence:
    - source_id: psu-microgreen-safety
      relation: supports
      locator: Water Quality, steps to ensure water safety
  - id: production-washing
    kind: descriptive
    statement: Penn State discourages post-harvest production washing unless necessary because it can
      spread contamination.
    applicability:
      conditions: General microgreen production guidance from Penn State; crop-specific application is
        an editorial transfer, not a tested intervention result or legal compliance determination.
    evidence:
    - source_id: psu-microgreen-safety
      relation: supports
      locator: Compliance with FSMA and Best Practices, final paragraph
  - id: consumer-washing
    kind: recommendation
    statement: Purdue advises rinsing microgreens with clean running water immediately before use, then
      drying them.
    applicability:
      conditions: Home preparation of microgreens; not a commercial wash-system design or pathogen-elimination
        claim.
    evidence:
    - source_id: purdue-microgreen-foodlink
      relation: supports
      locator: Preparation; Food Safety Tips
  - id: raw-meat-separation
    kind: recommendation
    statement: Keep microgreens away from raw meat and its juices.
    applicability:
      conditions: Home preparation and handling of fresh microgreens.
    evidence:
    - source_id: purdue-microgreen-foodlink
      relation: supports
      locator: Food Safety Tips
  - id: mold-disposition
    kind: descriptive
    statement: LSU discards mold-affected crops, sanitizes the trays and restarts when growth is uncertain.
    applicability:
      conditions: General home microgreens; uncertain growth is not classified as harmless from appearance
        alone.
    evidence:
    - source_id: lsu-home-microgreens
      relation: supports
      locator: Troubleshooting Microgreens, Are you seeing mold?
---

# Microgreen water and handling decisions

Use this guide alongside a crop-specific growing procedure. It describes selected controls, not an exhaustive food-safety plan. A source statement is not proof that a particular water supply or harvest meets it.

## Production water

<a id="water-quality"></a>
Penn State specifies E. coli-free water for soaking, rinsing, irrigation and harvest washing.[^psu-microgreen-safety]

<a id="private-water"></a>
Stop using private-source water with detectable E. coli until consistently effective treatment is established.[^psu-microgreen-safety]

<a id="hose-contact"></a>
Keep irrigation hoses and nozzles off the ground.[^psu-microgreen-safety]

Record the water source and available test evidence before production. For a private source, arrange applicable testing and treatment advice rather than inventing a sanitizer dose. This guide supplies no sampling frequency, analytical detection limit or treatment design. Actual water status remains a grower input. Local requirements and advisories need their own current assessment.

Editorial decision aid:

| What is known | Next decision |
| --- | --- |
| Water source or test status is unknown | Identify the source and obtain applicable testing advice; record uncertainty rather than assigning a passing result. |
| A private-source result detects E. coli | Follow the [stop-use instruction](#private-water); obtain a consistently effective treatment plan before resuming. |
| Treatment is proposed | Confirm the actual equipment, operating conditions and verification plan with qualified local support. A technology name is not a validated installation. |
| A report records no detection | Preserve the report's sample date, location, method and reporting limit. Do not turn that sample into a guarantee for every future use. |

These are recordkeeping and decision prompts, not a new sampling standard. This guide does not prescribe analytical limits, a testing interval or a treatment dose.

## Keep the washing stage explicit

<a id="production-washing"></a>
Penn State discourages post-harvest production washing unless necessary because it can spread contamination.[^psu-microgreen-safety]

<a id="consumer-washing"></a>
Purdue advises rinsing microgreens with clean running water immediately before use, then drying them.[^purdue-microgreen-foodlink]

<a id="raw-meat-separation"></a>
Keep microgreens away from raw meat and its juices.[^purdue-microgreen-foodlink]

These instructions address different stages: production before packaging, and preparation immediately before eating. A consumer rinse is not evidence that contaminated shoots have been made safe. Do not use this guide to justify harvesting a suspect tray or to infer a refrigerated shelf life.

The [corn-shoot procedure](../procedures/grow-corn-shoots.md) and [komatsuna harvest task](../procedures/harvest-komatsuna-microgreens.md) apply selected general controls as disclosed transfers. They do not establish the risk characteristics of dark-grown shoots, replace seed-lot information, or resolve crop temperature and nutrient settings. For the general cultivation arrangement see [indoor microgreen trays](../systems/indoor-microgreen-trays.md).

[Source inspection and limits](../sources/microgreen-handling-research.md).


[^psu-microgreen-safety]: [Penn State — Ensuring Food Safety in Microgreens Production (Stoltzfus and Fronk; updated 29 July 2025)](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production).
[^purdue-microgreen-foodlink]: [Purdue Extension FoodLink — Microgreens (undated)](https://extension.purdue.edu/foodlink/food.php?food=microgreens).


## Suspect crop disposition

Keep this response separate from adjusting conditions for the next sowing. Follow the cleaning product’s label; no chemical crop-rescue recipe is supplied.

<a id="mold-disposition"></a>
LSU discards mold-affected crops, sanitizes the trays and restarts when growth is uncertain.[^lsu-home-microgreens]

[^lsu-home-microgreens]: [LSU AgCenter — Home microgreens guide](https://www.lsuagcenter.com/articles/page1625257098667).

For observations before diagnosing a failed tray, use the [seedling-failure guide](microgreen-seedling-failure.md). Source fidelity was rechecked on 2026-12-31; see the [inspection record](../sources/microgreen-handling-research.md#december-review).

---
type: Guide
title: 'Bunya food research: keep preparation and mass basis together'
description: Interpretation of mixed-basis composition evidence without inventing
  a generic serving profile or home cooking validation.
status: draft
sources:
- id: nadolny-bunya2022
  title: Jaqueline Moura Nadolny, Odette Best, Emma Hassall, Heather M. Shewan, Sandra
    M. Olarte Mantilla, Jason R. Stokes and Heather E. Smyth — Sensory properties
    of Australian bunya nuts, Journal of Food Science 87(6), 2732–2743, 2022
  resource: https://ift.onlinelibrary.wiley.com/doi/10.1111/1750-3841.16184
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: boiled-water
    kind: descriptive
    statement: Table 3 reports boiled-kernel moisture as 55.3 g per 100 g of sample.
    applicability:
      conditions: Moura Nadolny et al. 2022 prepared bunya-kernel study samples; no
        named cultivar or universal food composition.
    evidence:
    - source_id: nadolny-bunya2022
      relation: supports
      locator: Table 3, Bunya nuts / Boiled, Moisture; footnote 1
    quantity:
      property: moisture_mass
      unit: g/100 g
      value: 55.3
      basis: Prepared boiled sample, as sampled; not dry-matter basis.
  - id: roasted-water
    kind: descriptive
    statement: Table 3 reports roasted-kernel moisture as 39.6 g per 100 g of sample.
    applicability:
      conditions: Moura Nadolny et al. 2022 prepared bunya-kernel study samples; no
        named cultivar or universal food composition.
    evidence:
    - source_id: nadolny-bunya2022
      relation: supports
      locator: Table 3, Bunya nuts / Roasted, Moisture; footnote 1
    quantity:
      property: moisture_mass
      unit: g/100 g
      value: 39.6
      basis: Prepared roasted sample, as sampled; not dry-matter basis.
  - id: boiled-starch
    kind: descriptive
    statement: The boiled-kernel starch value, 65.8 g per 100 g, uses dried-sample
      mass.
    applicability:
      conditions: Moura Nadolny et al. 2022 prepared bunya-kernel study samples; no
        named cultivar or universal food composition.
    evidence:
    - source_id: nadolny-bunya2022
      relation: supports
      locator: Table 3 caption, Bunya nuts / Boiled, Starch
    quantity:
      property: starch_mass
      unit: g/100 g
      value: 65.8
      basis: Dried-sample mass basis; not 100 g of cooked food.
  - id: roasted-starch
    kind: descriptive
    statement: The roasted-kernel starch value, 65.4 g per 100 g, uses dried-sample
      mass.
    applicability:
      conditions: Moura Nadolny et al. 2022 prepared bunya-kernel study samples; no
        named cultivar or universal food composition.
    evidence:
    - source_id: nadolny-bunya2022
      relation: supports
      locator: Table 3 caption, Bunya nuts / Roasted, Starch
    quantity:
      property: starch_mass
      unit: g/100 g
      value: 65.4
      basis: Dried-sample mass basis; not 100 g of cooked food.
---

# Bunya food research: keep preparation and mass basis together

For [bunya pine](../crops/bunya-pine.md), food identity alone does not establish comparable nutrient values. This guide helps read one original study; it is not a FoodProfile for generic cooked bunya or a cooking procedure.

## Two denominators in one table

<a id="boiled-water"></a>Table 3 reports boiled-kernel moisture as 55.3 g per 100 g of sample.[^nadolny-bunya2022]

<a id="roasted-water"></a>Table 3 reports roasted-kernel moisture as 39.6 g per 100 g of sample.[^nadolny-bunya2022]

<a id="boiled-starch"></a>The boiled-kernel starch value, 65.8 g per 100 g, uses dried-sample mass.[^nadolny-bunya2022]

<a id="roasted-starch"></a>The roasted-kernel starch value, 65.4 g per 100 g, uses dried-sample mass.[^nadolny-bunya2022]

The table footnote is essential: do not combine these entries as if every denominator were a serving of cooked food. A downstream food profile must preserve preparation state and denominator on every quantity, or explicitly document any calculated conversion. No conversion, calorie estimate or nutrient-retention claim is supplied here.

## Keep the preparation context

The study used cut nuts, separate boiling and roasting treatments, and a humidity-controlled convection oven for roasting.[^nadolny-bunya2022] Its experimental settings are not automatically equivalent to a household oven. Preparation methods, analytical composition and sensory results answer different questions; none alone supplies a validated storage period or establishes the adequacy of an adapted cooking process.

Before adopting a home preparation method, inspect a complete applicable recipe and its handling requirements. Do not borrow a sensory-study holding interval as a household shelf-life rule. Likewise, food storage and nursery seed viability are separate decisions.

## Investigate a confusing value

When a food table appears inconsistent, first check its caption, footnotes, units, food state and whether the edible sample includes the shell. Compare like states before concluding that a food differs nutritionally. If a mass basis or sample identity remains ambiguous, leave the calculation unresolved and seek author or analytical-laboratory clarification rather than averaging incompatible figures. These are editorial data-reading checks, not a reanalysis of the study.

The [source record](../sources/bunya-food-study-research.md) identifies what was inspected and what remains open. Physical harvest, food-processing validation and storage are still research tasks.


[^nadolny-bunya2022]: [Jaqueline Moura Nadolny, Odette Best, Emma Hassall, Heather M. Shewan, Sandra M. Olarte Mantilla, Jason R. Stokes and Heather E. Smyth — Sensory properties of Australian bunya nuts, Journal of Food Science 87(6), 2732–2743, 2022](https://ift.onlinelibrary.wiley.com/doi/10.1111/1750-3841.16184).

---
type: Guide
title: Muntries irrigated-trellis layout decisions
description: Contextual orchard spacing examples, wind exposure and water-recording
  guidance with local limits.
status: draft
sources:
- id: pirsa-muntries2006
  title: Anthony Hele; updated by Carolyn Schultz with Yvonne Latham, Maarten Ryder
    and Marie O’Hanlon — Muntries production, PIRSA Fact Sheet 13/03, updated March
    2006
  resource: https://ausbushfoods.com/bushfoodsonline/reports/Fact%20Sheets/pirsamuntries_prod.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: close
    kind: descriptive
    statement: PIRSA illustrates an intensive layout with 2 m between rows and 1 m
      between plants.
    applicability:
      conditions: PIRSA March 2006 South Australian guidance; spacing examples assume
        irrigation and a single-plane vertical trellis. Not measured cultivar optima
        or container dimensions.
    evidence:
    - source_id: pirsa-muntries2006
      relation: supports
      locator: p. 2, Orchard layout
    quantity:
      property: between_row_spacing
      value: 2
      unit: m
      basis: Illustrative layout; corresponding within-row spacing remains separately
        stated. Neither dimension is trellis-wire spacing.
  - id: wide
    kind: descriptive
    statement: Its wider conventional example uses 3 m between rows and 1.5 m between
      plants.
    applicability:
      conditions: PIRSA March 2006 South Australian guidance; spacing examples assume
        irrigation and a single-plane vertical trellis. Not measured cultivar optima
        or container dimensions.
    evidence:
    - source_id: pirsa-muntries2006
      relation: supports
      locator: p. 2, Orchard layout
    quantity:
      property: between_row_spacing
      value: 3
      unit: m
      basis: Illustrative layout; corresponding within-row spacing remains separately
        stated. Neither dimension is trellis-wire spacing.
  - id: wind
    kind: descriptive
    statement: Wind can break trellised branches and damage fruit through rubbing.
    applicability:
      conditions: PIRSA March 2006 South Australian guidance; spacing examples assume
        irrigation and a single-plane vertical trellis. Not measured cultivar optima
        or container dimensions.
    evidence:
    - source_id: pirsa-muntries2006
      relation: supports
      locator: p. 3, Wind protection
  - id: record
    kind: recommendation
    statement: Monitor and record irrigation and soil moisture to inform management
      adjustments.
    applicability:
      conditions: PIRSA March 2006 South Australian guidance; spacing examples assume
        irrigation and a single-plane vertical trellis. Not measured cultivar optima
        or container dimensions.
    evidence:
    - source_id: pirsa-muntries2006
      relation: supports
      locator: p. 3, Water requirements
---

# Muntries irrigated-trellis layout decisions

Use this guide for identified [muntries](../crops/muntries.md) when considering an irrigated, single-plane vertical trellis. Resolve actual stock, [pollination requirements](muntries-pollination.md), access and site constraints before placing plants. A plant-spacing example does not supply structural engineering or a complete irrigation design.

## Compare the layout examples

<a id="close"></a>PIRSA illustrates an intensive layout with 2 m between rows and 1 m between plants.[^pirsa-muntries2006]

<a id="wide"></a>Its wider conventional example uses 3 m between rows and 1.5 m between plants.[^pirsa-muntries2006]

Keep row spacing and within-row spacing distinct when drawing the site plan. These are illustrative alternatives, not evidence that closer planting outperforms wider planting in the reader's soil or climate. Do not average the values into a third supposedly tested layout. No home-bed, container or hydroponic adaptation is validated here.

Confirm working access for the actual equipment and harvesting method. Then use the [ground-planting task](../procedures/plant-muntries-ground.md) for root-ball-relative placement and its unresolved nursery-handling decision. The [training task](../procedures/train-muntries-trellis.md) owns support height and wire intervals; those values are not planting distances.

## Inspect exposure and water management

<a id="wind"></a>Wind can break trellised branches and damage fruit through rubbing.[^pirsa-muntries2006] Plan suitable local shelter and structural support. If damage appears, distinguish a visible broken branch or rubbing contact from poor fruit set without mechanical damage. The source does not supply a wind-speed threshold or universal windbreak geometry.

<a id="record"></a>Monitor and record irrigation and soil moisture to inform management adjustments.[^pirsa-muntries2006] Record the actual measurement method and location alongside watering events. Obtain locally appropriate targets; this guide supplies no trigger threshold, litres per plant or automatic stress-induction schedule.

The suggested inspection and record structure are editorial implementation, not real supplied observations. Keep any intervention and later condition separate from an inferred cause. The [source record](../sources/muntries-research.md) retains unresolved nutrient, root-handling, seasonal and postharvest inputs. This guide does not close a complete growing route.

[^pirsa-muntries2006]: [Anthony Hele; updated by Carolyn Schultz with Yvonne Latham, Maarten Ryder and Marie O’Hanlon — Muntries production, PIRSA Fact Sheet 13/03, updated March 2006](https://ausbushfoods.com/bushfoodsonline/reports/Fact%20Sheets/pirsamuntries_prod.pdf).

---
type: Guide
title: 'Malabar spinach: South Indian planting evidence'
description: Regional calendars and contrasting layouts from Kerala and Tamil Nadu extension sources.
status: draft
sources:
- id: kau-minor
  title: Kerala Agricultural University, Centre for E-Learning — Minor Vegetables
  resource: https://old.celkau.in/Crops/Vegetables/Minorvegetables/minor_vegetables.aspx
- id: tnau-minor
  title: Tamil Nadu Agricultural University — Minor Vegetable Crops (updated 2013-08-26)
  resource: https://agritech.tnau.ac.in/horticulture/horti_vegetables_minor%20vegetables.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: kerala-season
    kind: descriptive
    statement: Kerala Agricultural University lists May–June and September–October planting for Indian
      spinach (Basella spp.), using seed or stem cuttings.
    applicability:
      conditions: Kerala regional extension calendar; not a frost-based calendar for other climates.
    evidence:
    - source_id: kau-minor
      relation: supports
      locator: Indian spinach (Basella spp.), planting paragraph
  - id: kerala-cuttings
    kind: descriptive
    statement: The Kerala account specifies stem cuttings 20–30 cm long.
    applicability:
      conditions: Reported Kerala planting material; node count, burial depth and rooting conditions are
        not specified.
    evidence:
    - source_id: kau-minor
      relation: supports
      locator: Indian spinach (Basella spp.), planting paragraph
    quantity:
      property: cutting_length
      unit: cm
      min: 20
      max: 30
      basis: Stem cutting length, not planting depth.
  - id: kerala-layout
    kind: descriptive
    statement: The Kerala account specifies 1.0 × 0.6 m spacing and training on pandals or stakes.
    applicability:
      conditions: Reported Kerala ground layout; orientation of the two spacing axes is not identified.
    evidence:
    - source_id: kau-minor
      relation: supports
      locator: Indian spinach (Basella spp.), spacing and support sentences
    quantity:
      property: spacing_axis_1
      unit: m
      value: 1.0
      basis: First of the reported 1.0 × 0.6 m axes; row versus plant axis not assigned.
  - id: tamil-layout
    kind: descriptive
    statement: TNAU lists Basella planting in pits at 2 × 2 m, with trellis or pandal training.
    applicability:
      conditions: Tamil Nadu extension table updated 2013; pit dimensions and plant count per pit unspecified.
    evidence:
    - source_id: tnau-minor
      relation: supports
      locator: 'Minor Vegetable Crops table, Basella row: Spacing and After cultivation columns'
    quantity:
      property: pit_spacing
      unit: m
      value: 2
      basis: Both axes of the reported 2 × 2 m layout; not pit width or depth.
  - id: name-collision
    kind: descriptive
    statement: TNAU lists Ceylon spinach as Talinum triangulare in a separate row from Basella.
    applicability:
      conditions: Names as used in this regional table; not a current taxonomic determination for Talinum.
    evidence:
    - source_id: tnau-minor
      relation: supports
      locator: Minor Vegetable Crops table, Basella and Ceylon spinach rows
---

# Malabar spinach: South Indian planting evidence

This guide compares regional source instructions to help choose what to investigate locally. It is not yet a complete South Indian propagation procedure. Start with identified [Malabar spinach](../crops/malabar-spinach.md) planting material and preserve its supplier or grower selection name.

## Kerala account

<a id="kerala-season"></a>
Kerala Agricultural University lists May–June and September–October planting for Indian spinach (Basella spp.), using seed or stem cuttings.[^kau-minor]

<a id="kerala-cuttings"></a>
The Kerala account specifies stem cuttings 20–30 cm long.[^kau-minor]

<a id="kerala-layout"></a>
The Kerala account specifies 1.0 × 0.6 m spacing and training on pandals or stakes.[^kau-minor]

A pandal is a supporting overhead framework in this growing context. The reported calendar does not establish planting suitability in every elevation, rainfall pattern or protected structure in Kerala. Before attempting cuttings, obtain local instructions for selection health, nodes, insertion depth, rooting moisture and the point at which plants are established. Cutting length alone cannot supply those missing decisions.

## Tamil Nadu account

<a id="tamil-layout"></a>
TNAU lists Basella planting in pits at 2 × 2 m, with trellis or pandal training.[^tnau-minor]

Do not average these layouts or combine one layout’s per-pit inputs with another’s density. Neither page provides a comparative experiment that explains the spacing difference. Different plant material, canopy management or production duration are possible research questions, not established explanations. Ask local extension which layout and planting material its current advice covers; confirm pit dimensions and plants per pit before estimating space or inputs.

## Resolve names before transferring instructions

<a id="name-collision"></a>
TNAU lists Ceylon spinach as Talinum triangulare in a separate row from Basella.[^tnau-minor]

A common-name match alone is insufficient to select a procedure. Confirm the scientific identity on the planting-material record; do not import the separate Talinum row’s shade, cutting or spacing directions into Basella. The [crop hub](../crops/malabar-spinach.md#synonym) separately resolves the botanical Basella rubra synonym.

## What this comparison does and does not complete

The existing [seed procedure](../procedures/sow-malabar-spinach.md), [care](../procedures/care-for-malabar-spinach.md) and [picking procedure](../procedures/harvest-malabar-spinach.md) remain the owners of their explicitly scoped instructions. Combining those with a South Indian planting layout would be an editorial adaptation requiring local checks, not a source-published package.

The source summaries also print manure and yield figures, but manure condition/timing and crop-duration/harvest accounting are insufficient here for a complete input or output model. No dose, yield estimate or year-round home harvest guarantee is adopted. Research current regional packages, soil and water context, cutting establishment, canopy management and physical harvest methods next. Pots, hydroponics, aquaponics and aeroponics remain separate unresolved routes. [Source inspection notes](../sources/malabar-spinach-research.md).


[^kau-minor]: [Kerala Agricultural University, Centre for E-Learning — Minor Vegetables](https://old.celkau.in/Crops/Vegetables/Minorvegetables/minor_vegetables.aspx).
[^tnau-minor]: [Tamil Nadu Agricultural University — Minor Vegetable Crops (updated 2013-08-26)](https://agritech.tnau.ac.in/horticulture/horti_vegetables_minor%20vegetables.html).

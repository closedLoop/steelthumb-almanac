---
type: Guide
title: Quince orchard planning in Turkey
description: Yalova guidance on layout, season, pollination, irrigation and cultivar-label ambiguity.
status: draft
sources:
- id: akcay-quince
  title: Mehmet Emin Akçay — Ayva Yetiştiriciliği, Atatürk Horticultural Central Research Institute, Yalova
  resource: https://arastirma.tarimorman.gov.tr/yalovabahce/Belgeler/brosurler/Ayva.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: layout-one
    kind: recommendation
    statement: The brochure offers a 4 × 5 m orchard layout, with spacing chosen for soil and training
      system.
    applicability:
      conditions: Turkish orchard guidance from Yalova research institute; cultivar, soil and training
        system determine applicability; date unspecified.
    evidence:
    - source_id: akcay-quince
      relation: supports
      locator: PDF page 2, BAHÇE KURMA
    quantity:
      property: layout_first_dimension
      unit: m
      value: 4
      basis: First axis of a 4 × 5 m layout; source does not label row versus within-row axis.
  - id: layout-two
    kind: recommendation
    statement: A separate layout option is 5 × 6 m.
    applicability:
      conditions: Turkish orchard guidance from Yalova research institute; cultivar, soil and training
        system determine applicability; date unspecified.
    evidence:
    - source_id: akcay-quince
      relation: supports
      locator: PDF page 2, BAHÇE KURMA
    quantity:
      property: layout_first_dimension
      unit: m
      value: 5
      basis: First axis of the alternative 5 × 6 m layout; not a continuous spacing range.
  - id: season
    kind: recommendation
    statement: Plant in November–January in mild regions, or February–March in colder regions, keeping
      the graft above soil.
    applicability:
      conditions: Turkish orchard guidance from Yalova research institute; cultivar, soil and training
        system determine applicability; date unspecified.
    evidence:
    - source_id: akcay-quince
      relation: supports
      locator: PDF page 2, BAHÇE KURMA
  - id: pollination
    kind: recommendation
    statement: Although most cultivated quinces are self-fertile, the brochure recommends mixing cultivars
      that flower together.
    applicability:
      conditions: Turkish orchard guidance from Yalova research institute; cultivar, soil and training
        system determine applicability; date unspecified.
    evidence:
    - source_id: akcay-quince
      relation: supports
      locator: PDF page 2, BAHÇE KURMA
  - id: water
    kind: recommendation
    statement: Avoid excessive irrigation and wetting trunks; prefer drip or micro-sprinklers where practical.
    applicability:
      conditions: Turkish orchard guidance from Yalova research institute; cultivar, soil and training
        system determine applicability; date unspecified.
    evidence:
    - source_id: akcay-quince
      relation: supports
      locator: PDF page 1, Sulama
  - id: nutrition
    kind: recommendation
    statement: Base fertilizer decisions on annual soil analysis and leaf analysis every three years.
    applicability:
      conditions: Turkish orchard guidance from Yalova research institute; cultivar, soil and training
        system determine applicability; date unspecified.
    evidence:
    - source_id: akcay-quince
      relation: supports
      locator: PDF page 1, Gübreleme
    quantity:
      property: leaf_analysis_interval
      unit: year
      value: 3
      basis: Orchard advisory interval; soil analysis is annual.
  - id: training
    kind: descriptive
    statement: The brochure describes goblet forms and suggests a leader-based variant particularly for
      warmer climates.
    applicability:
      conditions: Turkish orchard guidance from Yalova research institute; cultivar, soil and training
        system determine applicability; date unspecified.
    evidence:
    - source_id: akcay-quince
      relation: supports
      locator: PDF page 1, Budama and two training diagrams
  - id: ekmek
    kind: descriptive
    statement: Ekmek is used for multiple quince types in this brochure.
    applicability:
      conditions: Turkish orchard guidance from Yalova research institute; cultivar, soil and training
        system determine applicability; date unspecified.
    evidence:
    - source_id: akcay-quince
      relation: supports
      locator: PDF page 2, ÇEŞİTLER — Ekmek
---

# Quince orchard planning in Turkey

Use this regional guide to plan a [common-quince](../crops/quince.md) planting with a nursery or local adviser. The Turkish orchard layouts are alternatives to investigate for the actual trees; they are not container dimensions or universal home-garden minimums. Keep this context separate from the [UK planting procedure](../procedures/plant-quince.md).

<a id="layout-one"></a>
The brochure offers a 4 × 5 m orchard layout, with spacing chosen for soil and training system.[^akcay-quince]

<a id="layout-two"></a>
A separate layout option is 5 × 6 m.[^akcay-quince]

<a id="season"></a>
Plant in November–January in mild regions, or February–March in colder regions, keeping the graft above soil.[^akcay-quince]

<a id="pollination"></a>
Although most cultivated quinces are self-fertile, the brochure recommends mixing cultivars that flower together.[^akcay-quince]

<a id="water"></a>
Avoid excessive irrigation and wetting trunks; prefer drip or micro-sprinklers where practical.[^akcay-quince]

<a id="nutrition"></a>
Base fertilizer decisions on annual soil analysis and leaf analysis every three years.[^akcay-quince]

<a id="training"></a>
The brochure describes goblet forms and suggests a leader-based variant particularly for warmer climates.[^akcay-quince]

<a id="ekmek"></a>
Ekmek is used for multiple quince types in this brochure.[^akcay-quince]

## Make the plan specific

Record scion identity, rootstock, anticipated mature canopy, irrigation arrangement and access needs before selecting a layout. The two dimensions are retained in source order without inventing which is between rows. Do not average the layouts or assign one automatically to a dwarfing rootstock.

Self-fertility and cross-pollination planning are different decisions. This guidance does not overturn the UK source’s self-fertility statement; it adds an orchard recommendation. Obtain local bloom-overlap evidence for the chosen cultivars instead of treating any second tree as a suitable partner. [Eşme](../cultivars/esme-quince.md) has a regional naming ambiguity; a label alone may need nursery clarification.

The graft landmark does not replace root-flare placement. Resolve both on the actual nursery tree before setting planting depth. The calendar applies to the source’s Turkish climate branches, not southern-hemisphere dates or a claim that frozen ground is plantable.

## Management and unresolved inputs

The training diagrams show alternative canopy forms but do not provide a complete sequence of measured cuts, scaffold angles or annual decisions. Seek a cultivar/rootstock-specific training plan before cutting. In particular, do not combine the leader sketch with unrelated apple-pruning measurements.

The irrigation recommendation does not size emitters or prescribe a universal interval. If trees decline, inspect moisture/drainage and wetting around trunks before increasing irrigation. Nutrient analysis should inform product and dose; the testing intervals are not fertilizer-application intervals. Record subsequent growth and fruit development after a justified change rather than assuming a response.

Exact irrigation volumes, leaf-sampling method, fertilizer formulation, nursery support geometry and regional cultivar trials remain open. Container, greenhouse, aquaponic, hydroponic and aeroponic performance is not established. [Inspection and translation notes](../sources/quince-turkey-research.md).


[^akcay-quince]: [Mehmet Emin Akçay — Ayva Yetiştiriciliği, Atatürk Horticultural Central Research Institute, Yalova](https://arastirma.tarimorman.gov.tr/yalovabahce/Belgeler/brosurler/Ayva.pdf).

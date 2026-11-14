---
type: Guide
title: Choose apricot pollen partners from cultivar evidence
description: Separate genetic compatibility, local flowering overlap and pollen transfer.
status: draft
sources:
- id: herrera-apricot-2018
  title: Sara Herrera, Jorge Lora, José I. Hormaza, Maria Herrero and Javier Rodrigo — Optimizing Production
    in the New Generation of Apricot Cultivars, Frontiers in Plant Science 9:527 (2018)
  resource: https://doi.org/10.3389/fpls.2018.00527
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: variation
    kind: descriptive
    statement: The study classified 47 of 92 cultivars as self-compatible and 45 as self-incompatible.
    applicability:
      conditions: Herrera et al. 2018, laboratory self-pollination and pollen-tube microscopy; cultivar
        accessions studied, not regional yield performance.
    evidence:
    - source_id: herrera-apricot-2018
      relation: supports
      locator: Results — Pollination experiments
    quantity:
      property: self_incompatible_cultivars
      unit: cultivar
      value: 45
      basis: Among 92 selected cultivars; 47 self-compatible. Not prevalence among all apricots.
  - id: assay
    kind: descriptive
    statement: Compatibility was assessed using pollen-tube growth after controlled laboratory pollination,
      alongside S-RNase genotyping.
    applicability:
      conditions: Herrera et al. 2018, laboratory self-pollination and pollen-tube microscopy; cultivar
        accessions studied, not regional yield performance.
    evidence:
    - source_id: herrera-apricot-2018
      relation: supports
      locator: Materials and methods — Pollination experiments; DNA extraction; Results
  - id: groups
    kind: descriptive
    statement: Self-incompatible cultivars in the same incompatibility group are genetically incompatible
      with one another.
    applicability:
      conditions: Applies to self-incompatible cultivars with established group assignments; self-compatible
        exceptions require separate interpretation.
    evidence:
    - source_id: herrera-apricot-2018
      relation: supports
      locator: Discussion, PDF p. 10
---

# Choose apricot pollen partners from cultivar evidence

Use before buying [apricot](../crops/apricot.md) trees or applying the [hand-pollination task](../procedures/hand-pollinate-apricot-uk.md). Broad species-level self-fertility advice is insufficient for selecting an orchard or a single patio tree.

<a id="variation"></a>
The study classified 47 of 92 cultivars as self-compatible and 45 as self-incompatible.[^herrera-apricot-2018]

<a id="assay"></a>
Compatibility was assessed using pollen-tube growth after controlled laboratory pollination, alongside S-RNase genotyping.[^herrera-apricot-2018]

<a id="groups"></a>
Self-incompatible cultivars in the same incompatibility group are genetically incompatible with one another.[^herrera-apricot-2018]

## Selection workflow

1. Record the exact cultivar name, aliases, supplier and rootstock. Seek a cultivar-specific compatibility source rather than inferring fertility from fruit color, nationality or compact growth.
2. For self-incompatible stock, require evidence for the proposed donor relationship. A different trade name alone does not establish compatibility. If only one allele or uncertain identity is reported, retain that uncertainty rather than computing a confident match.
3. Verify flowering overlap at the intended site with local nursery/extension information or actual bloom records. Genetic compatibility does not establish simultaneous bloom under local chilling and spring temperatures.
4. Plan pollen transfer and flower protection for the actual system. The hand-pollination procedure is relevant only after suitable pollen is available and flowers remain viable.
5. Record bloom, frost, pollinator access and subsequent fruit set separately. A failed crop does not by itself prove genetic incompatibility, and laboratory compatibility does not guarantee marketable yield.

This workflow is an editorial interpretation of the research for garden decisions. [Goldrich](../cultivars/goldrich-apricot.md) supplies a named example, not a complete regional partner list. Table 2 mixes new measurements with prior reports and includes incomplete or conflicting allele assignments; it has not been converted wholesale into an automated compatibility matrix. Current nursery aliases, donor pairs and regional phenology remain open research work. [Source audit](../sources/apricot-pollination-research.md).


[^herrera-apricot-2018]: [Sara Herrera, Jorge Lora, José I. Hormaza, Maria Herrero and Javier Rodrigo — Optimizing Production in the New Generation of Apricot Cultivars, Frontiers in Plant Science 9:527 (2018)](https://doi.org/10.3389/fpls.2018.00527).

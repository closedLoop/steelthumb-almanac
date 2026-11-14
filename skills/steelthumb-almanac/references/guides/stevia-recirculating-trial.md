---
type: Guide
title: 'Stevia recirculating trial: methods and limits'
description: Taiwan study conditions and the decisions still needed for a reproducible growing route.
status: draft
sources:
- id: stevia-taiwan-2025
  title: Chou, Christabel, Le, Tsai and Wang — Effects of Light Conditions on Hydroponically Cultivated
    Stevia Across Growth Stages, Horticulturae 11:316, 2025
  resource: https://doi.org/10.3390/horticulturae11030316
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: descriptive
    statement: The researchers used seed sold as Stevia rebaudiana var. criolla by KNOWN-YOU, with Japanese
      seed origin reported.
    applicability:
      conditions: Taiwan controlled recirculating-hydroponic experiment; reported methods, not recommended
        universal settings.
    evidence:
    - source_id: stevia-taiwan-2025
      relation: supports
      locator: Section 2.1
  - id: recirculation
    kind: descriptive
    statement: Four lighting compartments shared a hydroponic circulation system.
    applicability:
      conditions: Taiwan controlled recirculating-hydroponic experiment; reported methods, not recommended
        universal settings.
    evidence:
    - source_id: stevia-taiwan-2025
      relation: supports
      locator: Section 2.2; Figure 3a
  - id: ec
    kind: descriptive
    statement: The reported nutrient-solution EC was maintained at 1.4 mS/cm.
    applicability:
      conditions: Taiwan controlled recirculating-hydroponic experiment; reported methods, not recommended
        universal settings.
    evidence:
    - source_id: stevia-taiwan-2025
      relation: supports
      locator: Section 2.3
    quantity:
      property: reported_solution_ec
      unit: mS/cm
      value: 1.4
      basis: Experimental solution setting; nutrient composition and source water matter.
  - id: ph
    kind: descriptive
    statement: The reported nutrient-solution pH range was 6.8–7.2.
    applicability:
      conditions: Taiwan controlled recirculating-hydroponic experiment; reported methods, not recommended
        universal settings.
    evidence:
    - source_id: stevia-taiwan-2025
      relation: supports
      locator: Section 2.3
    quantity:
      property: reported_solution_ph
      unit: pH
      min: 6.8
      max: 7.2
      basis: Experimental solution setting, not soil pH or an optimized species range.
  - id: monitor
    kind: descriptive
    statement: The researchers measured solution EC and pH every 24 hours.
    applicability:
      conditions: Taiwan controlled recirculating-hydroponic experiment; reported methods, not recommended
        universal settings.
    evidence:
    - source_id: stevia-taiwan-2025
      relation: supports
      locator: Section 2.3
    quantity:
      property: reported_measurement_interval
      unit: hour
      value: 24
      basis: Study monitoring frequency; not a guarantee that daily checking suffices for every system.
  - id: sampling
    kind: descriptive
    statement: Plants were removed in successive destructive harvests, leaving fewer plants for later
      stages.
    applicability:
      conditions: Taiwan controlled recirculating-hydroponic experiment; reported methods, not recommended
        universal settings.
    evidence:
    - source_id: stevia-taiwan-2025
      relation: supports
      locator: Section 2.3
---

# Stevia recirculating trial: methods and limits

<a id="material"></a>
The researchers used seed sold as Stevia rebaudiana var. criolla by KNOWN-YOU, with Japanese seed origin reported.[^stevia-taiwan-2025]

<a id="recirculation"></a>
Four lighting compartments shared a hydroponic circulation system.[^stevia-taiwan-2025]

<a id="ec"></a>
The reported nutrient-solution EC was maintained at 1.4 mS/cm.[^stevia-taiwan-2025]

<a id="ph"></a>
The reported nutrient-solution pH range was 6.8–7.2.[^stevia-taiwan-2025]

<a id="monitor"></a>
The researchers measured solution EC and pH every 24 hours.[^stevia-taiwan-2025]

<a id="sampling"></a>
Plants were removed in successive destructive harvests, leaving fewer plants for later stages.[^stevia-taiwan-2025]

The material name is attributed to the paper, not independently established as a formal botanical variety or a uniform cultivar. The experimental source does not prove that current seed sold under a similar label has identical traits.

## Keep the two hydroponic experiments separate

The [Plymouth ebb-and-flow study](../systems/stevia-ebb-and-flow.md) and this Taiwan study used different material, lighting and cultivation arrangements. The Taiwan pH and EC values cannot silently fill Plymouth's missing method fields. Combining them would create an untested new procedure.

The Taiwan authors identify a commercial two-part nutrient product and its volumetric dilution, but give no full chemical formulation. Matching EC does not reproduce nutrient composition. Flow rate, operating cycle, root-zone oxygen management, solution volume and replacement details remain unspecified in the inspected methods. Those are required inputs before constructing an executable crop route.

## Light, density and harvest interpretation

The paper specifies a light measurement at the planting datum and a higher PPFD closer to the lamp. A nominal datum value is not constant leaf-level exposure as plants grow. Figure 3 depicts that geometry. Reproducing the comparison requires recording canopy height and the measurement plane, not just copying a single light number.

Plants were harvested from the same groups at successive stages. The declining stand changes competition and available space; the later per-plant result must not automatically be multiplied by the original density as if all plants remained to that stage. The paper's area-yield interpretation therefore needs a clearly stated harvest and occupancy accounting before it can support a production forecast.

The study compares fixed light conditions sampled over time. Its proposal to use different colors at different stages is an interpretation to test, not a demonstrated sequential-switch treatment. It also distinguishes leaf mass, compound concentration and calculated compound yield: the setting that maximizes one need not maximize another.

## Next practical work

Obtain a complete nutrient formulation and hydraulic/oxygen specification, resolve the experimental unit and identify the material. Then define a single harvest strategy with a reproducible endpoint and check it against an independent cultivation study. This guide is a method audit, not a hydroponic recipe or a recommendation to add aquarium fish or spray roots. [Stevia](../crops/stevia.md) · [Source audit](../sources/stevia-taiwan-research.md).


[^stevia-taiwan-2025]: [Chou, Christabel, Le, Tsai and Wang — Effects of Light Conditions on Hydroponically Cultivated Stevia Across Growth Stages, Horticulturae 11:316, 2025](https://doi.org/10.3390/horticulturae11030316).

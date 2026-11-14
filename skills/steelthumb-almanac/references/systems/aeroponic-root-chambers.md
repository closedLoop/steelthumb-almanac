---
type: GrowingSystem
title: Aeroponic root chambers
description: Sprayed suspended-root systems, equipment dependencies and crop-specific commissioning limits.
status: draft
sources:
- id: cip-aeroponics-2010
  title: Manual on quality seed potato production using aeroponics — Víctor Otazú, International Potato
    Center (2010)
  resource: https://cipotato.org/wp-content/uploads/2014/08/005447.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: root-delivery
    kind: descriptive
    statement: CIP’s aeroponic boxes support plants above a dark chamber with their roots exposed to nutrient
      spray.
    applicability:
      conditions: CIP 2010 recirculating aeroponic seed-potato boxes; general equipment checks are explicitly
        adapted when applied to other crops.
    evidence:
    - source_id: cip-aeroponics-2010
      relation: supports
      locator: Plant and nutrient handling, printed p. 33
  - id: return-flow
    kind: descriptive
    statement: CIP’s boxes drain unused sprayed solution by gravity back to a nutrient tank.
    applicability:
      conditions: CIP 2010 recirculating aeroponic seed-potato boxes; general equipment checks are explicitly
        adapted when applied to other crops.
    evidence:
    - source_id: cip-aeroponics-2010
      relation: supports
      locator: Construction of boxes, printed p. 23
  - id: power-dependence
    kind: descriptive
    statement: CIP warns that prolonged power failure can cause total crop loss in its aeroponic production
      system.
    applicability:
      conditions: CIP 2010 recirculating aeroponic seed-potato boxes; general equipment checks are explicitly
        adapted when applied to other crops.
    evidence:
    - source_id: cip-aeroponics-2010
      relation: supports
      locator: Limitations, printed p. 8; Electricity and plumbing, p. 26
  - id: shared-pathogens
    kind: descriptive
    statement: CIP warns that a root pathogen can spread through the connected aeroponic boxes.
    applicability:
      conditions: CIP 2010 recirculating aeroponic seed-potato boxes; general equipment checks are explicitly
        adapted when applied to other crops.
    evidence:
    - source_id: cip-aeroponics-2010
      relation: supports
      locator: Limitations, printed p. 8
  - id: water-analysis
    kind: recommendation
    statement: Assess source-water chemistry even when pH and EC appear acceptable; investigate microbiological
      contamination when the water source is suspect.
    applicability:
      conditions: CIP 2010 recirculating aeroponic seed-potato boxes; general equipment checks are explicitly
        adapted when applied to other crops.
    evidence:
    - source_id: cip-aeroponics-2010
      relation: supports
      locator: Water source, printed pp. 16–17
  - id: nutrient-fit
    kind: recommendation
    statement: CIP requires nutrient selection to account for the crop cultivar, source-water composition
      and actual fertilizer ingredients.
    applicability:
      conditions: CIP 2010 recirculating aeroponic seed-potato boxes; general equipment checks are explicitly
        adapted when applied to other crops.
    evidence:
    - source_id: cip-aeroponics-2010
      relation: supports
      locator: Sources of nutrients, printed p. 28; nutrient preparation, p. 31
---

# Aeroponic root chambers

<a id="root-delivery"></a>
CIP’s aeroponic boxes support plants above a dark chamber with their roots exposed to nutrient spray.[^cip-aeroponics-2010]

<a id="return-flow"></a>
CIP’s boxes drain unused sprayed solution by gravity back to a nutrient tank.[^cip-aeroponics-2010]

<a id="power-dependence"></a>
CIP warns that prolonged power failure can cause total crop loss in its aeroponic production system.[^cip-aeroponics-2010]

<a id="shared-pathogens"></a>
CIP warns that a root pathogen can spread through the connected aeroponic boxes.[^cip-aeroponics-2010]

<a id="water-analysis"></a>
Assess source-water chemistry even when pH and EC appear acceptable; investigate microbiological contamination when the water source is suspect.[^cip-aeroponics-2010]

<a id="nutrient-fit"></a>
CIP requires nutrient selection to account for the crop cultivar, source-water composition and actual fertilizer ingredients.[^cip-aeroponics-2010]

## Describe the actual system

For this Almanac entry, record how solution reaches the roots: continuous spray, intermittent spray or mist, any standing solution layer, drainage and recirculation. This is an editorial description convention, not a new OKF taxonomy or a claim that every product sold as aeroponic has the same root environment. Keep nozzle type, pressure at delivery, pump flow/head, filtration, chamber dimensions, root support and timer logic together. A pump's rated flow alone does not establish droplet size or coverage at the roots.

The [lettuce evidence guide](../guides/aeroponic-lettuce-evidence.md) compares published systems without merging their recipes. The Davis apparatus retains a shallow solution layer; the Lucknow account describes intermittent mist. Neither is equivalent by name alone to [floating aerated DWC](aerated-deep-water-culture.md) or an [aquaponic media bed](aquaponic-media-beds.md).

## Before planting

Use the [readiness assessment](../procedures/assess-aeroponic-root-chamber.md) to document delivery, drainage, water/recipe inputs, monitoring and failure response. It is a commissioning check, not a complete crop-growing procedure. A complete design also needs equipment-compatible cleaning, crop support through maturity, environmental control and an actual crop harvest route.

CIP’s examples are for [seed-potato multiplication](../crops/potato.md), not proof of food-tuber yields. Lettuce experiments supply distinct research examples, not a calibrated home misting schedule. No single pressure, droplet size, timer cycle or nutrient concentration is prescribed here. Missing those crop/system inputs leaves the proposed growing route unresolved.

## Coverage still needed

Resolve crop-specific delivery and root-contact requirements, nozzle blockage prevention, tested backup operation, seedling establishment, a complete nutrient/water example, harvest/renewal and cleaning. Assess the energy and temperature demands in the actual climate. Greenhouse presence alone establishes neither winter feasibility in Ontario/Sweden nor summer feasibility in Sudan or lowland India. [Inspected source boundaries](../sources/aeroponic-systems-research.md).


[^cip-aeroponics-2010]: [Manual on quality seed potato production using aeroponics — Víctor Otazú, International Potato Center (2010)](https://cipotato.org/wp-content/uploads/2014/08/005447.pdf).

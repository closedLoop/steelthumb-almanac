---
type: Procedure
title: Care for and harvest land cress
description: Investigate moisture and leaf damage, then choose repeated picking or a terminal rosette
  cut.
status: draft
sources:
- id: rhs-salads
  title: RHS Advice Team — Cut and come again salads
  resource: https://www.rhs.org.uk/vegetables/cut-come-again-salads
- id: rhs-flea
  title: RHS Advice Team — Flea beetles on brassicas and allied plants
  resource: https://www.rhs.org.uk/biodiversity/flea-beetles-on-brassicas-and-allied-plants
- id: uf-land-cress
  title: James M. Stephens — Upland Cress, UF/IFAS HS681, reviewed October 2018; Growables-hosted copy
  resource: https://www.growables.org/informationVeg/documents/CressUpland.pdf
- id: johnny-cress
  title: Johnny’s Selected Seeds — Cress Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/cress-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: care
    kind: recommendation
    statement: RHS includes land cress among repeat-cut salads and recommends keeping seedlings weed-free
      and well-watered, with regular watering after cuts.
    applicability:
      conditions: General UK salad guidance explicitly including land cress, not a crop-specific irrigation
        trial.
    evidence:
    - source_id: rhs-salads
      relation: supports
      locator: Suitable for; How to sow, steps 6 and 8
  - id: flea-signs
    kind: descriptive
    statement: RHS identifies small rounded leaf holes and beetles jumping when disturbed as clues to
      flea-beetle feeding.
    applicability:
      conditions: General UK brassica-family diagnostic guidance; not identification from holes alone.
    evidence:
    - source_id: rhs-flea
      relation: supports
      locator: Quick facts; Symptoms
  - id: exclusion
    kind: recommendation
    statement: RHS says insect-proof mesh may exclude flea beetles from susceptible crops.
    applicability:
      conditions: General flea-beetle exclusion applied to land cress, which its RHS profile lists as
        susceptible.
    evidence:
    - source_id: rhs-flea
      relation: supports
      locator: Management
  - id: leaf-picking
    kind: recommendation
    statement: UF/IFAS starts leaf picking on established land cress about 4 inches high, leaving stems
      and roots intact for further leaves.
    applicability:
      conditions: Barbarea verna in UF/IFAS Florida garden guidance, HS681, reviewed 2018; regional historical
        route.
    evidence:
    - source_id: uf-land-cress
      relation: supports
      locator: Page 1 — Use
    quantity:
      property: plant_height_at_picking
      unit: in
      value: 4
      basis: Approximate established plant height, not leaf length or cutting height.
  - id: rosette-cut
    kind: recommendation
    statement: Johnny’s harvests full-size upland-cress rosettes below the basal plate; its baby-leaf
      branch instead cuts above that base when leaves reach the desired size.
    applicability:
      conditions: Johnny’s Upland Cress soil-grown rosette branch, distinct from its other cress species
        and baby-leaf density.
    evidence:
    - source_id: johnny-cress
      relation: supports
      locator: DIRECT SEEDING — Upland Cress harvest sentences
  relations:
  - predicate: applies_to
    target: /crops/land-cress.md
---

# Care for and harvest land cress

Retain the [sowing route and stock identity](sow-land-cress.md). Have water, clean sharp scissors or a knife, and a clean collection container. Tool and hygiene choices are editorial implementation of the picking/cutting instructions.

<a id="care"></a>
RHS includes land cress among repeat-cut salads and recommends keeping seedlings weed-free and well-watered, with regular watering after cuts.[^rhs-salads]

<a id="flea-signs"></a>
RHS identifies small rounded leaf holes and beetles jumping when disturbed as clues to flea-beetle feeding.[^rhs-flea]

<a id="exclusion"></a>
RHS says insect-proof mesh may exclude flea beetles from susceptible crops.[^rhs-flea]

<a id="leaf-picking"></a>
UF/IFAS starts leaf picking on established land cress about 4 inches high, leaving stems and roots intact for further leaves.[^uf-land-cress]

<a id="rosette-cut"></a>
Johnny’s harvests full-size upland-cress rosettes below the basal plate; its baby-leaf branch instead cuts above that base when leaves reach the desired size.[^johnny-cress]

## Inspect and follow up

Editorial moisture check: compare wilt in dry soil with wilt that persists while soil is wet. Examine actual root-zone moisture and drainage before adding water. Maintain moisture for growth, but do not infer a standing-water requirement from the common name cress. Persistent collapse needs local root/plant-health diagnosis. Nutrient product and rate remain local inputs; yellow foliage alone does not establish a deficiency.

The [RHS crop profile](../sources/land-cress-research.md) lists flea-beetle susceptibility. Confirm visible feeding signs and inspect for beetles before responding. For exclusion, check a clean crop, cover integrity and edges; these are editorial implementation. Mesh does not remove insects already enclosed. Compare fresh leaves for new damage after adjustment, and refer unexplained severe loss to local diagnosis.

## Choose the harvest endpoint

For repeated picking, snip selected sound leaves at their stalks while retaining the central growing region and stem/root system. The snipping action and taking only a few leaves at a time are editorial implementation of UF/IFAS selective picking, not a measured removal fraction. Observe fresh growth before repeating. Pause if the retained plants are declining or not replacing foliage.

For whole rosettes, hold leaves clear and cut below the basal plate. Treat that as a terminal harvest of that plant; do not promise repeat production from a removed growing base. The Johnny’s baby-leaf cut remains a separate dense-crop route with unresolved sowing and nutrition inputs. A distinct [UK selective baby-leaf task](pick-land-cress-uk-baby-leaves.md) now links to its own sowing route; do not combine their cutting methods.

Flowering in a retained second-year plant can match the documented lifecycle; distinguish that from insect holes or wilting. Plan new labeled sowings for continued leaf production rather than infer disease from a flower stalk. No fixed repeat interval, yield, storage life or microgreen sanitation protocol is established. [Crop](../crops/land-cress.md) · [Sources and gaps](../sources/land-cress-research.md).


[^rhs-salads]: [RHS Advice Team — Cut and come again salads](https://www.rhs.org.uk/vegetables/cut-come-again-salads).
[^rhs-flea]: [RHS Advice Team — Flea beetles on brassicas and allied plants](https://www.rhs.org.uk/biodiversity/flea-beetles-on-brassicas-and-allied-plants).
[^uf-land-cress]: [James M. Stephens — Upland Cress, UF/IFAS HS681, reviewed October 2018; Growables-hosted copy](https://www.growables.org/informationVeg/documents/CressUpland.pdf).
[^johnny-cress]: [Johnny’s Selected Seeds — Cress Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/greens/cress-key-growing-information.html).

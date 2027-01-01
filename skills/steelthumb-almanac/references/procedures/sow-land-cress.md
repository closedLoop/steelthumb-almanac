---
type: Procedure
title: Sow land cress in a soil bed
description: Choose a regional sowing route and preserve its depth and spacing.
status: draft
sources:
- id: rhs-land-cress
  title: RHS — Barbarea verna
  resource: https://www.rhs.org.uk/plants/73341/barbarea-verna/details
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
  - id: site
    kind: recommendation
    statement: RHS recommends moist soil in full sun or partial shade for land cress.
    applicability:
      conditions: Barbarea verna land cress, UK RHS horticultural guidance.
    evidence:
    - source_id: rhs-land-cress
      relation: supports
      locator: Cultivation
  - id: florida-sow
    kind: recommendation
    statement: UF/IFAS gives September–December sowing in Florida, about ½ inch deep, with rows 12 inches
      apart and plants thinned to 3–6 inches apart.
    applicability:
      conditions: Barbarea verna in UF/IFAS Florida garden guidance, HS681, reviewed 2018; regional historical
        route.
    evidence:
    - source_id: uf-land-cress
      relation: supports
      locator: Page 1 — Culture
    quantity:
      property: sowing_depth
      unit: in
      value: 0.5
      basis: Florida route; row and within-row settings remain distinct.
  - id: supplier-sow
    kind: recommendation
    statement: Johnny’s rosette route starts from midspring, at about 15 seeds per foot and ¼ inch depth,
      thinning to 4–6 inches between plants.
    applicability:
      conditions: Johnny’s Upland Cress soil-grown rosette branch, distinct from its other cress species
        and baby-leaf density.
    evidence:
    - source_id: johnny-cress
      relation: supports
      locator: DIRECT SEEDING — Upland Cress, full-size rosettes
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Supplier rosette route; not averaged with the Florida depth.
  - id: seedbed
    kind: recommendation
    statement: UF/IFAS calls for a smooth, level seedbed without clods, debris or weeds.
    applicability:
      conditions: Barbarea verna in UF/IFAS Florida garden guidance, HS681, reviewed 2018; regional historical
        route.
    evidence:
    - source_id: uf-land-cress
      relation: supports
      locator: Page 1 — Culture
  relations:
  - predicate: applies_to
    target: /crops/land-cress.md
---

# Sow land cress in a soil bed

Have labeled B. verna seed, prepared soil, water and row markers. Select the Florida route only in its stated regional context; otherwise use actual-stock/local seasonal guidance with the supplier branch. Obtain germination temperature and expected-emergence guidance from the packet before diagnosing a late stand.

<a id="site"></a>
RHS recommends moist soil in full sun or partial shade for land cress.[^rhs-land-cress]

<a id="florida-sow"></a>
UF/IFAS gives September–December sowing in Florida, about ½ inch deep, with rows 12 inches apart and plants thinned to 3–6 inches apart.[^uf-land-cress]

<a id="supplier-sow"></a>
Johnny’s rosette route starts from midspring, at about 15 seeds per foot and ¼ inch depth, thinning to 4–6 inches between plants.[^johnny-cress]

<a id="seedbed"></a>
UF/IFAS calls for a smooth, level seedbed without clods, debris or weeds.[^uf-land-cress]

Do not mix depths or use watercress's pan-of-water arrangement as an implied land-cress requirement. For Florida, place seed fairly densely as the source describes, cover to its depth, then thin established seedlings to the stated final spacing. For the supplier route, retain the stated initial linear seed rate. A single row avoids inventing an unspecified rosette row spacing; extending its layout to multiple rows still needs stock guidance.

Water gently to settle the seedbed without displacing seed and retain moisture through emergence. This watering implementation is editorial; Johnny’s specifically warns that upland cress germination is slow and needs moist soil. Record emergence separately from sowing. Inspect whether seeds failed to emerge or seedlings emerged and were damaged before repeating a sowing.

The sources supply no crop-specific fertilizer amount. Resolve prepared-soil fertility from local soil/stock advice; no default dose is invented. RHS general salad guidance supplies a container-medium option, but not land-cress pot depth or width, so no complete pot/bag establishment is claimed. The RHS transplant-height passage needs clarification before a module route can be authored. Continue [care and harvest](care-and-harvest-land-cress.md). [Crop](../crops/land-cress.md) · [Sources](../sources/land-cress-research.md).


[^rhs-land-cress]: [RHS — Barbarea verna](https://www.rhs.org.uk/plants/73341/barbarea-verna/details).
[^uf-land-cress]: [James M. Stephens — Upland Cress, UF/IFAS HS681, reviewed October 2018; Growables-hosted copy](https://www.growables.org/informationVeg/documents/CressUpland.pdf).
[^johnny-cress]: [Johnny’s Selected Seeds — Cress Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/greens/cress-key-growing-information.html).

For a separate UK baby-leaf branch with a numeric emergence window, see [Fothergill’s sowing task](sow-land-cress-uk-baby-leaves.md). Its settings do not fill the nursery or rosette gaps above.

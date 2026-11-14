---
type: Procedure
title: Establish Rama Tulsi and investigate early decline
description: Surface sowing, field layout and observation-based care for a named holy-basil selection.
status: draft
sources:
- id: sms-rama
  title: Strictly Medicinal Seeds — Rama Tulsi, SEEDTULSRA
  resource: https://strictlymedicinalseeds.com/product/tulsi-rama-holy-basil-ocimum-sanctum-packet-of-50-seeds-organic/
- id: nparks-holy
  title: NParks — Ocimum tenuiflorum, species record updated 18 November 2025
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/2/2275
- id: tnau-tulsi
  title: Tamil Nadu Agricultural University — Tulsi
  resource: https://agritech.tnau.ac.in/horticulture/horti_medicinal%20crops_tulsi.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: surface
    kind: recommendation
    statement: For its Rama seed, Strictly Medicinal Seeds directs surface placement, pressing in, even
      moisture, strong light and warmth for germination.
    applicability:
      conditions: Strictly Medicinal Seeds Rama Tulsi SEEDTULSRA; supplier-specific directions, not all
        tulsi lots.
    evidence:
    - source_id: sms-rama
      relation: supports
      locator: Product description — sowing sentences
  - id: spacing
    kind: recommendation
    statement: The individual Rama product page specifies 2 feet between transplanted or thinned plants.
    applicability:
      conditions: Strictly Medicinal Seeds Rama Tulsi SEEDTULSRA; supplier-specific directions, not all
        tulsi lots.
    evidence:
    - source_id: sms-rama
      relation: supports
      locator: Product description — final sowing sentence
    quantity:
      property: plant_spacing
      unit: ft
      value: 2
      basis: Individual Rama page; mixed seed-set page gives a different spacing.
  - id: site
    kind: recommendation
    statement: NParks lists full sun and moist, well-drained soil for holy basil.
    applicability:
      conditions: Singapore species guidance combined editorially with named Rama propagation.
    evidence:
    - source_id: nparks-holy
      relation: supports
      locator: Plant Care and Propagation
  - id: leaf-rollers
    kind: descriptive
    statement: TNAU identifies leaf rollers as a possible tulsi pest.
    applicability:
      conditions: Indian tulsi guidance; observed rolling needs pest identification, not automatic treatment.
    evidence:
    - source_id: tnau-tulsi
      relation: supports
      locator: Plant protection
  relations:
  - predicate: applies_to
    target: /crops/holy-basil.md
  - predicate: applies_to
    target: /cultivars/rama-tulsi.md
---

# Establish Rama Tulsi and investigate early decline

Have identified [Rama seed](../cultivars/rama-tulsi.md), drained cells or a flat, potting medium, water and a warm bright nursery site. The supplier’s March 26, 2021 reply identifies standard potting soil as suitable. In its January 25, 2024 coastal California reply, it favors indoor starts for O. tenuiflorum outside the tropics; do not export that local calendar globally.[^sms-rama]

<a id="surface"></a>
For its Rama seed, Strictly Medicinal Seeds directs surface placement, pressing in, even moisture, strong light and warmth for germination.[^sms-rama]

<a id="spacing"></a>
The individual Rama product page specifies 2 feet between transplanted or thinned plants.[^sms-rama]

<a id="site"></a>
NParks lists full sun and moist, well-drained soil for holy basil.[^nparks-holy]

Editorial implementation: fill and moisten the medium, scatter seed thinly and press into contact without covering. Label the lot/date. Check surface moisture and emergence; avoid assuming that a failed batch needs deeper burial. Obtain nursery settings from the actual packet if temperature or lamp controls need numeric inputs. This surface branch resolves the selected lot's placement; it does not reconcile every supplier's instructions.

Grow rooted seedlings on, acclimate them to the destination and transplant into prepared drained soil at their previous root-ball level using the named spacing. Acclimation and root-ball handling are editorial implementation; exact local transplant weather and nutrient inputs require nursery/regional advice. Do not silently replace this layout with the denser mixed seed-set or Johnny's layout.

For pots, nursery soil advice alone does not establish final pot dimensions, plant count, irrigation volume or feeding. Obtain those inputs for the chosen container and medium before calling that branch complete. Do not inherit the sweet-basil minimum pot size as a tested Rama result.

## Care and investigation

<a id="leaf-rollers"></a>
TNAU identifies leaf rollers as a possible tulsi pest.[^tnau-tulsi]

Editorial checks: distinguish seedlings that never emerged from those that emerged then collapsed. Record burial, light, temperature, soil moisture, drainage and visible injury. For leaf rolling, open a sample carefully and inspect for larvae and feeding damage; compare with unrolled leaves. Ask a local crop adviser to identify the pest before selecting treatment. This collection does not import TNAU's historical pesticide or nursery-drench recipes.

Keep the root zone moist while allowing drainage; do not respond to wilting in already wet soil by automatically adding more water. Persistent decline without visible insects needs root/site assessment and local diagnosis. Record any change and compare later new growth and new damage. Routine nutrient dose and a full disease differential remain unresolved.

[Harvest route](harvest-holy-basil-leaves.md) · [Holy-basil hub](../crops/holy-basil.md).


[^sms-rama]: [Strictly Medicinal Seeds — Rama Tulsi, SEEDTULSRA](https://strictlymedicinalseeds.com/product/tulsi-rama-holy-basil-ocimum-sanctum-packet-of-50-seeds-organic/).
[^nparks-holy]: [NParks — Ocimum tenuiflorum, species record updated 18 November 2025](https://www.nparks.gov.sg/florafaunaweb/flora/2/2/2275).
[^tnau-tulsi]: [Tamil Nadu Agricultural University — Tulsi](https://agritech.tnau.ac.in/horticulture/horti_medicinal%20crops_tulsi.html).

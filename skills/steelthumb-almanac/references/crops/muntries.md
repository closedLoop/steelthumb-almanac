---
type: Crop
title: Muntries
description: Fruit-crop identity, supplier care and trellis guidance, with evidence
  on pollination limitations.
status: draft
sources:
- id: kew-muntries
  title: Kew — Kunzea pomifera F.Muell., Plants of the World Online
  resource: https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:597216-1
- id: tucker-muntries
  title: Tucker Bush — Muntries, Kunzea pomifera, undated supplier page
  resource: https://tuckerbush.com.au/muntries-kunzea-pomifera/
- id: fielke-muntries
  title: Andrew Fielke — Our Wild Foods to the World, Australian Plants online, March
    2002; reproduced 1997 seminar paper
  resource: https://anpsa.org.au/APOL25/mar02-5.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Kunzea pomifera F.Muell. is an accepted Myrtaceae subshrub native to
      southeastern South Australia and western Victoria.
    applicability:
      conditions: Identified cultivated Kunzea pomifera for fruit; no named nursery
        clone or globally transferable operating protocol.
    evidence:
    - source_id: kew-muntries
      relation: supports
      locator: Accepted name; native range; Classification
  - id: site
    kind: descriptive
    statement: The supplier describes sun or dappled shade and sandy soil.
    applicability:
      conditions: Identified cultivated Kunzea pomifera for fruit; no named nursery
        clone or globally transferable operating protocol.
    evidence:
    - source_id: tucker-muntries
      relation: supports
      locator: Groundcover paragraph
  - id: moisture
    kind: recommendation
    statement: Keep soil moist during flowering and fruiting; avoid root disturbance.
    applicability:
      conditions: Identified cultivated Kunzea pomifera for fruit; no named nursery
        clone or globally transferable operating protocol.
    evidence:
    - source_id: tucker-muntries
      relation: supports
      locator: Flowering/care paragraph
  - id: ripeness
    kind: descriptive
    statement: Fielke describes ripening from green to pink-tinged fruit with a crunchy
      texture.
    applicability:
      conditions: Identified cultivated Kunzea pomifera for fruit; no named nursery
        clone or globally transferable operating protocol.
    evidence:
    - source_id: fielke-muntries
      relation: supports
      locator: Muntries, Description
---

# Muntries

<a id="identity"></a>
*Kunzea pomifera* F.Muell. is an accepted Myrtaceae subshrub from southeastern South Australia and western Victoria.[^kew-muntries] This is a cultivated-fruit profile, not a wild-food identification key. Obtain botanical identity, nursery origin and clone information before planning fruit production.

## Quick reference

| Decision | Supported guidance or next check |
| --- | --- |
| Starting material | Identified nursery stock; [cutting preparation](../procedures/prepare-muntries-cuttings.md) is now supported, but resolve clone identity and the [complete rooting route](../guides/muntries-propagation-evidence.md). |
| Planting season / depth / spacing | [Ground planting](../procedures/plant-muntries-ground.md) supplies root-ball-relative dimensions; [irrigated-trellis layout examples](../guides/muntries-irrigated-layout.md) are contextual. Local season, layout choice and root handling remain decisions. |
| Site | <a id="site"></a>Supplier guidance allows sun/dappled shade and sandy soil.[^tucker-muntries] This is not a comparative fruit-yield trial under shade. |
| Water / nutrition | <a id="moisture"></a>Maintain moisture at flowering/fruiting and minimise root disturbance.[^tucker-muntries] Water volume, drying threshold and fertiliser inputs remain unresolved. |
| Support | [Low trellis task](../procedures/train-muntries-trellis.md); established plants only. |
| Pollination | [Study limitations and stock questions](../guides/muntries-pollination.md); plant count alone does not resolve donor identity. |
| Fruit readiness | <a id="ripeness"></a>Fielke reports a pink tinge developing on green fruit, retaining crunch.[^fielke-muntries] Confirm the appearance of the supplied stock. |
| Harvest / food | [Hand-harvest task](../procedures/harvest-muntries.md) supplies picking/collection guidance with local readiness inputs; storage and preservation endpoints remain unresolved. |
| Pots / grow bags | Supplier lists pots, but dimensions, root volume, mix, drainage and long-term inputs are unresolved.[^tucker-muntries] |
| Greenhouse / water-based systems | A research greenhouse is not a home production protocol. Hydroponics, aquaponics and aeroponics unassessed. |
| Failure | [Poor fruit set](../guides/muntries-pollination.md#investigate); [crowded support](../procedures/train-muntries-trellis.md#follow-up). |

[Sources and open decisions](../sources/muntries-research.md) retain regional, cultivar and attribution limits. This is a partial draft; the ground-planting sequence requires local inputs, and complete establishment and harvest-to-food handling are not yet supported end to end.

[^kew-muntries]: [Kew — Kunzea pomifera F.Muell., Plants of the World Online](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:597216-1).
[^tucker-muntries]: [Tucker Bush — Muntries, Kunzea pomifera, undated supplier page](https://tuckerbush.com.au/muntries-kunzea-pomifera/).
[^fielke-muntries]: [Andrew Fielke — Our Wild Foods to the World, Australian Plants online, March 2002; reproduced 1997 seminar paper](https://anpsa.org.au/APOL25/mar02-5.html).

---
type: Procedure
title: Care for purslane and contain unwanted spread
description: Regional moisture and cold-response guidance, with growth and unwanted-spread checks.
status: draft
sources:
- id: atoll-purslane
  title: 'Lyons, Dean and Kiata — Nutritious Leafy Vegetables for Atolls, Factsheet 12: Purslane'
  resource: https://piras.lrd.spc.int/sites/default/files/2021-01/Factsheet12_PURSLANE.pdf
- id: chiltern-purslane
  title: Chiltern Seeds — Purslane Golden, catalogue 1389A
  resource: https://www.chilternseeds.co.uk/item_1389a_purslane_golden_seeds
- id: uc-purslane
  title: 'Cudney, Elmore and Molinar — UC IPM Pest Notes 7461: Common Purslane (2007)'
  resource: https://ipm.ucanr.edu/home-and-landscape/common-purslane/
- id: wisconsin-purslane
  title: Susan Mahr; updated Bruce Spangenberg, 2025 — Common Purslane, Portulaca oleracea, Wisconsin
    Extension
  resource: https://hort.extension.wisc.edu/articles/common-purslane-portulaca-oleracea/
- id: uf-purslane
  title: 'Xueyan Zhang, Mary Dixon and Guodong Liu — UF/IFAS HS1484: Purslane'
  resource: https://ask.ifas.ufl.edu/publication/HS1484
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: atoll-site
    kind: recommendation
    statement: Atoll guidance favours sun and sparing water during establishment, avoiding wet or cold
      conditions.
    applicability:
      conditions: Atoll factsheet guidance for Portulaca oleracea in Kiribati/Tuvalu context.
    evidence:
    - source_id: atoll-purslane
      relation: supports
      locator: How to grow, PDF page 2
  - id: golden-water
    kind: descriptive
    statement: Chiltern’s Golden purslane guidance says watering improves leaf quality and succulence
      despite tolerance of dry conditions.
    applicability:
      conditions: Chiltern Golden purslane supplier route; no irrigation volume supplied.
    evidence:
    - source_id: chiltern-purslane
      relation: supports
      locator: Growing Instructions
  - id: spread
    kind: recommendation
    statement: Common purslane can reroot from stem fragments left on moist soil; unwanted plants should
      be removed or thoroughly dried before irrigation.
    applicability:
      conditions: California common-purslane management; editorial application to containing a cultivated
        patch.
    evidence:
    - source_id: uc-purslane
      relation: supports
      locator: Identification and Life Cycle; Cultural Control
  - id: seed-prevention
    kind: recommendation
    statement: Monitor surrounding areas and remove unwanted seedlings before seed production.
    applicability:
      conditions: California prevention guidance applied to unwanted escape around a cultivated patch.
    evidence:
    - source_id: uc-purslane
      relation: supports
      locator: Management
  - id: wisconsin-water
    kind: recommendation
    statement: For purslane grown as a food crop, water regularly; moisture-stressed leaves are less palatable
      than well-watered leaves.
    applicability:
      conditions: Wisconsin Extension garden-crop guidance; no fixed irrigation interval or volume.
    evidence:
    - source_id: wisconsin-purslane
      relation: supports
      locator: General Care of Common Purslane as a Crop
  - id: cool-stunting
    kind: descriptive
    statement: Young purslane can remain small and stunted in cool conditions.
    applicability:
      conditions: Common purslane in Wisconsin Extension guidance; candidate explanation, not a diagnostic
        test.
    evidence:
    - source_id: wisconsin-purslane
      relation: supports
      locator: Management of Common Purslane as a Weed
  - id: wisconsin-freeze
    kind: descriptive
    statement: Common purslane is killed by the first autumn freeze in the Wisconsin guidance.
    applicability:
      conditions: Wisconsin outdoor annual context; not a universal seasonal date.
    evidence:
    - source_id: wisconsin-purslane
      relation: supports
      locator: Management of Common Purslane as a Weed
  - id: florida-site
    kind: recommendation
    statement: For Florida leaf production, use a sunny site with moist, well-drained soil; dry conditions
      reduce leaf quality.
    applicability:
      conditions: Florida garden crop; no cultivar-specific irrigation threshold.
    evidence:
    - source_id: uf-purslane
      relation: supports
      locator: How do we grow purslane?
  relations:
  - predicate: applies_to
    target: /crops/purslane.md
---

# Care for purslane and contain unwanted spread

Use this with [sown edible purslane](sow-purslane.md). Keep supplier and growing context attached to the planting record. These water passages guide observation but do not establish a universal schedule or mature-crop fertility plan.

<a id="atoll-site"></a>
Atoll guidance favours sun and sparing water during establishment, avoiding wet or cold conditions.[^atoll-purslane]

<a id="golden-water"></a>
Chiltern’s Golden purslane guidance says watering improves leaf quality and succulence despite tolerance of dry conditions.[^chiltern-purslane]

<a id="spread"></a>
Common purslane can reroot from stem fragments left on moist soil; unwanted plants should be removed or thoroughly dried before irrigation.[^uc-purslane]

<a id="seed-prevention"></a>
Monitor surrounding areas and remove unwanted seedlings before seed production.[^uc-purslane]

Editorial diagnosis: when plants reappear after hoeing, distinguish new seedlings from broken stems that have rooted. Check discarded material and recent irrigation, remove unwanted material, then inspect the same area after the next watering. Do not count persistence after hoeing as proof of a seed-germination problem alone. Leaves with feeding damage or unexplained collapse need local pest/disease diagnosis; weed-removal advice is not a treatment for a failing food crop.

For weak growth, record shade, drainage, root-zone moisture and actual fertilizer history. Obtain local soil or supplier fertility guidance before adding nutrients; neither atoll adaptation nor a hydroponic trial supplies a universal ground dose. Container water volume, depth, medium and full feeding remain unresolved. Territorial's contrasting cold-season and fertilizer directions are retained in [source notes](../sources/purslane-research.md), not mixed into this route.

## Regional leaf-production care

<a id="wisconsin-water"></a>
For purslane grown as a food crop, water regularly; moisture-stressed leaves are less palatable than well-watered leaves.[^wisconsin-purslane]

<a id="cool-stunting"></a>
Young purslane can remain small and stunted in cool conditions.[^wisconsin-purslane]

<a id="wisconsin-freeze"></a>
Common purslane is killed by the first autumn freeze in the Wisconsin guidance.[^wisconsin-purslane]

<a id="florida-site"></a>
For Florida leaf production, use a sunny site with moist, well-drained soil; dry conditions reduce leaf quality.[^uf-purslane]

These passages address a food crop's leaf quality. Keep the atoll establishment advice above separate from ongoing leaf-production watering; the different stages and climates do not establish one universal irrigation frequency. The Florida and Wisconsin sources support observing moisture, not adding salt to irrigation or treating drought survival as a yield optimum.

### Investigate small plants and poor-quality leaves

Editorial sequence: record recent temperatures, root-zone moisture, drainage, sunlight and sowing date. Distinguish young plants remaining small during cool weather from a dry root zone with poor-quality leaves. Where soil is dry, apply the food-crop water guidance and recheck moisture and new leaves; do not keep adding water to already moist soil merely because growth is slow. For cool-weather stunting, observe growth as conditions warm and plan subsequent sowings using the [supported season](sow-purslane.md#season). This is a candidate-cause check, not proof that cold explains every small plant. Autumn freeze damage is not treated as a recoverable nutrient deficiency.

If plants remain small under warm, adequately moist conditions, or have lesions, feeding damage or collapse, seek local diagnosis with those records. No cold threshold, recovery interval, fertilizer rescue dose or disease treatment is established here. Local soil testing and a regionally appropriate fertility plan remain required before claiming a complete feeding route.

[Harvest](harvest-purslane.md) · [Crop](../crops/purslane.md).


[^atoll-purslane]: [Lyons, Dean and Kiata — Nutritious Leafy Vegetables for Atolls, Factsheet 12: Purslane](https://piras.lrd.spc.int/sites/default/files/2021-01/Factsheet12_PURSLANE.pdf).
[^chiltern-purslane]: [Chiltern Seeds — Purslane Golden, catalogue 1389A](https://www.chilternseeds.co.uk/item_1389a_purslane_golden_seeds).
[^uc-purslane]: [Cudney, Elmore and Molinar — UC IPM Pest Notes 7461: Common Purslane (2007)](https://ipm.ucanr.edu/home-and-landscape/common-purslane/).

[^wisconsin-purslane]: [Susan Mahr; updated Bruce Spangenberg, 2025 — Common Purslane, Portulaca oleracea, Wisconsin Extension](https://hort.extension.wisc.edu/articles/common-purslane-portulaca-oleracea/).
[^uf-purslane]: [Xueyan Zhang, Mary Dixon and Guodong Liu — UF/IFAS HS1484: Purslane](https://ask.ifas.ufl.edu/publication/HS1484).

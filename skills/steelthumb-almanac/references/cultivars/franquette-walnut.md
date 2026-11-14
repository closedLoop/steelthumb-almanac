---
type: Cultivar
title: Franquette walnut
description: French English-walnut selection with Oregon flowering and pollination limits.
status: draft
sources:
- id: osu-walnut
  title: Jeff Olsen — Growing walnuts in Oregon, EM 8907; revised March 2006, reviewed 2024
  resource: https://extension.oregonstate.edu/catalog/pub/em-8907-growing-walnuts-oregon
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: origin
    kind: descriptive
    statement: Franquette is a French walnut cultivar historically important in Oregon.
    applicability:
      conditions: English walnut, Juglans regia.
    evidence:
    - source_id: osu-walnut
      relation: supports
      locator: 'Varieties: Franquette'
  - id: bloom
    kind: descriptive
    statement: Franquette flowers relatively late but remains vulnerable to freezing injury and walnut
      blight.
    applicability:
      conditions: Oregon guidance; late flowering does not establish hardiness or disease resistance.
    evidence:
    - source_id: osu-walnut
      relation: supports
      locator: 'Varieties: Franquette'
  - id: overlap
    kind: descriptive
    statement: In unusually warm seasons, Franquette pollen shedding may finish before most female flowers
      are receptive, especially on young trees.
    applicability:
      conditions: Seasonal overlap problem, not genetic self-incompatibility.
    evidence:
    - source_id: osu-walnut
      relation: supports
      locator: Pollination and set of nuts
  relations:
  - predicate: cultivar_of
    target: /crops/english-walnut.md
---

# Franquette walnut

<a id="origin"></a>
Franquette is a French walnut cultivar historically important in Oregon.[^osu-walnut]

<a id="bloom"></a>
Franquette flowers relatively late but remains vulnerable to freezing injury and walnut blight.[^osu-walnut]

<a id="overlap"></a>
In unusually warm seasons, Franquette pollen shedding may finish before most female flowers are receptive, especially on young trees.[^osu-walnut]

Keep the exact scion and rootstock label. Use the [Oregon decision guide](../guides/walnut-pollination-and-rootstocks-oregon.md) to resolve local pollen availability; a late-flowering label is not a complete planting plan. If flowers form but few nuts follow, record both flower phases and bloom weather before attributing the result to cultivar failure. Mature dimensions, nursery stock, local disease pressure and annual training remain inputs. [Crop hub](../crops/english-walnut.md) · [Sources](../sources/walnut-oregon-postharvest-research.md).


[^osu-walnut]: [Jeff Olsen — Growing walnuts in Oregon, EM 8907; revised March 2006, reviewed 2024](https://extension.oregonstate.edu/catalog/pub/em-8907-growing-walnuts-oregon).

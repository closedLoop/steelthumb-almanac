---
type: Cultivar
title: Jubileum European plum
description: Swedish-origin plum with Nordic pollination and fruit-cluster guidance.
status: draft
sources:
- id: nibio-jubileum
  title: NIBIO — Jubileum, published March 30, 2020
  resource: https://www.nibio.no/tema/mat/plantegenetiske-ressurser/kulturplanter-i-norge/hagebruksplanter/fruktsorter/plomme/jubileum
- id: slu-plum-2015
  title: Ibrahim Tahir — Modern plommonodling i Sverige, SLU LTV fact sheet 2015:36
  resource: https://pub.epsilon.slu.se/12914/7/tahir_i_151223.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: origin
    kind: descriptive
    statement: Jubileum is a Swedish plum bred and tested at Balsgård from Giant × Yakima.
    applicability:
      conditions: NIBIO cultivar history; not a claim of current nursery availability.
    evidence:
    - source_id: nibio-jubileum
      relation: supports
      locator: Opening paragraph
  - id: self-set
    kind: descriptive
    statement: NIBIO describes Jubileum as apparently self-fertile or partly self-fertile.
    applicability:
      conditions: Norwegian cultivar account; preserves uncertainty rather than promising a crop from
        one tree.
    evidence:
    - source_id: nibio-jubileum
      relation: supports
      locator: God pollensort
  - id: partners
    kind: descriptive
    statement: SLU lists Opal and Viktoria as pollen donors that can increase Jubileum fruit set.
    applicability:
      conditions: Swedish cultivar advice; actual local flowering overlap and material identity still
        need confirmation.
    evidence:
    - source_id: slu-plum-2015
      relation: supports
      locator: p. 1 — Sorter, Jubileum
  - id: clusters
    kind: recommendation
    statement: NIBIO advises regulating clustered Jubileum fruit so that fruits hang individually, because
      clusters can be prone to rot.
    applicability:
      conditions: Norwegian cultivar guidance; no numerical thinning interval or removal technique supplied.
    evidence:
    - source_id: nibio-jubileum
      relation: supports
      locator: God pollensort
  relations:
  - predicate: cultivar_of
    target: /crops/european-plum.md
---

# Jubileum European plum

<a id="origin"></a>
Jubileum is a Swedish plum bred and tested at Balsgård from Giant × Yakima.[^nibio-jubileum]

<a id="self-set"></a>
NIBIO describes Jubileum as apparently self-fertile or partly self-fertile.[^nibio-jubileum]

<a id="partners"></a>
SLU lists Opal and Viktoria as pollen donors that can increase Jubileum fruit set.[^slu-plum-2015]

<a id="clusters"></a>
NIBIO advises regulating clustered Jubileum fruit so that fruits hang individually, because clusters can be prone to rot.[^nibio-jubileum]

Use with the [European plum hub](../crops/european-plum.md). Retain scion name, nursery label and rootstock. SLU's description calls the cultivar self-fertile, whereas the NIBIO wording above is more qualified; these advisory descriptions are not a replicated compatibility experiment.[^slu-plum-2015]

## Decide before buying and thinning

Editorial selection workflow: obtain cultivar-specific nursery confirmation and local bloom observations before choosing a donor. Keep the source's Viktoria spelling in the evidence record; confirm nursery identity rather than matching a translated name automatically. Do not infer that the reverse donor relationship or every European plum pairing is established.

For clustered fruit, distinguish intact crowding from visible decay. Obtain a locally appropriate thinning stage and removal method before cutting; the recommendation above does not authorize copying nectarine fruit-cutting settings. Record retained clusters, damage and subsequent rot separately. A cluster association does not diagnose every blemish or supply disease treatment.

The [existing planting task](../procedures/plant-bare-root-european-plum-minnesota.md) and [harvest task](../procedures/harvest-european-plums.md) retain their Minnesota scope. Nordic nursery placement, rootstock-specific spacing/support, pruning, thinning execution and harvest maturity still need a complete local route. No container dimensions, soilless settings or Swedish-zone-to-USDA conversion are inferred. [Source review](../sources/european-plum-nordic-research.md).


[^nibio-jubileum]: [NIBIO — Jubileum, published March 30, 2020](https://www.nibio.no/tema/mat/plantegenetiske-ressurser/kulturplanter-i-norge/hagebruksplanter/fruktsorter/plomme/jubileum).
[^slu-plum-2015]: [Ibrahim Tahir — Modern plommonodling i Sverige, SLU LTV fact sheet 2015:36](https://pub.epsilon.slu.se/12914/7/tahir_i_151223.pdf).

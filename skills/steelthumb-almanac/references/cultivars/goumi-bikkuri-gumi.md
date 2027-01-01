---
type: Cultivar
title: Goumi Bikkuri-gumi
description: Japanese Gigantea name mapping and unresolved nursery disagreement about self-fruitfulness.
status: draft
sources:
- id: kincho-gumi-ground
  title: KINCHO Engei, supervised by Yuji Kurashige — グミの仲間【地植え】の育て方; undated Japanese ground-growing
    guidance
  resource: https://www.kincho-engei.co.jp/cultivation/detail/5234/
- id: ffpri-bikkuri
  title: Forestry and Forest Products Research Institute, Forest Tree Breeding Center — ビックリグミ（ダイオウグミ）;
    undated one-page sheet
  resource: https://www.ffpri.go.jp/ftbc/research/osirase/documents/bixtukurigumi.pdf
- id: niitsu-gumi
  title: Niitsu Flower Land — グミ, 花の管理方法; undated Japanese care page
  resource: https://nf-land.com/care/421/
- id: nihonkaki-bikkuri
  title: Nihon Kaki Garden Center — ビックリグミ, product z-889516; undated nursery page
  resource: https://www.nihonkaki.com/c/gr1/gr135/889516
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: KINCHO lists Bikkuri-gumi as the deciduous cultivar ‘Gigantea’ under Elaeagnus multiflora
      var. hortensis.
    applicability:
      conditions: Japanese horticultural name mapping; source genus misspelling normalized, not an independent
        taxonomic revision.
    evidence:
    - source_id: kincho-gumi-ground
      relation: supports
      locator: 品種紹介, ビックリグミ
  - id: alias
    kind: descriptive
    statement: The FFPRI sheet also names Bikkuri-gumi as Daiō-gumi.
    applicability:
      conditions: ビックリグミ / ダイオウグミ in the named Japanese sheet; not proof that every nursery trade label
        is identical stock.
    evidence:
    - source_id: ffpri-bikkuri
      relation: supports
      locator: Title and parenthetical alternate name
  - id: niitsu
    kind: descriptive
    statement: Niitsu Flower Land describes Bikkuri-gumi as self-unfruitful and notes difficulty matching
      its late flowering with other gumi.
    applicability:
      conditions: Nursery care statement about Bikkuri-gumi; no controlled pollination trial or named
        compatible partner supplied.
    evidence:
    - source_id: niitsu-gumi
      relation: supports
      locator: ポイント, first paragraph
  - id: nihonkaki
    kind: descriptive
    statement: Nihon Kaki’s Bikkuri-gumi listing instead marks the plant self-fruitful and favors mixed
      varieties.
    applicability:
      conditions: Product z-889516 nursery description; not verified fruit set from an isolated plant
        or a compatibility trial.
    evidence:
    - source_id: nihonkaki-bikkuri
      relation: supports
      locator: Product table, タイプ and 自家結実性有り
  relations:
  - predicate: cultivar_of
    target: /crops/goumi.md
---

# Goumi Bikkuri-gumi

<a id="identity"></a>KINCHO lists Bikkuri-gumi as the deciduous cultivar ‘Gigantea’ under Elaeagnus multiflora var. hortensis.[^kincho-gumi-ground]

<a id="alias"></a>The FFPRI sheet also names Bikkuri-gumi as Daiō-gumi.[^ffpri-bikkuri]

This is a named selection within the [goumi collection](../crops/goumi.md). Retain the Japanese name, cultivar label and propagation record when acquiring stock. Do not label a seedling as this cultivar solely from its fruit size or common name. The name mapping is attributed to the source, not a determination that all similarly named products are equivalent.

## Pollination decision

<a id="niitsu"></a>Niitsu Flower Land describes Bikkuri-gumi as self-unfruitful and notes difficulty matching its late flowering with other gumi.[^niitsu-gumi]

<a id="nihonkaki"></a>Nihon Kaki’s Bikkuri-gumi listing instead marks the plant self-fruitful and favors mixed varieties.[^nihonkaki-bikkuri]

The disagreement is unresolved. Generic goumi self-fertility advice does not settle this cultivar’s behavior. Before relying on a single plant, seek supplier evidence for the actual stock, a named compatible partner and overlapping bloom at the intended site. A nearby plant described only as “gumi” does not establish these inputs. Record flowers, fruit set and later fruit retention separately; poor harvest alone does not prove pollen failure.

## Reachable growing guidance

| Decision | Owner / limit |
| --- | --- |
| Pruning | [Japanese deciduous branch-selection task](../procedures/prune-goumi-japanese-deciduous.md); does not establish a cultivar yield response |
| Establishment | [Ground-planning gaps](../guides/goumi-ground-planning.md#establishment); exact stock placement and local water/nutrition remain open |
| Harvest | [General cultivated-fruit task](../procedures/harvest-goumi.md); named-stock readiness and handling still need confirmation |
| Container / protected growing | No tested pot, winter, forcing or nutrient-water protocol established |

Neither hormonal fruit-setting instructions nor an unverified pollinizer pairing is adopted. The [Japanese source review](../sources/goumi-japanese-research.md) explains the source boundaries. This page records neither a planted specimen nor a successful fruiting outcome.

[^kincho-gumi-ground]: [KINCHO Engei, supervised by Yuji Kurashige — グミの仲間【地植え】の育て方; undated Japanese ground-growing guidance](https://www.kincho-engei.co.jp/cultivation/detail/5234/).
[^ffpri-bikkuri]: [Forestry and Forest Products Research Institute, Forest Tree Breeding Center — ビックリグミ（ダイオウグミ）; undated one-page sheet](https://www.ffpri.go.jp/ftbc/research/osirase/documents/bixtukurigumi.pdf).
[^niitsu-gumi]: [Niitsu Flower Land — グミ, 花の管理方法; undated Japanese care page](https://nf-land.com/care/421/).
[^nihonkaki-bikkuri]: [Nihon Kaki Garden Center — ビックリグミ, product z-889516; undated nursery page](https://www.nihonkaki.com/c/gr1/gr135/889516).

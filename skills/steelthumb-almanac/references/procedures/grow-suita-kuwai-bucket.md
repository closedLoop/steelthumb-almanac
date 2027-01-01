---
type: Procedure
title: Grow Suita kuwai in a bucket
description: Partial municipal soil-and-water method with unresolved setup inputs
  and contrasting workshop practice.
status: draft
sources:
- id: suita-city
  title: Suita City — 市の名産・吹田くわい
  resource: https://www.city.suita.osaka.jp/shisei/1018880/1034220/index.html
- id: suita-growth
  title: Suita City — 吹田くわい成長記録
  resource: https://www.city.suita.osaka.jp/shisei/1018880/1034220/1035304.html
- id: suita-workshop
  title: Makoto Sakamoto — 「吹田くわい」の栽培講座を開催
  resource: https://kominkan.senriyama.net/blog/?p=177
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: establish
    kind: recommendation
    statement: The city advises planting from late March to early June, bud upward
      under about 3 cm soil, with about 1 cm water above soil, in sun.
    applicability:
      conditions: Suita home gardening; bucket dimensions and plant count not supplied.
    evidence:
    - source_id: suita-city
      relation: supports
      locator: 吹田くわいの栽培方法 / 種芋（塊茎）から植え付ける場合
  - id: water
    kind: recommendation
    statement: The city says maintain water during growth; once leaves begin dying
      around October, keep soil moist without standing water.
    applicability:
      conditions: Municipal seasonal guidance for Suita; stage and local climate matter.
    evidence:
    - source_id: suita-city
      relation: supports
      locator: 種芋（塊茎）から植え付ける場合
  - id: alternative
    kind: descriptive
    statement: Sakamoto reports a workshop method with morning watering and evening
      surface exposure, followed by dry soil in November and December.
    applicability:
      conditions: 2022 Hirano Farm workshop account; supplied bucket setup, not a
        controlled comparison.
    evidence:
    - source_id: suita-workshop
      relation: supports
      locator: Points ③–⑤
  - id: aphids
    kind: descriptive
    statement: The city growth account identifies aphids on dark-looking stems and
      reports hand removal or water, taking care not to break stems.
    applicability:
      conditions: Municipal growing account; no treatment-effect comparison.
    evidence:
    - source_id: suita-growth
      relation: supports
      locator: 6月 / 成長
  - id: lift
    kind: descriptive
    statement: The city growth account describes fully dead leaves in December and
      tipping out the bucket to recover tubers from the soil.
    applicability:
      conditions: Local growing account, not a universal maturity interval.
    evidence:
    - source_id: suita-growth
      relation: supports
      locator: 12月 / 収穫
  relations:
  - predicate: applies_to
    target: /crops/suita-kuwai.md
---

# Grow Suita kuwai in a bucket

Use this partial route for [identified Suita kuwai](../crops/suita-kuwai.md) in the Osaka seasonal context. It supports planting position, water-method selection, a pest check and physical lifting. It is not yet a complete bucket setup specification.

## Before planting

Have named planting tubers and a complete setup specification. The [container-choice guide](../guides/suita-kuwai-container-choice.md) supplies two local container contexts and an agricultural material-enquiry route. Plant count and medium are partly specified for the booklet example; fertilizer product/dose remains unresolved. Ask the provider for the complete matching setup rather than substituting an arbitrary handful of fertilizer. Record the chosen specification with the stock identity. Do not start an improvised fertilizer trial under this procedure's name.

<a id="establish"></a>
## Establish

For its home method, the city gives **late March–early June**, buds upward, approximately **3 cm soil cover**, approximately **1 cm water above the soil**, and a sunny position.[^suita-city] These dates refer to Suita; obtain a local seasonal assessment elsewhere. Record planting date and inspect subsequent emergence; no guaranteed emergence interval is supplied here.

<a id="water"></a>
## Choose one water method

The city advises keeping water available during growth, then moist soil without standing water when foliage starts dying around October.[^suita-city]

<a id="alternative"></a>
A workshop account instead describes morning watering with evening surface exposure and dry soil in November–December.[^suita-workshop] This is a different operating method, not an extra instruction to insert into the municipal route. Ask the provider which method matches the supplied bucket and medium. If that choice cannot be resolved, retain it as a setup gap. Record the actual foliage stage and moisture regime rather than changing solely because the month has changed.

Feeding remains unresolved until a product and dose are established. [Source notes](../sources/suita-kuwai-research.md) identify the evidence needed; no numerical nutrient-solution or fertilizer setting is inferred.

<a id="aphids"></a>
## Investigate dark stem patches

The city's account identifies aphids on dark-looking stems, with hand removal or water used carefully to avoid breaking stems.[^suita-growth] First inspect whether the patch consists of insects: discoloration alone is not that diagnosis. For confirmed insects, use the described gentle removal; record remaining insects and stem condition at the next inspection. If no insects are visible, or damage continues after removal, document photographs and the water/feed history for local horticultural advice. This follow-up is an editorial observation plan, not evidence of treatment success.

<a id="lift"></a>
## Lift and follow up

The city account describes fully dead foliage in December and tipping out the bucket to retrieve tubers.[^suita-growth] Use this physical action only on a container that can be handled securely; obtain help if it cannot. Keep the crop's identity with the recovered material. If foliage remains green, seek local harvest guidance rather than treating the date alone as readiness.

Record the recovered crop and any failed or damaged plants. Continue to [basic tuber preparation](prepare-suita-kuwai.md) for cooking. Keeping duration and seed-tuber storage conditions remain research tasks; a successful lift does not establish those processes. Other systems and climates remain unassessed.

[^suita-city]: [Suita City — 市の名産・吹田くわい](https://www.city.suita.osaka.jp/shisei/1018880/1034220/index.html).

[^suita-growth]: [Suita City — 吹田くわい成長記録](https://www.city.suita.osaka.jp/shisei/1018880/1034220/1035304.html).

[^suita-workshop]: [Makoto Sakamoto — 「吹田くわい」の栽培講座を開催](https://kominkan.senriyama.net/blog/?p=177).

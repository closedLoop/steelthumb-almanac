---
type: Procedure
title: Harvest heading cabbage using Japanese guidance
description: Head assessment and cutting from JA Kyoto and Takii, with cultivar limits.
status: draft
sources:
- id: ja-kyoto-cabbage-256
  title: JA Kyoto — 「キャベツ」の栽培について, July 2023, Vol. 256
  resource: https://jakyoto.com/garden/256-kyabetsu/
- id: takii-cabbage-manual
  title: Takii Seed — cabbage cultivation manual, undated
  resource: https://www.takii.co.jp/tsk/manual/kyabetsu.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: recommendation
    statement: When a head has enlarged, press it by hand and harvest when it feels firmly filled.
    applicability:
      conditions: JA Kyoto heading-cabbage advice; interpret firmness with the selected cultivar’s head
        habit.
    evidence:
    - source_id: ja-kyoto-cabbage-256
      relation: supports
      locator: 5 収穫
  - id: expose-cut
    kind: recommendation
    statement: Tilt the head, press the outer leaves downward to expose a gap, and cut the head free with
      a knife.
    applicability:
      conditions: Takii Japanese heading-cabbage manual; bed harvest with access to the head base.
    evidence:
    - source_id: takii-cabbage-manual
      relation: supports
      locator: 収穫
  - id: wrapper-leaves
    kind: recommendation
    statement: Retain two or three outer leaves when cutting to avoid cutting too far into the head base.
    applicability:
      conditions: Takii manual cutting technique; wrapper leaves stay attached to the harvested head.
    evidence:
    - source_id: takii-cabbage-manual
      relation: supports
      locator: 収穫
  relations:
  - predicate: applies_to
    target: /crops/cabbage.md
---

# Harvest heading cabbage using Japanese guidance

Collect an intact cabbage head. This task combines a Kyoto readiness cue and Takii’s cutting instructions; it is not a tested combined crop program.

## Before starting

Confirm [heading cabbage](../crops/cabbage.md) and the cultivar’s intended head type and harvest size. Have a clean harvest knife and collection container, and clear access to the stem. A naturally loose spring type must not be held indefinitely waiting to resemble a tight winter type; consult the [source’s head-type distinction](../sources/cabbage-japan-harvest-research.md#head-habit) and the actual cultivar guidance.

## Assess and cut

<a id="readiness"></a>
When a head has enlarged, press it by hand and harvest when it feels firmly filled.[^ja-kyoto-cabbage-256]

<a id="expose-cut"></a>
Tilt the head, press the outer leaves downward to expose a gap, and cut the head free with a knife.[^takii-cabbage-manual]

<a id="wrapper-leaves"></a>
Retain two or three outer leaves when cutting to avoid cutting too far into the head base.[^takii-cabbage-manual]

## Follow-up and limits

Inspect the cut base and retained wrapper leaves for damage before repeating on another plant. Record cultivar, head stage, splitting and harvest date separately from the recommendation. Arrange suitable use or storage; this task supplies no shelf-life estimate or curing step. Do not infer a second harvest from the retained stump.

The wrapper leaves here belong to the harvested head, not a prescribed count left on the rooted plant. Restricted access in a container needs an appropriate cutting arrangement; the bed method does not establish container suitability. [Kyoto establishment](transplant-cabbage-kyoto.md) remains conditional on local care inputs. [Source review](../sources/cabbage-japan-harvest-research.md).

[^ja-kyoto-cabbage-256]: [JA Kyoto — 「キャベツ」の栽培について, July 2023, Vol. 256](https://jakyoto.com/garden/256-kyabetsu/).

[^takii-cabbage-manual]: [Takii Seed — cabbage cultivation manual, undated](https://www.takii.co.jp/tsk/manual/kyabetsu.html).

---
type: Procedure
title: Sow and raise Illawarra plum seedlings
description: Supplier sowing and tube-transfer cues with explicit environmental and
  seasonal limits.
status: draft
sources:
- id: seedy-plum-pine
  title: Living Green and Feeling Seedy — Podocarpus elatus – Plum Pine; undated one-page
    propagation sheet
  resource: https://www.livinggreenandfeelingseedy.com/_files/ugd/36df30_b570adb180934ca58db195d797b8ea08.pdf?index=true
- id: eden-plum-pine
  title: Eden Seeds — Trees Plum Pine Seeds, Podocarpus elatus; undated supplier page
  resource: https://www.edenseeds.com.au/products/trees-plum-pine-774
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Use free-draining seed-raising mix and press each seed into the surface
      until just covered.
    applicability:
      conditions: Supplier sowing guidance; no numerical depth or container size.
    evidence:
    - source_id: seedy-plum-pine
      relation: supports
      locator: Propagation, first two sentences
  - id: environment
    kind: recommendation
    statement: Eden advises warmth, consistent moisture and a sheltered position with
      filtered light or part shade.
    applicability:
      conditions: Qualitative supplier environment, editorially combined with the
        separate tube-handling guidance; no tested joint package.
    evidence:
    - source_id: eden-plum-pine
      relation: supports
      locator: Planting / Sowing
  - id: irregular
    kind: descriptive
    statement: Eden describes germination as potentially slow and irregular.
    applicability:
      conditions: Supplier description; no failure deadline or germination percentage.
    evidence:
    - source_id: eden-plum-pine
      relation: supports
      locator: Planting / Sowing
  - id: tubes
    kind: recommendation
    statement: Prick seedlings into individual forestry tubes when large enough to
      handle.
    applicability:
      conditions: Supplier developmental readiness; tube dimensions and physical handling
        technique unspecified.
    evidence:
    - source_id: seedy-plum-pine
      relation: supports
      locator: Propagation, second paragraph
  - id: pot-on
    kind: recommendation
    statement: Pot on when roots emerge from the tubes to avoid j-rooting.
    applicability:
      conditions: Supplier transfer cue; not permission to wait for severe deformation.
    evidence:
    - source_id: seedy-plum-pine
      relation: supports
      locator: Propagation, third paragraph
  relations:
  - predicate: applies_to
    target: /crops/illawarra-plum.md
---

# Sow and raise Illawarra plum seedlings

## Prepare

Start with botanically identified [Illawarra plum](../crops/illawarra-plum.md) seed and record the supplier, lot and collection/storage history. This nursery task does not produce sex-confirmed stock: retain the [pollination planning questions](../guides/illawarra-plum-food-and-pollination.md). Have suitable seed containers, seed-raising mix, labels, water and receiving forestry tubes ready.

Resolve container dimensions, drainage arrangement, local sowing season and practical temperature/moisture monitoring with the supplier before starting. The two sources below are combined editorially; neither reports a trial of this combined sequence. Their [calendar difference](../sources/illawarra-plum-nursery-research.md) prevents treating sowing as universally season-independent. This task leaves numerical environment settings and nutrition unresolved rather than manufacturing them.

## Sow and monitor

1. <a id="sow"></a>Use free-draining seed-raising mix and press each seed into the surface until just covered.[^seedy-plum-pine] This is a relative coverage instruction, not an invented millimetre depth.
2. <a id="environment"></a>Eden advises warmth, consistent moisture and a sheltered position with filtered light or part shade.[^eden-plum-pine] Use the locally resolved nursery plan to assess the mix and drainage; no fixed watering dose is supplied.
3. <a id="irregular"></a>Eden describes germination as potentially slow and irregular.[^eden-plum-pine] Record each emergence separately rather than assuming that a first seedling defines the whole batch.

## Transfer and follow up

4. <a id="tubes"></a>Prick seedlings into individual forestry tubes when large enough to handle.[^seedy-plum-pine] If readiness or handling technique is uncertain, seek a nursery demonstration before disturbing the seedlings. Keep their lot labels through transfer.
5. <a id="pot-on"></a>Pot on when roots emerge from the tubes to avoid j-rooting.[^seedy-plum-pine] Have receiving containers and their medium planned before this stage; this cue does not specify a final outdoor planting size.

If roots are emerging while a seedling otherwise appears healthy, compare it with the transfer cue before treating it as a disease problem. If there is visible deformation or unexplained deterioration, obtain nursery assessment rather than inventing a corrective root-pruning treatment. Record condition and renewed growth after any advised transfer. These are editorial checks of task execution, not measured treatment outcomes.

If nothing emerges, review seed history and actual growing conditions before declaring failure; the sources establish no discard deadline. Persistent deterioration needs assessment separately from delayed emergence. Do not add SOWN's presowing treatment to this supplier sequence without checking compatibility with the supplied seed lot.

## Beyond this task

Hardening, final planting depth/spacing, field irrigation and nutrition, reproductive maturity and food harvest still require a coherent local protocol. The [source record](../sources/illawarra-plum-nursery-research.md) keeps these open decisions and the original advice distinct.


[^seedy-plum-pine]: [Living Green and Feeling Seedy — Podocarpus elatus – Plum Pine; undated one-page propagation sheet](https://www.livinggreenandfeelingseedy.com/_files/ugd/36df30_b570adb180934ca58db195d797b8ea08.pdf?index=true).
[^eden-plum-pine]: [Eden Seeds — Trees Plum Pine Seeds, Podocarpus elatus; undated supplier page](https://www.edenseeds.com.au/products/trees-plum-pine-774).

---
type: Procedure
title: Install and inspect an Osaka shirona insect-net tunnel
description: Scoped soil-bed exclusion task with checks for pests already inside and
  a harvest handoff.
status: draft
sources:
- id: osaka-netting-2026
  title: Osaka Prefecture — 2026 pest-control guidance, netting section (2026-03-31)
  resource: https://www.pref.osaka.lg.jp/documents/84837/2603_17_03_net.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: mesh
    kind: recommendation
    statement: Osaka lists 0.6 mm mesh for striped flea beetles on shirona and favors
      tunnel covers for exclusion.
    applicability:
      conditions: Non-heading shirona in soil beds; not eradication of insects already
        inside.
    evidence:
    - source_id: osaka-netting-2026
      relation: supports
      locator: PDF page 4 / printed 17-8, table and section ②
  - id: install
    kind: recommendation
    statement: Start covering immediately after sowing or transplanting; allow crop-growth
      room and secure edges with fasteners or soil.
    applicability:
      conditions: Osaka row-cover guidance; material dimensions depend on bed and
        mature crop size.
    evidence:
    - source_id: osaka-netting-2026
      relation: supports
      locator: PDF page 5 / printed 17-9, ⑤被覆開始時期
  - id: inspect
    kind: recommendation
    statement: Inspect covered crops for pests and disease; covers can increase humidity.
    applicability:
      conditions: Soil row covers; no humidity threshold or disease diagnosis established.
    evidence:
    - source_id: osaka-netting-2026
      relation: supports
      locator: PDF page 5 / printed 17-9, ③, ④ and ⑤栽培期間中
  - id: remove
    kind: recommendation
    statement: For tender leafy crops, Osaka advises removing covers one week before
      harvest to recover leaf color.
    applicability:
      conditions: Source harvest-management advice; staggered harvests require a locally
        fitted removal plan.
    evidence:
    - source_id: osaka-netting-2026
      relation: supports
      locator: PDF page 5 / printed 17-9, ⑤栽培期間中
  relations:
  - predicate: applies_to
    target: /crops/osaka-shirona.md
---

# Install and inspect an Osaka shirona insect-net tunnel

Use for a known [Osaka shirona](../crops/osaka-shirona.md) soil bed. First check previous cropping and existing damage with the [striped flea beetle guide](../guides/osaka-shirona-flea-beetle.md). An exclusion task is not a treatment for an established infestation.

Have bed measurements, labeled mesh, compatible tunnel supports and edge fasteners. Follow the support manufacturer's assembly instructions; this task does not specify hoop dimensions or load ratings. Plan access for watering, inspection and harvest before installation.

<a id="mesh"></a>
## Select material

Osaka's table specifies **0.6 mm mesh** for striped flea beetles on shirona and prefers tunnel covering for exclusion.[^osaka-netting-2026] Check the product's opening size; a shade percentage does not identify mesh size. Do not substitute the temporary emergence-shading material in the sowing task without checking its specification.

<a id="install"></a>
## Cover the bed

Cover immediately after sowing or transplanting, leave room for crop growth, and anchor edges with fasteners or soil.[^osaka-netting-2026] Check the entire perimeter after installation. Opening for access temporarily changes the exclusion boundary; close and inspect it again afterward. These perimeter checks are an editorial implementation of the anchoring instruction.

<a id="inspect"></a>
## Inspect inside

Osaka calls for pest/disease inspection and notes increased humidity beneath covers.[^osaka-netting-2026] Inspect plants directly, not only the outside of the net. If damage develops, use the linked diagnostic guide and review bed history before assuming the mesh opening is the only cause. Record condensation, plant condition and whether damage appears on new leaves; seek locally fitted ventilation or cover advice when conditions deteriorate. No numerical humidity limit is established here.

<a id="remove"></a>
## Plan removal and harvest

The source advises removing covers **one week before harvest** for tender leafy crops to restore leaf color.[^osaka-netting-2026] This is a source-specific management choice, not a food-safety waiting period. The [harvest task](thin-harvest-osaka-shirona.md) uses selective harvests; agree a removal plan for that schedule locally before treating this instruction as universal. Record when the bed becomes uncovered and continue pest observation.

The task ends with an installed, inspected cover and an explicit removal decision. Pest treatment, disease diagnosis, hot-weather material choice and a complete greenhouse screen design remain separate work. [Source scope](../sources/osaka-shirona-research.md#pest-follow-up).

[^osaka-netting-2026]: [Osaka Prefecture — netting guidance](https://www.pref.osaka.lg.jp/documents/84837/2603_17_03_net.pdf), 2026-03-31, printed pages 17-8–17-9.

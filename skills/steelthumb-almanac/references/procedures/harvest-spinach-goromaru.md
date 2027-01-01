---
type: Procedure
title: Harvest Kanjime Goromaru spinach
description: Named-cultivar whole-plant harvest with a pulling-to-cutting branch.
status: draft
sources:
- id: sakata-goromaru-feature
  title: Sakata 園芸通信 — 寒締め吾郎丸 cultivation feature; 12 September 2023
  resource: https://sakata-tsushin.com/yomimono/tokushu/detail_858/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: Begin harvesting larger plants at about 20 cm tall.
    applicability:
      conditions: Sakata’s 2023 named Kanjime Goromaru outdoor garden guidance; Japanese climate categories,
        not a validated container or global calendar.
    evidence:
    - source_id: sakata-goromaru-feature
      relation: supports
      locator: 収穫, first paragraph
  - id: lift
    kind: recommendation
    statement: Support the surrounding soil and pull gently without damaging retained roots; if pulling
      fails, insert scissors or a knife slightly into the soil and cut at the base.
    applicability:
      conditions: Sakata’s 2023 named Kanjime Goromaru outdoor garden guidance; Japanese climate categories,
        not a validated container or global calendar.
    evidence:
    - source_id: sakata-goromaru-feature
      relation: supports
      locator: 収穫, first paragraph
  relations:
  - predicate: applies_to
    target: /crops/spinach.md
---

# Harvest Kanjime Goromaru spinach

Harvest established [Kanjime Goromaru](../cultivars/spinach-kanjime-goromaru.md), within the [annual spinach](../crops/spinach.md) collection. This task ends with collected whole plants. Confirm crop condition, suitable tool access and a postharvest handling plan before beginning.

## Choose and collect plants

<a id="ready"></a>
Begin harvesting larger plants at about 20 cm tall.[^sakata-goromaru-feature]

<a id="lift"></a>
Support the surrounding soil and pull gently without damaging retained roots; if pulling fails, insert scissors or a knife slightly into the soil and cut at the base.[^sakata-goromaru-feature]

Keep hands and neighboring plants clear of the blade path. Collect the detached plant and inspect whether adjacent plants remain anchored. These handling checks are editorial implementation. If the soil does not release the root, use the supported cutting branch rather than increasing pulling force. No remaining-plant regrowth or harvested shelf life is guaranteed.

Record plant height, date and whether pulling or cutting was used. Harvest size is a readiness cue, not a maturity duration from sowing. This method does not prescribe a cold-conditioning treatment or establish a sugar target. For a different harvest purpose, see [older-leaf picking](harvest-spinach.md#picking), retaining that source’s scope.

The source is an outdoor garden feature. Use in a narrow planter requires checking access and root disturbance; this is not independent validation of the Asahikawa or breeder planter combination. [Establishment](establish-spinach-goromaru.md) · [Source limits](../sources/spinach-goromaru-research.md).

[^sakata-goromaru-feature]: [Sakata 園芸通信 — 寒締め吾郎丸 cultivation feature; 12 September 2023](https://sakata-tsushin.com/yomimono/tokushu/detail_858/).

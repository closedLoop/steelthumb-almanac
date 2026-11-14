---
type: Cultivar
title: Winged bean Urizun Japanese
description: Original Japanese Urizun evidence alongside a separately attributed commercial description.
status: draft
sources:
- id: bc-urizun
  title: Baker Creek — Winged Bean Seeds, Urizun Japanese, product AB125
  resource: https://www.rareseeds.com/bean-winged-urizun-japanese
- id: jircas-urizun
  title: JIRCAS — Winged bean cultivar Urizun, undated cultivar record
  resource: https://www.jircas.go.jp/ja/patent/plant/urizun
- id: hanada-1993
  title: Urizun breeder group, Toshio Hanada representative — Breeding of Winged Bean Variety Urizun and
    Establishment of Its Cultivation in Japan, 1993, Tropical Agriculture 37(3):248–250
  resource: https://www.jstage.jst.go.jp/article/jsta1957/37/3/37_3_248/_pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: response
    kind: descriptive
    statement: Baker Creek describes Urizun Japanese as insensitive to day length.
    applicability:
      conditions: Supplier product AB125; no independent local trial inspected.
    evidence:
    - source_id: bc-urizun
      relation: supports
      locator: Description
  - id: breeder-identity
    kind: descriptive
    statement: JIRCAS identifies Urizun’s former breeding-line name as Ishigaki 1.
    applicability:
      conditions: Original Japanese cultivar; commercial seed-lot equivalence not established.
    evidence:
    - source_id: jircas-urizun
      relation: supports
      locator: Registration/application information, former line name
  - id: tested-photoperiod
    kind: descriptive
    statement: The breeder report found Urizun formed flower buds under day lengths from 12 to 24 hours.
    applicability:
      conditions: Reported original cultivar experiment; not a grow-light prescription.
    evidence:
    - source_id: hanada-1993
      relation: supports
      locator: Printed p.249, section 4, right column
    quantity:
      property: tested_day_length
      unit: h
      min: 12
      max: 24
      basis: Experimental photoperiod range; not optimal duration.
  relations:
  - predicate: cultivar_of
    target: /crops/winged-bean.md
---

# Winged bean Urizun Japanese

<a id="response"></a>
Baker Creek describes Urizun Japanese as insensitive to day length.[^bc-urizun]

Retain the actual packet and seed lot. The supplier describes production in its Missouri setting, but that does not prove season fit elsewhere. Its listed maturity interval disagrees with its FAQ, so no promised harvest date is adopted.

The product FAQ also differs from the same supplier's general guide in soaking, depth and spacing. [Source notes](../sources/winged-bean-research.md) retain that distinction. Obtain current packet instructions when growing this product; the [general sowing procedure](../procedures/plant-winged-bean.md) is not silently relabeled as a tested Urizun protocol. [Crop](../crops/winged-bean.md).


[^bc-urizun]: [Baker Creek — Winged Bean Seeds, Urizun Japanese, product AB125](https://www.rareseeds.com/bean-winged-urizun-japanese).

[^jircas-urizun]: [JIRCAS — Winged bean cultivar Urizun, undated cultivar record](https://www.jircas.go.jp/ja/patent/plant/urizun).

[^hanada-1993]: [Urizun breeder group, Toshio Hanada representative — Breeding of Winged Bean Variety Urizun and Establishment of Its Cultivation in Japan, 1993, Tropical Agriculture 37(3):248–250](https://www.jstage.jst.go.jp/article/jsta1957/37/3/37_3_248/_pdf).

## Original Japanese cultivar evidence

The primary breeder record below strengthens evidence for the original cultivar. It does not independently authenticate Baker Creek product AB125 or another packet as the same maintained lineage. Keep the supplier claim and original-cultivar experiment distinct. [Japanese regional guidance](../guides/winged-bean-japan.md) and [protected-cultivation results](../guides/winged-bean-protected-japan.md) supply further scoped evidence.
<a id="breeder-identity"></a>
JIRCAS identifies Urizun’s former breeding-line name as Ishigaki 1.[^jircas-urizun]

<a id="tested-photoperiod"></a>
The breeder report found Urizun formed flower buds under day lengths from 12 to 24 hours.[^hanada-1993]

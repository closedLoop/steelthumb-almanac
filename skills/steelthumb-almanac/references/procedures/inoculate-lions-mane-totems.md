---
type: Procedure
title: Inoculate lion’s mane log totems
description: A Fedco assembly branch with explicit wood-source adaptation and colonization
  limits.
status: draft
sources:
- id: fedco-mushroom-inoculation
  title: Fedco Seeds — Mushroom Inoculation Instructions; undated
  resource: https://fedcoseeds.com/forms/inoculation.pdf
- id: ff-lions-mane-logs
  title: Field & Forest Products — Lion’s Mane on Logs; undated, Wisconsin Mycological
    Society-hosted copy
  resource: https://www.wisconsinmycologicalsociety.org/uploads/7/1/9/5/71959193/lions_mane__web_.pdf
- id: baam-log-cultivation
  title: Bay Area Applied Mycology — Growing Mushrooms on Logs and Stumps; undated
  resource: https://bayareaappliedmycology.org/wp-content/uploads/2024/01/Log-Cultivation-Instructions.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wood
    kind: recommendation
    statement: Field & Forest lists oaks and sugar maple for lion’s mane logs.
    applicability:
      conditions: Cultivated lion’s mane sawdust-spawn log task; retain species/strain
        label and confirm supplier compatibility.
    evidence:
    - source_id: ff-lions-mane-logs
      relation: supports
      locator: PDF p.1, Growing on Logs
  - id: fresh
    kind: recommendation
    statement: Fedco specifies living, disease-free wood and inoculation 1–2 weeks
      after cutting.
    applicability:
      conditions: Cultivated lion’s mane sawdust-spawn log task; retain species/strain
        label and confirm supplier compatibility.
    evidence:
    - source_id: fedco-mushroom-inoculation
      relation: supports
      locator: PDF p.1, introductory wood-selection paragraphs
  - id: sections
    kind: recommendation
    statement: Use two 12–18-inch sections and a 1–3-inch cap.
    applicability:
      conditions: Cultivated lion’s mane sawdust-spawn log task; retain species/strain
        label and confirm supplier compatibility.
    evidence:
    - source_id: fedco-mushroom-inoculation
      relation: supports
      locator: PDF p.1, Totem Method step 1
    quantity:
      property: main_log_section_length
      unit: inch
      min: 12
      max: 18
      basis: Each main section; cap length separately 1–3 inches, not log diameter.
  - id: layers
    kind: recommendation
    statement: Layer spawn under the base, between sections and beneath the cap; bottom
      depth is about 1 inch.
    applicability:
      conditions: Cultivated lion’s mane sawdust-spawn log task; retain species/strain
        label and confirm supplier compatibility.
    evidence:
    - source_id: fedco-mushroom-inoculation
      relation: supports
      locator: PDF p.1, Totem Method step 3
    quantity:
      property: bottom_spawn_layer_depth
      unit: inch
      value: 1
      basis: Bottom layer only; no stated thickness for upper layers.
  - id: closure
    kind: recommendation
    statement: Close the bag loosely for air exchange while excluding rain.
    applicability:
      conditions: Cultivated lion’s mane sawdust-spawn log task; retain species/strain
        label and confirm supplier compatibility.
    evidence:
    - source_id: fedco-mushroom-inoculation
      relation: supports
      locator: PDF p.1, Totem Method step 4
  - id: release
    kind: recommendation
    statement: Fedco gives 4–12 months incubation; remove the bag when visible mycelium
      covers the logs.
    applicability:
      conditions: Cultivated lion’s mane sawdust-spawn log task; retain species/strain
        label and confirm supplier compatibility.
    evidence:
    - source_id: fedco-mushroom-inoculation
      relation: supports
      locator: PDF p.1, Totem Method step 5
    quantity:
      property: reported_incubation_interval
      unit: month
      min: 4
      max: 12
      basis: Supplier interval; colonization cue governs opening, not guaranteed fruiting
        time.
  - id: identity-check
    kind: recommendation
    statement: Confirm mushroom identity before eating; outdoor logs can support multiple
      fungal species.
    applicability:
      conditions: Cultivated lion’s mane sawdust-spawn log task; retain species/strain
        label and confirm supplier compatibility.
    evidence:
    - source_id: baam-log-cultivation
      relation: supports
      locator: PDF p.4, Important Dos and Don’ts, item 1
  relations:
  - predicate: applies_to
    target: /crops/lions-mane.md
---

# Inoculate lion’s mane log totems

Use labeled cultivated [lion’s mane](../crops/lions-mane.md) sawdust spawn, not plug spawn or an opened indoor fruiting kit. Retain supplier, species/strain and batch. Before starting, confirm that the supplied culture is intended for log cultivation and obtain its local incubation/site guidance; this sheet does not establish temperature, humidity or winter limits for every strain.

Have safely cut sections with stable, matching faces, a contractor-size black plastic bag, a loose tie, labels and enough spawn to cover all interfaces. Assemble at the chosen incubation location on a level, stable base; avoid moving a tall loose stack. Tree felling and saw operation require appropriate equipment and competence and are outside this task.

## Choose wood and assemble

<a id="wood"></a>
Field & Forest lists oaks and sugar maple for lion’s mane logs.[^ff-lions-mane-logs] Applying that wood selection to this Fedco assembly is an explicit editorial combination, not a trial of the combined method. Confirm the actual wood/culture pairing with the spawn supplier.

<a id="fresh"></a>
Fedco specifies living, disease-free wood and inoculation 1–2 weeks after cutting.[^fedco-mushroom-inoculation]

<a id="sections"></a>
Use two 12–18-inch sections and a 1–3-inch cap.[^fedco-mushroom-inoculation]

<a id="layers"></a>
Layer spawn under the base, between sections and beneath the cap; bottom depth is about 1 inch.[^fedco-mushroom-inoculation]

Build upright inside the bag in that order. No upper-layer thickness, per-log spawn mass or diameter is inferred from another method. Obtain enough material for the chosen faces before assembling; the supplier's different methods must not be treated as interchangeable spawn budgets.

<a id="closure"></a>
Close the bag loosely for air exchange while excluding rain.[^fedco-mushroom-inoculation]

## Observe establishment

Label wood species, cut and inoculation dates, culture and assembly details. Editorial checks: inspect stability, bag damage and blocked ventilation. If rain collects inside or the bag seals shut, correct the closure and seek supplier advice about the affected wood; no recovery guarantee is supplied. Record visible growth and drying rather than opening on a fixed deadline.

<a id="release"></a>
Fedco gives 4–12 months incubation; remove the bag when visible mycelium covers the logs.[^fedco-mushroom-inoculation]

Visible growth alone does not identify the fungus. If growth differs from the supplier's expected appearance, or competing mushrooms appear, isolate the uncertainty and obtain identification before proceeding. Do not import the sheet's drilled-log forcing instructions into this totem branch. A quantitative watering/rehydration or fruiting protocol remains a separate task.

<a id="identity-check"></a>
Confirm mushroom identity before eating; outdoor logs can support multiple fungal species.[^baam-log-cultivation]

This procedure ends at inoculation and colonization assessment. Once fruiting develops, use the separate [outdoor observation and harvest task](harvest-lions-mane-outdoors.md). The [indoor kit task](fruit-lions-mane-kit.md) is a separate starting material, not a totem fruiting schedule. [Source distinctions and next work](../sources/lions-mane-totem-research.md).

[^fedco-mushroom-inoculation]: [Fedco — Mushroom Inoculation Instructions](https://fedcoseeds.com/forms/inoculation.pdf).
[^ff-lions-mane-logs]: [Field & Forest — Lion’s Mane on Logs](https://www.wisconsinmycologicalsociety.org/uploads/7/1/9/5/71959193/lions_mane__web_.pdf).
[^baam-log-cultivation]: [Bay Area Applied Mycology — Log cultivation instructions](https://bayareaappliedmycology.org/wp-content/uploads/2024/01/Log-Cultivation-Instructions.pdf).

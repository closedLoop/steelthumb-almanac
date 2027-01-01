---
type: Guide
title: Choose a Pistacia atlantica seed-treatment route
description: Compare supplier seed states and pretreatments before selecting an establishment
  protocol.
status: draft
sources:
- id: vilmorin-atlantica
  title: Vilmorin tree seeds — PISTACIA ATLANTICA, product 513546-KG; undated, accessed
    2026-12-31
  resource: https://www.vilmorin-baumsamen.com/saatgut/zierbaumschule/1208-pistacia-atlantica.html
- id: exot-atlantica
  title: Exotische Nutz- und Zierpflanzen — Pistacia atlantica, product details 7365;
    undated, accessed 2026-12-31
  resource: https://www.exot-nutz-zier.de/Samenliste/Samen_P/Pistacia_atlantica/ProductDetails7365.aspx
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depulped
    kind: descriptive
    statement: Vilmorin lists depulped seed under product reference 513546-KG.
    applicability:
      conditions: Published supplier instructions for its listed P. atlantica seed;
        actual lot, prior treatment and provenance must be confirmed. Not a universal
        species protocol.
    evidence:
    - source_id: vilmorin-atlantica
      relation: supports
      locator: Provenance and Réf
  - id: soak
    kind: descriptive
    statement: Vilmorin specifies a 72-hour soak with daily water changes.
    applicability:
      conditions: Published supplier instructions for its listed P. atlantica seed;
        actual lot, prior treatment and provenance must be confirmed. Not a universal
        species protocol.
    evidence:
    - source_id: vilmorin-atlantica
      relation: supports
      locator: Conseils de prégermination
    quantity:
      property: pre-stratification soak duration
      value: 72
      unit: hours
      basis: Vilmorin listed seed; water changed daily
  - id: cold-duration
    kind: descriptive
    statement: Vilmorin follows soaking with 2–3 months of stratification.
    applicability:
      conditions: Published supplier instructions for its listed P. atlantica seed;
        actual lot, prior treatment and provenance must be confirmed. Not a universal
        species protocol.
    evidence:
    - source_id: vilmorin-atlantica
      relation: supports
      locator: Conseils de prégermination
    quantity:
      property: stratification duration
      min: 2
      max: 3
      unit: months
      basis: after the supplier’s soak step
  - id: cold-temperature
    kind: descriptive
    statement: Vilmorin specifies +3 to +5°C for that stratification.
    applicability:
      conditions: Published supplier instructions for its listed P. atlantica seed;
        actual lot, prior treatment and provenance must be confirmed. Not a universal
        species protocol.
    evidence:
    - source_id: vilmorin-atlantica
      relation: supports
      locator: Conseils de prégermination
    quantity:
      property: stratification temperature
      min: 3
      max: 5
      unit: °C
      basis: Vilmorin pre-germination treatment; not post-sowing temperature
  - id: hot-water
    kind: descriptive
    statement: Exotische Nutz- und Zierpflanzen starts its sowing instructions by
      pouring hot water over seed and allowing 24–48 hours of soaking.
    applicability:
      conditions: Published supplier instructions for its listed P. atlantica seed;
        actual lot, prior treatment and provenance must be confirmed. Not a universal
        species protocol.
    evidence:
    - source_id: exot-atlantica
      relation: supports
      locator: Aussaat
    quantity:
      property: supplier pre-sowing soak duration
      min: 24
      max: 48
      unit: hours
      basis: after initial hot-water pour; temperature and maintenance of heat unspecified
---

# Choose a Pistacia atlantica seed-treatment route

Start with the actual seed label and treatment history for [Pistacia atlantica](../crops/pistacia-atlantica-resin.md). Record the supplier, lot, collection or packing date, depulping, storage and any previous conditioning. This guide helps choose the evidence to follow; it is not yet a complete sowing procedure or a guarantee of resin-producing stock.

## Two supplier branches

<a id="depulped"></a>
Vilmorin lists depulped seed under product reference 513546-KG.[^vilmorin-atlantica]

<a id="soak"></a>
Vilmorin specifies a 72-hour soak with daily water changes.[^vilmorin-atlantica]

<a id="cold-duration"></a>
Vilmorin follows soaking with 2–3 months of stratification.[^vilmorin-atlantica]

<a id="cold-temperature"></a>
Vilmorin specifies +3 to +5°C for that stratification.[^vilmorin-atlantica]

Its page does not supply a stratification medium, moisture criterion, container/ventilation arrangement or instructions for seeds that germinate during conditioning. Obtain those details and the following sowing instructions for the supplied lot before treating it. These temperatures are not a germination-room setting.

<a id="hot-water"></a>
Exotische Nutz- und Zierpflanzen starts its sowing instructions by pouring hot water over seed and allowing 24–48 hours of soaking.[^exot-atlantica]

The page leaves the initial water temperature and whether heat is maintained undefined. Ask the supplier to specify them before attempting this branch; “hot” does not establish a boiling-water treatment. Its subsequent sowing advice does not resolve those missing pretreatment inputs.

## Select and follow up

| What you have | Next decision |
| --- | --- |
| A labeled supplier lot | Request the complete instructions for its current treatment state; retain the dated response with the lot record |
| Seed already conditioned or germinating | Ask how to handle that stage; do not automatically restart a pretreatment intended for untreated seed |
| Fruit or seed of unknown provenance | Resolve identity, preparation and storage history before borrowing a catalog treatment |
| A Cyprus nursery source | Check the original local protocol and seasonal seed handling; the [research notes](../sources/pistacia-atlantica-resin-research.md) retain its unresolved timing and visual-inspection gap |
| Poor or absent emergence | Compare actual treatment, medium, temperature and seed history with the chosen instructions; obtain a lot-specific viability assessment before treating delay as a diagnosis |

Editorial decision rule: select one coherent, applicable route. Do not append cold conditioning to the other supplier's hot-water branch merely because both mention the same species. Neither page presents a comparative trial demonstrating the better treatment or identifies a Cyprus resin selection. After obtaining complete instructions, record the applied steps and emergence observations separately; an instruction is not an observed outcome. A failed lot should retain its history rather than have repeated treatments erased from the record.

[^vilmorin-atlantica]: [Vilmorin, PISTACIA ATLANTICA, 513546-KG](https://www.vilmorin-baumsamen.com/saatgut/zierbaumschule/1208-pistacia-atlantica.html).
[^exot-atlantica]: [Exotische Nutz- und Zierpflanzen, Pistacia atlantica](https://www.exot-nutz-zier.de/Samenliste/Samen_P/Pistacia_atlantica/ProductDetails7365.aspx).

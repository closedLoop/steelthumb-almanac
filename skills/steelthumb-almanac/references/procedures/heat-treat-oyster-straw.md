---
type: Procedure
title: Heat-treat straw for cultivated oyster mushrooms
description: Separate Cornell and NAMA hot-water preparation methods, with inoculation
  prerequisites still required.
status: draft
sources:
- id: cornell-straw
  title: Four Methods of Commercial Cultivation — Cornell Small Farms
  resource: https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/4-four-methods-of-commercial-cultivation/
- id: nama-straw
  title: Preparation of Mushroom Growing Substrates — North American Mycological Association
  resource: https://namyco.org/interests/cultivation/preparation-of-mushroom-growing-substrates/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cornell-hold
    kind: recommendation
    statement: Keep straw substrate at 140–160°F for at least two hours.
    applicability:
      conditions: Cornell northeastern-US commercial oyster-on-straw guidance; substrate
        temperature, not room air.
    evidence:
    - source_id: cornell-straw
      relation: supports
      locator: Substrate Treatment — Hot Pasteurization, first paragraph
  - id: cornell-cool
    kind: recommendation
    statement: Drain; spread on a cleanable surface using a dedicated clean tool;
      cool below 100°F before inoculation.
    applicability:
      conditions: Cornell oyster-on-straw route; temperature branch of its cooling
        endpoint.
    evidence:
    - source_id: cornell-straw
      relation: supports
      locator: Substrate Treatment — Hot Pasteurization, final paragraph
  - id: nama-chop
    kind: recommendation
    statement: Cut straw into 3–4-inch pieces.
    applicability:
      conditions: NAMA oyster straw hot-water preparation; species and strain unspecified.
    evidence:
    - source_id: nama-straw
      relation: supports
      locator: Preparation of Straw Substrate — first bullet
  - id: nama-heat
    kind: recommendation
    statement: Submerge bagged straw in water at 160–170°F for one hour.
    applicability:
      conditions: NAMA stovetop route using a pillowcase or mesh bag; water temperature.
    evidence:
    - source_id: nama-straw
      relation: supports
      locator: Preparation of Straw Substrate — Pasteurize, Indoors bullet
  - id: nama-drain
    kind: recommendation
    statement: Drain until a squeezed handful releases only a few drops.
    applicability:
      conditions: NAMA hot-water straw preparation; qualitative drainage check, not
        a moisture percentage.
    evidence:
    - source_id: nama-straw
      relation: supports
      locator: Preparation of Straw Substrate — Drain straw well bullet
  relations:
  - predicate: applies_to
    target: /crops/oyster-mushroom.md
---

# Heat-treat straw for cultivated oyster mushrooms

This task covers straw preparation only. Choose identified cultivated oyster spawn whose supplier supports straw and supplies the subsequent inoculation and incubation instructions. These general oyster sources do not establish a named *Pleurotus ostreatus* strain protocol. Do not transfer the treatment to supplemented sawdust or a purchased colonized kit.

## Before starting

Choose one method below. Have a suitable heating vessel, draining arrangement, clean handling surface, thermometer and timer. Plan safe handling of the hot, wet load before heating. As an editorial recording practice, log batch mass, water volume, probe position and the temperature history; these sources do not specify a maximum load or a validated probe-placement plan.

## Cornell substrate-temperature method

<a id="cornell-hold"></a>
Keep the straw substrate at **140–160°F for at least two hours**.[^cornell-straw]

<a id="cornell-cool"></a>
Drain and spread on a cleanable surface with a dedicated clean tool; cool **below 100°F** before inoculation.[^cornell-straw]

This selects Cornell's measured-temperature cooling branch. Its optional heat-and-coast shortcut is not substituted for a measured hold. A water reading alone does not document the stated substrate target. If the record does not establish the hold, mark treatment unconfirmed and resolve the batch with the spawn provider; no corrective reheating schedule is established here.

## NAMA small stovetop method

<a id="nama-chop"></a>
Cut straw into **3–4-inch pieces**.[^nama-straw]

<a id="nama-heat"></a>
Using a pillowcase or mesh bag, submerge the straw in **160–170°F water for one hour**.[^nama-straw]

<a id="nama-drain"></a>
Drain until squeezing a handful produces only a few drops.[^nama-straw]

The source does not specify when to start timing after loading, a core-temperature criterion, or a cooling endpoint. Obtain these details from a compatible spawn protocol before using this as a complete inoculation preparation. The squeeze check is not a calibrated substrate moisture measurement.

## Handoff and unresolved decisions

The two heat schedules have different temperature bases and durations. Do not average them or present them as demonstrated equivalents. No comparative contamination trial was inspected.

Before starting a growing batch, obtain the actual spawn dose and its wet/dry mass basis, container/ventilation specification, incubation conditions, contamination response and fruiting transition for the chosen strain. [General bag-care stages](incubate-oyster-straw-bags.md) are now available, conditional on compatible preparation; the strain-specific handoff still needs confirmation. This page does not supply the missing inputs, and the [purchased-kit procedure](fruit-oyster-mushroom-kit.md) cannot fill them. Record deviations and subsequent colonization separately from source recommendations. No attempt or outcome is reported here.

[Crop hub](../crops/oyster-mushroom.md) · [Source scope](../sources/oyster-mushroom-research.md).

[^cornell-straw]: [Four Methods of Commercial Cultivation — Cornell Small Farms](https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/4-four-methods-of-commercial-cultivation/), Hot Pasteurization.
[^nama-straw]: [Preparation of Mushroom Growing Substrates — NAMA](https://namyco.org/interests/cultivation/preparation-of-mushroom-growing-substrates/), Preparation of Straw Substrate.

A separate [supplier inoculation method](inoculate-oyster-straw-bags.md) now documents an explicit wet-mass basis. It is not evidence that combining these sources produces a tested protocol.

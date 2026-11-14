---
type: Cultivar
title: Mashua Ken Aslet
description: Earlier-season grower observations with unresolved stock-health evidence.
status: draft
sources:
- id: rhs-ken-aslet
  title: RHS — Tropaeolum Ken Aslet, plant profile
  resource: https://www.rhs.org.uk/plants/154350/tropaeolum-ken-aslet/details
- id: cv-ken-aslet
  title: Cultivariable — Mashua, Ken Aslet, cultivar product and phytosanitary information
  resource: https://www.cultivariable.com/product/everything-else/mashua-ken-aslet/
- id: cv-ken-tests
  title: Bill, Cultivariable — Ken Aslet Mashua Tests Positive for Viruses PVS and PVY, February 15, 2020;
    updated March 5, 2020
  resource: https://www.cultivariable.com/ken-aslet-mashua-tropaeolum-tuberosum-tests-positive-for-viruses-pvs-and-pvy/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: RHS lists Tropaeolum tuberosum ‘Ken Aslet’ among the names for its ‘Ken Aslet’ plant profile.
    applicability:
      conditions: Named cultivar identity, not authentication of a supplied tuber.
    evidence:
    - source_id: rhs-ken-aslet
      relation: supports
      locator: Synonyms
  - id: earlier
    kind: descriptive
    statement: Cultivariable describes ‘Ken Aslet’ as forming tubers earlier than most of its mashua varieties,
      while rejecting a simple day-neutral description.
    applicability:
      conditions: Grower comparison in its growing context; not a controlled photoperiod trial or guaranteed
        short-season yield.
    evidence:
    - source_id: cv-ken-aslet
      relation: supports
      locator: Agronomic Traits
  - id: supplier-warning
    kind: descriptive
    statement: The inspected Cultivariable page advises against growing available ‘Ken Aslet’ stock while
      its reported virus problem remains unresolved.
    applicability:
      conditions: Supplier statement inspected 2026-09-28; not proof that every current stock source is
        infected.
    evidence:
    - source_id: cv-ken-aslet
      relation: supports
      locator: Description, paragraph linking the virus report
  - id: test-scope
    kind: descriptive
    statement: The 2020 grower report describes positive immunostrips for PVS and PVY, followed by ELISA
      confirmation for PVY but not PVS.
    applicability:
      conditions: Author’s report on tested Ken Aslet material, not an independently verified Almanac
        laboratory result.
    evidence:
    - source_id: cv-ken-tests
      relation: supports
      locator: Opening paragraph
  - id: test-limit
    kind: descriptive
    statement: The report notes that some PVM strains can produce a weak positive in the PVS serological
      test.
    applicability:
      conditions: Reported cross-reaction caveat; PVS identification remains uncertain in this account.
    evidence:
    - source_id: cv-ken-tests
      relation: supports
      locator: Opening paragraph, final sentence
  relations:
  - predicate: cultivar_of
    target: /crops/mashua.md
---

# Mashua Ken Aslet

<a id="identity"></a>
RHS lists Tropaeolum tuberosum ‘Ken Aslet’ among the names for its ‘Ken Aslet’ plant profile.[^rhs-ken-aslet]

<a id="earlier"></a>
Cultivariable describes ‘Ken Aslet’ as forming tubers earlier than most of its mashua varieties, while rejecting a simple day-neutral description.[^cv-ken-aslet]

<a id="supplier-warning"></a>
The inspected Cultivariable page advises against growing available ‘Ken Aslet’ stock while its reported virus problem remains unresolved.[^cv-ken-aslet]

<a id="test-scope"></a>
The 2020 grower report describes positive immunostrips for PVS and PVY, followed by ELISA confirmation for PVY but not PVS.[^cv-ken-tests]

<a id="test-limit"></a>
The report notes that some PVM strains can produce a weak positive in the PVS serological test.[^cv-ken-tests]

## Selection decision

This profile does not recommend acquiring stock on the strength of earlier tuber formation. Obtain current cultivar identity and health documentation from the supplier and seek plant-health advice where needed. The dated report does not diagnose an untested plant, establish present prevalence or certify later cleaned material. Photographs and apparently vigorous growth cannot resolve this evidence gap.

| Decision | Evidence boundary |
| --- | --- |
| Crop / purpose | [Mashua](../crops/mashua.md); confirm culinary stock rather than assuming nursery material was produced for food |
| Early season | [Grower comparison](#earlier), not a crop-wide maturity date |
| Stock health | [Supplier warning](#supplier-warning) and [test scope](#test-scope); current status needs confirmation |
| Ground route | [Maritime task](../procedures/plant-care-mashua-maritime.md), conditional on appropriate stock |
| Container / winter | [Evidence and remaining setup decisions](../guides/mashua-container-decisions.md) |
| Harvest / food | No guaranteed early yield or cultivar-specific cooking protocol established |

The product attribute labels tuber initiation day-neutral while its prose disputes that description. The older negative test log does not supersede the later warning and report. Do not use the RHS landscape maturity field as a food-harvest interval. [Source review](../sources/mashua-research.md).


[^rhs-ken-aslet]: [RHS — Tropaeolum Ken Aslet, plant profile](https://www.rhs.org.uk/plants/154350/tropaeolum-ken-aslet/details).
[^cv-ken-aslet]: [Cultivariable — Mashua, Ken Aslet, cultivar product and phytosanitary information](https://www.cultivariable.com/product/everything-else/mashua-ken-aslet/).
[^cv-ken-tests]: [Bill, Cultivariable — Ken Aslet Mashua Tests Positive for Viruses PVS and PVY, February 15, 2020; updated March 5, 2020](https://www.cultivariable.com/ken-aslet-mashua-tropaeolum-tuberosum-tests-positive-for-viruses-pvs-and-pvy/).

---
type: Procedure
title: Establish and train a vanilla cutting
description: South Florida support-and-substrate route with environmental limits.
status: draft
sources:
- id: uf-vanilla
  title: Wu, Moon, Chambers and Crane — Vanilla Growing in South Florida, HS1348
  resource: https://ask.ifas.ufl.edu/publication/HS1348
- id: uf-garden
  title: UF/IFAS Gardening Solutions — Vanilla
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/vanilla/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nodes
    kind: recommendation
    statement: Use a cutting with at least two nodes.
    applicability:
      conditions: Vegetative V. planifolia route.
    evidence:
    - source_id: uf-vanilla
      relation: supports
      locator: Propagation
    quantity:
      property: minimum_cutting_nodes
      unit: count
      value: 2
      basis: Nodes per cutting.
  - id: placement
    kind: recommendation
    statement: Heal cut ends for 1–2 days; remove the buried-node leaf and cover one node with substrate.
    applicability:
      conditions: Cuttings held at room temperature in low light before planting.
    evidence:
    - source_id: uf-vanilla
      relation: supports
      locator: Propagation
    quantity:
      property: cut_healing_period
      unit: day
      min: 1
      max: 2
      basis: Before planting; room temperature and low light.
  - id: site
    kind: recommendation
    statement: Provide good airflow, bright mottled shade and a tree or shaded trellis.
    applicability:
      conditions: South Florida home-garden arrangement.
    evidence:
    - source_id: uf-garden
      relation: supports
      locator: Vanilla in Your Home Garden
  - id: loop
    kind: recommendation
    statement: Loop growing vines around their support to keep pollination and harvest accessible.
    applicability:
      conditions: Training, not a promise of flowering.
    evidence:
    - source_id: uf-vanilla
      relation: supports
      locator: Pruning and Training
  - id: rot
    kind: descriptive
    statement: Browning and wilt can indicate root or stem rot; avoid waterlogging.
    applicability:
      conditions: Possible disease signs requiring diagnosis, not proof of Fusarium.
    evidence:
    - source_id: uf-vanilla
      relation: supports
      locator: Pests and Diseases
  relations:
  - predicate: applies_to
    target: /crops/vanilla.md
---

# Establish and train a vanilla cutting

Have authenticated healthy cutting material, a stable support, moisture-retentive but draining organic substrate and water. This procedure does not harden tissue-culture plantlets or germinate seed. Confirm that the site can sustain the crop through its local cold season before planting.

<a id="nodes"></a>
Use a cutting with at least two nodes.[^uf-vanilla]

<a id="placement"></a>
Heal cut ends for 1–2 days; remove the buried-node leaf and cover one node with substrate.[^uf-vanilla]

<a id="site"></a>
Provide good airflow, bright mottled shade and a tree or shaded trellis.[^uf-garden]

<a id="loop"></a>
Loop growing vines around their support to keep pollination and harvest accessible.[^uf-vanilla]

<a id="rot"></a>
Browning and wilt can indicate root or stem rot; avoid waterlogging.[^uf-vanilla]

Editorial sequence: label the cutting, complete the healing period, position the basal node in the substrate and secure the upper vine loosely to the support. Keep the remaining leaves clear of the medium. Inspect attachment and new roots as growth resumes; guide loops without sharply bending or crushing stems.

Check the substrate rather than watering solely by date. Maintain moisture during establishment while preventing standing water, and record irrigation and mulch changes. The Florida route does not establish a universal fertilizer recipe; obtain local guidance appropriate to the actual medium. Pot width, depth, final vine count and winter controls need separate research before this becomes a complete protected-container setup.

For decline, distinguish dry substrate from saturated substrate and inspect for localized decay, chewing damage or widespread wilt. Correct an observed drainage problem, keep suspect material out of propagation and seek diagnosis for continuing loss. Record subsequent new growth separately from any treatment. A living vine without flowers is a reproductive-management question, not necessarily disease.

[Hand-pollinate flowers](hand-pollinate-vanilla.md) · [Crop](../crops/vanilla.md).


[^uf-vanilla]: [Wu, Moon, Chambers and Crane — Vanilla Growing in South Florida, HS1348](https://ask.ifas.ufl.edu/publication/HS1348).
[^uf-garden]: [UF/IFAS Gardening Solutions — Vanilla](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/vanilla/).

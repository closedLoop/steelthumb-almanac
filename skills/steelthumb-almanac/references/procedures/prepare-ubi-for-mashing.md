---
type: Procedure
title: Prepare culinary ubi for mashing
description: A source-specific boiling and mashing step for a subsequent dish.
status: draft
sources:
- id: da-ubi
  title: Philippine Department of Agriculture RFO 02 — Ubi Production Guide, November 2012; writer/editor
    Prisca B. Baquiran
  resource: https://cagayanvalley.da.gov.ph/wp-content/uploads/2018/02/ube_production_guide.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: boil
    kind: recommendation
    statement: Peel ubi, slice thinly, cover with water and boil until very soft.
    applicability:
      conditions: Identified culinary Dioscorea alata tubers; source supplies no timed or measured-thickness
        protocol.
    evidence:
    - source_id: da-ubi
      relation: supports
      locator: Printed page 21, Maja de Ubi, Preparation, first bullet
  - id: mash
    kind: recommendation
    statement: Mash the cooked ubi and pass it through a coarse strainer.
    applicability:
      conditions: Initial preparation for a further recipe, not finished Maja de Ubi.
    evidence:
    - source_id: da-ubi
      relation: supports
      locator: Printed page 21, Maja de Ubi, Preparation, second bullet
  relations:
  - predicate: applies_to
    target: /crops/yam-dioscorea-alata.md
---

# Prepare culinary ubi for mashing

Use identified culinary [ubi](../crops/yam-dioscorea-alata.md), clean water, a knife, saucepan, heat source, utensil for checking texture, masher and coarse strainer. This route is not identification of wild yams or permission to substitute another Dioscorea species.

<a id="boil"></a>
Peel ubi, slice thinly, cover with water and boil until very soft.[^da-ubi]

<a id="mash"></a>
Mash the cooked ubi and pass it through a coarse strainer.[^da-ubi]

Editorial check: assess the interior of a representative thick slice with a utensil; continue cooking if still firm. Do not use raw tasting as a readiness test. No fixed cooking time is inferred from an unmeasured slice thickness. Follow the chosen dish's remaining instructions separately; this page stops at preparation and contains no rice, coconut-milk or dessert-setting protocol.

Record cultivar, slice size and cooking duration if documenting an attempt. Unexpected irritation is a reason to stop eating and reassess identity/preparation, not to keep taste-testing. Storage, preservation and nutrition for the resulting food remain unresearched. [Harvest](harvest-ubi-tubers.md) · [Source scope](../sources/greater-yam-research.md).


[^da-ubi]: [Philippine Department of Agriculture RFO 02 — Ubi Production Guide, November 2012; writer/editor Prisca B. Baquiran](https://cagayanvalley.da.gov.ph/wp-content/uploads/2018/02/ube_production_guide.pdf).

---
type: Procedure
title: Harvest wasabi leaves or stems and retain plantlets
description: Partial leaf picking and destructive stem harvest are separate choices.
status: draft
sources:
- id: twc-faq
  title: The Wasabi Company — Frequently Asked Questions
  resource: https://www.thewasabicompany.co.uk/pages/faqs
- id: twc-grow
  title: The Wasabi Company — Grow Your Own Wasabi
  resource: https://www.thewasabicompany.co.uk/pages/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: leaves
    kind: recommendation
    statement: On an established wasabi plant, pick older outer leaves while retaining the younger inner
      leaves.
    applicability:
      conditions: Supplier leaf harvest guidance; rhizome-yield preservation not independently verified.
    evidence:
    - source_id: twc-faq
      relation: supports
      locator: How can I harvest the leaves to enjoy without damaging the plant?
  - id: leaf-limit
    kind: recommendation
    statement: The supplier limits a leaf picking to no more than one-third of the leaves.
    applicability:
      conditions: Maximum per picking, not a required amount or a repeat interval.
    evidence:
    - source_id: twc-faq
      relation: supports
      locator: How can I harvest the leaves to enjoy without damaging the plant?
    quantity:
      property: maximum_leaf_harvest_fraction
      unit: fraction
      value: 0.3333333333333333
      basis: Leaf count per picking; retain inner leaves.
  - id: stem-harvest
    kind: recommendation
    statement: When the wasabi stem is enlarged and firm, gently lift the whole plant and remove soil.
    applicability:
      conditions: Supplier readiness and action; marketed rhizome is the enlarged stem.
    evidence:
    - source_id: twc-grow
      relation: supports
      locator: How to harvest wasabi
  - id: renewal
    kind: recommendation
    statement: Separate mature side shoots with attached roots and replant them individually.
    applicability:
      conditions: Rooted plantlet branch, not arbitrary leaf or root cuttings.
    evidence:
    - source_id: twc-grow
      relation: supports
      locator: Can I propagate wasabi myself?
  relations:
  - predicate: applies_to
    target: /crops/wasabi.md
---

# Harvest wasabi leaves or stems and retain plantlets

<a id="leaves"></a>
On an established wasabi plant, pick older outer leaves while retaining the younger inner leaves.[^twc-faq]

<a id="leaf-limit"></a>
The supplier limits a leaf picking to no more than one-third of the leaves.[^twc-faq]

<a id="stem-harvest"></a>
When the wasabi stem is enlarged and firm, gently lift the whole plant and remove soil.[^twc-grow]

<a id="renewal"></a>
Separate mature side shoots with attached roots and replant them individually.[^twc-grow]

For leaves, editorial hand method: snip selected outer leaf stalks with clean scissors, leave the central growing point intact, and observe replacement growth before another picking. Do not treat the maximum fraction as a target on a small or declining plant.

For the stem, loosen the surrounding medium if needed before lifting; avoid pulling against firmly attached roots. Keep any healthy rooted offshoots separate from the harvested main stem, then follow the [crown and care instructions](grow-wasabi-in-shaded-soil.md). Retain supplier and cultivar labels through division. Reject suspect propagules rather than declaring visible health proof of freedom from pathogens.

The supplier guide and FAQ give different approximate waiting periods. Starting size, cultivar and conditions are not sufficiently standardized to make one calendar a guarantee; use the physical readiness cue and record actual elapsed time. Commercial grading is a separate endpoint from collecting a household portion.

The guide uses freshly grated stem as a condiment; detailed washing, preparation, storage duration and freezing protocols need separate treatment. The inspected sources differ on dry versus damp refrigerated storage, so this page supplies no synthesized preservation method. [Crop hub](../crops/wasabi.md) · [Evidence limits](../sources/wasabi-research.md).


[^twc-faq]: [The Wasabi Company — Frequently Asked Questions](https://www.thewasabicompany.co.uk/pages/faqs).
[^twc-grow]: [The Wasabi Company — Grow Your Own Wasabi](https://www.thewasabicompany.co.uk/pages/grow-your-own).

The [Tochigi field route](transplant-wasabi-tochigi-soil.md) explicitly chooses seed-raised plants. Do not apply the rooted-side-shoot renewal branch to that route without separate evidence.

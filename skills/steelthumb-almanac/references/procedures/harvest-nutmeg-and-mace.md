---
type: Procedure
title: Harvest nutmeg fruit and separate mace
description: Ripe-fruit selection and clean separation before a researched drying process.
status: draft
sources:
- id: kau-nutmeg
  title: Kerala Agricultural University — Nutmeg
  resource: https://old.celkau.in/Crops/Spices/Nutmeg/nutmeg.aspx
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ripe
    kind: recommendation
    statement: Harvest fully ripe fruit when it splits, by picking it from the tree.
    applicability:
      conditions: Ripe fruit stage; not every split fruit is mature.
    evidence:
    - source_id: kau-nutmeg
      relation: supports
      locator: Harvesting
  - id: separate
    kind: recommendation
    statement: Remove the fleshy husk, detach the red mace from the seed and keep mace and seeds separate
      for drying.
    applicability:
      conditions: Preparation for processing; seed still includes its shell.
    evidence:
    - source_id: kau-nutmeg
      relation: supports
      locator: Harvesting
  - id: premature
    kind: descriptive
    statement: Immature fruit can split and fall without visible infection.
    applicability:
      conditions: Premature splitting needs investigation rather than automatic harvest classification.
    evidence:
    - source_id: kau-nutmeg
      relation: supports
      locator: Diseases — Fruit rot
  - id: rot-signs
    kind: descriptive
    statement: Fruit rot may begin as dark lesions near the pedicel and spread over the rind, with mace
      decay in advanced cases.
    applicability:
      conditions: Signs warrant diagnosis; they do not establish the causal organism.
    evidence:
    - source_id: kau-nutmeg
      relation: supports
      locator: Diseases — Fruit rot
  relations:
  - predicate: applies_to
    target: /crops/nutmeg-and-mace.md
---

# Harvest nutmeg fruit and separate mace

Prepare clean collection vessels, a clean work surface and safe access to bearing branches. Arrange a processing destination before collecting fruit. Retain the tree or clone identifier with each batch.

<a id="ripe"></a>
Harvest fully ripe fruit when it splits, by picking it from the tree.[^kau-nutmeg]

<a id="separate"></a>
Remove the fleshy husk, detach the red mace from the seed and keep mace and seeds separate for drying.[^kau-nutmeg]

Editorial handling: inspect fruit on the tree, pick selectively at the ripe stage and keep damaged or suspect fruit apart. Work on the clean surface, remove the husk and gently detach the aril without mixing it with waste. Label the separate batches with date and tree identity. KAU also permits fallen fruit collection; this initial procedure chooses tree-picked fruit and does not establish safe recovery criteria for fruit lying on soil.

## Investigate premature splitting

<a id="premature"></a>
Immature fruit can split and fall without visible infection.[^kau-nutmeg]

<a id="rot-signs"></a>
Fruit rot may begin as dark lesions near the pedicel and spread over the rind, with mace decay in advanced cases.[^kau-nutmeg]

Record fruit development, rind and pedicel condition, recent water conditions and whether symptoms spread to other fruit. Refer recurrent premature loss or decay for local diagnosis. Do not treat splitting alone as proof of maturity or apply an old pesticide recipe from a general crop page. This procedure provides no salvage method for decayed fruit.

The task ends at separation. The inspected KAU page gives drying times and a seed-rattle cue, but these do not supply a complete moisture measurement, packaging or shelf-life protocol. Drying, shell removal, storage and food preparation need their own validated processing guidance before treating a batch as shelf-stable spice. Fleshy husk preserves are a different food process. [Care](establish-and-care-for-nutmeg.md) · [Crop](../crops/nutmeg-and-mace.md).


[^kau-nutmeg]: [Kerala Agricultural University — Nutmeg](https://old.celkau.in/Crops/Spices/Nutmeg/nutmeg.aspx).

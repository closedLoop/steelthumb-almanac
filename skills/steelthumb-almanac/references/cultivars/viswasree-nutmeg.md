---
type: Cultivar
title: Viswasree nutmeg
description: Named Indian clonal selection with unresolved published yield discrepancies.
status: draft
sources:
- id: iisr-viswasree
  title: ICAR-IISR — Viswasree nutmeg
  resource: https://www.spices.res.in/pages/viswasree-nutmeg
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: IISR describes Viswasree as a clonal selection from elite trees, released in 2001.
    applicability:
      conditions: Maintain clonal identity; seedlings from a named tree are not the same clone.
    evidence:
    - source_id: iisr-viswasree
      relation: supports
      locator: Variety table — Year of release; Pedigree
  - id: region
    kind: descriptive
    statement: IISR lists the nutmeg-growing areas of Kerala as the region of adoption.
    applicability:
      conditions: Regional recommendation, not worldwide adaptation.
    evidence:
    - source_id: iisr-viswasree
      relation: supports
      locator: Variety table — Recommended area/region of adoption
  relations:
  - predicate: cultivar_of
    target: /crops/nutmeg-and-mace.md
---

# Viswasree nutmeg

<a id="selection"></a>
IISR describes Viswasree as a clonal selection from elite trees, released in 2001.[^iisr-viswasree]

<a id="region"></a>
IISR lists the nutmeg-growing areas of Kerala as the region of adoption.[^iisr-viswasree]

Ask the nursery to document scion origin, rootstock, sex and whether growth arose from upright or lateral material. The name alone does not establish graft architecture or a pollen source. A compact habit description does not specify productive pot size.

IISR distinguishes flowering and first-harvest ages, but those clocks are not a guarantee for a different site or propagation route. Yield values on the inspected IISR and KAU pages disagree, and the IISR hectare entry appears malformed. No numerical yield or disease-resistance promise is adopted without the underlying release or trial record. [Evidence notes](../sources/nutmeg-research.md).

[Crop](../crops/nutmeg-and-mace.md) · [Field care](../procedures/establish-and-care-for-nutmeg.md).


[^iisr-viswasree]: [ICAR-IISR — Viswasree nutmeg](https://www.spices.res.in/pages/viswasree-nutmeg).

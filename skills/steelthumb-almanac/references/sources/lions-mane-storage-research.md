---
type: Source
title: Lion’s mane storage research
description: Species-scope tracing and separation of experimental equipment from storage
  advice.
status: draft
sources:
- id: unh-specialty-mushroom-quality
  title: Mary Saucier Choate, UNH Extension — Boosting the Quality and Safety of Specialty
    Mushrooms; undated HTML
  resource: https://extension.unh.edu/resource/boosting-quality-safety-specialty-mushrooms-fact-sheet
- id: mushroom-council-lions-mane
  title: Mushroom Council — Lion’s Mane; undated
  resource: https://www.mushroomcouncil.com/mushroom-101/varieties/lions-mane/
- id: usda-ah66-mushroom
  title: Franciszek Adamicki — Mushroom, Agriculture Handbook 66, revised February
    2016
  resource: https://www.ars.usda.gov/is/np/CommercialStorage/CommercialStorage.pdf
- id: silva-hericium-storage-2025
  title: Silva, Vida, Ramos, Lidon, Reboredo and Gonçalves — Storage Temperature Effect
    on Quality and Shelf-Life of Hericium erinaceus Mushroom; 2025-02-02
  resource: https://www.mdpi.com/2311-7524/11/2/158
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: commodity-scope
    kind: descriptive
    statement: The USDA Mushroom chapter identifies its commodity as Agaricus bisporus.
    applicability:
      conditions: Source-scope check; not a Hericium storage recommendation.
    evidence:
    - source_id: usda-ah66-mushroom
      relation: supports
      locator: Printed p.415 (PDF page 425), Scientific Name and Introduction
  - id: jar-method
    kind: descriptive
    statement: Silva et al. used airtight jars for respiration measurements, separately
      from plastic-box storage samples.
    applicability:
      conditions: Portugal indoor-grown H. erinaceus laboratory study; equipment description,
        not household packaging.
    evidence:
    - source_id: silva-hericium-storage-2025
      relation: supports
      locator: Sections 2.1 and 2.2
---

# Lion’s mane storage research

Inspected 2026-12-31 for [fresh storage and preparation](../procedures/store-lions-mane.md). Five task claims and two source-scope claims were compared with original passages. No source table, figure, illustration or complete recipe is reproduced.

Read UNH’s original HTML, including handling, refrigeration, packaging and transport.[^unh-specialty-mushroom-quality] The linked PDF failed through the web tool; HTML supplied the adopted passages. No publication date established. This is practical guidance, not a lion’s mane shelf-life trial.

Read Mushroom Council’s species page, identity and Handling sections.[^mushroom-council-lions-mane] No publication date established. Its general duration language is not adopted as a guaranteed endpoint. Freezing and culinary suggestions require separate task development.

## Trace the commodity behind the duration

<a id="commodity-scope"></a>
The USDA Mushroom chapter identifies its commodity as Agaricus bisporus.[^usda-ah66-mushroom]

Read its original introduction and storage section in the February 2016 handbook. UNH cites this handbook for numerical storage-life guidance. That citation does not establish the same duration for H. erinaceus. No button-mushroom humidity, storage duration or atmosphere recipe is transferred.

## Distinguish measurement apparatus

<a id="jar-method"></a>
Silva et al. used airtight jars for respiration measurements, separately from plastic-box storage samples.[^silva-hericium-storage-2025]

Read original HTML methods §§2.1–2.5 and conclusions. The study used indoor-grown Portuguese mushrooms and compared 5, 13 and 21°C. Microbiology was assessed at the lowest and highest temperatures; the intermediate treatment was not a parallel microbiological test. The paper does not establish a validated home paper-bag lifespan or justify sealed storage. No numerical result or health-effect claim is adopted here. Its tables and figures were not evaluated for new outcome claims.

Next work: assess storage outcomes and packaging details in the full experimental record, inspect further species-specific safety evidence, and develop fresh cooking and preservation tasks. Regional market compliance remains a separate local review. There is no invented field observation or verification event. This closes a bounded handling gap, not the whole crop or global food-use coverage.


[^unh-specialty-mushroom-quality]: [Mary Saucier Choate, UNH Extension — Boosting the Quality and Safety of Specialty Mushrooms; undated HTML](https://extension.unh.edu/resource/boosting-quality-safety-specialty-mushrooms-fact-sheet).

[^mushroom-council-lions-mane]: [Mushroom Council — Lion’s Mane; undated](https://www.mushroomcouncil.com/mushroom-101/varieties/lions-mane/).

[^usda-ah66-mushroom]: [Franciszek Adamicki — Mushroom, Agriculture Handbook 66, revised February 2016](https://www.ars.usda.gov/is/np/CommercialStorage/CommercialStorage.pdf).

[^silva-hericium-storage-2025]: [Silva, Vida, Ramos, Lidon, Reboredo and Gonçalves — Storage Temperature Effect on Quality and Shelf-Life of Hericium erinaceus Mushroom; 2025-02-02](https://www.mdpi.com/2311-7524/11/2/158).

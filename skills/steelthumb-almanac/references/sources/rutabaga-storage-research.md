---
type: Source
title: Rutabaga household and commercial storage evidence
description: Traced household advice and a separate higher-humidity commercial account.
status: draft
sources:
- id: osu-rutabaga-home
  title: Todd Anderson — Rutabagas harvest and storage suggestions?, OSU Extension; revised January 2026
  resource: https://extension.oregonstate.edu/ask-extension/featured/rutabagas-harvest-storage-suggestions
- id: mu-root-cellars
  title: MU Extension — Home Storage of Fruits and Vegetables in Root Cellars, MP562; reviewed January
    2023 by Leslie Bertsch
  resource: https://extension.missouri.edu/publications/mp562
- id: osu-rutabaga-commercial
  title: OSU Oregon Vegetables — Rutabaga (Swede) and Turnip; last revised 15 February 2010
  resource: https://agsci.oregonstate.edu/oregon-vegetables/article/rutabaga-swede-and-turnip
- id: usda66-rutabaga-2016
  title: Maria Cecilia do Nascimento Nunes — Rutabaga, in USDA Agriculture Handbook 66; revised February
    2016, pp. 535–537
  resource: https://www.govinfo.gov/content/pkg/GOVPUB-A-PURL-gpo87416/pdf/GOVPUB-A-PURL-gpo87416.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: commercial-humidity
    kind: descriptive
    statement: OSU’s commercial account specifies 32°F and 98–100% relative humidity for rutabagas.
    applicability:
      conditions: 2010 commercial guidance, not the household sawdust task.
    evidence:
    - source_id: osu-rutabaga-commercial
      relation: supports
      locator: STORAGE
  - id: usda-humidity-lineage
    kind: descriptive
    statement: The 2016 USDA rutabaga chapter gives 0°C and 98–100% relative humidity for commercial storage,
      citing van den Berg and Lentz (1973).
    applicability:
      conditions: Commercial-storage synthesis; underlying experiment not independently inspected and
        household packing transfer unvalidated.
    evidence:
    - source_id: usda66-rutabaga-2016
      relation: supports
      locator: Printed p. 535, Optimum Storage Conditions; reference identification on p. 537
---

# Rutabaga household and commercial storage evidence

Inspected 2027-01-01. Original summaries are MIT; external material retains its rights. No images, tables or full source text redistributed. Source advice is not an observed household outcome.

- OSU household answer: read Storing rutabagas and author/revision metadata. Todd Anderson; revised January 2026. Its environmental guidance explicitly points to Missouri. Adopted physical packing only, with targets traced separately; no maximum duration or regional frost threshold adopted.[^osu-rutabaga-home]
- Missouri MP562: browser access failed, direct original HTML retrieval succeeded. Inspected the Rutabaga heading and its following bullet list plus reviewer/date metadata: Leslie Bertsch, reviewed January 2023; September 2017 also shown. No numeric table/image inference. This supports the targets in the [packing task](../procedures/pack-rutabaga-root-cellar.md).[^mu-root-cellars]
- OSU commercial page: read STORAGE and revision metadata. Last revised 15 February 2010; page publication date 21 July 2010. Its section credits USDA Agriculture Handbook 66 and other sources; the unnamed Canadian research behind its comparison was not independently inspected. The later 2016 handbook below is not established as the edition used by this 2010 page.[^osu-rutabaga-commercial]

<a id="commercial-humidity"></a>
OSU’s commercial account specifies 32°F and 98–100% relative humidity for rutabagas.[^osu-rutabaga-commercial]

Both ranges in the [Ontario discrepancy](../guides/rutabaga-ontario.md#chapter-humidity) therefore have counterparts in extension guidance. That does not identify the intended correction to Ontario's manual, prove independence of the underlying evidence or establish interchangeability of packing systems. Do not average the ranges or select one by counting websites. Obtain an applicable corrected recommendation and complete storage-system details before asserting commercial conformance or comparative keeping quality.

## Handbook citation trail

Inspected the original government-hosted PDF on 2027-01-01: cover and editorial metadata, rutabaga chapter prose on printed pp. 535–537, and its bibliography. The cover identifies the February 2016 revision; Nunes is the chapter author. No numerical table or experimental result was adopted.[^usda66-rutabaga-2016]

<a id="usda-humidity-lineage"></a>
The 2016 USDA rutabaga chapter gives 0°C and 98–100% relative humidity for commercial storage, citing van den Berg and Lentz (1973).[^usda66-rutabaga-2016]

This is an attributed handbook recommendation, not independent experimental confirmation. Its cited study has not been inspected in full; cultivar, replication, humidity control and applicability to household sawdust packing remain unassessed. The handbook's keeping-duration estimate is not a household guarantee. Its publication date also prevents treating this edition as the demonstrated ancestor of OSU's 2010 text. The Ontario discrepancy remains open.

[^osu-rutabaga-home]: [Todd Anderson — Rutabagas harvest and storage suggestions?, OSU Extension; revised January 2026](https://extension.oregonstate.edu/ask-extension/featured/rutabagas-harvest-storage-suggestions).

[^mu-root-cellars]: [MU Extension — Home Storage of Fruits and Vegetables in Root Cellars, MP562; reviewed January 2023 by Leslie Bertsch](https://extension.missouri.edu/publications/mp562).

[^osu-rutabaga-commercial]: [OSU Oregon Vegetables — Rutabaga (Swede) and Turnip; last revised 15 February 2010](https://agsci.oregonstate.edu/oregon-vegetables/article/rutabaga-swede-and-turnip).

[^usda66-rutabaga-2016]: [Maria Cecilia do Nascimento Nunes — Rutabaga, in USDA Agriculture Handbook 66; revised February 2016, pp. 535–537](https://www.govinfo.gov/content/pkg/GOVPUB-A-PURL-gpo87416/pdf/GOVPUB-A-PURL-gpo87416.pdf).

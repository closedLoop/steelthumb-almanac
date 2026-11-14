---
type: Source
title: Forcing chicory research sources
description: Source inspection and distinct home/supplier forcing branches.
status: draft
sources:
- id: rhs-chicory
  title: RHS Advice Team — How to Grow Chicory
  resource: https://www.rhs.org.uk/vegetables/chicory/grow-your-own
- id: johnny-witloof
  title: Johnny’s Selected Seeds — Belgian Endive Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-belgian-endive-key-growing-information.html
- id: johnny-witloof-pdf
  title: Johnny’s Selected Seeds — Belgian Endive Production, revision 3 April 2024
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3f3a1c79/assets/information/belgian-endive-production.pdf
- id: sare-endive-pa
  title: James Eisenstein, Jade Family Farm — SARE FNE16-841 final report
  resource: https://projects.sare.org/project-reports/fne16-841/
- id: johnny-bingo
  title: Johnny’s Selected Seeds — Bingo Belgian Endive, 4899.56
  resource: https://www.johnnyseeds.com/vegetables/chicory/belgian-endive-witloof/bingo-endive-seed-4899.56.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: supplier-cold
    kind: recommendation
    statement: Johnny’s web guide stores roots at 32°F, then moves them to forcing after 6–10 weeks.
    applicability:
      conditions: Supplier alternative to RHS shed holding; not a combined protocol.
    evidence:
    - source_id: johnny-witloof
      relation: supports
      locator: HARVEST
    quantity:
      property: pre_forcing_cold_interval
      unit: week
      min: 6
      max: 10
      basis: Web guide at 32°F (0°C).
  - id: supplier-force
    kind: recommendation
    statement: Its forcing room is 55–70°F, with dense chicons expected in about 21–29 days in complete
      darkness.
    applicability:
      conditions: Supplier web summary; distinct from RHS 10–15°C pot route.
    evidence:
    - source_id: johnny-witloof
      relation: supports
      locator: HARVEST
    quantity:
      property: supplier_forcing_room_temperature
      unit: degF
      min: 55
      max: 70
      basis: Web summary; about 21–29 days, density endpoint.
---

# Forcing chicory research sources

Inspected 2026-09-28. Original summaries are MIT; source documents retain their rights. No independent trials, field reports or verified outcomes are claimed.

RHS: read forcing identity, sowing, plant care, forcing bullets, harvest and problems. Adopted only the forcing branch. Monthly graphic, linked videos and cultivar trials were not used. The home route does not supply controlled-storage humidity/duration.

Johnny’s: read the actual Key Growing Information and four-page production PDF, revision 3 April 2024. Adopted identity, soil/cultivation, root handling and medium-moisture guidance from prose. Read but did not adopt Table 1 or its seasonal soil/air temperatures; no table-derived claim is made. The web summary provides these separately retained alternatives:

<a id="supplier-cold"></a>
Johnny’s web guide stores roots at 32°F, then moves them to forcing after 6–10 weeks.[^johnny-witloof]

<a id="supplier-force"></a>
Its forcing room is 55–70°F, with dense chicons expected in about 21–29 days in complete darkness.[^johnny-witloof]

The PDF’s storage discussion includes an inconsistent Fahrenheit/Celsius pair for its colder commercial setting; that pair is withheld rather than silently corrected. Its humidity, packaging and inspection instructions are now reviewed in the [root-storage procedure](../procedures/store-chicory-roots.md); cultivar-specific earlier forcing and prolonged storage remain unresolved. Neither the web summary nor this RHS route establishes hydroponic nutrient composition, EC/pH, oxygen, cycling or disease controls. The PDF’s mention of ebb-and-flow is orientation, not completion of that growing system.

[Crop hub](../crops/chicory-forcing.md) links the maintained tasks. Next evidence needs: named forcing cultivar, local root timing, controlled storage, current European production methods, and complete water-forcing systems. No claim about health benefits or nutrient content was adopted.


[^rhs-chicory]: [RHS Advice Team — How to Grow Chicory](https://www.rhs.org.uk/vegetables/chicory/grow-your-own).
[^johnny-witloof]: [Johnny’s Selected Seeds — Belgian Endive Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-belgian-endive-key-growing-information.html).
[^johnny-witloof-pdf]: [Johnny’s Selected Seeds — Belgian Endive Production, revision 3 April 2024](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3f3a1c79/assets/information/belgian-endive-production.pdf).


## Pennsylvania grower report — inspected 2026-09-28

Read the actual [SARE FNE16-841 final report](https://projects.sare.org/project-reports/fne16-841/) by James Eisenstein/Jade Family Farm: summary, context, seed procurement, root growing/harvest, chamber construction, hydroponic and soil forcing, yield and harvest sections. The [evidence guide](../guides/chicory-forcing-pennsylvania-evidence.md) adopts selected prose observations and retains failures and interpretive limits. No image or table-derived result adopted. Source describes its own attempt; it does not independently validate the Almanac route. Neither the ambiguous additive dose nor historical marketing/profitability statements become a current recommendation. The supplier Totem page attempted this turn was inaccessible and supplies no claim.


## Bingo and root storage — inspected 2026-09-28

Opened Bingo product 4899.56 and read Quick Facts, description and Growing Information. The 115-day value concerns root harvest, not finished chicons. Supplier identity is retained as stated; comparative marketing and lifecycle tooltip were not turned into independent claims. The qualitative early-forcing description does not resolve the generic cold-interval requirement.

Reopened PDF page 2 storage prose. Authored the supplier storage branch using its humidity, bagging, monitoring and discard instructions, linked to the already-owned web temperature/interval claim. No table or image used. The inconsistent colder commercial conversion remains withheld. RHS Witloof Zoom profile was also opened for discovery, but no cultivar-specific claim from it was adopted. [Bingo](../cultivars/chicory-bingo.md) and [storage](../procedures/store-chicory-roots.md) are supplier guidance, not field validation.

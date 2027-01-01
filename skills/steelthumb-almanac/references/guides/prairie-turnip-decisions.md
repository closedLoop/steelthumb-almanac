---
type: Guide
title: Prairie turnip production decisions
description: Harvest-age differences, indoor limitations and an attributed published Lakota
  food account.
status: draft
sources:
- id: nrcs-prairie2025
  title: USDA NRCS Bismarck Plant Materials Center — Prairie Turnip Propagation; May 2025
  resource: https://www.nrcs.usda.gov/plantmaterials/ndpmcbr14229.pdf
- id: reese-prairie
  title: 'R. Neil Reese — Fabaceae: Pediomelum esculentum, South Dakota Native Plant Research,
    record 194; undated'
  resource: https://openprairie.sdstate.edu/nativeplant/194/
- id: norton-prairie
  title: Norton Naturals — Prairie Turnip, Pediomelum esculentum; undated supplier account
  resource: https://www.nortonnaturals.com/products/prairie-turnip-pediomelum-esculentum
- id: hanblechia-wohanpi2014
  title: Hanblechia Designs — Wohanpi (Traditional Lakota Soup); 6 May 2014
  resource: https://hanblechiadesigns.wordpress.com/2014/05/06/wohanpi-traditional-lakota-soup/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: age
    kind: descriptive
    statement: Reese describes harvest-sized roots after about four years.
    applicability:
      conditions: Approximate garden account; starting event is not explicitly defined and
        no target root size is given.
    evidence:
    - source_id: reese-prairie
      relation: supports
      locator: Additional Notes
    quantity:
      property: reported_time_to_harvest_size
      value: 4
      unit: year
      basis: Approximate; starting event and root-size criterion unspecified in source.
  - id: quality
    kind: descriptive
    statement: Norton Naturals favors second-year roots for eating quality in its own experience.
    applicability:
      conditions: Supplier experience, not a controlled comparison or a universal harvest
        age.
    evidence:
    - source_id: norton-prairie
      relation: supports
      locator: Opening product description
  - id: indoor
    kind: descriptive
    statement: NRCS identifies low light, high humidity and poor drainage as indoor seedling
      risks.
    applicability:
      conditions: Propagation risks; no quantitative light, humidity or moisture thresholds
        supplied.
    evidence:
    - source_id: nrcs-prairie2025
      relation: supports
      locator: p. 2 — Greenhouse/Indoor Seeding
  - id: food-context
    kind: descriptive
    statement: Hanblechia Designs describes using fresh or dried timpsula in its published
      account of Wohanpi.
    applicability:
      conditions: Attributed Lakota food account published 6 May 2014; not a species identification
        key or validated preservation protocol.
    evidence:
    - source_id: hanblechia-wohanpi2014
      relation: supports
      locator: Opening recollection; What I use; How I prepare it
---

# Prairie turnip production decisions

Use this with the [crop hub](../crops/prairie-turnip.md). Start by choosing root production or seed multiplication and identifying the actual stock; neither purpose establishes the other one's yield or calendar.

## Harvest age is not a single deadline

<a id="age"></a>Reese describes harvest-sized roots after about four years.[^reese-prairie]

<a id="quality"></a>Norton Naturals favors second-year roots for eating quality in its own experience.[^norton-prairie]

Size and eating quality are different endpoints. Do not average these accounts into a universal age or treat the earlier preference as a refutation of later root enlargement. Ask the grower for a root-size criterion; document plant age and quality separately in any future trial. The [collection task](../procedures/harvest-prairie-turnip.md) now covers seasonal stage and lifting, while washing/storage remain unresolved.

## Indoor propagation is not greenhouse food production

<a id="indoor"></a>NRCS identifies low light, high humidity and poor drainage as indoor seedling risks.[^nrcs-prairie2025]

For struggling seedlings, record light conditions, humidity and whether containers drain before seeking a diagnosis. These are candidate checks, not proof of a particular disease or a reason to invent controller settings. The [direct-sowing task](../procedures/sow-prairie-turnip.md) avoids depending on an unreviewed transplant schedule. The [field establishment guide](prairie-turnip-establishment.md) adds early growth/moisture interpretation. A complete container or protected food route still needs evidence from establishment through harvest.

## Attributed food context

<a id="food-context"></a>Hanblechia Designs describes using fresh or dried timpsula in its published account of Wohanpi.[^hanblechia-wohanpi2014]

Read the original for its author's family recollection and presentation. This citation represents that public account, not all Lakota practices or authority to reproduce unpublished knowledge. The linked account supplies no botanical voucher; stock identity must come from the species-specific cultivation sources. Its recipe is not copied here, and its cooking times are not converted into food-safety endpoints. Drying method and shelf life need separate support.

Next seek published community-led cultivation guidance and named regional trials alongside supplier accounts. No Indigenous knowledge coverage, climate queue or growing system is declared complete. [Inspection boundaries](../sources/prairie-turnip-research.md) separate documentary evidence from future garden observations.

[^nrcs-prairie2025]: [USDA NRCS Bismarck Plant Materials Center — Prairie Turnip Propagation; May 2025](https://www.nrcs.usda.gov/plantmaterials/ndpmcbr14229.pdf).

[^reese-prairie]: [R. Neil Reese — Fabaceae: Pediomelum esculentum, South Dakota Native Plant Research, record 194; undated](https://openprairie.sdstate.edu/nativeplant/194/).

[^norton-prairie]: [Norton Naturals — Prairie Turnip, Pediomelum esculentum; undated supplier account](https://www.nortonnaturals.com/products/prairie-turnip-pediomelum-esculentum).

[^hanblechia-wohanpi2014]: [Hanblechia Designs — Wohanpi (Traditional Lakota Soup); 6 May 2014](https://hanblechiadesigns.wordpress.com/2014/05/06/wohanpi-traditional-lakota-soup/).

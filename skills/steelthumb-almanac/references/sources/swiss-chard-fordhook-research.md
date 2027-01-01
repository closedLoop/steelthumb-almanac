---
type: Source
title: Fordhook Giant supplier evidence
description: Named-stock sources, maturity bases and an internally inconsistent historical bulletin.
status: draft
sources:
- id: starke-fordhook-2022
  title: Starke Ayres — Fordhook Giant fact sheet, June 2022
  resource: https://www.starkeayres.com/uploads/files/Fordhook-Giant-2022.pdf
- id: seedsplants-fordhook
  title: Seeds and Plants — Fordhook Giant, undated product and growing instructions
  resource: https://seedsandplants.co.za/online-store/vegetable-seeds/swiss-chard-seeds/fordhook-giant-swiss-chard-seeds/
- id: sakata-fordhook-2014
  title: Sakata Seed Southern Africa — Fordhook Giant technical bulletin, 31 July 2014; McDonald Seeds
    hosted copy
  resource: https://www.mcdonaldseeds.co.za/wp-content/uploads/2015/10/FORDHOOK_GIANT.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bulletin-error
    kind: descriptive
    statement: The 2014 Sakata bulletin labels its product Swiss chard but prints “Spinacea oleracea”
      in the kind row and gives head-weight and leaf-curl-over-head harvest instructions.
    applicability:
      conditions: Document-content discrepancy in the dealer-hosted 31 July 2014 bulletin; not crop identity
        or harvest advice.
    evidence:
    - source_id: sakata-fordhook-2014
      relation: supports
      locator: Page 1, Kind row and Special varietal requirements
---

# Fordhook Giant supplier evidence

Inspected 2027-01-01. Read Starke Ayres’ product HTML and linked one-page fact sheet, visibly dated June 2022; visually checked the fact sheet. Read Seeds and Plants’ identity, description and Growing Fordhook Giant Swiss Chard prose. The retailer page is undated; its footer year is not an edition date. Five claims are maintained in the [cultivar profile](../cultivars/swiss-chard-fordhook-giant.md). These are supplier/retailer descriptions, not comparative trials or supplied field observations.[^starke-fordhook-2022][^seedsplants-fordhook]

Read and visually inspected the entire dealer-hosted Sakata bulletin, visibly dated 31 July 2014. Its request to obtain a current version does not establish that this copy is current.[^sakata-fordhook-2014]

<a id="bulletin-error"></a>
The 2014 Sakata bulletin labels its product Swiss chard but prints “Spinacea oleracea” in the kind row and gives head-weight and leaf-curl-over-head harvest instructions.[^sakata-fordhook-2014]

Do not adopt that row as taxonomy or those instructions as a chard harvest endpoint. The [crop identity](../crops/swiss-chard.md) remains Beta vulgaris Leaf Beet Group. The anomalies appear in the rendered page, not just extracted text. Obtain a corrected supplier edition; the cause of the errors is unknown. No head weight, stature or head-harvest threshold from this bulletin was adopted.

The bulletin’s descriptive prose measures maturity after transplant, while its table gives a range without that explicit basis. The retailer also uses a transplant-based estimate. Their similar wording is not evidence of independent trials; copying is possible but unproven. Do not average those estimates with Starke Ayres’ sowing-based range. Supplier lots and harvest endpoints have not been reconciled.

Retailer emergence timing, broad heat/cold tolerance and unlocalized seasonal advice were not adopted. Its planting interval does not supply row separation or a complete thinning procedure. No price, inventory or availability claim is maintained. Original summaries are MIT; external text and photographs retain their rights. No source page image is distributed.

[^starke-fordhook-2022]: [Starke Ayres — Fordhook Giant fact sheet, June 2022](https://www.starkeayres.com/uploads/files/Fordhook-Giant-2022.pdf).

[^seedsplants-fordhook]: [Seeds and Plants — Fordhook Giant, undated product and growing instructions](https://seedsandplants.co.za/online-store/vegetable-seeds/swiss-chard-seeds/fordhook-giant-swiss-chard-seeds/).

[^sakata-fordhook-2014]: [Sakata Seed Southern Africa — Fordhook Giant technical bulletin, 31 July 2014; McDonald Seeds hosted copy](https://www.mcdonaldseeds.co.za/wp-content/uploads/2015/10/FORDHOOK_GIANT.pdf).

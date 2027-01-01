---
type: Guide
title: Japanese raisin tree regional identity checks
description: Resolve Hovenia names and material provenance before transferring Thai
  nursery guidance.
status: draft
sources:
- id: nesom-hovenia2023
  title: Guy L. Nesom (2023) — The American Colubrina celtidifolia (Rhamnaceae) is
    a member of the Asian genus Hovenia, Phytoneuron 2023-18:1–75; published 10 July,
    key amended 1 November
  resource: https://www.phytoneuron.net/wp-content/uploads/2023/11/18PhytoN-Hovenia.pdf
- id: kew-hovenia-pubescens
  title: Royal Botanic Gardens, Kew — Hovenia pubescens Sweet, Plants of the World
    Online
  resource: https://powo.science.kew.org/taxon/717563-1
- id: forru-hovenia
  title: FORRU–Chiang Mai University — Hovenia dulcis Thunb. (RHAMNACEAE) – Mhon Hin;
    undated species page
  resource: https://www.forru.org/species/hovenia-dulcis?from=seedlings
- id: kopachon-hovenia1996
  title: Siriporn Kopachon and colleagues (1996) — Forest restoration research in
    northern Thailand, 1. The fruits, seeds and seedlings of Hovenia dulcis Thunb.
    (Rhamnaceae), Natural History Bulletin of the Siam Society 44:41–52
  resource: https://cdn.forru.org/publications/files/forru-0000018-0001-en.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: accepted-name
    kind: descriptive
    statement: Kew accepts Hovenia pubescens as a species.
    applicability:
      conditions: Taxonomic reference inspected 2027-01-01; not authentication of
        nursery material.
    evidence:
    - source_id: kew-hovenia-pubescens
      relation: supports
      locator: Accepted-name summary and Publications
  - id: original-voucher
    kind: descriptive
    statement: Kopachon and colleagues list Suriya S18b2 among their Thai herbarium
      vouchers.
    applicability:
      conditions: Original study used the name Hovenia dulcis; material deposited
        at CMU.
    evidence:
    - source_id: kopachon-hovenia1996
      relation: supports
      locator: p. 42, Habit and Habitat; p. 43, Figure 1 caption
  - id: reidentification
    kind: descriptive
    statement: Nesom identifies the photographed Suriya s18b2 material as Hovenia
      pubescens rather than Hovenia dulcis.
    applicability:
      conditions: Published taxonomic interpretation based on geography and inflorescence
        structure; not a new examination of the herbarium specimen.
    evidence:
    - source_id: nesom-hovenia2023
      relation: supports
      locator: p. 7, Thai study discussion; p. 75, Figure 59 caption
  - id: current-label
    kind: descriptive
    statement: The inspected FORRU species page presents northern Thai restoration
      and nursery guidance under Hovenia dulcis.
    applicability:
      conditions: Undated web guidance inspected 2027-01-01; accession linkage to
        the older study unresolved.
    evidence:
    - source_id: forru-hovenia
      relation: supports
      locator: Page title; Where does it grow?; How are saplings grown?
---

# Japanese raisin tree regional identity checks

Use this guide before applying a regional nursery source to [Japanese raisin tree](../crops/japanese-raisin-tree.md). A shared printed species name is not enough when later taxonomic work changes the identity of the studied material.

## Evidence to keep separate

<a id="accepted-name"></a>Kew accepts Hovenia pubescens as a species.[^kew-hovenia-pubescens]

<a id="original-voucher"></a>Kopachon and colleagues list Suriya S18b2 among their Thai herbarium vouchers.[^kopachon-hovenia1996]

<a id="reidentification"></a>Nesom identifies the photographed Suriya s18b2 material as Hovenia pubescens rather than Hovenia dulcis.[^nesom-hovenia2023]

<a id="current-label"></a>The inspected FORRU species page presents northern Thai restoration and nursery guidance under Hovenia dulcis.[^forru-hovenia]

Kew cites Nesom for its accepted name; those two references are not independent identification studies. The older paper and the current nursery page also must not be presumed to describe identical accessions merely because both concern northern Thailand.

## Resolve the match before using a recipe

This is an editorial evidence-check sequence:

1. Retain the source's original name, publication or inspection date, locality, voucher/accession and identification authority. Do not silently rename a historical experiment.
2. Obtain the nursery stock's provenance and any documented identification. Compare that material with the scope of the proposed instructions.
3. Where the match is uncertain, seek confirmation from the nursery, a regional herbarium or the source institution. Provide the source passage and accession information; a common name or leaf photograph alone is not the missing provenance record.
4. Keep the Thai sowing, transplant and performance values outside the H. dulcis production route until that match is resolved. Preserve the study for research rather than discard it or transfer its instructions to another species automatically.

No H. pubescens food profile is established by this identification work. Food-use evidence for H. dulcis does not authenticate edible use of a different species or unknown stock. Likewise, restoration survival does not establish edible production. The [seed-evidence guide](japanese-raisin-tree-seed-evidence.md) remains limited to its named materials; its applicability is not broadened here.

If supplied stock cannot be matched, keep its identity unresolved and obtain identification before choosing a species-specific food-growing route. No specimen or actual garden outcome was supplied. [Source inspection boundaries](../sources/japanese-raisin-tree-research.md#regional-identity-follow-up) preserve the inspected portions and remaining work.

[^nesom-hovenia2023]: [Guy L. Nesom (2023) — The American Colubrina celtidifolia (Rhamnaceae) is a member of the Asian genus Hovenia, Phytoneuron 2023-18:1–75; published 10 July, key amended 1 November](https://www.phytoneuron.net/wp-content/uploads/2023/11/18PhytoN-Hovenia.pdf).

[^kew-hovenia-pubescens]: [Royal Botanic Gardens, Kew — Hovenia pubescens Sweet, Plants of the World Online](https://powo.science.kew.org/taxon/717563-1).

[^forru-hovenia]: [FORRU–Chiang Mai University — Hovenia dulcis Thunb. (RHAMNACEAE) – Mhon Hin; undated species page](https://www.forru.org/species/hovenia-dulcis?from=seedlings).

[^kopachon-hovenia1996]: [Siriporn Kopachon and colleagues (1996) — Forest restoration research in northern Thailand, 1. The fruits, seeds and seedlings of Hovenia dulcis Thunb. (Rhamnaceae), Natural History Bulletin of the Siam Society 44:41–52](https://cdn.forru.org/publications/files/forru-0000018-0001-en.pdf).

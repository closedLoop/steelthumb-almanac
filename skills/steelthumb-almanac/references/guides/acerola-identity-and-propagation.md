---
type: Guide
title: Acerola identity and propagation evidence
description: Distinguish cultivated acerola from similarly labeled Malpighia and check what a propagation source
  actually establishes.
status: draft
tags:
- guide
- acerola
- identity
- propagation
sources:
- id: powo-glabra
  title: Royal Botanic Gardens, Kew — Malpighia glabra L., Plants of the World Online
  resource: https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:557048-1
- id: anderson-malpighia
  title: 'W. R. Anderson, C. Anderson and C. C. Davis — Malpighiaceae: Malpighia (2006–), Uses and key'
  resource: https://malpighiaceae.org/malpigh/MalpClade/Malpighia/Malp1.html
- id: ctahr-fn49
  title: Ken Love, Robert E. Paull, Alyssa Cho and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, F_N-49
    (July 2017)
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: glabra-separate-name
    kind: descriptive
    statement: Kew accepts Malpighia glabra L. separately and lists Malpighia punicifolia L. as its synonym.
    applicability:
      conditions: POWO taxonomy inspected 2027-01-01; not authentication of a historical cultivated specimen.
    evidence:
    - source_id: powo-glabra
      relation: supports
      locator: Accepted name; Heterotypic Synonyms
  - id: nursery-name-confusion
    kind: descriptive
    statement: The Malpighiaceae reference reports confusion and misidentification of M. glabra and M. emarginata
      in nursery trade.
    applicability:
      conditions: United States horticultural trade discussed by the reference; no individual seller is assessed.
    evidence:
    - source_id: anderson-malpighia
      relation: supports
      locator: Uses, first paragraph
  - id: leaf-pattern-check
    kind: descriptive
    statement: The key contrasts usually tapered leaf tips and regular internodes in M. glabra with usually blunt
      or notched tips and alternating crowded and longer-spaced leaf pairs in M. emarginata.
    applicability:
      conditions: Typical key characters, not a guarantee for one leaf or a wild-food identification.
    evidence:
    - source_id: anderson-malpighia
      relation: supports
      locator: Uses, two-couplet species key
  - id: cuttings-general-scope
    kind: descriptive
    statement: UH-CTAHR lists acerola among fruits propagated by cuttings; its media and humidity discussion is
      general tropical-fruit guidance.
    applicability:
      conditions: F_N-49 (2017); no complete species-specific hormone, mist or transplant protocol in this passage.
    evidence:
    - source_id: ctahr-fn49
      relation: supports
      locator: Printed p. 3, Cuttings
---

# Acerola identity and propagation evidence

Start here before buying or propagating [acerola](../crops/acerola.md). An accepted botanical name, a nursery label and the identity of the delivered plant are different pieces of evidence.

<a id="glabra-separate-name"></a>
Kew treats *M. glabra* as a separate accepted species and places *M. punicifolia* L. under it.[^powo-glabra] Do not silently replace either name with *M. emarginata* in a historical publication.

<a id="nursery-name-confusion"></a>
The specialist reference flags nursery misidentification.[^anderson-malpighia] Editorial purchasing check: retain the seller’s exact name, cultivar and propagation origin. Ask for parent-stock documentation when labels conflict; a familiar common name is insufficient.

<a id="leaf-pattern-check"></a>
## Check a possible mismatch

Compare several shoots, not one leaf. The published key uses tapered tips and regularly spaced leaf pairs for *M. glabra*, versus generally blunt/notched tips and a mixture of crowded and longer-spaced pairs for *M. emarginata*.[^anderson-malpighia] If the pattern conflicts with the label, retain photographs of whole shoots and leaf tips, seek nursery or botanical identification, and postpone transferring crop-specific claims. Recheck the corrected identification against the supplied plant. This is a referral check, not a complete key to all edible or ornamental species.

<a id="cuttings-general-scope"></a>
## Check a propagation recipe before combining sources

UH-CTAHR includes acerola in its general cuttings discussion, but the passage does not supply an acerola-specific hormone dose, mist cycle or readiness test.[^ctahr-fn49] Its general paragraph cannot independently validate every setting in a different author's recipe.

The [Brazilian covered-tray mini-cutting task](../procedures/start-acerola-minicuttings.md) provides a sourced starting method, with [rooting and rootstock limits](../sources/acerola-nursery-research.md). It does not close every propagation input.

For an actual propagation attempt, first obtain a matched protocol for identified parent material: cutting maturity, leaf retention, hormone product and dose, medium, insertion, humidity delivery, rooting assessment and acclimation. Record those inputs together. Do not assemble them from unrelated species or presume a rootstock is resistant because grafting is possible.

A gardener with established nursery stock can instead use the [ground transplant task](../procedures/establish-acerola.md), subject to its site prerequisites. Full propagation and long-term crop care remain separate work; see the [source boundaries](../sources/acerola-research.md).

[^powo-glabra]: [Royal Botanic Gardens, Kew — Malpighia glabra L., Plants of the World Online](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:557048-1).
[^anderson-malpighia]: [W. R. Anderson, C. Anderson and C. C. Davis — Malpighiaceae: Malpighia (2006–), Uses and key](https://malpighiaceae.org/malpigh/MalpClade/Malpighia/Malp1.html).
[^ctahr-fn49]: [Ken Love, Robert E. Paull, Alyssa Cho and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, F_N-49 (July 2017)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf).

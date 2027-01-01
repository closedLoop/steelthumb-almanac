---
type: Guide
title: Manna wattle identity and propagation evidence
description: Taxonomic scope, sowing experiment and limitations of seed imaging.
status: draft
sources:
- id: wattle-microbotrya
  title: B.R. Maslin — WATTLE Acacia microbotrya, revised account, 2018
  resource: https://apps.lucidcentral.org/wattle/text/entities/acacia_microbotrya.htm
- id: acaciasearch-microbotrya
  title: B.R. Maslin and M.W. McDonald — AcaciaSearch, February 2004, pages 136–140
  resource: https://library.dbca.wa.gov.au/FullTextFiles/025208.pdf
- id: pigott1994-depth
  title: J.P. Pigott, P.H. Brown and M.R. Williams — Direct seeding trees on farmland
    in the Western Australian wheatbelt, CALMScience 1(2):131–158, 1994
  resource: https://library.dbca.wa.gov.au/Journals/080273/080273-01.007.pdf
- id: greening2015-xray
  title: 'Dave Collins and Anne Smith — Inside seeds: the power of X-rays, Greening
    Australia, 18 May 2015'
  resource: https://www.greeningaustralia.org.au/inside-seeds-the-power-of-x-rays/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-boundary
    kind: descriptive
    statement: WATTLE excludes A. daphnifolia but includes the variant formerly called
      A. bartleana ms within A. microbotrya.
    applicability:
      conditions: Current account differs from AcaciaSearch typical-form scope.
    evidence:
    - source_id: wattle-microbotrya
      relation: supports
      locator: Taxonomy, paragraphs on variants and A. bartleana
  - id: sowing
    kind: descriptive
    statement: In the nursery depth experiment, covered A. microbotrya seed produced
      more emergence than surface-sown seed.
    applicability:
      conditions: Lot D348; mechanically scarified seed, Narrogin nursery, two replications,
        six-week observation; light-depth labels conflict.
    evidence:
    - source_id: pigott1994-depth
      relation: supports
      locator: Printed pages 150–152; Table 14 and Figure 10
  - id: renewal
    kind: descriptive
    statement: AcaciaSearch reports common suckering but treats coppicing as likely
      rather than established.
    applicability:
      conditions: Typical form; no validated crop-renewal schedule.
    evidence:
    - source_id: acaciasearch-microbotrya
      relation: supports
      locator: Printed page 138, Biological features
  - id: seed-assessment
    kind: descriptive
    statement: Greening Australia notes that seed X-rays cannot determine dormancy
      or detect an impermeable coat preventing germination.
    applicability:
      conditions: Article includes A. microbotrya; imaging is not a germination outcome.
    evidence:
    - source_id: greening2015-xray
      relation: supports
      locator: Discussion of X-ray limitations
---

# Manna wattle identity and propagation evidence

<a id="identity-boundary"></a>WATTLE separates *A. daphnifolia* and retains the variant called *A. bartleana* ms within *A. microbotrya*.[^wattle-microbotrya] AcaciaSearch instead assesses a narrower typical form.[^acaciasearch-microbotrya] Record each source's concept before transferring advice to nursery stock.

<a id="sowing"></a>Covered seed outperformed surface sowing in a Narrogin nursery experiment.[^pigott1994-depth] The study used mechanically scarified lot D348, two replications and six weeks of seedling counts. Its methods label light cover 2–5 mm, while Figure 10 labels it 1–2 mm. No precise light-cover recommendation is adopted. This historical experiment does not establish an optimum for every provenance or a complete home nursery method.

<a id="renewal"></a>AcaciaSearch reports suckering; coppicing is only considered likely.[^acaciasearch-microbotrya] Obtain crop-specific management evidence before choosing a renewal cycle.

## Investigate poor emergence

<a id="seed-assessment"></a>X-ray assessment does not resolve dormancy or whether an impermeable coat prevents germination.[^greening2015-xray] A seed image alone cannot close the emergence question.

Proposed investigation: retain identity, lot, storage, treatment, sowing and observation records; ask the nursery to distinguish seed quality, treatment and growing conditions. Record any later test and outcome separately. These are investigation steps, not a tested rescue procedure. Establish scarification technique, sowing medium, environmental settings and transfer endpoints before beginning a nursery batch.

[Crop hub](../crops/manna-wattle.md) · [source ledger](../sources/manna-wattle-research.md).

[^wattle-microbotrya]: [B.R. Maslin — WATTLE Acacia microbotrya, revised account, 2018](https://apps.lucidcentral.org/wattle/text/entities/acacia_microbotrya.htm).

[^acaciasearch-microbotrya]: [B.R. Maslin and M.W. McDonald — AcaciaSearch, February 2004, pages 136–140](https://library.dbca.wa.gov.au/FullTextFiles/025208.pdf).

[^pigott1994-depth]: [J.P. Pigott, P.H. Brown and M.R. Williams — Direct seeding trees on farmland in the Western Australian wheatbelt, CALMScience 1(2):131–158, 1994](https://library.dbca.wa.gov.au/Journals/080273/080273-01.007.pdf).

[^greening2015-xray]: [Dave Collins and Anne Smith — Inside seeds: the power of X-rays, Greening Australia, 18 May 2015](https://www.greeningaustralia.org.au/inside-seeds-the-power-of-x-rays/).

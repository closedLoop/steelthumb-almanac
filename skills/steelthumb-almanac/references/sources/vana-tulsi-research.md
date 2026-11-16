---
type: Source
title: 'Research Dossier — Vana Tulsi (Ocimum gratissimum)'
description: Botanical, agronomic, chemical, and extension sources grounding perennial woody clove basil (Ocimum gratissimum) and clarifying Indian/Western "Ram/Rama" trade naming.
status: draft
sources:
  - id: grin_gratissimum
    title: 'USDA ARS GRIN-Global — Ocimum gratissimum L.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25483'
  - id: icraf_vana
    title: 'CIFOR-ICRAF Agroforestree Database 4.0 — Ocimum gratissimum (Orwa et al. 2009)'
    resource: 'https://apps.worldagroforestry.org/treedb/AFTPDFS/Ocimum_gratissimum.PDF'
  - id: rhs_gratissimum
    title: 'RHS — Ocimum gratissimum Plant Details'
    resource: 'https://www.rhs.org.uk/plants/122358/ocimum-gratissimum/details'
  - id: nparks_gardenwise
    title: 'NParks Gardenwise Vol. 51 (Aug 2018) — Wilson Wong: Basil Basics (pp. 32–33)'
    resource: 'https://www.nparks.gov.sg/sbg/research/publications/-/media/sbg/gardenwise/gw_pdf_2010-2019/gw_2018_vol_51_08aug.pdf'
  - id: strictly_vana
    title: 'Strictly Medicinal Seeds — Tulsi, Vana (Ocimum gratissimum) Organic'
    resource: 'https://strictlymedicinalseeds.com/product/tulsi-vana-ocimum-gratissimum-seeds-organic/'
  - id: strictly_blog
    title: 'Strictly Medicinal Seeds — Tulsi / Holy Basil Type Comparisons'
    resource: 'https://blog.strictlymedicinalseeds.com/tulsi-holy-basil-type-comparisons/'
  - id: ut_sp810c
    title: 'UT Extension SP 810-C — Producing Basils in Tennessee'
    resource: 'https://solutions.tennessee.edu/?view_pub_pdf=2284'
  - id: uw_pddc
    title: 'UW-Madison PDDC — Basil Downy Mildew (D0015)'
    resource: 'https://hort.extension.wisc.edu/articles/basil-downy-mildew/'
  - id: rutgers_bdm
    title: 'Rutgers Plant & Pest Advisory — Controlling Basil Downy Mildew in the Greenhouse'
    resource: 'https://plant-pest-advisory.rutgers.edu/controlling-basil-downy-mildew-in-the-greenhouse/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: source-vana-naming-divergence
      kind: descriptive
      statement: 'CIFOR-ICRAF and Singapore Botanic Gardens document that Ocimum gratissimum is called "ram tulsi" in parts of India and Southeast Asia, conflicting with North American seed trade convention where Rama tulsi denotes green O. tenuiflorum.'
      evidence:
        - source_id: icraf_vana
          relation: supports
        - source_id: nparks_gardenwise
          relation: supports
        - source_id: strictly_blog
          relation: qualifies
    - id: source-vana-pinch-vs-sweet-basil
      kind: descriptive
      statement: 'Grower guidance for Vana tulsi diverges from standard O. basilicum and O. × africanum: Richo Cech recommends refraining from continuous early pinching on O. gratissimum because it slows already late autumn bloom and unpinched bushes remain leafier.'
      evidence:
        - source_id: strictly_vana
          relation: supports
        - source_id: ut_sp810c
          relation: contradicts
---

This dossier logs verified primary sources consulted for [Vana tulsi](../crops/vana-tulsi.md), [Establish Vana Tulsi](../procedures/establish-vana-tulsi.md), and [Harvest and Overwinter Vana Tulsi](../procedures/harvest-and-overwinter-vana-tulsi.md).

## Source Reconciliation Notes

<a id="source-vana-naming-divergence"></a>
USDA GRIN, RHS, CIFOR-ICRAF Agroforestree Database 4.0, and Singapore Botanic Gardens (*Gardenwise* Vol. 51) anchor *Ocimum gratissimum* cleanly as a distinct woody shrubby species (incorporating older segregates *O. suave* and *O. viride*) apart from *O. tenuiflorum* and *O. × africanum*[^grin_gratissimum][^rhs_gratissimum][^icraf_vana][^nparks_gardenwise]. Crucial regional naming nuance emerges across sources: ICRAF and Wilson Wong note South/Southeast Asian usage of `"ram tulsi"` for *O. gratissimum*, whereas North American seed catalogs (Strictly Medicinal, Johnny's) reserve `"Rama tulsi"` for green *O. tenuiflorum* (see [Holy basil](../crops/holy-basil.md)) and use `"Vana tulsi"` for eugenol-chemotype *O. gratissimum*[^icraf_vana][^nparks_gardenwise][^strictly_blog]. Meanwhile, Richo Cech cautions growers against packets of lemon basil (*O. × citriodorum*) misidentified in the herb trade as Vana[^strictly_blog].

<a id="source-vana-pinch-vs-sweet-basil"></a>
Generic basil extension manuals (e.g., UT Extension SP 810-C) recommend aggressive early tip-pinching at `15–20 cm` to force compact bushiness on annual sweet/temperate basils[^ut_sp810c], whereas Strictly Medicinal's grower trial experience with *O. gratissimum* specifically advises against habitual early pinching when raising woody Vana for maximum leaf and seed development in temperate summers[^strictly_vana]. Similarly, downy mildew guidance from UW-Madison PDDC and Rutgers greenhouse trials is retained solely for quarantine and wet-foliage prevention when overwintering *O. gratissimum* alongside susceptible basils, since formal *Peronospora belbahrii* disease screening on *O. gratissimum* from peer-reviewed pathology journals (behind publisher 403 paywalls) could not be directly inspected here[^uw_pddc][^rutgers_bdm].

## Remaining Knowledge Gaps

- **Exact lower chilling/frost threshold and Zone 8–9 root-mulch survivorship:** Missing controlled temperature-response assays establishing root-crown survival below `0–5°C` -> Zone 8–9 growers rely only on unverified grower anecdotes of heavy winter mulch vs indoor potting -> locate multi-site temperate perennial overwintering trials on *O. gratissimum*.
- **Optimal soil pH range and fertilizer rate in temperate gardens:** Missing species-specific *O. gratissimum* soil-pH and NPK curve data -> growers currently inherit Wilson Wong's general "slightly acidic" basil mix guidance -> inspect open-access Indian/West African agronomy trials (e.g., CIMAP or NIFOR *O. gratissimum* field pH/fertility series).
- **Direct open-access downy mildew lesion/sporulation data:** PubMed/APS *O. gratissimum* *Peronospora belbahrii* resistance papers returned HTTP 203/403 during automated inspection -> resistance claim is treated conservatively as unverified-beyond-secondary-summary and quarantine procedures remain active -> inspect open-access *Phytopathology* / HortScience PDF directly.

---
[^grin_gratissimum]: [USDA ARS GRIN-Global — *Ocimum gratissimum* L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25483)
[^icraf_vana]: [CIFOR-ICRAF Agroforestree Database 4.0 — *Ocimum gratissimum* PDF](https://apps.worldagroforestry.org/treedb/AFTPDFS/Ocimum_gratissimum.PDF)
[^rhs_gratissimum]: [RHS — *Ocimum gratissimum* Plant Details](https://www.rhs.org.uk/plants/122358/ocimum-gratissimum/details)
[^nparks_gardenwise]: [NParks *Gardenwise* Vol. 51 (Aug 2018) — Wilson Wong: Basil Basics (pp. 32–33)](https://www.nparks.gov.sg/sbg/research/publications/-/media/sbg/gardenwise/gw_pdf_2010-2019/gw_2018_vol_51_08aug.pdf)
[^strictly_vana]: [Strictly Medicinal Seeds — Tulsi, Vana (*Ocimum gratissimum*)](https://strictlymedicinalseeds.com/product/tulsi-vana-ocimum-gratissimum-seeds-organic/)
[^strictly_blog]: [Strictly Medicinal Seeds — Tulsi / Holy Basil Type Comparisons](https://blog.strictlymedicinalseeds.com/tulsi-holy-basil-type-comparisons/)
[^ut_sp810c]: [UT Extension SP 810-C — Producing Basils in Tennessee](https://solutions.tennessee.edu/?view_pub_pdf=2284)
[^uw_pddc]: [UW-Madison PDDC — Basil Downy Mildew (D0015)](https://hort.extension.wisc.edu/articles/basil-downy-mildew/)
[^rutgers_bdm]: [Rutgers Plant & Pest Advisory — Controlling Basil Downy Mildew in the Greenhouse](https://plant-pest-advisory.rutgers.edu/controlling-basil-downy-mildew-in-the-greenhouse/)

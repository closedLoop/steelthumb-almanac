---
type: Crop
title: 'Vana Tulsi (Ocimum gratissimum)'
description: Tall, woody, frost-tender perennial clove basil rich in eugenol, distinct from O. tenuiflorum and O. × africanum and suited to long warm seasons or indoor container overwintering.
status: draft
sources:
  - id: grin_gratissimum
    title: 'USDA ARS GRIN-Global — Ocimum gratissimum L. Taxon Detail'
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
  - id: uw_pddc
    title: 'UW-Madison Plant Disease Diagnostics Clinic — Basil Downy Mildew (D0015)'
    resource: 'https://hort.extension.wisc.edu/articles/basil-downy-mildew/'
  - id: rutgers_bdm
    title: 'Rutgers Plant & Pest Advisory — Controlling Basil Downy Mildew in the Greenhouse'
    resource: 'https://plant-pest-advisory.rutgers.edu/controlling-basil-downy-mildew-in-the-greenhouse/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: herb-spice-flower
  claims:
    - id: vana-taxon-woody
      kind: descriptive
      statement: 'Vana tulsi (Ocimum gratissimum L.; African, tree, or clove basil) is a distinct tropical perennial subshrub growing 1–3 m tall with peeling woody basal stems, broader pubescent leaves, and larger crowns than O. tenuiflorum or O. × africanum.'
      quantity:
        property: mature_plant_height
        unit: m
        min: 1.0
        max: 3.0
      evidence:
        - source_id: grin_gratissimum
          relation: supports
        - source_id: icraf_vana
          relation: supports
        - source_id: rhs_gratissimum
          relation: supports
        - source_id: nparks_gardenwise
          relation: supports
        - source_id: strictly_vana
          relation: qualifies
    - id: vana-eugenol-chemotype
      kind: descriptive
      statement: 'Culinary and tea Vana tulsi lines are high-eugenol clove chemotypes, measuring 8.89 mg/g dry eugenol and 3.51 mg/g rosmarinic acid in Strictly Medicinal assays (and 40–95% eugenol within 0.8–1.2% fresh essential oil across ICRAF eugenol accessions), though thymol, citral, and geraniol wild chemotypes also exist in the species.'
      quantity:
        property: dry_leaf_eugenol
        unit: mg/g
        value: 8.89
      evidence:
        - source_id: strictly_blog
          relation: supports
        - source_id: icraf_vana
          relation: qualifies
        - source_id: nparks_gardenwise
          relation: supports
    - id: vana-long-season-flowering
      kind: descriptive
      statement: 'Ocimum gratissimum exhibits delayed flowering and seed set relative to sweet or temperate basils, initiating bloom at roughly 136–195 days and maturing seed near 259 days in ICRAF records, which often prevents outdoor seed ripening before northern autumn frosts.'
      quantity:
        property: days_to_flowering
        unit: d
        min: 136
        max: 195
      evidence:
        - source_id: icraf_vana
          relation: supports
        - source_id: strictly_vana
          relation: supports
    - id: vana-diagnostics-pests
      kind: descriptive
      statement: 'Under container or warm-climate culture, scout Vana tulsi for indoor/dry-air sap feeders (aphids, mealybugs, spider mites) and leaf-rolling caterpillars, alongside root rot in poorly drained cold soil and latent Peronospora belbahrii downy mildew when overwintered alongside susceptible basils.'
      evidence:
        - source_id: nparks_gardenwise
          relation: supports
        - source_id: rutgers_bdm
          relation: qualifies
        - source_id: uw_pddc
          relation: qualifies
---

**Vana tulsi** (*Ocimum gratissimum* L.) is a woody-stemmed, frost-tender perennial subshrub known as clove basil, African basil, or tree basil, valued for intensely clove-spiced tea foliage and multi-year indoor or tropical persistence.

## Botanical Distinction and Trade Naming

<a id="vana-taxon-woody"></a>
USDA GRIN and CIFOR-ICRAF place *Ocimum gratissimum* L. in a tall polymorphic perennial species native across tropical Africa and Asia (`1–3 m` tall with `1–1.5 m` spread in RHS trials; typically reaching `1.2–1.5 m` / `4–5 ft` in single temperate summers), with peeling woody lower stems and broad, slightly hairy elliptical-ovate leaves[^grin_gratissimum][^icraf_vana][^rhs_gratissimum][^nparks_gardenwise][^strictly_vana]. Keep *O. gratissimum* strictly separate from smaller sacred holy basil *Ocimum tenuiflorum* (Rama and Krishna tulsi) in [Holy basil](../crops/holy-basil.md) and compact annual [Kapoor / Temperate tulsi](../crops/kapoor-temperate-tulsi.md) (*O. × africanum*)[^icraf_vana][^strictly_blog]. Watch for two common trade confusions: ICRAF and NParks note *O. gratissimum* is sometimes called *"ram tulsi"* in India/Southeast Asia whereas Western seed houses use Rama tulsi for green *O. tenuiflorum*, and Richo Cech cautions growers not to accept mislabeled lemon basil (*O. × citriodorum*) packets sold as Vana[^icraf_vana][^nparks_gardenwise][^strictly_blog].

<a id="vana-eugenol-chemotype"></a>
Analytical dry-leaf comparisons underscore why Vana tastes utterly distinct from Kapoor tulsi: Strictly Medicinal's *O. gratissimum* tested at `8.89 mg/g` eugenol (nearly twelvefold higher than Temperate *O. × africanum*'s `0.74 mg/g`) and `3.51 mg/g` rosmarinic acid[^strictly_blog]. ICRAF notes `0.8–1.2%` fresh aboveground essential oil containing `40–95%` eugenol in clove-type lines, though at least six species chemotypes exist worldwide (eugenol, thymol, citral, ethyl cinnamate, geraniol, linalool)—verifying culinary Vana seed provenance prevents accidentally growing bitter medicinal thymol ecotypes[^icraf_vana].

## Quick Reference

| Topic | Operational Summary | Authoritative Claim / Guide |
| --- | --- | --- |
| **Material** | True eugenol-chemotype *O. gratissimum* seed or leafy stem cuttings; do not confuse with *O. tenuiflorum* (`holy-basil.md`) or lemon basil. | [`#vana-taxon-woody`](#vana-taxon-woody), [`#vana-eugenol-chemotype`](#vana-eugenol-chemotype) |
| **Site, Soil & pH** | Full sun (`>= 6 hr`) in fertile, friable, sharply drained, slightly acidic to moist soil; never waterlogged; frost-tender (hardy perennial Zones `10–12`). | [Establish Vana Tulsi](../procedures/establish-vana-tulsi.md) |
| **Planting & Spacing** | Light-dependent surface sow indoors early or root water stem cuttings (`~1 wk`); transplant frost-free `40–90 cm` (`16–36 in`) apart. | [Establish Vana Tulsi](../procedures/establish-vana-tulsi.md) |
| **Care & Training** | Build woody structural framework without aggressive early pinching in short summers; avoid wet feet. | [Establish Vana Tulsi](../procedures/establish-vana-tulsi.md) |
| **Diagnostics / Investigate** | Inspect leaf undersides/joints indoors for aphids, mealybugs, and spider mites (wash, castile soap, or neem), hand-pick leaf-roller caterpillars, and quarantine overwintered plants for latent downy mildew. | [`#vana-diagnostics-pests`](#vana-diagnostics-pests) |
| **Harvest & Overwintering** | Take selective leaf/shoot cuts (`2–5 cuts/yr` in perennial tropical stands); pot `>= 4 L` (`1 gal`) stock before frost onto a bright sunny windowsill for winter survival. | [Harvest & Overwinter Vana Tulsi](../procedures/harvest-and-overwinter-vana-tulsi.md) |
| **Safety & Lookalikes** | High-eugenol essential oil yields concentrated clove flavor (`1–2` leaves go far in stir-fries or tea); verify source chemotype vs thymol-heavy wild selections. | [`#vana-eugenol-chemotype`](#vana-eugenol-chemotype) |
| **Sources & Gaps** | 8 verified sources across GRIN, CIFOR-ICRAF, NParks, RHS, Strictly Medicinal, and UW/Rutgers extensions; cold minima and soil pH bounds flagged as gaps. | [Research Dossier](../sources/vana-tulsi-research.md) |

## Phenology and Pest Diagnostics

<a id="vana-long-season-flowering"></a>
Unlike fast-bolting *O. × africanum*, Vana tulsi stays vegetative much longer: ICRAF phenology records report `136–195 days` to flowering and `~259 days` to mature seed with notably poorer seed set than sweet basil[^icraf_vana]. In cool-temperate regions, field-sown Vana routinely yields abundant summer leaves yet drops no ripe seed before autumn frost unless overwintered indoors or sited in long frost-free seasons[^strictly_vana].

<a id="vana-diagnostics-pests"></a>
Wilson Wong (NParks *Gardenwise*) highlights that suboptimal air circulation, low indoor humidity, or heavy nitrogen feeding triggers sap-sucking pests (aphids, mealybugs, spider mites—rinse off small colonies with clean water or prune and apply dilute castile soap, neem oil, or summer oil) alongside leaf-rolling caterpillars (remove rolled leaves manually)[^nparks_gardenwise]. When moving field plants indoors for winter, check cautiously for overwintering *Peronospora belbahrii* inoculum (`5–10 day` latent asymptomatic phase) so infected summer foliage does not contaminate indoor herb windowsills[^rutgers_bdm][^uw_pddc].

---
[^grin_gratissimum]: [USDA ARS GRIN-Global — *Ocimum gratissimum* L. Taxon Detail](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25483)
[^icraf_vana]: [CIFOR-ICRAF Agroforestree Database 4.0 — *Ocimum gratissimum* PDF](https://apps.worldagroforestry.org/treedb/AFTPDFS/Ocimum_gratissimum.PDF)
[^rhs_gratissimum]: [RHS — *Ocimum gratissimum* Plant Details](https://www.rhs.org.uk/plants/122358/ocimum-gratissimum/details)
[^nparks_gardenwise]: [NParks *Gardenwise* Vol. 51 (Aug 2018) — Wilson Wong: Basil Basics (pp. 32–33)](https://www.nparks.gov.sg/sbg/research/publications/-/media/sbg/gardenwise/gw_pdf_2010-2019/gw_2018_vol_51_08aug.pdf)
[^strictly_vana]: [Strictly Medicinal Seeds — Tulsi, Vana (*Ocimum gratissimum*)](https://strictlymedicinalseeds.com/product/tulsi-vana-ocimum-gratissimum-seeds-organic/)
[^strictly_blog]: [Strictly Medicinal Seeds — Tulsi / Holy Basil Type Comparisons](https://blog.strictlymedicinalseeds.com/tulsi-holy-basil-type-comparisons/)
[^uw_pddc]: [UW-Madison PDDC — Basil Downy Mildew (D0015)](https://hort.extension.wisc.edu/articles/basil-downy-mildew/)
[^rutgers_bdm]: [Rutgers Plant & Pest Advisory — Controlling Basil Downy Mildew in the Greenhouse](https://plant-pest-advisory.rutgers.edu/controlling-basil-downy-mildew-in-the-greenhouse/)

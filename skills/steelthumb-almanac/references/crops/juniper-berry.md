---
type: Crop
title: Common Juniper (Juniperus communis)
description: 'Dioecious evergreen conifer producing aromatic seed cones (galbuli) over a 2–3 year ripening cycle; strict exclusion of toxic ornamental Savin juniper (Juniperus sabina) and therapeutic renal/pregnancy dosing bounds.'
status: draft
sources:
- id: grin-juniper
  title: 'Juniperus communis L. (Taxon Detail 20821) — USDA-ARS GRIN-Global'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=20821
- id: ncsu-juniper-communis
  title: Juniperus communis var. communis (Common Juniper) — NC State Extension Gardener Plant Toolbox
  resource: https://plants.ces.ncsu.edu/plants/juniperus-communis-var-communis/
- id: rhs-juniper-communis
  title: 'Juniperus communis (common juniper) — Royal Horticultural Society'
  resource: https://www.rhs.org.uk/plants/9557/juniperus-communis/details
- id: usfs-feis-juncom
  title: 'Juniperus communis (Common Juniper) — USDA Forest Service Fire Effects Information System (FEIS)'
  resource: https://research.fs.usda.gov/feis/species-reviews/juncom
- id: psu-juniper-diseases
  title: Juniper Diseases — Penn State Extension
  resource: https://extension.psu.edu/juniper-diseases
- id: umn-cedar-apple-rust
  title: Cedar-Apple Rust — University of Minnesota Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/yard-and-garden-problems/cedar-apple-rust
- id: ema-juniper-monograph
  title: 'European Union Herbal Monograph on Juniperus communis L., galbulus (pseudo-fructus) — EMA/HMPC/241320/2021 Rev. 1'
  resource: https://www.ema.europa.eu/en/documents/herbal-monograph/final-european-union-herbal-monograph-juniperus-communis-l-pseudo-fructus-galbulus-revision-1_en.pdf
- id: ema-juniper-ar
  title: 'Final Assessment Report on Juniperus communis L., galbulus (pseudo-fructus) — EMA/HMPC/241319/2021 Rev. 1'
  resource: https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-juniperus-communis-l-pseudo-fructus-galbulus-revision-1_en.pdf
- id: ncsu-juniper-sabina
  title: "Juniperus sabina 'Skandia' — NC State Extension Gardener Plant Toolbox"
  resource: https://plants.ces.ncsu.edu/plants/juniperus-sabina-skandia/
- id: pmc11676215-sabina
  title: 'Phytochemistry, Pharmacology, and Traditional Medicine Applications of Juniperus sabina L.: A Comprehensive Overview (Pan et al., 2024)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11676215/
- id: pmc8952110-juniper
  title: 'Zimbro (Juniperus communis L.) as a Promising Source of Bioactive Compounds and Biomedical Activities: A Review on Recent Trends (Gonçalves et al., 2022)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8952110/
- id: cfr-182-20
  title: '21 CFR 182.20: Essential Oils, Oleoresins, and Natural Extractives (GRAS) — US FDA / eCFR'
  resource: https://www.law.cornell.edu/cfr/text/21/182.20
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: taxonomy-and-dioecious-habit
    kind: descriptive
    statement: 'Juniperus communis L. (Cupressaceae, section Juniperus) is a circumboreal dioecious evergreen shrub or small tree (up to 4–8 m tall and 2.5–4 m wide in upright wild forms, down to prostrate alpina selections) bearing exclusively needle-like (acicular) leaves in whorls of three and separate male pollen shrubs vs. female seed-cone shrubs.'
    evidence:
    - source_id: grin-juniper
      relation: supports
      locator: Juniperus communis L. accepted taxon and varieties
    - source_id: ncsu-juniper-communis
      relation: supports
      locator: Needle whorls (3 per whorl) and dioecious cone biology
    - source_id: rhs-juniper-communis
      relation: supports
      locator: Max height 4–8 m and spread 2.5–4 m
    - source_id: pmc8952110-juniper
      relation: supports
      locator: Section Juniperus acicular leaves vs Section Sabina
  - id: biennial-triennial-cone-ripening
    kind: descriptive
    statement: 'Female Juniperus communis seed cones (galbuli, botanically coalesced cones rather than true angiosperm berries) emerge green in Year 1 and require 2 to 3 growing seasons to mature into waxy blue-black cones containing 2–3 seeds and meeting the Ph. Eur. >=10 mL/kg essential-oil benchmark.'
    quantity:
      property: cone_maturation_years
      unit: yr
      min: 2
      max: 3
      basis: 'Fleshy seed cones ripen from green to waxy dark blue-black in the 2nd or 3rd year after pollination'
    evidence:
    - source_id: ncsu-juniper-communis
      relation: supports
      locator: Fruit description (2nd or 3rd year ripening, 2–3 seeds)
    - source_id: usfs-feis-juncom
      relation: supports
      locator: Seed cone ripening cycle and double dormancy
    - source_id: ema-juniper-ar
      relation: supports
      locator: Ph. Eur. >=10 mL/kg essential oil quality standard
  - id: toxic-juniperus-sabina-exclusion
    kind: recommendation
    statement: 'Never harvest or substitute ornamental or wild Juniperus sabina (Savin juniper, section Sabina) for common juniper: mature J. sabina develops opposite decussate rhombic scale leaves (1–2.5 mm with abaxial gland), disagreeable crushed odor, and irregularly globose 5–8 mm dark cones rich in abortifacient sabinyl acetate and cytotoxic podophyllotoxin, whereas culinary J. communis always bears prickly acicular needles in whorls of 3.'
    evidence:
    - source_id: ncsu-juniper-sabina
      relation: supports
      locator: Juniperus sabina toxicity and landscape identification
    - source_id: pmc11676215-sabina
      relation: supports
      locator: Section 2 morphology (opposite rhombic scale leaves) and abortifacient folk warnings
    - source_id: pmc8952110-juniper
      relation: supports
      locator: Section Juniperus (acicular whorled needles) vs Section Sabina (scale leaves)
  - id: site-drainage-and-blight-diagnostics
    kind: descriptive
    statement: 'Common juniper succeeds across acid (<6.0) to alkaline (>8.0) sandy, loamy, or clay soils in full sun to light woodland when sharply drained (Zones 2/3–6/9 depending on provenance, poor south of Zone 6); waterlogging invites Phytophthora root rot, while foliage yellowing/browning separates Cercospora blight (progressing outward from oldest inner/lower needles), Kabatina/Phomopsis twig dieback (shoot tips), and spring orange gelatinous Gymnosporangium rust galls.'
    evidence:
    - source_id: ncsu-juniper-communis
      relation: supports
      locator: Soil texture, broad pH range, full sun, and southern heat limit
    - source_id: psu-juniper-diseases
      relation: supports
      locator: Differential diagnosis of Cercospora, Kabatina, Phomopsis, and Phytophthora
    - source_id: umn-cedar-apple-rust
      relation: supports
      locator: Gymnosporangium brown galls and spring orange spore horns
  - id: culinary-gras-and-therapeutic-bounds
    kind: recommendation
    statement: 'Juniperus communis berries and essential oil/extractives are US FDA GRAS for culinary flavoring (21 CFR 182.20), but traditional medicinal infusions (EMA 2.0–2.5 g comminuted cones, up to 2.5–10 g/day) are restricted to a 2-week maximum and contraindicated in under-18s, pregnancy, lactation, reduced-fluid disorders, and severe infectious renal disease; note that Schilcher & Heil (1994) dispute older nephritis attributions to berry terpinen-4-ol oil, whereas NCSU also flags volatile/thujone caution on excess ingestion.'
    evidence:
    - source_id: cfr-182-20
      relation: supports
      locator: Juniper (berries) Juniperus communis L. GRAS entry
    - source_id: ema-juniper-monograph
      relation: supports
      locator: Sections 4.2–4.6 Posology, 2-week cap, pregnancy, and severe renal exclusions
    - source_id: ema-juniper-ar
      relation: supports
      locator: Section 3.3 and Schilcher & Heil (1994) renal oil reassessment
    - source_id: ncsu-juniper-communis
      relation: supports
      locator: Poisonous-to-humans large-dose GI/renal caution
---

# Common Juniper (*Juniperus communis*)

*Juniperus communis* L. is a slow-growing, circumboreal dioecious conifer in Cupressaceae valued across European and North American cuisine, bitters, and distilled spirits (*gin*, *borovička*, *aquavit*) for its resinous pine-citrus mature female seed cones (*galbuli*)[^grin-juniper][^pmc8952110-juniper].

## Quick reference

| Dimension | Guidance |
| :--- | :--- |
| **Material** | Verified *Juniperus communis* (section *Juniperus*) nursery clones with **known female (cone-bearing) + male pollinizer** ratio; foliage strictly **acicular (prickly needles) in whorls of 3** on all mature shoots (`4–8 m` tall, `2.5–4 m` wide for typical var. *communis*; dwarf/prostrate varieties smaller)[^ncsu-juniper-communis][^rhs-juniper-communis][^pmc8952110-juniper]. |
| **Site / Soil / pH** | Full sun (`>=6 h`) to light partial shade in sharply drained sandy, gravelly, loamy, or well-structured clay soil across broad pH (`<6.0` acid to `>8.0` alkaline); intolerant of poorly drained standing water and performs poorly in humid southern heat south of `USDA Zone 6`[^ncsu-juniper-communis][^psu-juniper-diseases]. |
| **Planting / Spacing** | Plant bare-root/container nursery stock in early spring or autumn (avoid seed-starting without multi-season cold-warm stratification); include **at least 1 male pollinizer** nearby for wind pollination of female shrubs and allow `1.5–3 m+` spacing for upright forms[^ncsu-juniper-communis][^rhs-juniper-communis][^usfs-feis-juncom]. |
| **Care / Pruning / Fire** | Establish with supplemental watering in Year 1 only; once rooted, mature plants are drought-tolerant and need minimal fertilizer or pruning (never hard-cut back into leafless old woody interior); exclude fire due to thin bark and resinous flammable foliage[^ncsu-juniper-communis][^usfs-feis-juncom]. |
| **Diagnostics / Investigate** | **Branch tips dying back uniformly:** check *Kabatina* (early spring grey lesions) vs *Phomopsis* (summer tip blight). **Oldest inner/lower needles purpling/browning outward:** check *Cercospora* needle blight. **Brown corky galls erupting bright orange gelatinous horns in wet spring:** *Gymnosporangium* (cedar-apple/hawthorn) rust near *Malus*/*Crataegus*. **Uniform dulling + root collapse in wet soil:** *Phytophthora* root rot[^psu-juniper-diseases][^umn-cedar-apple-rust]. |
| **Harvest & Postharvest** | Hand-harvest or beat drop-tarps exclusively for **fully ripened 2nd–3rd-year blue-black waxy cones** (`~10–12 mm`, Ph. Eur. `>=10 mL/kg` volatile oil), leaving **Year-1 green cones** intact on the branch for future crops; dry cool and store whole, crushing/grinding only just before maceration or cooking[^ncsu-juniper-communis][^ema-juniper-ar][^pmc8952110-juniper]. |
| **Safety / Toxins / Lookalikes** | **STRICTLY EXCLUDE *Juniperus sabina* (Savin juniper):** opposite scale leaves on mature wood, foul odor, `5–8 mm` dark cones, abortifacient `sabinyl acetate` & cytotoxic `podophyllotoxin`. Keep within culinary spice levels (`21 CFR 182.20`); EMA medicinal limits (`2–2.5 g` tea, max `2 wks`) exclude `<18 yr`, pregnancy, lactation, and severe renal disease[^ncsu-juniper-sabina][^pmc11676215-sabina][^cfr-182-20][^ema-juniper-monograph]. |
| **Sources / Gaps** | High confidence in botany, rust/blight diagnostics, and EMA/FDA regulatory limits; cultivar-level yield curves (kg/bush by age) and exact orchard fertilization trials for commercial berry production remain key gaps. |

## Botanical verification and cycle

<a id="taxonomy-and-dioecious-habit"></a>*Juniperus communis* belongs to Cupressaceae section *Juniperus* (`Oxycedrus`) and is easily separated from scale-leaved ornamental cypresses and junipers because every shoot—juvenile and adult alike—carries spreading, awl-shaped (`acicular`), often white-banded prickly needles arranged strictly **3 at a whorl**[^grin-juniper][^ncsu-juniper-communis][^pmc8952110-juniper]. Because plants are **dioecious** (bearing yellow spring pollen cones on male individuals and tiny green ovulate cones on separate female individuals), solitary ornamental plantings of all-male or all-female cultivars produce zero cones without a wind-pollinated partner within neighborhood range[^ncsu-juniper-communis][^rhs-juniper-communis].

<a id="biennial-triennial-cone-ripening"></a>What is called a "juniper berry" is botanically a **galbulus**—a fleshy, fused seed cone containing `2–3` hard, bitter seeds inside resin-rich pulp[^ncsu-juniper-communis][^pmc8952110-juniper]. Cones require **2 to 3 years** on the shrub to transition from tiny first-year green globes (`Year 1`) through pale blue-green (`Year 2`) to frosted blue-black maturity (`Year 2–3` autumn), so healthy female bushes simultaneously carry two or three overlapping age cohorts of cones on different wood ages[^ncsu-juniper-communis][^usfs-feis-juncom]. Pharmacopeial-grade dried cone berries comply with Ph. Eur. specifications (`>=10 mL/kg` essential oil dominated by monoterpene hydrocarbons such as `alpha-pinene`, `myrcene`, and `sabinene`, with lesser `terpinen-4-ol`)[^ema-juniper-ar][^pmc8952110-juniper].

## Fatal lookalike exclusion: *Juniperus sabina* (Savin juniper)

<a id="toxic-juniperus-sabina-exclusion"></a>Ornamental prostrate and spreading landscape junipers commonly belong to section *Sabina*—especially ***Juniperus sabina*** (Savin juniper), widely planted as groundcover cultivars such as `'Skandia'` or `'Tamariscifolia'`[^ncsu-juniper-sabina][^pmc8952110-juniper]. Never forage or kitchen-harvest cones from unknown ornamental junipers:
- **Leaf check on mature wood:** Culinary *J. communis* has **prickly needles in whorls of 3** throughout the canopy; *J. sabina* bears needle-like leaves mostly on juvenile shoots while adult branchlets (`0.8–1 mm` thick) carry **opposite, decussate, rhombic scale-like leaves** (`1–2.5 mm`) with a conspicuous elliptic dorsal oil gland[^ncsu-juniper-communis][^pmc11676215-sabina][^pmc8952110-juniper].
- **Odor and cone check:** Crushed *J. sabina* foliage emits a harsh, disagreeable odor, and its `5–8 mm` irregularly globose dark cones and foliage carry **abortifacient `sabinyl acetate`** and **cytotoxic `podophyllotoxin` lignans**, causing severe gastrointestinal, uterine, kidney, and systemic poisoning[^ncsu-juniper-sabina][^pmc11676215-sabina].

## Site tolerances and disease differentiation

<a id="site-drainage-and-blight-diagnostics"></a>Adapted to thin stony slopes, chalk downs, and acidic heaths alike, *J. communis* tolerates strongly acidic (`pH <6.0`) to alkaline (`>8.0`) soils provided excess water drains away freely; heat-and-humidity stress limits persistence south of `USDA Zone 6`[^ncsu-juniper-communis]. Extension pathology diagnostics distinguish four visually similar decline syndromes:
1. **Standing water / soggy clay dieback:** Suspect *Phytophthora* root rot—remediate drainage before replanting[^psu-juniper-diseases].
2. **Outer shoot tips browning:** Separate *Kabatina* tip blight (symptoms erupt in **early spring** with grey lesions and black fruiting bodies at the dead/live bark margin) from *Phomopsis* tip blight (targets young summer flush)[^psu-juniper-diseases].
3. **Inner/lower oldest needles purpling and dropping outward:** Suspect *Cercospora* needle blight rather than drought stress[^psu-juniper-diseases].
4. **Corky brown galls blooming into orange gelatinous horns in wet springs:** *Gymnosporangium* (cedar-apple or cedar-hawthorn) rust alternating with nearby *Malus* or *Crataegus* hosts—manage air movement and host separation rather than confusing galls with cones[^umn-cedar-apple-rust].

## Culinary status, medicinal limits, and toxicology nuance

<a id="culinary-gras-and-therapeutic-bounds"></a>US `21 CFR 182.20` lists *Juniperus communis* berries among GRAS natural flavor extractives for normal culinary and spirit distillation use[^cfr-182-20]. In medicinal phytotherapy, EMA monograph `EMA/HMPC/241320/2021` sets traditional adult dosing at `2.0–2.5 g` comminuted cones per `150 mL` boiling water `1–3` times daily (`2.5–6 g/day` urinary flushing) or `1–4` times daily (`2.5–10 g/day` dyspepsia), caps self-use at **`2 weeks`**, mandates adequate hydration, and excludes **children/adolescents `<18 years`**, **pregnancy and lactation** (supported by rat implantation/embryotoxic losses at `300–500 mg/kg` in older toxicity studies), and **severe renal disease** (`infectious interstitial nephritis, pyelitis, pyelonephritis`)[^ema-juniper-monograph][^ema-juniper-ar]. Note a key literature disagreement: EMA's Assessment Report cites Schilcher & Heil (1994) disputing older Commission E assumptions that pure *J. communis* cone oil (`terpinen-4-ol`) causes parenchymal nephritis in healthy humans, attributing earlier renal toxicity reports partly to *J. sabina* contamination or excessive rectified oil; nevertheless, EMA retains severe renal contraindications out of precaution, and NCSU also cautions against large ingested doses causing gastrointestinal irritation/diarrhea or kidney injury[^ema-juniper-ar][^ema-juniper-monograph][^ncsu-juniper-communis].

## Related procedures and evidence synthesis

- Establishment and training: [Establish and Maintain Common Juniper](../procedures/establish-juniper-berry.md)
- Selective multi-year cone harvesting: [Harvest and Cure Common Juniper Cones](../procedures/harvest-juniper-berry.md)
- Literature synthesis and gaps: [Common Juniper Source Synthesis](../sources/juniper-berry-research.md)

[^grin-juniper]: Juniperus communis L. (Taxon Detail 20821) — USDA-ARS GRIN-Global — [npgsweb.ars-grin.gov](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=20821)
[^ncsu-juniper-communis]: Juniperus communis var. communis — NC State Extension — [plants.ces.ncsu.edu](https://plants.ces.ncsu.edu/plants/juniperus-communis-var-communis/)
[^rhs-juniper-communis]: Juniperus communis | common juniper — Royal Horticultural Society — [rhs.org.uk](https://www.rhs.org.uk/plants/9557/juniperus-communis/details)
[^usfs-feis-juncom]: Juniperus communis FEIS Species Review — USDA Forest Service — [research.fs.usda.gov](https://research.fs.usda.gov/feis/species-reviews/juncom)
[^psu-juniper-diseases]: Juniper Diseases — Penn State Extension — [extension.psu.edu](https://extension.psu.edu/juniper-diseases)
[^umn-cedar-apple-rust]: Cedar-Apple Rust — University of Minnesota Extension — [extension.umn.edu](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/yard-and-garden-problems/cedar-apple-rust)
[^ema-juniper-monograph]: European Union Herbal Monograph on Juniperus communis L., galbulus (EMA/HMPC/241320/2021 Rev. 1) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-monograph/final-european-union-herbal-monograph-juniperus-communis-l-pseudo-fructus-galbulus-revision-1_en.pdf)
[^ema-juniper-ar]: Final Assessment Report on Juniperus communis L., galbulus (EMA/HMPC/241319/2021 Rev. 1) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-juniperus-communis-l-pseudo-fructus-galbulus-revision-1_en.pdf)
[^ncsu-juniper-sabina]: Juniperus sabina 'Skandia' — NC State Extension — [plants.ces.ncsu.edu](https://plants.ces.ncsu.edu/plants/juniperus-sabina-skandia/)
[^pmc11676215-sabina]: Phytochemistry, Pharmacology, and Traditional Medicine Applications of Juniperus sabina L. — Pan et al. (2024) — [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC11676215/)
[^pmc8952110-juniper]: Zimbro (Juniperus communis L.) Bioactive Compounds and Biomedical Activities — Gonçalves et al. (2022) — [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC8952110/)
[^cfr-182-20]: 21 CFR 182.20 Essential Oils, Oleoresins, and Natural Extractives — US FDA / eCFR — [law.cornell.edu](https://www.law.cornell.edu/cfr/text/21/182.20)

---
type: Source
title: 'Kava Cultivation, Quality Control & Safety Research'
description: 'Source ledger for Piper methysticum sterile clonal propagation, CTAHR/SPC Pacific agronomy, false kava (Piper auritum) exclusion, Noble/FKB chemotype QC, pipermethystine risk, and FAO/WHO liver/CYP450 safety.'
status: draft
sources:
  - id: grin_kava
    title: 'USDA-ARS GRIN-Global: Piper methysticum G. Forst.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=28587'
  - id: ctahr_fn72
    title: 'UH CTAHR F_N-72: Cultivation of Awa (Piper methysticum) in Hawaii'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-72.pdf'
  - id: ctahr_pd28
    title: 'UH CTAHR PD-28: Kava Dieback and Root Rot'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-28.pdf'
  - id: ctahr_pd66
    title: 'UH CTAHR PD-66: Phoma Shot Hole of Awa (Kava)'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-66.pdf'
  - id: ctahr_bio4
    title: 'UH CTAHR BIO-4: Micropropagation of Awa (Piper methysticum)'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/bio-4.pdf'
  - id: spc_kava
    title: 'SPC: Pacific Kava — A Producer Guide'
    resource: 'https://www.awadevelopment.org/wp-content/uploads/2014/01/Kava-Production-Guide-Final-Edited1.pdf'
  - id: nelson_agroforestry
    title: 'Agroforestry.net: Piper methysticum (Kava) Specialty Crop Profile'
    resource: 'https://agroforestry.org/images/pdfs/Kava_specialty_crop.pdf'
  - id: harc_awa
    title: 'Hawaii Agriculture Research Center (HARC): Awa Propagation and Harvest Poster'
    resource: 'https://www.harc-hspa.com/uploads/2/6/1/7/26170270/awa_poster.pdf'
  - id: kisc_false_kava
    title: 'Kauai Invasive Species Committee (KISC): False Kava (Piper auritum) Identification'
    resource: 'https://www.kauaiisc.org/pests/false-kava/'
  - id: fao_who_2016
    title: 'FAO/WHO: Kava — A Review of the Safety of Traditional and Recreational Beverage Consumption'
    resource: 'https://openknowledge.fao.org/server/api/core/bitstreams/f97fbe5f-244e-4301-be2a-03ac39ef630b/content'
  - id: tari_2026
    title: 'Dry Kava Quality Control: Chemotypes, Flavokavain B, Acetonic Absorbance, and Oven Moisture Validation'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13353233/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations: []
  claims:
    - id: source-kava-verified-evidence-base
      kind: descriptive
      statement: 'The Kava bundle rests on 11 inspected HTTP-200 extension, Pacific agronomic, invasive-species, analytical chemistry, and FAO/WHO toxicology references covering clonal propagation, disease diagnostics, Noble QC thresholds, pipermethystine exclusion, and CYP450/hepatic safety, while noting exact cultivar-by-soil NPK fertilizer curves and commercial Tudei prevalence surveys as remaining research gaps.'
      evidence:
        - source_id: grin_kava
          relation: supports
          locator: 'Taxonomic record'
        - source_id: ctahr_fn72
          relation: supports
          locator: 'Core Hawaiian cultivation, cutting diameter, shade, spacing, and <38 C drying manual'
        - source_id: ctahr_pd28
          relation: supports
          locator: 'CMV dieback, Pythium splendens root rot, nematode management'
        - source_id: ctahr_pd66
          relation: supports
          locator: 'Phoma shot hole epidemiology, agroforestry resistance, and salvage harvest'
        - source_id: ctahr_bio4
          relation: supports
          locator: 'MS tissue culture propagation protocol'
        - source_id: spc_kava
          relation: supports
          locator: 'Pacific agroforestry density, KL organ gradient, and raised drying'
        - source_id: nelson_agroforestry
          relation: supports
          locator: 'Climate, pH 5.5-6.5, yields, <=12% storage moisture, zero-aerial rule'
        - source_id: harc_awa
          relation: supports
          locator: '13 Hawaiian cultivars, 2.5-3 mo sphagnum rooting, frozen pulp'
        - source_id: kisc_false_kava
          relation: supports
          locator: 'Piper auritum lookalike venation and safrole odor key'
        - source_id: fao_who_2016
          relation: supports
          locator: 'Pipermethystine, aqueous vs solvent extract safety, CYP450, GGT, dermopathy'
        - source_id: tari_2026
          relation: supports
          locator: 'Noble vs Tudei FKB (<0.2%), Codex 400 nm (<=0.9), and oven moisture pitfalls'
---

# Kava Cultivation, Quality Control & Safety Research

This source synthesis documents verified primary references backing [Kava](../crops/kava.md) and its linked propagation and harvest/safety procedures.

## Verified Primary Corpus Summary

<a id="source-kava-verified-evidence-base"></a>Eleven HTTP-200 institutional, extension, analytical, and toxicology sources underpin the `kava` bundle:

- **Botany, Agronomy & Diseases:** USDA-ARS GRIN-Global taxonomy,[^grin_kava] four University of Hawaiʻi CTAHR extension bulletins (`F_N-72` cultivation, `PD-28` CMV kava dieback / *Pythium splendens* / root-knot nematodes, `PD-66` *Phoma* shot hole resistance and `22–24 month` salvage, and `BIO-4` micropropagation),[^ctahr_fn72][^ctahr_pd28][^ctahr_pd66][^ctahr_bio4] the Secretariat of the Pacific Community's *Pacific Kava: A Producer's Guide*,[^spc_kava] Scot Nelson's *Agroforestry.net* profile (`pH 5.5–6.5`, `1,900–4,570 mm` rain, `9–27 kg` yields, `<= 12%` moisture),[^nelson_agroforestry] and HARC's ʻawa propagation/pulp workflow poster.[^harc_awa]
- **Lookalike Exclusion & Chemical/Clinical Safety:** Kauaʻi Invasive Species Committee's field key separating safrole-scented pinnate-veined *Piper auritum* false kava from palmate-veined *P. methysticum*,[^kisc_false_kava] FAO/WHO's 2016 monograph contrasting aqueous Noble root infusions against `30–70%` acetone/ethanol extracts while warning on aerial **pipermethystine**, unpeeled skins, **CYP450 inhibition**, alcohol/drug co-toxicity, **GGT**, and `> 435 g/wk` **kava dermopathy**,[^fao_who_2016] and Tari et al. (2026) validating Codex CXS 336R-2020 `400 nm` (`<= 0.9`) / Vanuatu `440 nm` (`<= 0.42`) Noble QC, `< 0.2%` `FKB`, and `<= 12%` oven-moisture accuracy.[^tari_2026]

## Explicitly Documented Differences & Open Gaps

- **Hawaiian vs. Melanesian systems preserved:** Hawaiʻi (`F_N-72` / HARC) often roots single-node sphagnum cuttings for `2.5–3 months` into `1.2–1.8 m` monocrop rows and freezes fresh pulp, whereas Pacific Island agroforestry (`SPC`) frequently uses `2–3 yr` multi-node stem segments planted at `10,000 -> 5,000 -> 2,500 plants/ha` sequential thinning and solar-dried peeled stump/lateral-root chips.
- **Early vs. standard harvest age:** Early Hawaiian selections (`'Papa Kea'`, `'Honokane Iki'`) or severely *Phoma*-struck fields (`22–24 mo`) contrast with standard `3–5+ year` root maturity.
- **Open gaps:** Quantitative site-specific NPK fertilization rates balancing root growth against aphid/*Pythium* fertilizer burn remain qualitative ("moderate balanced") in extension bulletins, and Hawaii Department of Agriculture's older `Piper-auritum.pdf` URL returned HTTP 404 (replaced cleanly with verified KISC diagnostics).

[^grin_kava]: USDA-ARS GRIN-Global — *Piper methysticum*: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=28587
[^ctahr_fn72]: UH CTAHR `F_N-72` — *Cultivation of Awa in Hawaii*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-72.pdf
[^ctahr_pd28]: UH CTAHR `PD-28` — *Kava Dieback and Root Rot*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-28.pdf
[^ctahr_pd66]: UH CTAHR `PD-66` — *Phoma Shot Hole of Awa*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-66.pdf
[^ctahr_bio4]: UH CTAHR `BIO-4` — *Micropropagation of Awa*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/bio-4.pdf
[^spc_kava]: SPC (2001) — *Pacific Kava: A Producer's Guide*: https://www.awadevelopment.org/wp-content/uploads/2014/01/Kava-Production-Guide-Final-Edited1.pdf
[^nelson_agroforestry]: Agroforestry.net — *Piper methysticum (Kava) Specialty Crop Profile*: https://agroforestry.org/images/pdfs/Kava_specialty_crop.pdf
[^harc_awa]: HARC — *Awa Propagation and Harvest Poster*: https://www.harc-hspa.com/uploads/2/6/1/7/26170270/awa_poster.pdf
[^kisc_false_kava]: Kauai Invasive Species Committee — *False Kava (Piper auritum)*: https://www.kauaiisc.org/pests/false-kava/
[^fao_who_2016]: FAO/WHO (2016) — *Kava Safety Review*: https://openknowledge.fao.org/server/api/core/bitstreams/f97fbe5f-244e-4301-be2a-03ac39ef630b/content
[^tari_2026]: Tari et al. (2026) — *Dry Kava QC & Oven Moisture Validation*: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353233/

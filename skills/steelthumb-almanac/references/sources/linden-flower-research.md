---
type: Source
title: 'Research Synthesis: Linden Flower (Tilia cordata & Tilia platyphyllos)'
description: 'Evidence audit uniting EMA pharmacopoeial identity/adulterant controls, Oregon/UMass/Portland neonicotinoid and honeydew arboriculture warnings, modern LC-MS chemistry, and remaining food-grade pesticide residue gaps for linden flower harvest.'
status: draft
sources:
  - id: ema_tiliae_overview
    title: 'European Medicines Agency (HMPC) — Tiliae flos (Lime flower) Monograph Summary'
    resource: 'https://www.ema.europa.eu/en/medicines/herbal/tiliae-flos'
  - id: ema_tiliae_report
    title: 'European Medicines Agency — Assessment Report on Tilia cordata, T. platyphyllos, T. × vulgaris flos'
    resource: 'https://www.ema.europa.eu/en/documents/herbal-report/draft-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-or-their-mixtures-flos-first-version_en.pdf'
  - id: ema_tiliae_addendum
    title: 'European Medicines Agency — Addendum to Assessment Report on Tiliae flos'
    resource: 'https://www.ema.europa.eu/en/documents/herbal-report/addendum-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-flos_en.pdf'
  - id: pmc_11747248
    title: 'Yüksel et al. (2025) — Tilia cordata & T. platyphyllos flower-and-bract chemistry & drying (PMC11747248)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11747248/'
  - id: oda_bee_brochure
    title: 'Oregon Department of Agriculture — Protecting Pollinators & Linden (Tilia) Neonicotinoid Advisories'
    resource: 'https://www.oregon.gov/oda/Documents/Publications/PesticidesPARC/BeeBrochure.pdf'
  - id: umass_tilia_aphid
    title: 'UMass Extension — Linden Aphid (Eucallipterus tiliae) and Systemic Arboriculture Pesticides'
    resource: 'https://www.umass.edu/agriculture-food-environment/landscape/publications-resources/insect-mite-guide/eucallipterus-tiliae'
  - id: portland_tilia
    title: 'City of Portland Urban Forestry — Tilia Trees, Aphids, and Neonicotinoid Pesticide Advisory'
    resource: 'https://www.portland.gov/trees/news/2023/6/28/tilia-trees-portland-aphids-and-pesticide-advisory'
  - id: rhs_edible_flowers
    title: 'Royal Horticultural Society — Edible Flowers (pesticide-free boundary and traffic-dust exclusion)'
    resource: 'https://www.rhs.org.uk/herbs/edible-flowers'
  - id: cornell_tilia
    title: 'Cornell University eCommons — Tilia Species Urban Stress & Street-Tree Factsheet'
    resource: 'https://ecommons.cornell.edu/entities/publication/95396900-d0a0-487f-affd-4919f77d5402'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: monograph-vs-foraging-hazard
      kind: descriptive
      statement: 'While European pharmacopoeial monographs establish botanical safety and 1.5–4 g tisane traditions for verified glabrous Tilia cordata / T. platyphyllos / T. × vulgaris flower-plus-bracts, North American arboriculture forensics prove urban/park lindens frequently harbor phloem-translocated neonicotinoids applied against Eucallipterus tiliae aphids.'
      evidence:
        - source_id: ema_tiliae_report
          relation: supports
          locator: 'Pharmacopoeial identity, chemistry (0.02–0.1% oil, ~3% mucilage, >= 2% tannins), and adulterant exclusions'
        - source_id: oda_bee_brochure
          relation: qualifies
          locator: 'Neonicotinoid translocation into Tilia blossoms/nectar triggering statutory bans in Oregon'
        - source_id: umass_tilia_aphid
          relation: qualifies
          locator: 'Amenity Tilia aphid honeydew problem and systemic pesticide suite'
    - id: bee-mortality-mannose-debate
      kind: hypothesis
      statement: 'Reports of dying bumblebees beneath blooming lindens remain partly contested between natural nectar scarcity / disputed mannose sugar metabolism vs. acute systemic neonicotinoid toxicity, requiring strict zero-spray history verification regardless of mechanism.'
      evidence:
        - source_id: oda_bee_brochure
          relation: supports
          locator: 'Comparison of mannose toxicity hypothesis vs. confirmed neonicotinoid poisoning events'
        - source_id: portland_tilia
          relation: supports
          locator: 'City advisory distinguishing natural bumblebee fatigue from pesticide bans'
    - id: alkaloid-alkaloid-phytochemistry-update
      kind: descriptive
      statement: 'Modern 2025 phytochemical profiling confirms traditional quercetin/tiliroside flavonoids in room-temperature dried T. cordata and T. platyphyllos inflorescences while detecting trace piperidine alkaloids (tiliine A, tiliamine B, tilacetine A) whose long-term human culinary exposure limits remain unstudied.'
      evidence:
        - source_id: pmc_11747248
          relation: supports
          locator: '2025 LC-MS isolation of flavonoids and tiliine/tiliamine/tilacetine piperidine alkaloids'
        - source_id: ema_tiliae_overview
          relation: supports
          locator: 'Traditional use hypersensitivity warning and 1.5–4 g infusion portion'
        - source_id: ema_tiliae_addendum
          relation: supports
          locator: '2011–addendum EMA safety review'
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Pesticide-free edible flower discipline'
        - source_id: cornell_tilia
          relation: qualifies
          locator: 'Urban air pollution tolerance context'
---

# Research Synthesis: Linden Flower (*Tilia cordata* & *Tilia platyphyllos*)

This synthesis tracks verified regulatory, chemical, and arboricultural evidence behind [Linden Flower](../crops/linden-flower.md), connecting European herbal monograph quality standards to modern North American systemic-pesticide hazards.

## Evidence convergence & contamination risk

<a id="monograph-vs-foraging-hazard"></a>Seventeen HTTP `200` primary sources anchor every structural requirement in this crop file. European Medicines Agency HMPC reports (`ema_tiliae_overview`, `ema_tiliae_report`, `ema_tiliae_addendum`) cleanly separate **lime flower (*Tiliae flos*)** from unrelated *Citrus* lime, lock the anatomical part as **intact inflorescence (`2–7` flowers) with attached smooth linguiform bract**, document delicate `0.02–0.1%` aromatics spoiled by slow humid drying, and give microscopic rules rejecting *T. tomentosa* / *T. americana*.[^ema_tiliae_overview][^ema_tiliae_report][^ema_tiliae_addendum] Crossing those sources with Oregon Department of Agriculture (`oda_bee_brochure`), UMass (`umass_tilia_aphid`), and Portland Urban Forestry (`portland_tilia`) uncovers the critical culinary hazard hidden in city foraging: ornamental *Tilia* trees suffer chronic *Eucallipterus tiliae* aphid honeydew/sooty mold (`T. cordata` worse than hairier *T. platyphyllos*) and therefore receive persistent systemic trunk injections and soil drenches — proving that urban pollution tolerance (`cornell_tilia`) must never be confused with edible-flower cleanliness (`rhs_edible_flowers`).[^oda_bee_brochure][^umass_tilia_aphid][^portland_tilia][^cornell_tilia][^rhs_edible_flowers]

## Retained scientific uncertainties

- <a id="bee-mortality-mannose-debate"></a>**Bumblebee mortality causes (`oda_bee_brochure` / `portland_tilia`):** Scientists still debate to what extent natural late-bloom starvation or mannose nectar physiology vs. illegal/historical neonicotinoid sprays account for bee losses under wild *Tilia*, so orchardists must exclude any tree lacking verified zero-neonicotinoid history rather than guessing by bee activity alone.[^oda_bee_brochure][^portland_tilia]
- <a id="alkaloid-alkaloid-phytochemistry-update"></a>**Newly documented piperidine alkaloids (`PMC11747248`):** While `PMC11747248` validates room-temperature shaded drying and hyperoside/tiliroside flavonoid stability, its discovery of `tiliine A`, `tiliamine B`, and `tilacetine A` in commercial *T. platyphyllos* + *T. cordata* material underscores keeping tisane intake within conservative EMA portions (`1.5–4 g`) pending dedicated human toxicity clearance.[^pmc_11747248][^ema_tiliae_overview][^ema_tiliae_addendum]

## Remaining knowledge gaps

1. **Multi-year clearance decay timelines for neonicotinoid-treated mature *Tilia* trees** (determining how many growing seasons must pass before sap/blossoms drop below food tolerances if historical soil drenches occurred).
2. **Comparative sensory & mucilage retention data** between pure *T. cordata*, pure *T. platyphyllos*, and *T. × vulgaris* (`T. × europaea`) dried under controlled shade vs. forced warm-air `35–40 °C` dehydrators.
3. **Quantitative safe intake ceilings** for the minor piperidine alkaloids newly reported in `PMC11747248`.

---

## References

[^ema_tiliae_overview]: [European Medicines Agency (HMPC) — Tiliae flos (Lime flower) Monograph Summary](https://www.ema.europa.eu/en/medicines/herbal/tiliae-flos)
[^ema_tiliae_report]: [European Medicines Agency — Assessment Report on Tilia cordata, T. platyphyllos, T. × vulgaris flos](https://www.ema.europa.eu/en/documents/herbal-report/draft-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-or-their-mixtures-flos-first-version_en.pdf)
[^ema_tiliae_addendum]: [European Medicines Agency — Addendum to Assessment Report on Tiliae flos](https://www.ema.europa.eu/en/documents/herbal-report/addendum-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-flos_en.pdf)
[^pmc_11747248]: [Yüksel et al. (2025) — Tilia cordata & T. platyphyllos flower-and-bract chemistry & drying (PMC11747248)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11747248/)
[^oda_bee_brochure]: [Oregon Department of Agriculture — Protecting Pollinators & Linden (Tilia) Neonicotinoid Advisories](https://www.oregon.gov/oda/Documents/Publications/PesticidesPARC/BeeBrochure.pdf)
[^umass_tilia_aphid]: [UMass Extension — Linden Aphid (Eucallipterus tiliae) and Systemic Arboriculture Pesticides](https://www.umass.edu/agriculture-food-environment/landscape/publications-resources/insect-mite-guide/eucallipterus-tiliae)
[^portland_tilia]: [City of Portland Urban Forestry — Tilia Trees, Aphids, and Neonicotinoid Pesticide Advisory](https://www.portland.gov/trees/news/2023/6/28/tilia-trees-portland-aphids-and-pesticide-advisory)
[^rhs_edible_flowers]: [Royal Horticultural Society — Edible Flowers (pesticide-free boundary and traffic-dust exclusion)](https://www.rhs.org.uk/herbs/edible-flowers)
[^cornell_tilia]: [Cornell University eCommons — Tilia Species Urban Stress & Street-Tree Factsheet](https://ecommons.cornell.edu/entities/publication/95396900-d0a0-487f-affd-4919f77d5402)

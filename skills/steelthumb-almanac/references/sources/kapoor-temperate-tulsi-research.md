---
type: Source
title: 'Research Dossier — Kapoor / Temperate Tulsi (Ocimum × africanum)'
description: Primary taxonomy, seed trade nomenclature, phytochemistry, cultivation extension, and downy mildew trial sources grounding Kapoor / Temperate tulsi knowledge.
status: draft
sources:
  - id: grin_africanum
    title: 'USDA ARS GRIN-Global — Ocimum ×africanum Lour.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=463843'
  - id: johnny_6021
    title: "Johnny's Selected Seeds — Kapoor Tulsi Holy Basil Seed (6021)"
    resource: 'https://www.johnnyseeds.com/herbs/basil/holy-basil/kapoor-tulsi-holy-basil-basil-seed-6021.html'
  - id: strictly_temperate
    title: 'Strictly Medicinal Seeds — Tulsi, Temperate Holy Basil (O. africanum)'
    resource: 'https://strictlymedicinalseeds.com/product/tulsi-temperate-holy-basil-africanum-packet-of-50-seeds-organic/'
  - id: strictly_blog
    title: 'Strictly Medicinal Seeds — Tulsi / Holy Basil Type Comparisons'
    resource: 'https://blog.strictlymedicinalseeds.com/tulsi-holy-basil-type-comparisons/'
  - id: nparks_africanum
    title: 'NParks Flora & Fauna Web — Ocimum × africanum'
    resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/5/7/5782'
  - id: ut_sp810c
    title: 'UT Extension SP 810-C — Producing Basils in Tennessee'
    resource: 'https://solutions.tennessee.edu/?view_pub_pdf=2284'
  - id: ut_dm_2018
    title: 'UT West Tennessee AgResearch — 2018 Basil Downy Mildew Trials'
    resource: 'https://westtn.tennessee.edu/wp-content/uploads/sites/35/2021/09/BasilTrialsResults11-30-18.pdf'
  - id: uw_pddc
    title: 'UW-Madison PDDC — Basil Downy Mildew (D0015)'
    resource: 'https://hort.extension.wisc.edu/articles/basil-downy-mildew/'
  - id: uconn_dm
    title: 'UConn IPM — Downy Mildew of Basil'
    resource: 'https://ipm.cahnr.uconn.edu/downy-mildew-of-basil/'
  - id: umn_dm
    title: 'University of Minnesota Extension — Basil Downy Mildew'
    resource: 'https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/disease-management/basil-downy-mildew'
  - id: rutgers_bdm
    title: 'Rutgers Plant & Pest Advisory — Controlling Basil Downy Mildew in the Greenhouse'
    resource: 'https://plant-pest-advisory.rutgers.edu/controlling-basil-downy-mildew-in-the-greenhouse/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: source-kapoor-nomenclature-split
      kind: descriptive
      statement: 'Botanical databases place Kapoor / Temperate tulsi in the hybrid O. × africanum (syn. O. × citriodorum), whereas older seed listings and popular herb guides occasionally mislabel it O. sanctum (properly O. tenuiflorum).'
      evidence:
        - source_id: grin_africanum
          relation: supports
        - source_id: johnny_6021
          relation: supports
        - source_id: strictly_blog
          relation: supports
        - source_id: strictly_temperate
          relation: supports
    - id: source-kapoor-maturity-spread
      kind: descriptive
      statement: 'Reported days-to-harvest figures span 40 days to first tea leaf clip (Strictly Medicinal) through 60 days from seeding to full cutting maturity (Johnny 6021), depending on transplant vs direct-seed basis.'
      quantity:
        property: maturity_spread_days
        unit: d
        min: 40
        max: 60
      evidence:
        - source_id: strictly_temperate
          relation: supports
        - source_id: johnny_6021
          relation: supports
---

This dossier aggregates verified primary references supporting [Kapoor / Temperate tulsi](../crops/kapoor-temperate-tulsi.md) alongside establishment and harvest workflows.

## Source Evaluation Summary

<a id="source-kapoor-nomenclature-split"></a>
Taxonomic grounding rests on USDA ARS GRIN-Global (*Ocimum × africanum* Lour. = *O. americanum* × *O. basilicum*, syn. *O. × citriodorum*)[^grin_africanum], corroborated by Strictly Medicinal's genetically verified *O. africanum* Temperate Tulsi release[^strictly_temperate] and comparative HPLC phytochemistry separating it from Rama/Krishna *O. tenuiflorum* and clove-scented *O. gratissimum*[^strictly_blog]. Johnny's Selected Seeds (catalog `#6021`) specifically warns growers not to equate Kapoor tulsi with *O. sanctum*[^johnny_6021], though their web page's dynamic growing-table accordion rendered empty without JavaScript, so spacing and seed-starting numbers rely primarily on Strictly Medicinal, NParks Flora & Fauna Web (*O. × africanum*), and UT Extension SP 810-C[^strictly_temperate][^nparks_africanum][^ut_sp810c].

<a id="source-kapoor-maturity-spread"></a>
Cultural metrics vary logically by production system: NParks cites `20 cm` (`8 in`) tropical container/bed spacing and `2–10 d` germination[^nparks_africanum], Strictly Medicinal recommends `30 cm` (`1 ft`) garden spacing and notes `40 d` to leaf harvest / `120 d` to winnowed seed[^strictly_temperate], while UT Extension advises `30–45 cm` (`12–18 in`) outdoor basil spacing and `15–20 cm` (`6–8 in`) first pinch height[^ut_sp810c]. Downy mildew resistance is strongly anchored in West Tennessee's 2018 53-cultivar trial (`Kapoor Sacred` rated `resistant`)[^ut_dm_2018], framed conservatively by UW-Madison PDDC, UConn IPM, UMN Extension, and Rutgers greenhouse humidity thresholds[^uw_pddc][^uconn_dm][^umn_dm][^rutgers_bdm].

## Remaining Knowledge Gaps

- **Optimal soil pH and fertility rates specific to *O. × africanum*:** Missing cultivar-specific pH trial bounds -> growers currently extrapolate general sweet basil mild acid–neutral fertilization (`~6.0–7.0`) -> consult North American *O. × africanum* fertilizer response studies or run comparative soil-pH trials measuring essential oil vs nitrate accumulation.
- **Controlled-temperature drying curve for tutti-frutti monoterpenes:** Missing exact dehydrator ceiling for linalool/nerol/geraniol retention in Kapoor tulsi -> shade vs warm-air drying risk volatilizing top-note aroma -> review GC-MS drying-temperature trials on *O. × citriodorum* / *O. × africanum*.
- **Cold-night threshold below chill injury:** Missing exact chilling-injury temperature (typically `5–10°C` in *O. basilicum*) separating Kapoor from hardier or more tropical *Ocimum* accessions -> affects early spring set-out risk -> locate cool-germination/chilling physiology assays on *O. × africanum*.

---
[^grin_africanum]: [USDA ARS GRIN-Global — *Ocimum ×africanum* Lour.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=463843)
[^johnny_6021]: [Johnny's Selected Seeds — Kapoor Tulsi Holy Basil Seed (6021)](https://www.johnnyseeds.com/herbs/basil/holy-basil/kapoor-tulsi-holy-basil-basil-seed-6021.html)
[^strictly_temperate]: [Strictly Medicinal Seeds — Tulsi, Temperate Holy Basil (*O. africanum*)](https://strictlymedicinalseeds.com/product/tulsi-temperate-holy-basil-africanum-packet-of-50-seeds-organic/)
[^strictly_blog]: [Strictly Medicinal Seeds — Tulsi / Holy Basil Type Comparisons](https://blog.strictlymedicinalseeds.com/tulsi-holy-basil-type-comparisons/)
[^nparks_africanum]: [NParks Flora & Fauna Web — *Ocimum × africanum*](https://www.nparks.gov.sg/florafaunaweb/flora/5/7/5782)
[^ut_sp810c]: [UT Extension SP 810-C — Producing Basils in Tennessee](https://solutions.tennessee.edu/?view_pub_pdf=2284)
[^ut_dm_2018]: [UT West Tennessee AgResearch — 2018 Basil Downy Mildew Trials PDF](https://westtn.tennessee.edu/wp-content/uploads/sites/35/2021/09/BasilTrialsResults11-30-18.pdf)
[^uw_pddc]: [UW-Madison PDDC — Basil Downy Mildew (D0015)](https://hort.extension.wisc.edu/articles/basil-downy-mildew/)
[^uconn_dm]: [UConn IPM — Downy Mildew of Basil](https://ipm.cahnr.uconn.edu/downy-mildew-of-basil/)
[^umn_dm]: [University of Minnesota Extension — Basil Downy Mildew](https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/disease-management/basil-downy-mildew)
[^rutgers_bdm]: [Rutgers Plant & Pest Advisory — Controlling Basil Downy Mildew in the Greenhouse](https://plant-pest-advisory.rutgers.edu/controlling-basil-downy-mildew-in-the-greenhouse/)

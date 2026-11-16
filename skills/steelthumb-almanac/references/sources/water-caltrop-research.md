---
id: /sources/water-caltrop-research.md
title: 'Water Caltrop Research Notes and Source Assessment'
type: Source
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: aquatic-and-specialty
sources:
  - id: usda-grin-trapa-natans
    title: 'GRIN-Global: Trapa natans L. taxonomy record (#36824)'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=36824
  - id: usda-grin-trapa-bicornis
    title: 'GRIN-Global: Trapa bicornis Osbeck taxonomy record (#40035)'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=40035
  - id: pmc-trapa-genomics
    title: 'Fan et al. (2023): Genomic insights into cultivated Trapa bicornis and wild relatives'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10290653/
  - id: usda-nisic-trapa
    title: 'USDA National Invasive Species Information Center: Water Chestnut'
    resource: https://www.invasivespeciesinfo.gov/aquatic/plants/water-chestnut
  - id: usfws-trapa-erss
    title: 'USFWS Ecological Risk Screening Summary: Water Chestnut (Trapa natans)'
    resource: https://www.fws.gov/sites/default/files/documents/Ecological-Risk-Screening-Summary-Water-Chestnut.pdf
  - id: usgs-nas-trapa
    title: 'USGS Nonindigenous Aquatic Species: Trapa natans profile (#263)'
    resource: https://nas.er.usgs.gov/queries/factsheet.aspx?SpeciesID=263
  - id: mn-dnr-invasives
    title: 'Minnesota DNR: Invasive Aquatic Plant Laws'
    resource: https://www.dnr.state.mn.us/invasives/laws.html
  - id: uwsp-water-chestnut
    title: 'UW-Stevens Point Extension Lakes: Water Chestnut (Trapa natans) fact sheet'
    resource: https://www.uwsp.edu/extension-lakes/wp-content/uploads/sites/39/2026/06/18WaterChestnut.pdf
  - id: pfaf-trapa-natans
    title: 'Plants For A Future (PFAF): Trapa natans plant database entry'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Trapa+natans
  - id: jans-jana-2019
    title: 'Jana et al. (2019): Improved production technology of water chestnut (Trapa natans var. bispinosa)'
    resource: https://journals.ansfoundation.org/index.php/jans/article/download/2105/1807/4752
  - id: isvs-dubey-2024
    title: 'Dubey et al. (2024): PCA morphological characterization of water chestnut (Trapa natans var. bispinosa)'
    resource: https://isvsvegsci.in/index.php/vegetable/article/download/939/754
  - id: agris-trapa-dried
    title: 'FAO AGRIS: Composition and storage pests of dried Trapa bispinosa'
    resource: https://agris.fao.org/search/en/providers/122535/records/65de97df4c5aef494fdc8ba8
  - id: cdc-fasciolopsis-lifecycle
    title: 'CDC PHIL #26718: Fasciolopsis buski transmission and life cycle'
    resource: https://wwwn.cdc.gov/phil/Details.aspx?pid=26718
  - id: pmc-fasciolopsis-review
    title: 'Wu et al. (2020): Fasciolopsis buski transmission and clinical review'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7695077/
  - id: pmc-fasciolopsis-2009
    title: 'Mas-Coma et al. (2009): Fasciolopsis buski snail hosts and aquatic plant infection'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC2769220/
---

# Water Caltrop (*Trapa bicornis* and *Trapa natans*) Research Notes

This research dossier supports [Water caltrop](../crops/water-caltrop.md), [Establish water caltrop](../procedures/establish-water-caltrop.md), and [Harvest water caltrop](../procedures/harvest-water-caltrop.md).

## Evidence Synthesis & Methodological Notes

- **Taxonomic complexity & lookalike separation**: USDA-ARS GRIN-Global treats *Trapa bicornis* Osbeck under *T. natans* L. (Lythraceae)[^usda-grin-trapa-natans][^usda-grin-trapa-bicornis], whereas Fan et al. resolve diploid 2-horned cultivated *T. bicornis* cleanly apart from wild 4-horned *T. incisa* and polyploid lineages[^pmc-trapa-genomics]. UW-Stevens Point Extension explicitly highlights the culinary distinction between *Trapa* nuts and canned Asian sedge corms (*Eleocharis dulcis*, Cyperaceae)[^uwsp-water-chestnut].
- **Biosecurity & invasive ecology**: USFWS ERSS, USDA NISIC, Minnesota DNR, and USGS NAS establish broad state bans and quarantines on *T. natans*—specifically cautioning that mail-order nursery sales of cultivated two-horned *T. natans* var. *bispinosa* still pose severe ecological escape hazards—alongside 2–12 year sediment seedbank longevity and mechanical spine injury risks[^usfws-trapa-erss][^usda-nisic-trapa][^mn-dnr-invasives][^usgs-nas-trapa][^uwsp-water-chestnut].
- **Agronomy & postharvest data**: ICAR field synthesis (`Jana et al., 2019`) and `Dubey et al. (2024)` deliver hard cultivar, fertilization (`8 t/ha` FYM; West Bengal urea splits), pest (*Galerucella birmanica*, *Rhopalosiphum nymphaeae*), `1 x 2 m` spacing, harvest window (Sept–Nov), and submerged `10–15 °C` (`3.51%` PLW at 14 d) storage metrics (noting a raw PDF table typography error `"40C"` likely denoting `4 °C`)[^jans-jana-2019][^isvs-dubey-2024]. Dried kernel composition (`9.25–10.10%` moisture, `~76.8%` carbs) and lesser grain borer risk come from FAO AGRIS[^agris-trapa-dried].
- **Preserved pH conflict**: PFAF records preference for slightly acidic water/soil and intolerance of high calcium[^pfaf-trapa-natans], directly contrasting with USGS field water pH `6.7–8.2` (`12–128 mg/L` CaCO3)[^usgs-nas-trapa] and Darbhanga heavy muddy soil at pH `7.2`[^jans-jana-2019]. Both views remain transparently documented.
- **Parasite & raw-toxin food safety**: CDC PHIL, Wu et al., and Mas-Coma et al. substantiate *Fasciolopsis buski* metacercarial infection on water caltrop shells when cracked/peeled with teeth, complementing PFAF's warning on raw kernel toxins removed by cooking[^cdc-fasciolopsis-lifecycle][^pmc-fasciolopsis-review][^pmc-fasciolopsis-2009][^pfaf-trapa-natans].
- **Excluded / inaccessible candidates**: Direct CDC text page (`cdc.gov/fasciolopsis/about/`) returned HTTP 403 and direct MDPI article endpoints returned HTTP 403 and were replaced with verified PMC/CDC PHIL/ICAR primary sources.

## Open Research Gaps

- **Unreconciled pH and calcium tolerance across cultivated *T. bicornis* vs. wild *T. natans*** -> **Affects liming, substrate selection, and hard-water pond fertility recommendations** -> Locate controlled water-hardness/pH agronomic trials comparing diploid *T. bicornis* cultivars against polyploid *T. natans*.
- **Missing minimum thermal death-time (time × temperature) curve for *Fasciolopsis buski* metacercariae inside thick *Trapa* shells** -> **Affects standardized boiling-minute guidance** -> Inspect open veterinary/parasitology thermal-inactivation tables for fasciolid metacercariae on aquatic macrophytes.
- **Missing small-scale temperate container tub yield budgets (`kg/m^2`) for *T. bicornis*** -> **Affects household aquatic-patio yield expectations** -> Collect non-invasive indoor/greenhouse container production records in permitted jurisdictions.

[^usda-grin-trapa-natans]: USDA-ARS GRIN-Global Taxon #36824 (*Trapa natans* L.) — https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=36824
[^usda-grin-trapa-bicornis]: USDA-ARS GRIN-Global Taxon #40035 (*Trapa bicornis* Osbeck) — https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=40035
[^pmc-trapa-genomics]: Fan et al. (2023), *Front. Plant Sci.* / PMC10290653 — https://pmc.ncbi.nlm.nih.gov/articles/PMC10290653/
[^usda-nisic-trapa]: USDA NISIC Water Chestnut profile — https://www.invasivespeciesinfo.gov/aquatic/plants/water-chestnut
[^usfws-trapa-erss]: USFWS Ecological Risk Screening Summary: Water Chestnut (*Trapa natans*) — https://www.fws.gov/sites/default/files/documents/Ecological-Risk-Screening-Summary-Water-Chestnut.pdf
[^usgs-nas-trapa]: USGS Nonindigenous Aquatic Species Fact Sheet #263 — https://nas.er.usgs.gov/queries/factsheet.aspx?SpeciesID=263
[^mn-dnr-invasives]: Minnesota DNR Invasive Aquatic Plant Laws — https://www.dnr.state.mn.us/invasives/laws.html
[^uwsp-water-chestnut]: UW-Stevens Point Extension Lakes Water Chestnut fact sheet — https://www.uwsp.edu/extension-lakes/wp-content/uploads/sites/39/2026/06/18WaterChestnut.pdf
[^pfaf-trapa-natans]: Plants For A Future (PFAF): *Trapa natans* — https://pfaf.org/user/Plant.aspx?LatinName=Trapa+natans
[^jans-jana-2019]: Jana et al. (2019), *J. Appl. Nat. Sci.* 11(2):528-533 — https://journals.ansfoundation.org/index.php/jans/article/download/2105/1807/4752
[^isvs-dubey-2024]: Dubey et al. (2024), *Vegetable Science* PCA characterization — https://isvsvegsci.in/index.php/vegetable/article/download/939/754
[^agris-trapa-dried]: FAO AGRIS dried *Trapa bispinosa* record — https://agris.fao.org/search/en/providers/122535/records/65de97df4c5aef494fdc8ba8
[^cdc-fasciolopsis-lifecycle]: CDC PHIL #26718 (*Fasciolopsis buski* life cycle) — https://wwwn.cdc.gov/phil/Details.aspx?pid=26718
[^pmc-fasciolopsis-review]: Wu et al. (2020), PMC7695077 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7695077/
[^pmc-fasciolopsis-2009]: Mas-Coma et al. (2009), PMC2769220 — https://pmc.ncbi.nlm.nih.gov/articles/PMC2769220/

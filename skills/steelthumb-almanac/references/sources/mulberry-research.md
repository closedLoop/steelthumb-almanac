---
type: Source
title: Mulberry Research Sources
status: draft
sources:
  - id: grin_morus_alba
    title: 'USDA ARS GRIN-Global Taxon: Morus alba L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24607
  - id: grin_morus_rubra
    title: 'USDA ARS GRIN-Global Taxon: Morus rubra L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24621
  - id: grin_morus_nigra
    title: 'USDA ARS GRIN-Global Taxon: Morus nigra L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24619
  - id: rhs_mulberry_grow
    title: 'RHS Grow Your Own: Mulberries'
    resource: https://www.rhs.org.uk/fruit/mulberries/grow-your-own
  - id: rhs_bleeding
    title: 'RHS Advice: Bleeding from pruning cuts'
    resource: https://www.rhs.org.uk/pruning/bleeding-from-cuts
  - id: nmsu_wetwood
    title: 'NMSU Extension: Dormant pruning and bacterial wetwood/slime flux'
    resource: https://swyg.nmsu.edu/2005/111905.html
  - id: ncsu_morus_alba
    title: 'NC State Extension Gardener Plant Toolbox: Morus alba'
    resource: https://plants.ces.ncsu.edu/plants/morus-alba/
  - id: ncsu_morus_rubra
    title: 'NC State Extension Gardener Plant Toolbox: Morus rubra'
    resource: https://plants.ces.ncsu.edu/plants/morus-rubra/
  - id: uconn_morus_alba
    title: 'University of Connecticut Plant Database: Morus alba'
    resource: https://plantdatabase.uconn.edu/detail.php?pid=291
  - id: purdue_morus_rubra
    title: 'Purdue Arboretum Explorer: Morus rubra'
    resource: https://www.arboretum.purdue.edu/explorer/plants/453/
  - id: mofga_mulberry
    title: 'MOFGA: Grow Your Own Mulberries'
    resource: https://www.mofga.org/resources/mulberries/mulberries/
  - id: uaex_popcorn
    title: 'University of Arkansas Extension Plant Health Clinic Newsletter Issue 14: Popcorn Disease'
    resource: https://www.uaex.uada.edu/yard-garden/plant-health-clinic/docs/2011_Plant_Health_Clinic_Newsletters/Plant%20Health%20Clinic%20Newsletter-Issue%2014.pdf
  - id: pmc8057602_ciboria
    title: 'Lv et al. (2021): Ciboria carunculoides and mulberry sclerotial disease (Frontiers in Plant Science)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8057602/
  - id: epmc_pmc12858321_ppd
    title: 'Kim & Lee (2026): Severe Phytophotodermatitis Caused by Mulberry Tree (Europe PMC)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12858321/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: mulberry-source-synthesis
      kind: descriptive
      statement: Verified HTTP 200 taxonomic, horticultural, extension, and peer-reviewed pathology/clinical dermatology sources establish mulberry species identity, bleeding-safe dormant pruning, popcorn disease sanitation, tarp-shake harvesting, and milky-sap/UVA phytophotodermatitis protections.
      evidence:
        - source_id: grin_morus_alba
          relation: supports
          locator: GRIN 24607
        - source_id: grin_morus_rubra
          relation: supports
          locator: GRIN 24621
        - source_id: grin_morus_nigra
          relation: supports
          locator: GRIN 24619
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: RHS Mulberries Grow Your Own
        - source_id: rhs_bleeding
          relation: supports
          locator: RHS Bleeding from cuts
        - source_id: nmsu_wetwood
          relation: supports
          locator: NMSU Dormant Pruning
        - source_id: ncsu_morus_alba
          relation: supports
          locator: NCSU Morus alba
        - source_id: ncsu_morus_rubra
          relation: supports
          locator: NCSU Morus rubra
        - source_id: uconn_morus_alba
          relation: supports
          locator: UConn Morus alba
        - source_id: purdue_morus_rubra
          relation: supports
          locator: Purdue Morus rubra
        - source_id: mofga_mulberry
          relation: supports
          locator: MOFGA Mulberries
        - source_id: uaex_popcorn
          relation: supports
          locator: UAEX Plant Health Clinic Issue 14
        - source_id: pmc8057602_ciboria
          relation: supports
          locator: PMC8057602
        - source_id: epmc_pmc12858321_ppd
          relation: supports
          locator: Europe PMC PMC12858321
---

# Mulberry Research Sources

<a id="mulberry-source-synthesis"></a>Verified primary source base supporting [Mulberry](../crops/mulberry.md), [Establish Mulberry](../procedures/establish-mulberry.md), [Prune Mulberry](../procedures/prune-mulberry.md), and [Harvest Mulberry](../procedures/harvest-mulberry.md).

## Source inventory

| Source ID | Focus | Type |
| :--- | :--- | :--- |
| `grin_morus_alba` | *Morus alba* nomenclature, China native origin, and *M. rubra* hybridization literature | Germplasm taxonomy database[^grin_morus_alba] |
| `grin_morus_rubra` | *Morus rubra* nomenclature, eastern North America native distribution | Germplasm taxonomy database[^grin_morus_rubra] |
| `grin_morus_nigra` | *Morus nigra* nomenclature and taxonomy | Germplasm taxonomy database[^grin_morus_nigra] |
| `rhs_mulberry_grow` | *M. nigra* culture, 8-yr bearing lag, `'Charlotte Russe'` >=50 cm containers, training heights, tarp-shake harvest | National horticultural institution[^rhs_mulberry_grow] |
| `rhs_bleeding` | Autumn–early winter dormant pruning for bleed-prone *Morus*, ban on wound sealants | Horticultural pruning advisory[^rhs_bleeding] |
| `nmsu_wetwood` | Nov–Feb dormant window for wetwood/slime flux avoidance, 1:9 bleach blade sanitation | University extension[^nmsu_wetwood] |
| `ncsu_morus_alba` | *M. alba* invasive spread, `'Pendula'`/`'Chaparral'`, unripe fruit & sap GI/CNS toxicity | University extension plant toolbox[^ncsu_morus_alba] |
| `ncsu_morus_rubra` | *M. rubra* leaf diagnostics, hybrids, sap contact dermatitis & low-severity GI/CNS risk | University extension plant toolbox[^ncsu_morus_rubra] |
| `uconn_morus_alba` | Zone 4–5 cold hardiness, 30–50 ft size, warm-season white sap emission, `'Fruitless'`/`'Pendula'` | University plant database[^uconn_morus_alba] |
| `purdue_morus_rubra` | *M. rubra* regional phenology and woodland context | University arboretum database[^purdue_morus_rubra] |
| `mofga_mulberry` | 25–30 ft spacing, clear-of-paving rule, year-1 2 ft mulch + weekly irrigation, 2–4 wk harvest, `'Illinois Everbearing'` | Organic growers extension pub[^mofga_mulberry] |
| `uaex_popcorn` | *Ciboria carunculoides* symptoms strictly on fruit carpels, higher *M. alba* susceptibility, mummy removal | University extension pathology clinic[^uaex_popcorn] |
| `pmc8057602_ciboria` | Floral ascospore infection pathway, *C. carunculoides* vs. *Scleromitrula shiraiana*, early swollen drupelet signs | Peer-reviewed journal (OA)[^pmc8057602_ciboria] |
| `epmc_pmc12858321_ppd` | Psoralen/furocoumarin UVA (320–400 nm) phytophotodermatitis from *M. alba*, *M. rubra*, *M. nigra* sap | Peer-reviewed clinical report & review[^epmc_pmc12858321_ppd] |

## Key source disagreements preserved

- **Dermatitis classification:** NC State's *Morus alba* profile marks `Causes Contact Dermatitis: No` while flagging *M. rubra* as `Yes`[^ncsu_morus_alba][^ncsu_morus_rubra]. Clinical dermatology case and review evidence (`PMC12858321`) places all three species (*M. alba*, *M. rubra*, *M. nigra*) in the psoralen/UVA phytophotodermatitis risk group[^epmc_pmc12858321_ppd]; OKF claims keep both findings visible and recommend PPE during sunlit pruning.
- **Regional dormant windows:** RHS advises autumn to early/mid-winter in maritime UK conditions to avoid sap bleeding[^rhs_bleeding], while U.S. extensions such as NMSU specify November–February to avoid spring wetwood/slime flux[^nmsu_wetwood]; both align on cutting strictly during deep dormancy before sap rise.

## References

[^grin_morus_alba]: USDA ARS GRIN-Global Taxon: *Morus alba* L., https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24607
[^grin_morus_rubra]: USDA ARS GRIN-Global Taxon: *Morus rubra* L., https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24621
[^grin_morus_nigra]: USDA ARS GRIN-Global Taxon: *Morus nigra* L., https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24619
[^rhs_mulberry_grow]: RHS Grow Your Own: Mulberries, https://www.rhs.org.uk/fruit/mulberries/grow-your-own
[^rhs_bleeding]: RHS Advice: Bleeding from pruning cuts, https://www.rhs.org.uk/pruning/bleeding-from-cuts
[^nmsu_wetwood]: NMSU Extension: Dormant pruning and bacterial wetwood/slime flux, https://swyg.nmsu.edu/2005/111905.html
[^ncsu_morus_alba]: NC State Extension Gardener Plant Toolbox: *Morus alba*, https://plants.ces.ncsu.edu/plants/morus-alba/
[^ncsu_morus_rubra]: NC State Extension Gardener Plant Toolbox: *Morus rubra*, https://plants.ces.ncsu.edu/plants/morus-rubra/
[^uconn_morus_alba]: University of Connecticut Plant Database: *Morus alba*, https://plantdatabase.uconn.edu/detail.php?pid=291
[^purdue_morus_rubra]: Purdue Arboretum Explorer: *Morus rubra*, https://www.arboretum.purdue.edu/explorer/plants/453/
[^mofga_mulberry]: MOFGA: Grow Your Own Mulberries, https://www.mofga.org/resources/mulberries/mulberries/
[^uaex_popcorn]: University of Arkansas Extension Plant Health Clinic Newsletter Issue 14: Popcorn Disease, https://www.uaex.uada.edu/yard-garden/plant-health-clinic/docs/2011_Plant_Health_Clinic_Newsletters/Plant%20Health%20Clinic%20Newsletter-Issue%2014.pdf
[^pmc8057602_ciboria]: Lv et al. (2021), *Frontiers in Plant Science*, https://pmc.ncbi.nlm.nih.gov/articles/PMC8057602/
[^epmc_pmc12858321_ppd]: Kim & Lee (2026), Severe Phytophotodermatitis Caused by Mulberry Tree, Europe PMC Full Text XML, https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12858321/fullTextXML

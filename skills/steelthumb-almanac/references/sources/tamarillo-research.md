---
type: Source
title: 'Tamarillo Research Notes and Source Registry'
status: draft
sources:
  - id: grin_tamarillo
    title: 'USDA GRIN-Global: Solanum betaceum Cav.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=100825
  - id: rhs_tamarillo
    title: 'Royal Horticultural Society (RHS): Solanum betaceum'
    resource: https://www.rhs.org.uk/plants/300972/solanum-betaceum-f/details
  - id: morton_1987_tamarillo
    title: 'Morton, J. 1987. Tree Tomato (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/tree_tomato.html
  - id: rnzih_tamarillo
    title: 'RNZIH Plant Doctor (Blanchon, D.): Growing Tamarillos'
    resource: https://www.rnzih.org.nz/Plant_Doctor/Growing_tamarillos.htm
  - id: icraf_tamarillo
    title: 'World Agroforestry (ICRAF): Cyphomandra betacea (Uganda Monograph)'
    resource: https://apps.worldagroforestry.org/usefultrees/pdflib/Cyphomandra_betacea_UGA.pdf
  - id: jaramillo_2011_tamarillo
    title: 'Jaramillo et al. 2011. Detection of a complex of viruses in tamarillo orchards in Colombia (Trop. Plant Pathol. 36:150-159)'
    resource: https://www.scielo.br/j/tpp/a/9JJyKjHww54Xhn5fVJRpBGb/?lang=en
  - id: rhs_tomato_viruses
    title: 'Royal Horticultural Society (RHS): Tomato Viruses'
    resource: https://www.rhs.org.uk/disease/tomato-viruses
  - id: ucipm_prune_nematodes
    title: 'UC IPM: Dagger and Root-Knot Nematodes (Xiphinema and Meloidogyne)'
    resource: https://ipm.ucanr.edu/agriculture/prune/nematodes/
  - id: ucipm_nematodes
    title: 'UC IPM Floriculture & Ornamental Nurseries: Nematodes'
    resource: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: tamarillo-source-virus-epidemiology
      kind: descriptive
      statement: 'Molecular ELISA/RT-PCR surveys of 60 symptomatic Andean Colombian tamarillo plants detected viruses in 59 samples (led by Potyvirus 52/60, CMV 29/60, PLRV 29/60, ToMV 8/60, ToRSV 5/60), with PVYNTN and PLRV coat genes sharing >96 to 97% sequence identity with potato crops.'
      evidence:
        - source_id: jaramillo_2011_tamarillo
          relation: supports
          locator: 'Results & Sequencing'
    - id: tamarillo-source-spacing-divergence
      kind: descriptive
      statement: 'Published orchard spacing differs sharply across regions from dense 1.2 to 1.5 m Indian blocks and 1.5 to 1.8 x 2.5 to 3.0 m windy shelter spacings up to 2.5 to 3.0 m inside paired 4.25 m New Zealand alleys and 5.0 m square on fertile soil.'
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Culture'
---

Research compilation supporting [Tamarillo](../crops/tamarillo.md), [Establish and Sheltered-Train Tamarillo](../procedures/establish-tamarillo.md), [Prune, Mulch, and Defend Tamarillo Against Viruses](../procedures/care-for-tamarillo.md), and [Harvest, Scald-Peel, and Prepare Tamarillo](../procedures/harvest-tamarillo.md).

## Source Inventory and Coverage

| Source ID | Type / Institution | Verified Contribution |
| --- | --- | --- |
| `grin_tamarillo` | USDA ARS GRIN-Global | Current taxonomy *Solanum betaceum* Cav. (syn. *Cyphomandra betacea*), Andean Argentina/Bolivia origin[^grin_tamarillo] |
| `rhs_tamarillo` | Royal Horticultural Society (UK) | Tender `4–8 x 2.5–4 m` fast evergreen woody form, orange/red autumn fruit profile[^rhs_tamarillo] |
| `morton_1987_tamarillo` | Purdue NewCROP (`Fruits of Warm Climates`) | Comprehensive ecology & management: `3–5.5 m` brittle shallow roots, `-2.2 C` (`28 F`) kill, `"wet feet"` waterlogging death, windbreaks, seed vs `18–30 in` cuttings architecture, Year 1 `3–4 ft` heading, spring/fall harvest-shifting pruning, `20–30 kg/tree`, `4`-minute boiling-water skin peel, bitter flat seeds, indelible stain warning[^morton_1987_tamarillo] |
| `rnzih_tamarillo` | Royal New Zealand Inst. of Horticulture | Practical homeowner/orchard triage: coastal salt wind-burn vs frost, `"wet feet"`, incurable *Tamarillo Mosaic Virus*, zero digging near roots, `~5`-yr turnover[^rnzih_tamarillo] |
| `icraf_tamarillo` | World Agroforestry (ICRAF Uganda PDF) | Tropical highland zone (`1,000–2,000 m`), ~`2 yr` bearing, ~`100,000 seeds/kg`, deep drainage, coffee agroforestry notes[^icraf_tamarillo] |
| `jaramillo_2011_tamarillo` | *Trop. Plant Pathol.* (`36:150-159`) | Field pathology of `50–80%` Andean orchard decline (`59/60` samples positive: `Potyvirus` 52, `CMV` 29, `PLRV` 29, `ToMV` 8, `ToRSV` 5, `TSWV` 1, `AMV` 1), `>96–97%` identity with potato `PLRV`/`PVYNTN`, *Colletotrichum acutatum* anthracnose & *Meloidogyne* notes[^jaramillo_2011_tamarillo] |
| `rhs_tomato_viruses` | Royal Horticultural Society (UK) | Virus hygiene protocol (rogueing, hand washing, hot soapy wash + `Virkon S` tool sterilization, vector control)[^rhs_tomato_viruses] |
| `ucipm_prune_nematodes` | UC IPM Agricultural Guide | *Xiphinema* dagger nematodes transmitting nepoviruses (`ToRSV`, CRLV) + `4–24 in` moist soil sampling before perennial planting[^ucipm_prune_nematodes] |
| `ucipm_nematodes` | UC IPM Nursery Hygiene Guide | *Meloidogyne* root-knot clean-stock propagation on elevated benches with pasteurized media and zero runoff reuse[^ucipm_nematodes] |

## Key Empirical Highlights & Discrepancies

- <a id="tamarillo-source-virus-epidemiology"></a>Jaramillo et al. (2011) proved that symptomatic Colombian tamarillos regularly harbor **3 to 4 viruses simultaneously** (`Potyvirus`/`PVY` + `CMV` + `PLRV` + `ToRSV`/`ToMV`) and matched tamarillo `PVYNTN` and `PLRV` coat sequences at `>96–97%` identity with neighboring potato crops—confirming Solanaceae crop isolation is non-negotiable[^jaramillo_2011_tamarillo]. Note also that earlier New Zealand reporting highlights `TaMV` (`100%` regional incidence) and `"bootlace"` symptoms while recording `TMV` resistance in Morton[^morton_1987_tamarillo][^rnzih_tamarillo].
- <a id="tamarillo-source-spacing-divergence"></a>Orchard spacing recommendations are kept distinct by region/exposure: dense `1.2–1.5 m` Indian plantings, `0.8 x 2.0 m` thinned temporary rows, `1.5–1.8 x 2.5–3.0 m` windy self-sheltered stands, and wide New Zealand orchard paired-rows (`2.5–3.0 m` inside `4.25 m` alleys, up to `5.0 m` on very rich soils)[^morton_1987_tamarillo].
- Textual erratum logged: Morton's NewCROP HTML prints `"(12.5 cm)"` next to `"1/2 in"` for fruit stem length at harvest; `1/2 in` converts to `1.27 cm` (`~1.3 cm`), not `12.5 cm`, so collection procedures specify `~1.3 cm (1/2 in)`.

## Known Evidence Gaps

- Comparative cold-hardiness tolerances across red, amber, and gold tamarillo cultivar groups (`'Oratia Red'`, `'Bold Gold'`, `'Rothamer'`) under controlled frost trials were inaccessible due to offline New Zealand Tree Crops redirects (`treecrops.org.nz` `302`).
- Validated small-scale home orchard fertilization rates (`g N-P-K / tree / year`) calibrated for mulched shallow-root systems need empirical trial backing beyond general rich-soil organic mulch advice.

[^grin_tamarillo]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=100825
[^rhs_tamarillo]: https://www.rhs.org.uk/plants/300972/solanum-betaceum-f/details
[^morton_1987_tamarillo]: https://hort.purdue.edu/newcrop/morton/tree_tomato.html
[^rnzih_tamarillo]: https://www.rnzih.org.nz/Plant_Doctor/Growing_tamarillos.htm
[^icraf_tamarillo]: https://apps.worldagroforestry.org/usefultrees/pdflib/Cyphomandra_betacea_UGA.pdf
[^jaramillo_2011_tamarillo]: https://www.scielo.br/j/tpp/a/9JJyKjHww54Xhn5fVJRpBGb/?lang=en
[^rhs_tomato_viruses]: https://www.rhs.org.uk/disease/tomato-viruses
[^ucipm_prune_nematodes]: https://ipm.ucanr.edu/agriculture/prune/nematodes/
[^ucipm_nematodes]: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/

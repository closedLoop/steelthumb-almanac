---
type: Procedure
title: Establishing and Thinning Clustering Acai Stands across Varzea and Terra Firme Orchards
description: 'Orchard establishment, nursery shading, spacing (5x5 m or 14x7 m SAF), micro-sprinkler irrigation, selective 3-4 stem clump thinning (desbaste), and Atlantic Forest biosecurity procedure for Euterpe oleracea.'
status: draft
sources:
- id: embrapa-2025
  title: 'Cultivo do Açaizeiro em Terra Firme (Farias Neto, Embrapa CPAC 2025)'
  resource: https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1174949/1/CPAC-2025-Fruticultura-tropical-Acai.pdf
- id: embrapa-plantas-futuro
  title: 'Euterpe oleracea e E. precatoria (Oliveira et al., Plantas para o Futuro - Regiao Norte, Embrapa)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1144331/1/Plantas-para-o-Futuro-Norte-304-324.pdf
- id: embrapa-nogueira-1998
  title: 'Manejo de Açaizeiros Cultivados em Latossolo Amarelo na Amazônia (Nogueira et al., Rev. Bras. Frutic., Embrapa, 1998)'
  resource: https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/961317/1/Manejo-de-acaizeiros.pdf
- id: cattanio-2002
  title: 'Floristic Composition and Floodplain Ecology of Euterpe oleracea Varzea Stands (Cattanio et al., Rev. Bras. Bot., SciELO, 2002)'
  resource: https://www.scielo.br/j/rbb/a/xyYgqcVXzBTjxqRZmtvSPBK/?lang=en
- id: pmc-hybrid-edulis
  title: 'Hybridization and Genetic Introgression Risk Between Introduced Euterpe oleracea and Native Euterpe edulis (Francisconi et al., PMC12751509, 2025)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12751509/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: est-acai-site-irrigation
    kind: recommendation
    statement: 'Site upland Euterpe oleracea plantings in humid tropics (>80% RH, ~26-28 C, >2,000 mm rain or dry-season micro-sprinklers) on Latossolo amarelo or establish managed varzea floodplain stands without displacing native Euterpe edulis populations (where introgression occurs); keep seedlings under 50% nursery shade prior to field planting into 40 x 40 x 40 cm to 50 x 50 x 50 cm pits.'
    applicability:
      conditions: 'Nursery seedling rearing and Amazonian vs extra-Amazonian site clearance'
    quantity:
      property: nursery shade cloth level for young acai seedlings prior to field transplant
      value: 50
      unit: '%'
      basis: 'Embrapa upland seedling shading prior to full-sun adult canopy development'
    evidence:
    - source_id: embrapa-2025
      relation: supports
      locator: '50% nursery shade, 40 x 40 x 40 cm planting pits, micro-sprinklers, and boron checks'
    - source_id: embrapa-plantas-futuro
      relation: supports
      locator: 'Juvenile shade tolerance turning into full-sun demand for fruiting, >2,000 mm moisture, Gleissolo vs Latossolo amarelo'
    - source_id: cattanio-2002
      relation: supports
      locator: 'Tidal varzea ecology where aerial roots and lenticels drive natural stand vigor'
    - source_id: pmc-hybrid-edulis
      relation: supports
      locator: 'Biosecurity restriction near native Atlantic Forest E. edulis stands'
  - id: est-acai-spacing-thinning
    kind: recommendation
    statement: 'Lay out irrigated upland monocrops (such as ''BRS Para'' or ''BRS Pai d''Egua'') at 5 x 5 m (400 clumps/ha) or agroforestry SAF lines at 14 x 7 m, then thin excess basal suckers progressively to leave 3 stems/clump in intensive irrigated blocks or 4 stems/clump in rainfed Belem upland plantings.'
    applicability:
      conditions: 'First 3 years from flowering onward across monocrop and agroforestry clumps'
    quantity:
      property: target standard irrigated monocrop planting density
      value: 400
      unit: clumps/ha
      basis: '5 x 5 m spacing standard recommended in Embrapa guidelines'
    evidence:
    - source_id: embrapa-2025
      relation: supports
      locator: '5 x 5 m layout and 3-stem/clump management on irrigated BRS Pai d''Egua / BRS Para'
    - source_id: embrapa-plantas-futuro
      relation: supports
      locator: 'p. 311, p. 313, 400 touceiras/ha at 5 x 5 m and 14 x 7 m SAF spacing retaining up to 3 stems/clump'
    - source_id: embrapa-nogueira-1998
      relation: supports
      locator: '50 x 50 x 50 cm pits at 4 x 4 m; 4 stems/clump outyielding 6, 8, or unthinned 13 stems across 3 years'
  relations:
  - predicate: applies_to
    target: /crops/acai.md
---

This procedure covers propagation, biosecurity siting, pit establishment, irrigation, and selective multi-stem thinning (*desbaste*) for [acai](../crops/acai.md).

## 1. Climate, Biosecurity Siting, and Nursery Preparation

<a id="est-acai-site-irrigation"></a>
1. **Verify regional ecological boundaries**: Plant *E. oleracea* in native eastern Amazonian floodplains (*várzeas*) or humid upland *terra firme* zones (>80% relative humidity, ~26–28 °C mean, **>2,000 mm/year** moisture) rather than Atlantic Forest fragments harboring native *Euterpe edulis*, where exotic *E. oleracea* pollen introduces **genetic introgression** into threatened *E. edulis* populations[^embrapa-plantas-futuro][^pmc-hybrid-edulis].
2. **Rear seedlings under 50% shade, then move into full sun**: *E. oleracea* lacks prolonged seed dormancy and thrives in understory shade only as a juvenile—grow certified cultivars (`'BRS Pará'`, `'BRS Pai d'Égua'`) under **50% nursery shade** before planting out into sunny orchards required for heavy flowering[^embrapa-2025][^embrapa-plantas-futuro].
3. **Prepare planting pits and dry-season irrigation**: Dig **40 × 40 × 40 cm** (up to **50 × 50 × 50 cm**) planting pits amended with organic matter; install **micro-sprinkler irrigation** on *terra firme* upland sites to sustain fruiting across pronounced dry seasons and monitor upland soils for **boron deficiency**[^embrapa-2025][^embrapa-nogueira-1998]. On tidally flooded *várzea* alluvial soils (*Gleissolos*), native pneumatophores, lenticels, and aerenchyma adapt plants naturally to submerged episodes without drainage ditches[^embrapa-plantas-futuro][^cattanio-2002].

## 2. Spacing and Selective Clump Thinning (*Desbaste*)

<a id="est-acai-spacing-thinning"></a>
1. **Plant at functional canopy density**: Set monocrop fruit orchards at **5 × 5 m** (**400 clumps/ha**; regional alternatives include 4 × 4 m or 6 × 4 m), or widen to **14 × 7 m** in multi-strata agroforestry (SAF) systems intercropped with cacao, cupuaçu, or timber[^embrapa-2025][^embrapa-plantas-futuro][^embrapa-nogueira-1998].
2. **Thin overcrowded clumps down to 3–4 adult stems**: Leave healthy staggered replacement suckers rather than letting clumps choke into 10–13+ thin vegetative shoots[^embrapa-nogueira-1998]:
   - Modern Embrapa irrigated fruit plantations keep up to **3 well-spaced adult stems per clump** across staggered height tiers[^embrapa-2025][^embrapa-plantas-futuro].
   - In rainfed Belém *Latossolo amarelo* trials (`Nogueira et al. 1998`), keeping **4 stems/clump** maximized 3-year cumulative fruit yield (`4,166 kg/ha` across years 5–7) over 6, 8, or unthinned 13-stem controls, with basal sprout thinning tapering off naturally after roughly **3 years** of bearing[^embrapa-nogueira-1998].

[^embrapa-2025]: [Cultivo do Açaizeiro em Terra Firme (Farias Neto, Embrapa CPAC 2025)](https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1174949/1/CPAC-2025-Fruticultura-tropical-Acai.pdf)
[^embrapa-plantas-futuro]: [Euterpe oleracea e E. precatoria (Oliveira et al., Plantas para o Futuro - Regiao Norte, Embrapa)](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1144331/1/Plantas-para-o-Futuro-Norte-304-324.pdf)
[^embrapa-nogueira-1998]: [Manejo de Açaizeiros Cultivados em Latossolo Amarelo na Amazônia (Nogueira et al., Rev. Bras. Frutic., Embrapa, 1998)](https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/961317/1/Manejo-de-acaizeiros.pdf)
[^cattanio-2002]: [Floristic Composition and Floodplain Ecology of Euterpe oleracea Varzea Stands (Cattanio et al., Rev. Bras. Bot., SciELO, 2002)](https://www.scielo.br/j/rbb/a/xyYgqcVXzBTjxqRZmtvSPBK/?lang=en)
[^pmc-hybrid-edulis]: [Hybridization and Genetic Introgression Risk Between Introduced Euterpe oleracea and Native Euterpe edulis (Francisconi et al., PMC12751509, 2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12751509/)

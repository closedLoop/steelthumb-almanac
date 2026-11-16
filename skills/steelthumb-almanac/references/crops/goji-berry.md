---
type: Crop
title: Goji berry
description: 'Solanaceous Lycium barbarum L. and L. chinense Mill. shrubs requiring sharp drainage in neutral-to-alkaline soil to prevent Phytophthora and Fusarium root rots, Solanaceae mildew/gall-mite checks, gentle non-bruising harvest, and low-heat tray drying.'
status: draft
sources:
- id: grin-barbarum
  title: 'USDA-ARS GRIN-Global — Lycium barbarum L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=22939
- id: grin-chinense
  title: 'USDA-ARS GRIN-Global — Lycium chinense Mill.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=22942
- id: usu-goji
  title: 'Utah State University Extension — Goji in the Garden'
  resource: https://extension.usu.edu/yardandgarden/research/goji-in-the-garden.pdf
- id: uarizona-goji
  title: 'University of Arizona Cooperative Extension — Goji Berries (AZ Backyard Gardener #218)'
  resource: https://extension.arizona.edu/sites/default/files/attachment/GogiBerries.pdf
- id: rhs-goji
  title: 'RHS — Goji berries'
  resource: https://www.rhs.org.uk/fruit/goji-berries/grow-your-own
- id: ars-fusarium
  title: 'USDA-ARS (Xu et al., 2024) — Fusarium redolens goji root rot'
  resource: https://www.ars.usda.gov/research/publications/publication/?seqNo115=399367
- id: sun-fusarium
  title: 'Sun et al. (2024) — First report of root rot of goji (Lycium barbarum) caused by Fusarium sambucinum'
  resource: https://oajournals.fupress.net/index.php/pm/article/view/15146
- id: oo-anthracnose
  title: 'Oo et al. (2016) — Colletotrichum fioriniae anthracnose and oomycete/mildew threats on Lycium chinense'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5287167/
- id: yeh-mildew
  title: 'Yeh et al. (2021) — Arthrocladiella mougeotii powdery mildew on Lycium chinense'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7788129/
- id: defra-kuko
  title: 'UK Defra Plant Health Risk Register — Aceria kuko (Goji gall mite) PRA'
  resource: https://planthealthportal.defra.gov.uk/pests-and-diseases/uk-plant-health-risk-register/downloadExternalPra.cfm?id=3806
- id: eppo-kuko
  title: 'EPPO Reporting Service — Aceria kuko on Lycium spp., Capsicum annuum, and Solanum nigrum'
  resource: https://gd.eppo.int/reporting/article-2439
- id: zhang-warfarin
  title: 'Zhang et al. (2015) — Goji (Gouqizi) interaction with warfarin anticoagulation'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5598317/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: species-identity
    kind: descriptive
    statement: 'Cultivated goji berry comprises two self-fruitful deciduous woody shrubs in Solanaceae: Lycium barbarum L. (Ningxia wolfberry, primary commercial dried berry) and Lycium chinense Mill. (Chinese boxthorn / teaplant, used both for fruit and edible leaves as a leafy vegetable or tea).'
    applicability:
      conditions: 'Named Lycium barbarum and L. chinense selections; native North American desert species such as pale wolfberry (Lycium pallidum) differ taxonomically.'
    evidence:
    - source_id: grin-barbarum
      relation: supports
      locator: 'Taxon Lycium barbarum L. (Solanaceae)'
    - source_id: grin-chinense
      relation: supports
      locator: 'Taxon Lycium chinense Mill. — Economic uses (fruit and leafy vegetable)'
    - source_id: usu-goji
      relation: supports
      locator: 'Uses (fruit and edible leaves for tea)'
    - source_id: uarizona-goji
      relation: qualifies
      locator: 'Self-fruitful Zones 4-7 and native Lycium pallidum caution'
  - id: alkaline-drainage-root-rot
    kind: recommendation
    statement: 'Plant goji in full sun and fast-draining neutral-to-alkaline soil (optimal pH 7.0 to 8.0), strictly avoiding acidic soils and soggy clay where Solanaceae collar and root rots caused by Phytophthora nicotianae, P. drechsleri, Fusarium redolens, and F. sambucinum destroy fibrous roots and cause dark-brown vascular root staining—with F. redolens also threatening potato, tomato, eggplant, and pepper.'
    quantity:
      property: target_soil_ph
      min: 7.0
      max: 8.0
      unit: pH
    applicability:
      conditions: 'Elevated mounding/berming or sandy-loam/gritty amendments are required in heavy clay or rainy maritime climates.'
    evidence:
    - source_id: usu-goji
      relation: supports
      locator: 'Site and Soil (pH 7-8; dislikes acid and wet heavy clay)'
    - source_id: uarizona-goji
      relation: supports
      locator: 'Site requirements (pH 7-8)'
    - source_id: rhs-goji
      relation: supports
      locator: 'Free-draining soil requirement'
    - source_id: ars-fusarium
      relation: supports
      locator: 'Fusarium redolens vascular staining, root loss, and Solanaceae crop risk'
    - source_id: sun-fusarium
      relation: supports
      locator: 'Fusarium sambucinum and Phytophthora nicotianae collar/root rot of L. barbarum'
    - source_id: oo-anthracnose
      relation: supports
      locator: 'Phytophthora drechsleri and P. nicotianae on Lycium chinense'
  - id: pruning-wood-disagreement
    kind: descriptive
    statement: 'Regional horticultural sources differ on fruiting wood age: North American arid-summer guides report flowering and fruiting on current-season shoots (stimulating lateral spurs by winter shortening 6 to 18 inches and summer tipping 2 to 3 inches), whereas UK RHS guidance notes goji fruits on previous year''s shoots and restricts pruning to light late-winter dead/crossing thinning.'
    applicability:
      conditions: 'Match pruning severity to local climate and cultivar wood habit; always avoid summer shear-off if unsure whether your selection blooms predominantly on 1-year wood.'
    evidence:
    - source_id: usu-goji
      relation: supports
      locator: 'Pruning (shorten laterals 6-18 in dormant; summer tip top 2-3 in)'
    - source_id: uarizona-goji
      relation: supports
      locator: 'Current-year wood fruiting and year 3-4 suckering'
    - source_id: rhs-goji
      relation: contradicts
      locator: 'Pruning (fruits on previous year''s wood)'
  - id: solanaceae-mildew-mite-checks
    kind: recommendation
    statement: 'Inspect foliage regularly for powdery mildew (Arthrocladiella mougeotii, distinct in mycology though grouped under Sphaerotheca in older Utah garden sheets) and eriophyid gall mites (Aceria kuko or Aceria pallida); remove nearby nightshade weeds (Solanum nigrum), peppers, and eggplants that host A. kuko, inspect incoming nursery stock, and prefer open drip-irrigated canopies over evening overhead sprinkling.'
    applicability:
      conditions: 'Arid-summer and greenhouse/nursery stock pathways; sulfur applications must wait until temperatures drop below 90 degF to avoid leaf burn.'
    evidence:
    - source_id: usu-goji
      relation: supports
      locator: 'Powdery mildew, Aceria kuko mite controls (< 90 degF sulfur/soap), and Solanaceae hosts'
    - source_id: yeh-mildew
      relation: supports
      locator: 'Host-specific Arthrocladiella mougeotii identification on Lycium chinense'
    - source_id: defra-kuko
      relation: supports
      locator: 'Aceria kuko overwintering in bud scales/bark crevices and nursery stock pathway'
    - source_id: eppo-kuko
      relation: supports
      locator: 'Aceria kuko host range spanning Lycium spp., Capsicum annuum, and Solanum nigrum'
  - id: warfarin-and-solanaceae-caution
    kind: recommendation
    statement: 'Inform anyone taking warfarin anticoagulants to consult their clinician before consuming goji berries, teas, juices, or wines—clinical case reports document elevated INR and bleeding risk above roughly 6 to 12 g dry goji—and restrict foraging/consumption to verified L. barbarum or L. chinense rather than unverified wild Solanaceae or poorly vetted native wolfberries.'
    applicability:
      conditions: 'Dietary drug-nutrient caution (warfarin/INR elevation) and Solanaceae taxon verification.'
    evidence:
    - source_id: zhang-warfarin
      relation: supports
      locator: 'Warfarin-Gouqizi elevated INR and bleeding > 6-12 g/day'
    - source_id: uarizona-goji
      relation: supports
      locator: 'Caution distinguishing cultivated goji from native Lycium pallidum'
---

# Goji berry

<a id="species-identity"></a>
Cultivated goji berry comprises two self-fruitful deciduous woody shrubs in Solanaceae: *Lycium barbarum* L. (Ningxia wolfberry, primary commercial dried berry)[^grin-barbarum] and *Lycium chinense* Mill. (Chinese boxthorn / teaplant, used both for fruit and edible leaves as a leafy vegetable or tea).[^grin-chinense][^usu-goji][^uarizona-goji]

<a id="alkaline-drainage-root-rot"></a>
Plant goji in full sun and fast-draining neutral-to-alkaline soil (optimal pH 7.0 to 8.0),[^usu-goji][^uarizona-goji] strictly avoiding acidic soils and soggy clay[^rhs-goji] where Solanaceae collar and root rots caused by *Phytophthora nicotianae*, *P. drechsleri*, *Fusarium redolens*, and *F. sambucinum* destroy fibrous roots and cause dark-brown vascular root staining—with *F. redolens* also threatening potato, tomato, eggplant, and pepper.[^ars-fusarium][^sun-fusarium][^oo-anthracnose]

<a id="pruning-wood-disagreement"></a>
Regional horticultural sources differ on fruiting wood age: North American arid-summer guides report flowering and fruiting on current-season shoots (stimulating lateral spurs by winter shortening 6 to 18 inches and summer tipping 2 to 3 inches),[^usu-goji][^uarizona-goji] whereas UK RHS guidance notes goji fruits on previous year's shoots and restricts pruning to light late-winter dead/crossing thinning.[^rhs-goji]

<a id="solanaceae-mildew-mite-checks"></a>
Inspect foliage regularly for powdery mildew (*Arthrocladiella mougeotii*,[^yeh-mildew] distinct in mycology though grouped under *Sphaerotheca* in older Utah garden sheets) and eriophyid gall mites (*Aceria kuko* or *Aceria pallida*); remove nearby nightshade weeds (*Solanum nigrum*), peppers, and eggplants that host *A. kuko*, inspect incoming nursery stock, and prefer open drip-irrigated canopies over evening overhead sprinkling.[^usu-goji][^defra-kuko][^eppo-kuko]

<a id="warfarin-and-solanaceae-caution"></a>
Inform anyone taking warfarin anticoagulants to consult their clinician before consuming goji berries, teas, juices, or wines—clinical case reports document elevated INR and bleeding risk above roughly 6 to 12 g dry goji[^zhang-warfarin]—and restrict foraging/consumption to verified *L. barbarum* or *L. chinense* rather than unverified wild Solanaceae or poorly vetted native wolfberries.[^uarizona-goji]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Select verified *Lycium barbarum* or *L. chinense* (self-fruitful); inspect arrival stock closely for woody leaf/bud galls (*Aceria kuko* / *A. pallida*); see [Establish goji berry plantings](../procedures/establish-goji-berry.md) |
| Site / Soil / pH | Full hot sun, sharp internal drainage, neutral-to-alkaline `pH 7.0–8.0`; avoid acid sites, wet heavy clay, and low frost pockets or rotated Solanaceae wilt ground carrying *Fusarium* / *Phytophthora* |
| Planting / Spacing | US rows `2–4 ft` in-row x `6–8 ft` aisles (`>= 2 m` RHS wall/wire training); mulch root zone; support sprawling 4–5 ft arching canes on simple wires or stakes; drip-irrigate ~1 in/wk avoiding overhead spray |
| Care / Pruning / Fertility | Avoid heavy nitrogen fertilizing (pushes rank mildew-prone shoots over fruit); dormant thin dead canes and dig out year 3+ suckers; follow USU lateral shortening (6–18 in) + summer tipping (2–3 in) only where fruiting on current wood, vs. light RHS 1-yr-wood thinning |
| Diagnostics / Investigate | (1) Raised green/black leaf galls -> *Aceria* gall mites (trace Solanaceae/nightshade bridge hosts; treat dormant 2% oil or < 90 °F oil/soap/sulfur); (2) White summer leaf powder -> *Arthrocladiella mougeotii* (thin airflow, stop evening overhead water); (3) Sudden wilting + missing fibrous roots + dark-brown root vascular streak -> *Fusarium* / *Phytophthora* collar-root rot; (4) Dark sunken berry lesions -> *Colletotrichum* anthracnose; (5) Sunken blossom scars -> blossom-end rot |
| Harvest & Postharvest | Fresh goji bruises on touch and oxidizes black within hours; harvest ~35 d post-bloom only by pulling sideways gently or shaking ripe berries onto a suspended clean sheet in cool weather; never stack wet; dry at 105 °F (~3 days) or staged 40–60 °C hot air trays to preserve carotenoids/polysaccharides; refrigerate fresh <= ~2 weeks in [Harvest and dry goji berry](../procedures/harvest-goji-berry.md) |
| Safety / Toxins / Lookalikes | Warfarin drug interaction (INR elevation / bleeding above ~6–12 g dry fruit or teas/extracts); thorny stems require gloves; distinguish cultivated *L. barbarum*/*L. chinense* from wild *Lycium pallidum* and toxic ornamental Solanaceae |
| Sources & Gaps | [Source inspection](../sources/goji-berry-research.md) records root-rot pathogen IDs, *Aceria* host lists, drying temperatures, and unassessed *L. barbarum* vs. *L. chinense* cold-hardiness splits |

Species-by-species cold-hardiness limits distinguishing commercial *L. barbarum* cultivars from *L. chinense* leaf-type selections, exact *Phytophthora* biological control drainage thresholds, and fresh-market modified-atmosphere packaging shelf-life curves remain outside this initial scope. No supplied field report is attached.

[^grin-barbarum]: [USDA-ARS GRIN-Global — Lycium barbarum L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=22939).
[^grin-chinense]: [USDA-ARS GRIN-Global — Lycium chinense Mill.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=22942).
[^usu-goji]: [Utah State University Extension — Goji in the Garden](https://extension.usu.edu/yardandgarden/research/goji-in-the-garden.pdf).
[^uarizona-goji]: [University of Arizona Cooperative Extension — Goji Berries (AZ Backyard Gardener #218)](https://extension.arizona.edu/sites/default/files/attachment/GogiBerries.pdf).
[^rhs-goji]: [RHS — Goji berries](https://www.rhs.org.uk/fruit/goji-berries/grow-your-own).
[^ars-fusarium]: [USDA-ARS (Xu et al., 2024) — Fusarium redolens goji root rot](https://www.ars.usda.gov/research/publications/publication/?seqNo115=399367).
[^sun-fusarium]: [Sun et al. (2024) — First report of root rot of goji (Lycium barbarum) caused by Fusarium sambucinum](https://oajournals.fupress.net/index.php/pm/article/view/15146).
[^oo-anthracnose]: [Oo et al. (2016) — Colletotrichum fioriniae anthracnose and oomycete/mildew threats on Lycium chinense](https://pmc.ncbi.nlm.nih.gov/articles/PMC5287167/).
[^yeh-mildew]: [Yeh et al. (2021) — Arthrocladiella mougeotii powdery mildew on Lycium chinense](https://pmc.ncbi.nlm.nih.gov/articles/PMC7788129/).
[^defra-kuko]: [UK Defra Plant Health Risk Register — Aceria kuko (Goji gall mite) PRA](https://planthealthportal.defra.gov.uk/pests-and-diseases/uk-plant-health-risk-register/downloadExternalPra.cfm?id=3806).
[^eppo-kuko]: [EPPO Reporting Service — Aceria kuko on Lycium spp., Capsicum annuum, and Solanum nigrum](https://gd.eppo.int/reporting/article-2439).
[^zhang-warfarin]: [Zhang et al. (2015) — Goji (Gouqizi) interaction with warfarin anticoagulation](https://pmc.ncbi.nlm.nih.gov/articles/PMC5598317/).

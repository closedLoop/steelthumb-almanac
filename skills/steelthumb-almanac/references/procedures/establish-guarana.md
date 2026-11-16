---
title: Establish Guarana
type: Procedure
status: draft
categories:
- herb-spice-flower
- procedure
summary: Propagate clonal guarana cuttings (or immediate fresh seeds) in humid, well-aerated mist nurseries and establish young plants in mounded, temporarily shaded 5 × 5 m terra firme pits.
updated: '2026-11-14'
sources:
- id: embrapa-sistema-2005
  title: 'Cultura do Guaranazeiro no Amazonas (4th ed., Sistemas de Produção 2)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/678408/1/SistemaProdGuarana.pdf
  license: Institutional publication
- id: embrapa-rondonia-2011
  title: 'Instruções para o cultivo do guaranazeiro em Rondônia (Embrapa Folder)'
  resource: https://www.infoteca.cnptia.embrapa.br/bitstream/doc/950541/1/folderguaranazeiro.pdf
  license: Institutional publication
- id: arruda-2007-cuttings
  title: 'Enraizamento de estacas herbáceas de guaranazeiro em diferentes substratos (Ciênc. agrotec. 31(1):236–241)'
  resource: https://www.scielo.br/j/cagro/a/tTGhQkznjch6L3McZLZMQFL/?format=pdf&lang=pt
  license: CC-BY
- id: nascimento-2023-review
  title: 'Guarana propagation strategies: a review (Brazilian Journal of Biology)'
  resource: https://www.scielo.br/j/bjb/a/6TrbZHTQSfXWsQTq3f3vsBc/?lang=en
  license: CC-BY
- id: embrapa-brasil50-2023
  title: 'Brasil em 50 Alimentos: Guaraná (Embrapa 2023)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160571/1/Guarana-Brasil50Alimentos.pdf
  license: Institutional publication
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/guarana.md
  claims:
  - id: establish-guarana-seed-vs-cutting
    kind: recommendation
    statement: Sow recalcitrant guarana seeds immediately after pod extraction only for breeding or BRS-Noçoquém production (expecting 60–180 days germination and 12 months in the nursery), and rely on semi-herbaceous nodal cuttings from fertilized mother gardens for commercial orchards requiring anthracnose resistance and uniform 1.0–1.5 kg/plant/year yields.
    applies_when: Choosing propagation stock prior to wet-season planting.
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: nascimento-2023-review
      relation: supports
    - source_id: embrapa-brasil50-2023
      relation: qualifies
  - id: establish-guarana-nursery-shade-mist
    kind: recommendation
    statement: Root single-node cuttings in 23 × 18 cm black polybags (with ≥24 5-mm drain holes in the bottom third) under 70% shade cloth and intermittent misting synchronized to leaf transpiration for the first 90 days—because mist failure kills unrooted cuttings within ~2 hours—before shifting to 40–50% shade until transplant at 7–9 months.
    applies_when: Rooting and growing out clonal stock in tropical nursery houses.
    quantity:
      property: rooting_mist_duration
      unit: d
      value: 90
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
  - id: establish-guarana-substrate-aeration
    kind: recommendation
    statement: Fill nursery bags with high-porosity media—either Embrapa's 4:1 forest topsoil-to-sand mix amended with 3 kg/m3 single superphosphate and a 1–2 cm surface sand cap, or commercial vegetable substrate / 1:1 poultry manure + ≤10 mm sieved charcoal—while avoiding dense unamended soil + manure blends that suffocate new roots.
    applies_when: Mixing and packing rooting containers before cutting insertion.
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: arruda-2007-cuttings
      relation: supports
    - source_id: nascimento-2023-review
      relation: supports
  - id: establish-guarana-cutting-and-iba
    kind: recommendation
    statement: Harvest semi-herbaceous non-woody shoots (excluding very soft apical tips) between 05:00 and 07:00 during the March–May flush, trim each cutting 2–3 cm above one bud with one pair of halved leaflets, keep cool and moist in insulated coolers (≤30 hours), and treat bases with 2,000 ppm IBA in inert talc per Embrapa protocol—noting that easy-rooting clones (such as BRS-Amazonas) root well without exogenous auxin while harder-to-root clones or high doses (>4,000–8,000 ppm) show genotype-specific inhibition.
    applies_when: Collecting and sticking cuttings from fertilized clonal mother plants.
    quantity:
      property: iba_talc_concentration
      unit: ppm
      value: 2000
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: nascimento-2023-review
      relation: qualifies
  - id: establish-guarana-field-pits-shade
    kind: recommendation
    statement: Dig 40 × 40 × 40 cm pits on 5 × 5 m centers at least 30 days early, backfill topsoil blended with cured manure plus phosphate/lime slightly proud of surrounding grade to avoid water pooling, transplant hardy plants (≥2 full compound leaves) on overcast rainy-season days (December–March), and erect three 1-m crossed palm fronds (one east, two west) to shield young foliage from afternoon sun.
    applies_when: Field outplanting on well-drained upland capoeira or cleared pasture.
    quantity:
      property: pit_depth
      unit: cm
      value: 40
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: embrapa-rondonia-2011
      relation: supports
---

# Establish Guarana

This procedure details nursery propagation and field establishment for [Guarana](../crops/guarana.md). Because guarana seeds are recalcitrant and seedlings suffer high segregation and anthracnose losses, Embrapa Amazônia Ocidental recommends clonal semi-herbaceous stem cuttings for commercial orchards alongside immediate sowing only where resistant seed stock (`BRS-Noçoquém`) or breeding stock is required.

## Propagation Stock: Recalcitrant Seed vs. Clonal Cuttings

<a id="establish-guarana-seed-vs-cutting"></a>
- **If propagating by seed (`BRS-Noçoquém` or breeding lots):** Depulp and wash seeds cleanly right after capsule split and **sow immediately without drying or chilling**, because recalcitrant guarana seeds lose viability rapidly under desiccation [^arruda-2007-cuttings] [^nascimento-2023-review]. Even fresh seeds lack an externally differentiated radicle and emerge slowly over 60–180 days (40–70 days in damp sawdust; 90–150 days in sand), requiring roughly 12 months in the nursery before field planting [^nascimento-2023-review] [^embrapa-sistema-2005]. Expect unselected open-pollinated seedlings to yield low and variable crops and suffer ~80% anthracnose attrition by year 4 [^embrapa-sistema-2005] [^embrapa-rondonia-2011], whereas Embrapa later released `BRS-Noçoquém` as its first disease-resistant seed-propagated cultivar alongside 18 clonal cultivars [^embrapa-brasil50-2023].
- **If propagating by clonal cuttings (commercial standard):** Source healthy, anthracnose-resistant clonal cultivars (`BRS-Amazonas`, `BRS-Maués`, `BRS-CG611`, `BRS-CG648`, `BRS-CG882`, `BRS-CG612`) maintained under balanced fertilization, raising cutting survival above 60%–88% and orchard yields to a uniform 1.0–1.5 kg/plant/year compared with traditional seed-grown stands [^embrapa-sistema-2005] [^arruda-2007-cuttings] [^nascimento-2023-review] [^embrapa-brasil50-2023].

## Clonal Nursery Setup & Substrates

<a id="establish-guarana-nursery-shade-mist"></a>
1. **Site & shade house:** Locate the nursery near reliable clean water on flat or slightly sloped ground; if underlying soil is heavy clay, lay a **≥10 cm sand drainage bed** underneath bags so pot bases never sit in standing water [^embrapa-sistema-2005]. Frame at 2.2 m height with **70% shade cloth** over the rooting zone (reducing to **40–50% shade** plus perimeter windbreak cloth for the grow-out zone) [^embrapa-sistema-2005].
2. **Intermittent mist system:** Install mist nozzles controlled by an evaporation balance trigger (`balança de evaporação`) keeping leaflet surfaces coated in a thin film throughout daylight for the first **90 days** [^embrapa-sistema-2005]. Unrooted guarana cuttings lose turgor and die in **~2 hours** if misting fails [^embrapa-sistema-2005]. Set bags *between* overhead lines rather than directly under nozzles to prevent heavy dripping [^embrapa-sistema-2005].

<a id="establish-guarana-substrate-aeration"></a>
3. **Containers & aerated media:** Use black polybags measuring **23 × 18 cm (0.15 mm gauge)** with at least **24 holes (5 mm)** punched in the bottom third for drainage [^embrapa-sistema-2005]. Choose an open, oxygen-permeable substrate:
   - *Embrapa standard:* 4 parts forest topsoil (`terriço da mata`) : 1 part washed sand (v/v) + **3 kg/m³ single superphosphate**, lightly tamped to remove large voids and topped with **1–2 cm washed sand** to check crusting and weeds [^embrapa-sistema-2005].
   - *High-porosity alternative (Arruda et al.):* Commercial vegetable potting mix (55.9% average rooting across 12 clones; `BRS-Amazonas` reached 88.2%) or **50% poultry manure + 50% charcoal** sieved to `≤10 mm` (49.3% average), both outperforming heavy 50% soil + 50% manure mixes that induce root hypoxia [^arruda-2007-cuttings] [^nascimento-2023-review].

## Cutting Collection, Sticking & Nursery Care

<a id="establish-guarana-cutting-and-iba"></a>
1. **Timing & harvest:** Collect newly hardened, non-woody **herbaceous current-season shoots** during the vegetative flush (March–May in Amazonas) between **05:00 and 07:00** to minimize transpirational stress, discarding soft green shoot tips [^embrapa-sistema-2005].
2. **Cutting geometry & transport:** Trim single-node cuttings with **one axillary bud and one pair of opposite leaflets cut in half** to curb transpiration, slicing on a bevel **2–3 cm above the bud** to limit dieback [^embrapa-sistema-2005]. Keep bundled cuttings damp inside insulated polystyrene boxes—viable for up to **30 hours** before sticking [^embrapa-sistema-2005].
3. **Auxin treatment (context-dependent):** Embrapa's 2005 production manual prepares a **2,000 ppm IBA dry talc dust** (5 g indole-3-butyric acid shaken 20 min with 2,400 g inert talc in an inflated plastic bag) and touches cutting bases before inserting **one-third of their length** into a 3–5 cm dibble hole at ~80 bags/m² [^embrapa-sistema-2005]. However, clonal trials report that easy-rooting cultivars such as `BRS-Amazonas` root well without exogenous IBA, high concentrations (8,000 ppm, or moderate doses in sensitive genotypes like `BRS-CG372`) can depress survival, and 2,000 ppm mainly enhances root volume and dry biomass [^nascimento-2023-review].
4. **Grow-out (Months 3–9):** At 90 days, reduce density to ~50 bags/m², transition misting to daily irrigation as needed, apply **25 mL/plant** every 30 days of a freshly mixed solution (200 g urea + 200 g KCl per 20 L water) before watering, scout every 20 days for *Liothrips adisi*, rogue any plants showing anthracnose or witches'-broom, and **stop fertilizer 30 days before field transplant** [^embrapa-sistema-2005]. Select hardy stock with **≥2 fully expanded compound leaves** and shield plants from wind and root shock in transit [^embrapa-sistema-2005] [^embrapa-rondonia-2011].

## Field Site Prep, Transplanting & Shading

<a id="establish-guarana-field-pits-shade"></a>
1. **Site clearing & tillage:** Prefer cleared *capoeira* or degraded pasture over primary forest; rip or plow compacted pastures ahead of staking and clear decaying forest logs/stumps whose fungal colonization triggers *Ganoderma philippii* red root rot [^embrapa-sistema-2005]. Terrace slopes on contour where erosion threatens [^embrapa-sistema-2005].
2. **Staking & pre-dug pits (30 days before planting):** Stake rows at **5 × 5 m (400 plants/ha)** using green wooden stakes to deter termites [^embrapa-sistema-2005] [^embrapa-rondonia-2011]. Scrape aside the top 5 cm of dark organic topsoil across a 1 m radius, excavate **40 × 40 × 40 cm pits**, blend the reserved dark topsoil with **≥10–20 L cured cattle manure** (or 4–7 L poultry manure), **100–150 g phosphate fertilizer** (single or triple superphosphate, plus 150 g agricultural lime where soil acidity requires amendment per Rondônia guidance), and refill so pit soil sits **flush or slightly mounded above surrounding grade**—never sunken into a water-holding dish [^embrapa-sistema-2005] [^embrapa-rondonia-2011].
3. **Planting & initial shade:** Reopen a root-ball hole during steady rainy-season overcast weather (December–March), slit and slide off the black polybag cleanly without fracturing the root ball, align the root-ball top strictly level with field grade, firm soil with a wooden dibble to remove air pockets, and immediately shelter each plant with **three 1-m bevel-cut palm fronds** driven at an angle—**one on the eastern side and two on the western side** against harsher afternoon sun (or interplant temporary cassava 3 months beforehand) [^embrapa-sistema-2005] [^embrapa-rondonia-2011].

## Immediate Post-Plant Care

During Years 1–2, hand-weed a **0.5 m radius clean ring** (expanding up to 1.5 m per Rondônia guidance) with minimal soil disturbance so shallow roots are uninjured, lay cut weed biomass as dry-season mulch **kept away from direct stem contact**, intercrop compatible annuals if desired, and mow alleys whenever growth exceeds 40 cm [^embrapa-sistema-2005] [^embrapa-rondonia-2011].

[^embrapa-sistema-2005]: Pereira JCR (ed.) 2005 — *Cultura do Guaranazeiro no Amazonas* (4th ed., Embrapa Amazônia Ocidental) ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/678408/1/SistemaProdGuarana.pdf))
[^embrapa-rondonia-2011]: Costa & Ferreira 2011 — *Instruções para o cultivo do guaranazeiro em Rondônia* ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/bitstream/doc/950541/1/folderguaranazeiro.pdf))
[^arruda-2007-cuttings]: Arruda et al. 2007 — *Enraizamento de estacas herbáceas de guaranazeiro* ([scielo.br](https://www.scielo.br/j/cagro/a/tTGhQkznjch6L3McZLZMQFL/?format=pdf&lang=pt))
[^nascimento-2023-review]: Nascimento et al. — *Guarana propagation strategies: a review* ([scielo.br](https://www.scielo.br/j/bjb/a/6TrbZHTQSfXWsQTq3f3vsBc/?lang=en))
[^embrapa-brasil50-2023]: Embrapa 2023 — *Brasil em 50 Alimentos: Guaraná* ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160571/1/Guarana-Brasil50Alimentos.pdf))

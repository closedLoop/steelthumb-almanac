---
title: Establish Kola Nut
type: Procedure
status: draft
categories:
- herb-spice-flower
- procedure
summary: Propagate recalcitrant fresh kola seeds by moist curing, scarification, or mini-nut cotyledon excision, or root semi-lignified cuttings into rigid baskets for 10 × 10 m cross-compatible orchards.
updated: '2026-11-14'
sources:
- id: asogwa-2012-crin
  title: 'A Review of Kola Production, Processing and Utilization in Nigeria (Asogwa et al. 2012)'
  resource: http://idosi.org/aejaes/jaes12(1)12/6.pdf
  license: Open Access Journal
- id: icraf-vegetative-2006
  title: 'Vegetative Propagation of Tropical Agroforestry Trees (ICRAF Lecture Note)'
  resource: https://apps.worldagroforestry.org/projects1/allanblackia/workshop/2006/sessions/s2/2.4%20and%202.5%20vegetative%20propagation%20lecture%20note.pdf
  license: Institutional publication
- id: crin-kola-programme
  title: 'Cocoa Research Institute of Nigeria (CRIN): Kola Research Programme'
  resource: https://crin.gov.ng/programmes/kola/
  license: Institutional publication
- id: areola-2026-kola
  title: 'Ecological factors and agronomic management of Cola species in Nigeria (Areola et al. 2026)'
  resource: https://africanscholarpub.com/ajbar/article/download/1269/1256
  license: Open Access Journal
- id: boladale-2026-seed
  title: 'Seed curing devices and cotyledon excision (mini-nut) effects on Cola nitida germination (Boladale et al. 2026)'
  resource: https://www.journal.funaab.edu.ng/index.php/JAgSE/article/download/2595/2045
  license: Open Access Journal
- id: icraf-cola-nitida
  title: 'Agroforestree Database: Cola nitida Species Profile (Orwa et al. 2009)'
  resource: https://apps.worldagroforestry.org/treedb2/AFTPDFS/Cola_nitida.PDF
  license: Institutional publication
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/kola-nut.md
  claims:
  - id: establish-kola-compatible-stock
    kind: recommendation
    statement: Source clonal propagation material or cross-compatible seed progenies separately for C. nitida and C. acuminata (never mixing species in the same orchard because interspecific hybrids produce sterile trees), and always establish at least five unrelated seedlings or mixed cross-compatible clones such as CRIN pollinizer AA231 paired with high-yielding selections.
    applies_when: Selecting nursery mother stock or orchard block layout.
    evidence:
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: icraf-vegetative-2006
      relation: supports
    - source_id: areola-2026-kola
      relation: supports
  - id: establish-kola-recalcitrant-seed-prep
    kind: recommendation
    statement: Keep harvested seeds damp in shade (recalcitrant nuts die if dried or frozen), select large mature nuts ≥15 g, break physiological dormancy via 45-day humid curing plus scarifying/trimming the coat (~1 cm distal to hilum) with a 24–48 h soak or Boladale et al. cotyledon-excision 'mini-nut' method retaining 25–50% of cotyledon tissue, and sow horizontally 3 cm deep in shaded moist sawdust boxes before potting into topsoil bags for 6–8 months.
    applies_when: Raising rootstocks or seed-grown stands in shaded humid nurseries.
    quantity:
      property: minimum_seed_mass
      unit: g
      value: 15
    evidence:
    - source_id: icraf-cola-nitida
      relation: supports
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: areola-2026-kola
      relation: supports
    - source_id: boladale-2026-seed
      relation: qualifies
  - id: establish-kola-cutting-rigid-baskets
    kind: recommendation
    statement: Take 15–20 cm semi-lignified cuttings from flushed clonal shoots in cool morning/evening hours, hold bases in water in transit, strip lower foliage and flower buds to leave ≥6 apical leaves (and optionally nip the terminal bud to boost rooting), make fresh basal cuts under water, stick obliquely 10 cm deep in 50%-shaded 60–75 cm closed propagators for ~9 weeks until callused and rooted, and pot strictly into rigid ≥40 × 25 cm baskets because soft polybags fracture brittle clonal roots.
    applies_when: Vegetative clonal propagation to cut juvenility to ~3 years.
    quantity:
      property: cutting_length
      unit: cm
      min: 15
      max: 20
    evidence:
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: areola-2026-kola
      relation: qualifies
    - source_id: crin-kola-programme
      relation: supports
  - id: establish-kola-field-planting-and-shade
    kind: recommendation
    statement: Transplant hardy 6–8-month potted seedlings or rooted clonal baskets into clear, root-stump-free humus-rich soil at 10 × 10 m during steady wet-season rains, maintaining temporary food-crop or nurse shade and clean 1 m weed rings for the first 3–4 years.
    applies_when: Field outplanting on well-drained forest or forest-savannah transition sites.
    quantity:
      property: nursery_growout_duration
      unit: mo
      min: 6
      max: 8
    evidence:
    - source_id: icraf-cola-nitida
      relation: supports
    - source_id: asogwa-2012-crin
      relation: supports
---

# Establish Kola Nut

This procedure covers propagation and field establishment for [Kola Nut](../crops/kola-nut.md), balancing recalcitrant fresh-seed dormancy management against rigid-basket semi-lignified cutting propagation for early, cross-compatible orchard bearing.

## Selecting Cross-Compatible Propagation Stock

<a id="establish-kola-compatible-stock"></a>
1. **Isolate species blocks:** Choose strictly *Cola nitida* or *C. acuminata* for any single plantation block; interplanting both risks *C. nitida* × *C. acuminata* crosses that grow into sterile adult trees [^asogwa-2012-crin].
2. **Design for cross-pollination:** Because unisexual male and self-incompatible hermaphroditic flowers leave ~70–90% of single-source seedling stands poorly productive, never plant clonal monocultures or narrow single-tree seedlots [^icraf-vegetative-2006] [^asogwa-2012-crin]. Combine at least five genetically distinct seed parents or pair compatible CRIN clonal selections alongside wide-compatible pollinizer **`AA231`** (or verified self-compatible selections **`AA31`, `AA42`, `AB6`, `AD44`**) [^icraf-vegetative-2006] [^areola-2026-kola].

## Option A: Fresh Recalcitrant Seed Propagation

<a id="establish-kola-recalcitrant-seed-prep"></a>
Because kola seeds are **recalcitrant**, never sun-dry or freeze planting stock; store nuts damp inside leaf-lined baskets in cool shade up to 5 months if sowing is delayed [^icraf-cola-nitida] [^asogwa-2012-crin].
1. **Select vigorous nuts:** Grade healthy, weevil-free nuts weighing **`≥15 g`** [^asogwa-2012-crin].
2. **Accelerate sluggish dormancy:** Uncured fresh seed requires ~60 days (*C. acuminata*) to ~80 days (*C. nitida*) for germination in nursery beds [^asogwa-2012-crin]. Choose one proven dormancy-breaking protocol:
   - *45-day humid curing + scarification soak:* Cure clean washed nuts in damp shaded baskets for ~45 days, then either nick the distal end (`1 cm` opposite the hilum) and soak **24 hours**, or gently scarify and soak **48 hours** (achieving ~94% emergence by 84 days after sowing in Côte d'Ivoire trials) [^areola-2026-kola].
   - *Mini-nut cotyledon excision (high-rate alternative):* Store in a cool humid palm-leaf basket or plywood pyramidal curing device (`~28–29.5 °C`, `76–83%` RH), then excise excess cotyledon lobes to retain **25–50% cotyledon volume** around the embryonic axis—lowering polyphenol/caffeine inhibition to reach **100% germination at 8 weeks after sowing** vs. 53–77% for whole nuts [^boladale-2026-seed].
3. **Pre-germinate and pot:** Lay prepared nuts horizontally **3 cm deep** (partially exposed) in shaded **moist sawdust boxes** sealed under clear polythene until radicles/plumules emerge, then pot germinated seedlings **7–10 cm deep** into rich topsoil baskets or perforated polybags under nursery shade for **6–8 months** prior to field outplanting [^asogwa-2012-crin].

## Option B: Semi-Lignified Clonal Cuttings (Earliest Bearing)

<a id="establish-kola-cutting-rigid-baskets"></a>
Vegetatively rooted cuttings cut juvenility to **~3 years** (vs. 6–7+ years from seed, or ~4 years for budded rootstocks) and lock in cross-compatible high yielders [^crin-kola-programme].
1. **Harvest cool shoots:** ~2 months after a vegetative flush breaks, cut **15–20 cm semi-lignified shoots** from vigorous, *Phosphorus*-free mother trees during cool morning or evening hours and stand cut ends immediately in clean water or damp polythene sleeves [^asogwa-2012-crin].
2. **Prepare foliage & terminal bud:** Strip lower leaves and all flower buds so an apical rosette of **at least 6 healthy leaves** remains; in slow-rooting *C. nitida* genotypes, removing the apical terminal bud further doubles rooting efficiency (`0.48 -> 0.81`) and taproot extension [^asogwa-2012-crin] [^areola-2026-kola]. Make a fresh slanted basal cut **underwater** to prevent air embolism [^asogwa-2012-crin].
3. **Stick in humid closed propagator:** Insert cuttings obliquely **10 cm deep** into well-drained coarse sand/sawdust beds inside **60–75 cm high polythene-covered propagators** shaded at **50%**, watering lightly so water never pools [^asogwa-2012-crin]. Expect heavy basal callus and rooting by **~9 weeks** [^asogwa-2012-crin].
4. **Pot strictly into rigid baskets:** Transfer rooted cuttings cautiously into **rigid cane/woven baskets measuring `≥40 × 25 cm`** filled with fertile forest topsoil—**avoid flexible polybags**, whose flexing snaps kola's brittle clonal adventitious roots during handling and field transport [^asogwa-2012-crin].

## Field Planting & Early Establishment

<a id="establish-kola-field-planting-and-shade"></a>
1. **Clear & space:** Remove decaying forest stumps harboring *Armillaria* or *Fomes* root rots and stake well-drained deep loam at **10 × 10 m** (~100 trees/ha) [^icraf-cola-nitida] [^asogwa-2012-crin].
2. **Transplant under rainy season & shade:** Outplant **6–8-month** shaded nursery trees during established rains alongside plantain, cocoyam, or fast legume nurse shade so young foliage never suffers full-sun drought scorch [^icraf-cola-nitida] [^asogwa-2012-crin]. Maintain shallow hand-weeded rings through Years 1–4 until canopies close [^icraf-cola-nitida] [^asogwa-2012-crin].

[^asogwa-2012-crin]: Asogwa et al. 2012 — *A Review of Kola Production, Processing and Utilization in Nigeria* ([idosi.org](http://idosi.org/aejaes/jaes12(1)12/6.pdf))
[^icraf-vegetative-2006]: ICRAF 2006 — *Vegetative Propagation Lecture Note (Allablackia/Tree Crops)* ([apps.worldagroforestry.org](https://apps.worldagroforestry.org/projects1/allanblackia/workshop/2006/sessions/s2/2.4%20and%202.5%20vegetative%20propagation%20lecture%20note.pdf))
[^crin-kola-programme]: CRIN — *Kola Research Programme Overview* ([crin.gov.ng](https://crin.gov.ng/programmes/kola/))
[^areola-2026-kola]: Areola et al. 2026 — *Ecological factors and agronomic management of Cola species in Nigeria* ([africanscholarpub.com](https://africanscholarpub.com/ajbar/article/download/1269/1256))
[^boladale-2026-seed]: Boladale et al. 2026 — *Seed curing devices and cotyledon excision (mini-nut) effects on Cola nitida germination* ([journal.funaab.edu.ng](https://www.journal.funaab.edu.ng/index.php/JAgSE/article/download/2595/2045))
[^icraf-cola-nitida]: Orwa et al. 2009 — *Agroforestree Database: Cola nitida* ([apps.worldagroforestry.org](https://apps.worldagroforestry.org/treedb2/AFTPDFS/Cola_nitida.PDF))

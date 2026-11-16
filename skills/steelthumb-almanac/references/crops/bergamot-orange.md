---
type: Crop
title: Bergamot Orange
description: 'Calabria-adapted aromatic citrus grown for terpene- and linalyl-acetate-rich rind oil rather than dessert pulp; cold-pressed peel carries severe UVA-activated bergapten phototoxicity.'
status: draft
sources:
- id: grin-bergamia
  title: 'USDA ARS GRIN-Global Taxon: Citrus × bergamia Risso'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10698
- id: rhs-bergamot
  title: 'RHS Plant Profile: Citrus × limon Bergamot Group (F)'
  resource: https://www.rhs.org.uk/plants/320533/citrus-%C3%97-limon-bergamot-group-f/details
- id: rhs-citrus
  title: 'RHS: How to grow citrus'
  resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
- id: ucr-crc2881
  title: 'UCR Givaudan Citrus Variety Collection: Citrus bergamia (CRC 2881)'
  resource: https://citrusvariety.ucr.edu/crc2881
- id: ucr-fantastico
  title: 'UCR Givaudan Citrus Variety Collection: Bergamotto Fantastico (CRC 4267)'
  resource: https://citrusvariety.ucr.edu/crc4267
- id: cirad-gullo-2020
  title: 'Gullo et al. (2020), Rootstock effects on Bergamot growth and oil yield, Fruits 75(4):170-179'
  resource: https://revues.cirad.fr/index.php/fruits/article/download/37341/37331/44480
- id: ejfa-gioffre-2020
  title: 'Gioffre et al. (2020), Peel essential oil of Reggio Calabria bergamot review, Emir. J. Food Agric. 32(11):835-845'
  resource: https://ejfa.me/index.php/journal/article/download/2197/1401
- id: ema-hmpc-2012
  title: 'EMA HMPC Assessment Report on Citrus bergamia aetheroleum (EMA/HMPC/56155/2011)'
  resource: https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-citrus-bergamia-risso-et-poiteau-aetheroleum_en.pdf
- id: pmc-phytophotodermatitis
  title: 'Phytophotodermatitis from Rutaceae furanocoumarins review (PMC11355232)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11355232/
- id: ucipm-phytophthora
  title: 'UC IPM Home and Landscape: Phytophthora Gummosis of Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/phytophthora-gummosis-of-citrus/
- id: ucipm-fertilizing
  title: 'UC IPM Home and Landscape: Fertilizing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/fertilizing-citrus/
- id: ucipm-pruning
  title: 'UC IPM Home and Landscape: Training, Pruning, and Thinning Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/training-pruning-and-thinning-citrus/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bergamot-taxonomy-disagreement
    kind: descriptive
    statement: Bergamot is treated across authoritative references as Citrus bergamia Risso, Citrus × bergamia, Citrus × limon Bergamot Group, or Citrus aurantium subsp. bergamia, with molecular data identifying sour orange (Citrus aurantium) as its maternal parent.
    evidence:
    - source_id: grin-bergamia
      relation: supports
      locator: Taxon nomenclature and Polat et al. 2012 maternal parent note
    - source_id: rhs-bergamot
      relation: supports
      locator: RHS accepted classification Citrus × limon Bergamot Group
    - source_id: ucr-crc2881
      relation: supports
      locator: Citrus bergamia Risso / C. aurantium ssp. bergamia synonymy
  - id: bergamot-grafted-clones
    kind: recommendation
    statement: Plant certified virus-tested grafted nursery trees of Calabrian cultivars ('Fantastico', 'Femminello', or 'Castagnaro') on disease-adapted rootstock rather than seed-grown stock; true bergamot is nearly thornless, monoembryonic with few or no seeds, and Calabrian production centers ~70% on 'Fantastico' (a budsport of 'Castagnaro'), ~20% on 'Femminello', and ~10% on 'Castagnaro'.
    applicability:
      conditions: Applies to orchard and home-citrus production seeking true-to-type bergamot peel oil composition and early cropping.
    evidence:
    - source_id: ucr-crc2881
      relation: supports
      locator: Monoembryonic seeded habit, thornlessness, and Calabria clone list
    - source_id: ucr-fantastico
      relation: supports
      locator: Fantastico budsport shares (~70% / ~20% / ~10%) and shoot-tip grafting cleanup
    - source_id: rhs-citrus
      relation: supports
      locator: Grafted early fruiting vs up to 10-year seed lag and biosecurity risk
  - id: bergamot-rootstock-ctv-tradeoff
    kind: recommendation
    statement: Sour orange (Citrus aurantium) historically replaced sweet lime rootstock to curb foot-rot gummosis on bergamot, but in Citrus tristeza virus (CTV)-endemic zones growers should prefer CTV-tolerant rootstocks such as Volkamer lemon (Citrus volkameriana), which outperformed sour orange and Troyer citrange for canopy vigor and essential-oil yield per tree in Calabria.
    applicability:
      conditions: Calabria sandy-loam orchard soil (pH 8.0, 1.2% active lime) under 5 × 5 m globe training, where CTV is present.
    evidence:
    - source_id: ucr-fantastico
      relation: supports
      locator: Historical transition from sweet lime to sour orange for gummosis resistance
    - source_id: cirad-gullo-2020
      relation: supports
      locator: Three-year 'Femminello' rootstock trial comparing Volkamer lemon, sour orange, and Troyer citrange
  - id: bergamot-orchard-site-and-spacing
    kind: descriptive
    statement: Commercial bergamot production (~90% of world supply) concentrates along a frost-free coastal strip of Reggio Calabria up to 12 km inland sheltered from north winds by the Aspromonte massif, planted on irrigated calcareous-tolerant loam (trialed at pH 8.0 and 1.2% active lime) at 5 × 5 m spacing (400 trees/ha), whereas container trees reach 2.5–4.0 m ultimate height if unconstrained.
    quantity:
      property: orchard tree spacing
      value: 5
      unit: m
    applicability:
      conditions: Field orchard spacing in coastal Calabria; patio containers remain smaller via root restriction and light shaping.
    evidence:
    - source_id: cirad-gullo-2020
      relation: supports
      locator: 5 × 5 m (400 plants/ha), pH 8.0, 1.2% active lime trial parameters
    - source_id: ejfa-gioffre-2020
      relation: supports
      locator: Reggio Calabria <=12 km coastal belt and Aspromonte wind shelter
    - source_id: rhs-bergamot
      relation: supports
      locator: Ultimate height 2.5–4 m and 1–1.5 m spread
  - id: bergamot-container-overwintering
    kind: recommendation
    statement: In frost-prone climates, grow bergamot in free-draining containers (peat-free citrus mix or loam-based potting compost amended with ~20% horticultural grit or sharp sand) watered with rainwater, and move indoors before autumn frost to a bright frost-free space held at roughly 5–13 °C depending on citrus type rather than warm, dry centrally heated rooms.
    quantity:
      property: winter indoor holding temperature (general citrus range)
      min: 5
      max: 13
      unit: °C
    applicability:
      conditions: Temperate container cultivation; range comes from general RHS citrus guidance because bergamot-specific cold-hardiness trials were not located.
    evidence:
    - source_id: rhs-citrus
      relation: supports
      locator: Overwintering, rainwater irrigation, repotting mix (~20% grit), and heating caution
  - id: bergamot-fertilizing-and-pruning
    kind: recommendation
    statement: Apply split nitrogen fertilization during active growth (January/February, May, and June outdoors, or March–October high-nitrogen liquid feed in containers) while avoiding late-season nitrogen and autumn/winter heavy pruning that stimulate frost-tender flushes; supplement foliar chelated zinc and iron on spring flush if interveinal chlorosis appears, and remove rootstock suckers emerging below the bud union.
    applicability:
      conditions: Established in-ground trees under UC IPM guidance; container timing follows RHS March–October feeding schedule.
    evidence:
    - source_id: ucipm-fertilizing
      relation: supports
      locator: Split nitrogen timing, avoiding late-season N, and foliar Zn/Fe correction
    - source_id: ucipm-pruning
      relation: supports
      locator: Removing rootstock suckers below bud union and avoiding late-season pruning
    - source_id: rhs-citrus
      relation: supports
      locator: Container March–October summer high-N vs winter citrus feeding schedule
  - id: bergamot-phytophthora-diagnostics
    kind: recommendation
    statement: Distinguish Phytophthora trunk gummosis (sap oozing, vertical cracking, and water-soaked reddish-brown inner bark low near the soil line) from high scaffold branch gumming caused by frost injury or fungal wood cankers; prevent lower-trunk infection by keeping the graft union well above soil and mulch, using drip or basin rings off the bark, and painting sun-exposed bark with 50:50 white interior latex paint and water.
    evidence:
    - source_id: ucipm-phytophthora
      relation: supports
      locator: Lower-trunk Phytophthora diagnostic symptoms vs scaffold branch gumming and mounding/irrigation hygiene
    - source_id: ucipm-pruning
      relation: supports
      locator: Whitewash 50:50 interior latex and water sunburn protection
  - id: bergamot-harvest-and-yield
    kind: descriptive
    statement: Harvest bergamot fruit with a short clipped stem from November through March (about 260 days after full bloom in Calabria, or 9–12 months from blossom on home-grown citrus) when rind essence peaks; 'Bergamotto Fantastico' yields ~130 g fruits with 0.55–0.65% cold-pressed peel essence, and processing in low light slows volatile oxidation.
    quantity:
      property: peel essential oil yield ('Bergamotto Fantastico')
      min: 0.55
      max: 0.65
      unit: '%'
    applicability:
      conditions: Fresh weight essence yield reported for 'Bergamotto Fantastico' in Calabria; sour flesh is rarely eaten fresh out of hand, though juice and zest have culinary and nutraceutical uses.
    evidence:
    - source_id: ucr-fantastico
      relation: supports
      locator: December–January maturity, ~130 g fruit weight, and 0.55–0.65% essence yield
    - source_id: cirad-gullo-2020
      relation: supports
      locator: Harvest at 260 days after full bloom (DAFB)
    - source_id: ejfa-gioffre-2020
      relation: supports
      locator: November–March harvest window and low-light cold rasping extraction
    - source_id: rhs-citrus
      relation: supports
      locator: Clipping with short stem at 9–12 months
  - id: bergamot-bergapten-phototoxicity
    kind: recommendation
    statement: Cold-pressed bergamot peel oil contains a 4–7% non-volatile residue carrying approximately 0.2% bergapten (5-methoxypsoralen) plus bergamottin and citropten; when skin contacts fresh expressed peel oil or sap and receives UVA sunlight (320–380 nm), severe non-allergic phytophotodermatitis ("berloque dermatitis") with erythema, blistering second-degree burns, and persistent hyperpigmentation can occur, so wear nitrile gloves when zesting/pruning and wash thoroughly before sun exposure.
    quantity:
      property: bergapten content in cold-pressed bergamot essential oil
      value: 0.2
      unit: '%'
    applicability:
      conditions: Cold-expressed peel oil and fresh rind/sap; vacuum-distilled or furocoumarin-free (FCF / BEO-BF) oil removes bergapten phototoxicity, and IFRA caps unrectified BEO in sun-exposed leave-on cosmetics at 0.4% (<=15 ppm bergapten).
    evidence:
    - source_id: ema-hmpc-2012
      relation: supports
      locator: Non-volatile fraction 4–7%, ~0.2% 5-MOP, second-degree burn risk, IFRA 0.4% / 15 ppm limit, and BEO-BF note
    - source_id: pmc-phytophotodermatitis
      relation: supports
      locator: UVA 320–380 nm activation mechanism and occupational/gardening citrus dermatitis presentation
---
Bergamot orange is a perfume, tea-flavoring (Earl Grey), and essential-oil citrus rather than a sweet dessert orange: its sour, pale flesh serves mainly for juice or culinary acidulation, while its ribbed, aromatic flavedo yields cold-pressed bergamot essential oil (BEO) and young shoots yield bergamot petitgrain oil.[^ucr-crc2881][^rhs-bergamot] Botanists disagree on nomenclature, treating bergamot as *Citrus bergamia* Risso, *Citrus × bergamia*, *Citrus × limon* Bergamot Group, or *Citrus aurantium* subsp. *bergamia*, while molecular markers trace its maternal parent to sour orange (*Citrus aurantium*).<a id="bergamot-taxonomy-disagreement"></a>[^grin-bergamia][^rhs-bergamot][^ucr-crc2881]

| Aspect | Practical Bergamot Summary | Go Deeper / Next Action |
|---|---|---|
| **Material & Cultivars** | Plant certified virus-free grafted trees of Calabrian clones (**'Fantastico'** ~70% of Calabria plantings, budsport of **'Castagnaro'** ~10%; **'Femminello'** ~20%). True bergamot is nearly thornless and monoembryonic (few/no seeds); seedlings take up to ~10 years and carry quarantine risk.<a id="bergamot-grafted-clones"></a>[^ucr-crc2881][^ucr-fantastico][^rhs-citrus] | [Establishment SOP](../procedures/establish-bergamot-orange.md#select-certified-grafted-clone-and-rootstock) |
| **Rootstocks** | **Sour orange** (*C. aurantium*) curbed historical foot-rot losses on sweet lime, but fails to **Citrus tristeza virus (CTV)**. In CTV zones, favor CTV-tolerant **Volkamer lemon** (*C. volkameriana*), which beat sour orange and Troyer citrange for oil yield.<a id="bergamot-rootstock-ctv-tradeoff"></a>[^ucr-fantastico][^cirad-gullo-2020] | Check nursery budwood certification and rootstock label before planting[^cirad-gullo-2020] |
| **Site, Soil & Climate** | ~90% of commercial fruit comes from a wind-sheltered coastal strip <=12 km from the sea in Reggio Calabria under globe training at **5 × 5 m** (400 trees/ha; trial sandy-loam **pH 8.0**, **1.2% active lime**; tree height **2.5–4 m**).<a id="bergamot-orchard-site-and-spacing"></a>[^cirad-gullo-2020][^ejfa-gioffre-2020][^rhs-bergamot] Temperate growers use movable containers kept frost-free at **5–13 °C** in bright winter shelter away from hot dry radiators; mix peat-free citrus compost or John Innes No. 2/3 with ~20% grit/sharp sand and water with rainwater.<a id="bergamot-container-overwintering"></a>[^rhs-citrus] | [Establishment SOP](../procedures/establish-bergamot-orange.md#site-planting-and-container-potting) |
| **Care, Nutrition & Pruning** | Split N in **Jan/Feb, May, June** (outdoors) or **Mar–Oct** high-N liquid citrus feed in pots; skip late-season N and autumn pruning. Correct spring interveinal chlorosis with foliar chelated **Zn/Fe** and cut rootstock shoots below the bud union.<a id="bergamot-fertilizing-and-pruning"></a>[^ucipm-fertilizing][^ucipm-pruning][^rhs-citrus] | Keep graft union well clear of soil/mulch; whitewash sun-exposed trunk bark 50:50 latex/water[^ucipm-phytophthora][^ucipm-pruning] |
| **Diagnostics & Investigate** | **If trunk oozes sap near soil:** suspect *Phytophthora* foot rot/gummosis rather than high-scaffold frost/fungal gumming — check for water-soaked reddish-brown inner bark at the root crown, pull back damp mulch, divert sprinklers/emitters off the bark, and verify the bud union sits above grade before re-wetting.<a id="bergamot-phytophthora-diagnostics"></a>[^ucipm-phytophthora] **If leaves yellow between green veins in winter/spring:** inspect root wetness first; only then apply spring chelated Zn/Fe foliar spray.[^ucipm-fertilizing][^rhs-citrus] | Monitor container undersides for scale, mealybugs, and spider mites[^rhs-citrus] |
| **Harvest & Postharvest** | Clip with a short stem from **Nov–Mar** (~**260 days after full bloom** in Calabria; 9–12 months on home citrus). **'Fantastico'** averages **~130 g** fruit and **0.55–0.65%** peel oil; chill fruit cool/well-ventilated for weeks or cold-extract peel in dim light to limit volatile oxidation.<a id="bergamot-harvest-and-yield"></a>[^ucr-fantastico][^cirad-gullo-2020][^ejfa-gioffre-2020][^rhs-citrus] | [Harvest & Zesting SOP](../procedures/harvest-bergamot-orange.md#clip-fruit-at-peak-flavedo-aroma) |
| **Safety (Phototoxicity)** | **CRITICAL:** Cold-pressed peel oil contains **4–7%** non-volatile residue with **~0.2% bergapten (5-MOP)** plus bergamottin/citropten; skin contact plus **UVA sunlight (320–380 nm)** causes severe blistering burns ("berloque dermatitis") and lasting hyperpigmentation. Wear gloves when pruning/zesting and wash immediately; IFRA caps cold-pressed BEO in sun-exposed leave-on cosmetics at **0.4%** (**<=15 ppm** bergapten), whereas vacuum-distilled **FCF / BEO-BF** removes bergapten.<a id="bergamot-bergapten-phototoxicity"></a>[^ema-hmpc-2012][^pmc-phytophotodermatitis] | [Safety & Peel Extraction Protocol](../procedures/harvest-bergamot-orange.md#prevent-uva-bergapten-phytophotodermatitis) |
| **Sources & Known Gaps** | *Gaps:* Cultivar-specific freeze threshold for *C. bergamia* scions on Volkamer lemon -> determines safe unheated overwintering cutoffs outside Calabria -> frost-chamber tolerance trial; quantitative non-calcareous low-pH field yield curves -> guides acidic-soil container fertilization -> pH-factorial rootstock trial; home hydrosol/oil-yield benchmarks for micro-scale peelers -> prevents wasted harvests -> controlled kitchen-peel extraction test. | [Source & Gap Dossier](../sources/bergamot-orange-research.md) |

## Cultivars, Taxonomy, and Rootstock Trade-offs

Botanical treatment remains split: USDA GRIN and UC Riverside recognize *Citrus bergamia* Risso (with *C. aurantium* subsp. *bergamia* and *C. × limon* var. *bergamia* as synonyms), while the Royal Horticultural Society lists *Citrus × limon* Bergamot Group.[^grin-bergamia][^rhs-bergamot][^ucr-crc2881] Practically, all commercial bergamot is propagated vegetatively onto rootstocks because nursery budwood cleaned by shoot-tip grafting eliminates exocortis and other graft-transmissible viroids/viruses while compressing time to bearing compared with seed propagation.[^ucr-crc2881][^ucr-fantastico][^rhs-citrus]

In Reggio Calabria, growers face an active rootstock conflict: sour orange (*C. aurantium*) historically solved the severe gummosis losses suffered on sweet lime rootstocks and produces high-quality fruit, yet sour orange is vulnerable to Citrus tristeza virus (CTV), now established in Calabria.[^ucr-fantastico][^cirad-gullo-2020] In a three-year Calabrian field comparison on 'Femminello' at 5 × 5 m spacing on calcareous sandy-loam soil (pH 8.0, 1.2% active lime), CTV-tolerant Volkamer lemon (*C. volkameriana*) delivered superior tree vigor and higher essential-oil production per tree than either sour orange or Troyer citrange.[^cirad-gullo-2020]

## Phytophotodermatitis Caution for Growers and Processors

Bergamot peel oil has far higher phototoxic potency than sweet orange because its cold-pressed flavedo oil retains furanocoumarins (chiefly ~0.2% 5-methoxypsoralen / bergapten, alongside bergamottin and coumarins such as citropten).[^ema-hmpc-2012] Under solar UVA radiation (320–380 nm), psoralen-class furanocoumarins form covalent adducts and reactive oxygen species inside epidermal cells without requiring prior sensitization, producing delayed erythema, painful second-degree blisters, streaky pigment trails ("berloque dermatitis"), and months-long hyperpigmentation.[^ema-hmpc-2012][^pmc-phytophotodermatitis] Treat fresh peel expression, cold pressing, and summer foliage pruning as sun-sensitive tasks requiring gloves and soap-and-water washing before outdoor UV exposure.[^pmc-phytophotodermatitis]

---
[^grin-bergamia]: USDA ARS GRIN-Global. Taxon: *Citrus × bergamia* Risso. https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10698
[^rhs-bergamot]: Royal Horticultural Society (RHS). *Citrus × limon* Bergamot Group (F). https://www.rhs.org.uk/plants/320533/citrus-%C3%97-limon-bergamot-group-f/details
[^rhs-citrus]: Royal Horticultural Society (RHS). How to grow citrus. https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^ucr-crc2881]: University of California Riverside Givaudan Citrus Variety Collection. *Citrus bergamia* Risso (CRC 2881). https://citrusvariety.ucr.edu/crc2881
[^ucr-fantastico]: University of California Riverside Givaudan Citrus Variety Collection. *Bergamotto Fantastico* (CRC 4267). https://citrusvariety.ucr.edu/crc4267
[^cirad-gullo-2020]: Gullo, G. et al. (2020). Rootstock effects on plant growth, yield, essential oil quality, and nutrient efficiency of 'Femminello' bergamot. *Fruits*, 75(4), 170–179. https://revues.cirad.fr/index.php/fruits/article/download/37341/37331/44480
[^ejfa-gioffre-2020]: Gioffrè, G. et al. (2020). The peel essential oil composition of bergamot fruit (*Citrus bergamia*, Risso) of Reggio Calabria (Italy): a review. *Emirates Journal of Food and Agriculture*, 32(11), 835–845. https://ejfa.me/index.php/journal/article/download/2197/1401
[^ema-hmpc-2012]: European Medicines Agency (EMA/HMPC/56155/2011). Assessment report on *Citrus bergamia* Risso et Poiteau, aetheroleum. https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-citrus-bergamia-risso-et-poiteau-aetheroleum_en.pdf
[^pmc-phytophotodermatitis]: Phytophotodermatitis review of Rutaceae furanocoumarins and cutaneous UVA injury (PMC11355232). https://pmc.ncbi.nlm.nih.gov/articles/PMC11355232/
[^ucipm-phytophthora]: University of California IPM. Phytophthora Gummosis of Citrus. https://ipm.ucanr.edu/home-and-landscape/phytophthora-gummosis-of-citrus/
[^ucipm-fertilizing]: University of California IPM. Fertilizing Citrus. https://ipm.ucanr.edu/home-and-landscape/fertilizing-citrus/
[^ucipm-pruning]: University of California IPM. Training, Pruning, and Thinning Citrus. https://ipm.ucanr.edu/home-and-landscape/training-pruning-and-thinning-citrus/

---
type: Crop
title: Star Anise
description: Subtropical acid-loving evergreen spice tree (Illicium verum) requiring 6–10 years from seed to fruit; sun-cured 8-carpel pods must be strictly separated from neurotoxic Illicium anisatum (shikimi) and ornamental lookalikes.
status: draft
sources:
- id: icraf-illicium
  title: 'Orwa et al. (2009), Agroforestree Database Species Profile: Illicium verum Hook.f. (CIFOR-ICRAF PDF)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Illicium_verum.PDF
- id: prosea-illicium
  title: 'Vu Ngoc Lo, PROSEA Monograph: Illicium verum Hook.f. (Pl@ntUse)'
  resource: https://plantuse.plantnet.org/en/Illicium_verum_(PROSEA)
- id: ncsu-illicium-anisatum
  title: 'NC State Extension Gardener Plant Toolbox: Illicium anisatum (Poison Warning)'
  resource: https://plants.ces.ncsu.edu/plants/illicium-anisatum/
- id: pfaf-illicium
  title: 'Plants For A Future (PFAF): Illicium verum Hook.f.'
  resource: https://pfaf.org/user/Plant.aspx?LatinName=Illicium+verum
- id: pmc-star-anise-10648513
  title: 'Zou et al. (2023), Pharmacology, Chemistry, Traditional Uses and Quality Control of Illicium verum (PMC10648513)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10648513/
- id: pmc-star-anise-11119909
  title: 'He et al. (2024), Resource Distribution and Quality of Illicium verum in China (PMC11119909)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11119909/
- id: pmc-bhutan-toxicity
  title: 'Wangdi et al. (2024), Case Series: Star Anise Toxicity in Eastern Bhutan (PMC11391840)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11391840/
- id: ahp-star-anise
  title: 'American Herbal Products Association (AHP): Star Anise Fruits Safety & Adulteration Warning'
  resource: https://herbal-ahp.org/online-ordering-star-anise-fruits/
- id: epmc-efsa-10388226
  title: 'EFSA FEEDAP Panel (2023), Safety of Star Anise Oil from Illicium verum (PMC10388226 EPMC XML)'
  resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10388226/fullTextXML
- id: fda-star-anise-oil
  title: 'US FDA Food Substances Database: Anise Star Oil (Illicium verum, FEMA 2096)'
  resource: https://www.hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=FoodSubstances&id=ANISESTAROIL
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: star-anise-taxonomy-and-homonym
    kind: descriptive
    statement: True edible Chinese star anise is Illicium verum Hook.f. (placed in Schisandraceae by modern phylogenetic sources, historically Illiciaceae, and occasionally Magnoliaceae in pharmacognosy reviews); avoid confusion caused by Loureiro's homonym "Illicium anisatum Lour. (non L.)" which is a synonym of I. verum, whereas Linnaean Illicium anisatum L. is the poisonous Japanese star anise (shikimi).
    evidence:
    - source_id: prosea-illicium
      relation: supports
      locator: Synonym Illicium anisatum Lour. non L. vs Linnaean I. anisatum / I. religiosum
    - source_id: ncsu-illicium-anisatum
      relation: supports
      locator: Schisandraceae placement and warning that all Illicium except I. verum vary in toxicity
    - source_id: pmc-star-anise-10648513
      relation: qualifies
      locator: Pharmacognosy literature placing I. verum in Magnoliaceae while Zou et al. and He et al. span traditional vs modern family labels
    - source_id: pmc-star-anise-11119909
      relation: supports
      locator: Modern Schisandraceae Blume placement
  - id: star-anise-long-juvenile-lag-and-shade-transition
    kind: descriptive
    statement: Star anise is a slow-maturing 8–15(–20) m evergreen subtropical tree (stunted around ~3 m in cold-sheltered Britain) that first flowers around 5–6 years from seed and reaches meaningful fruiting at 7–10 years (productive for ~80 years with heavier harvests roughly every 3 years); seedlings demand shade in the nursery for the first 1–4 years before transitioning to open sun-lit canopies at maturity.
    quantity:
      property: years from seed to initial economic fruit harvest
      min: 6
      max: 10
      unit: years
    applicability:
      conditions: Seed-grown orchard trees in Guangxi/Vietnam subtropical climates; vegetative clones/grafts can bypass seedling juvenility where available.
    evidence:
    - source_id: icraf-illicium
      relation: supports
      locator: Flowers 5–6 yr, economic crop 9–10 yr, ~80 yr lifespan, 3-yr bumper cycle, and juvenile-shade to mature-light shift
    - source_id: prosea-illicium
      relation: supports
      locator: Flowers at 6 yr, first harvest 7–10 yr, shaded nursery beds 3–4 yr prior to field planting
    - source_id: pfaf-illicium
      relation: qualifies
      locator: Cool-temperate sheltered UK habit stays near ~3 m tall vs 18 m native trees
  - id: star-anise-acid-soil-climate-and-spacing
    kind: recommendation
    statement: Site trees in humid cool-subtropical uplands (12–18 °C annual mean, 1000–2400 mm precipitation; hardy down to roughly -5 to -10 °C only against sheltered walls in cooler zones) on deep (>=120 cm), well-drained acidic humus-rich loam at pH 4.0–6.0 (>=2% organic matter), strictly avoiding calcareous/limestone soils and stagnant waterlogged ravines; space pure stands 4 × 5 m (ICRAF, 420 trees/ha) up to 5–7 m (PROSEA), or 3–4 m in shaded agroforestry rows with tea or mandarin.
    quantity:
      property: target soil pH range
      min: 4
      max: 6
      unit: pH units
    evidence:
    - source_id: icraf-illicium
      relation: supports
      locator: '>=120 cm deep soil, pH 4–6, >=2% humus, limestone/waterlogging avoidance, 4 × 5 m pure vs 3–4 m agroforestry spacing'
    - source_id: prosea-illicium
      relation: supports
      locator: 12–18 °C, 1000–2000 mm rainfall, ~pH 5.8, and 5–7 m field spacing
    - source_id: pfaf-illicium
      relation: supports
      locator: Lime-free humus-rich loam and sheltered -5 to -10 °C survival limits
  - id: star-anise-recalcitrant-seed-and-cloning
    kind: recommendation
    statement: Sow fresh brown seeds collected from vigorous 15–20 year mother trees within 3 days of harvest after a 6-hour 35–37 °C warm-water soak under nursery shade (recalcitrant seeds lose viability if dried below 30% moisture; temporary storage requires ~40% moisture at 5–10 °C in moist sand/charcoal), or propagate vegetatively via August half-ripe mist/frame cuttings, grafting, or slow early-spring layering (~18 months to root).
    quantity:
      property: critical seed desiccation moisture threshold (dies below)
      value: 30
      unit: '%'
    evidence:
    - source_id: icraf-illicium
      relation: supports
      locator: Recalcitrant behavior (<30% lethality, ~40% MC / 5–10 °C sand storage, ~40% fresh germination) plus cutting/graft options
    - source_id: prosea-illicium
      relation: supports
      locator: Sow within 3 days, 6-hour 35–37 °C warm-water soak, and nursery transplanting at 4-leaf stage
    - source_id: pfaf-illicium
      relation: supports
      locator: Early-spring layering (~18 mo) and August half-ripe cuttings under winter protection
  - id: star-anise-care-and-diagnostics
    kind: recommendation
    statement: Weed regularly around trunks for fire safety and clean fruit drop, apply farm manure (~7 kg/tree) plus nitrogen at rainy-season onset, and spread thick mulch at the end of rains; if foliage yellows chlorotically, roots stall, or young growth collapses without foliar blight, check soil pH and limestone proximity first (iron/nutrient lockup above pH 6.0) alongside stagnant drainage or Radopholus similis root-lesion nematode damage rather than blindly adding lime or heavy soluble salt fertilizers.
    evidence:
    - source_id: prosea-illicium
      relation: supports
      locator: ~7 kg manure/tree, rainy-onset fertilizer, end-of-rains mulch, weeding, and Radopholus similis nematode note
    - source_id: icraf-illicium
      relation: supports
      locator: Strict intolerance of limestone soils and waterlogged ravines
  - id: star-anise-harvest-curing-and-yield
    kind: descriptive
    statement: Pick aggregate fruits before pods split open (autumn August–October crop yields higher essential oil and market value than the secondary spring harvest) using hand-picking or a hooked pole; cure initially in shade and finish ~10 days in bright sun in flat baskets until dry (4–5 kg fresh to 1 kg dry per ICRAF, or 25–30% dry recovery per PROSEA); mature trees yield 5–20 kg fresh fruit/tree (bumper years up to 40–45 kg) with dried pods holding 8–9% essential oil (European Pharmacopoeia 11.0 >=70 mL/kg oil and >=86.0% trans-anethole).
    quantity:
      property: European Pharmacopoeia minimum trans-anethole in essential oil
      value: 86
      unit: '%'
    evidence:
    - source_id: prosea-illicium
      relation: supports
      locator: Aug–Sep pre-split harvest, hooked pole, 10-day sun dry, 25–30% dry recovery, 5–20 kg/tree yields, 8–9% dry oil
    - source_id: icraf-illicium
      relation: supports
      locator: Shade-then-sun drying, 4–5 kg fresh to 1 kg dry, 8–12 kg/tree seasonal average
    - source_id: pmc-star-anise-11119909
      relation: supports
      locator: Superior quality and market value of autumn vs spring fruit in China
    - source_id: epmc-efsa-10388226
      relation: supports
      locator: PhEur 11.0 minimum 70 mL/kg oil and >=86.0% trans-anethole specifications
    - source_id: fda-star-anise-oil
      relation: supports
      locator: FDA food flavoring recognition (FEMA 2096) for true I. verum
  - id: star-anise-fatal-anisatum-and-veranisatin-safety
    kind: recommendation
    statement: Strictly distinguish edible Illicium verum (regular ~8 plump symmetrical 14–20 mm follicles with straight/blunt beaks and sweet licorice/anethole scent) from fatally neurotoxic Japanese star anise / shikimi (Illicium anisatum, smaller irregular aborted/shrunken wrinkled follicles with sharp upward-hooked apices and harsh balsamic/bitter taste) and other poisonous Illicium species (e.g., I. griffithii, I. floridanum, I. cambodianum); because broken or powdered pods cannot be verified visually, never prepare or give loose star anise herbal teas to infants or children, avoid concentrated high-dose decoctions (>1 star/200 mL boiled long) even of true I. verum due to water-soluble veranisatins, and handle distilled essential oil cautiously due to skin/eye sensitization and >=1% estragole.
    evidence:
    - source_id: ahp-star-anise
      relation: supports
      locator: Infant convulsions from I. anisatum adulteration and failure of visual/sensory checks on broken pods
    - source_id: pmc-bhutan-toxicity
      relation: supports
      locator: GABA-antagonist seizures from anisatin/neoanisatin, I. griffithii risk, and I. verum over-steeping veranisatins (>1 star/200 mL)
    - source_id: prosea-illicium
      relation: supports
      locator: Morphological keys contrasting I. verum vs I. anisatum (irregular shrunken, pointed tips, bitter/balsamic) and I. cambodianum
    - source_id: ncsu-illicium-anisatum
      relation: supports
      locator: Warning that all Illicium species except I. verum carry toxicity
    - source_id: pmc-star-anise-10648513
      relation: supports
      locator: Blunt rounded rostrum of I. verum and mouse neurotoxicity (anisatin 1 mg/kg vs veranisatins 3 mg/kg)
    - source_id: epmc-efsa-10388226
      relation: supports
      locator: Essential oil skin/eye irritation, sensitization, and >=1% estragole genotoxicity hazard
---
Star anise (*Illicium verum* Hook.f.) is a slow-growing subtropical evergreen tree whose dried, boat-shaped woody follicles yield sweet *trans*-anethole spice and pharmaceutical shikimic acid—NOT a quick backyard annual (`6–10 years` from seed to economic fruiting), and **NOT safe to harvest from unknown ornamental *Illicium* shrubs**.[^icraf-illicium][^pmc-star-anise-10648513][^ncsu-illicium-anisatum] Family placement spans **Schisandraceae** (modern phylogeny), **Illiciaceae** (PROSEA/PFAF), and **Magnoliaceae** (traditional TCM reviews), while historical botany also created the dangerous homonym ***Illicium anisatum* Lour. (non L.)** as an old synonym of edible *I. verum*—completely distinct from Linnaean ***Illicium anisatum* L.**, the deadly neurotoxic Japanese shikimi.<a id="star-anise-taxonomy-and-homonym"></a>[^prosea-illicium][^ncsu-illicium-anisatum][^pmc-star-anise-10648513][^pmc-star-anise-11119909]

> [!CAUTION]
> **FATAL ADULTERANT & INFANT POISONING HAZARD:** Every *Illicium* species **except *I. verum*** carries significant toxicity.[^ncsu-illicium-anisatum] Poisonous **Japanese star anise / shikimi (*I. anisatum*)** contains **anisatin**, neoanisatin, and pseudoanisatin (potent noncompetitive GABA-receptor antagonists) causing violent vomiting, paresthesia, nystagmus, tonic-clonic seizures, and death.[^pmc-bhutan-toxicity][^ahp-star-anise] **Visual inspection is unreliable on broken/ground pods or blends**, and **no star anise tea should ever be given to infants** or steeped in excess (`>1 star/200 mL`), because prolonged heavy boiling even of true *I. verum* extracts neurotoxic water-soluble veranisatins.<a id="star-anise-fatal-anisatum-and-veranisatin-safety"></a>[^ahp-star-anise][^pmc-bhutan-toxicity][^pmc-star-anise-10648513]

| Aspect | Practical Star Anise Summary | Go Deeper / Next Action |
|---|---|---|
| **Timeline & Shade Shift** | Evergreen tree (**8–15(–20) m** native; ~**3 m** sheltered UK). First blooms **yr 5–6**, economic harvest **yr 6–10** (PROSEA **7–10 yr**, ICRAF **9–10 yr**), bearing up to **~80 yr** with bumper mast crops every **3 yr**; shade-loving first 1–4 years in nursery/understory, light-demanding at maturity.<a id="star-anise-long-juvenile-lag-and-shade-transition"></a>[^icraf-illicium][^prosea-illicium][^pfaf-illicium] | Plan patient understory-to-canopy spacing (`establish` SOP) |
| **Site, Climate & Soil/pH** | Subtropical humid uplands (**12–18 °C** annual mean, **1000–2400 mm** rain; sheltered **-5 to -10 °C** wall tolerance in temperate Zones 7–10). Deep **>=120 cm** well-drained acidic humus loam at **pH 4.0–6.0** (**>=2% humus**; **strictly avoid limestone/alkaline soils and waterlogged ravines**). Spacing varies by goal: **4 × 5 m** pure (`420 trees/ha`, ICRAF) to **5–7 m** (PROSEA), or **3–4 m** agroforestry rows.<a id="star-anise-acid-soil-climate-and-spacing"></a>[^icraf-illicium][^prosea-illicium][^pfaf-illicium] | [Establishment SOP](../procedures/establish-star-anise.md#site-in-deep-acid-loam-avoid-limestone) |
| **Propagules (Recalcitrant Seed vs. Clones)** | Recalcitrant brown seed from 15–20 yr mother trees **dies below 30% moisture**—soak **6 h at 35–37 °C** and sow **within 3 days** under shade (or hold briefly at **40% moisture / 5–10 °C** in damp sand). Transplant at 4-leaf stage (~1–1.5 yr) 25 cm apart; field-plant 3 yr later. Clonal **August half-ripe cuttings**, **grafting**, or **early-spring layering (~18 mo)** preserve elite *I. verum* genetics.<a id="star-anise-recalcitrant-seed-and-cloning"></a>[^icraf-illicium][^prosea-illicium][^pfaf-illicium] | [Propagation & Nursery SOP](../procedures/establish-star-anise.md#sow-recalcitrant-seed-fresh-or-clone) |
| **Diagnostics & Care** | Keep trunks weeded, mulch end of rains, apply ~**7 kg/tree manure + ammonium sulfate** at rain onset. **If leaves turn chlorotic or trees stagnate:** test **soil pH / calcareous rock depth** before fertilizing (alkaline pH `>6.0` locks up nutrients), verify free drainage away from ravines, and check root lesions for ***Radopholus similis* nematodes**.<a id="star-anise-care-and-diagnostics"></a>[^prosea-illicium][^icraf-illicium] | Avoid liming near *Illicium verum* beds[^icraf-illicium] |
| **Harvest, Curing & Yield** | Autumn **Aug–Oct** harvest beats spring fruit for quality/value; pick pods mature-green-to-brown **before carpels split** using hand climbing or a hooked pole. Cure **shade first then sun ~10 days** in flat baskets (`4–5 kg fresh -> 1 kg dry`, 25–30% recovery). Trees yield **5–20 kg fresh/tree** (bumper **40–45 kg**); dried fruits hold **8–9% essential oil** (**PhEur 11.0 >=70 mL/kg oil**, **>=86.0% *trans*-anethole**; FDA FEMA **2096**).<a id="star-anise-harvest-curing-and-yield"></a>[^prosea-illicium][^icraf-illicium][^pmc-star-anise-11119909][^epmc-efsa-10388226][^fda-star-anise-oil] | [Harvest, Curing & ID Verification SOP](../procedures/harvest-star-anise.md#pick-before-pod-splitting-and-cure-shade-then-sun) |
| **Toxicity & Botanical Verification** | Inspect **whole unbroken pods** (broken mixtures require HPTLC/HPLC-MS): **true *I. verum*** = regular star of **(5–)8(–13) plump, evenly swollen boat carpels (14–20 mm)** with **straight/blunt rounded beaks** and sweet licorice scent; **toxic *I. anisatum*** = smaller irregular star, shrunken/wrinkled carpels with **sharp upward-curved beaks** and **camphor/bitter** odor; *I. cambodianum* = **12–13** low-oil carpels. Concentrated essential oil also sensitizes skin/eyes and holds **>=1% estragole**.[^ahp-star-anise][^prosea-illicium][^icraf-illicium][^pmc-star-anise-10648513][^epmc-efsa-10388226] | [POD ID & Lookalike SOP](../procedures/harvest-star-anise.md#verify-whole-verum-pods-and-ban-infant-teas) |
| **Sources & Known Gaps** | *Gaps:* Grafted vs. seedling years-to-first-fruit benchmarks in backyard orchards -> tells home growers whether grafted nursery stock pays off -> multi-year scion-on-rootstock fruiting comparison; minimum safe dormant freeze threshold distinguishing twig dieback vs. root-crown mortality between Zones 7 and 9 -> refines temperate wall siting -> multi-winter trial; accessible verified farm-gate dry yield by age class under modern agroforestry spacing -> guides orchard spacing payback -> 10-year agroforestry cohort study. | [Source & Gap Dossier](../sources/star-anise-research.md) |

## Quick Morphological Check: True *Illicium verum* vs. Neurotoxic Adulterants

1. **Always verify living nursery identity & mother tree voucher:** Do not trust common name `"star anise tree"` at general ornamental nurseries—U.S. and European landscapes widely grow toxic *I. anisatum*, *I. floridanum*, and *I. parviflorum*, and NC State warns every *Illicium* except *I. verum* is toxic.[^ncsu-illicium-anisatum][^pfaf-illicium]
2. **Whole-fruit pod audit before culinary use:** True *I. verum* stars measure ~2.5–4.5 cm across with typically **8 symmetrical, thick-walled follicles** (14–20 mm long) ending in a **straight or obtusely blunt beak** and fragrant sweet licorice flavor.[^icraf-illicium][^prosea-illicium][^pmc-star-anise-10648513] Reject any pod that is smaller, asymmetrical with aborted or **12–13** crowded narrow carpels, or ends in a **pointed upward-hooked tip** smelling resinous, camphoraceous, or bitter (*I. anisatum*, *I. griffithii*, *I. cambodianum*).[^prosea-illicium][^pmc-bhutan-toxicity]
3. **Never inspect broken shards visually alone:** Adulterated spice shipments often hide shikimi carpels inside crushed lots; rely on certified botanical lots verified analytically (HPTLC/HPLC-MS) and keep infusions moderate (`<=1 whole verified star per cup`, zero infant use).[^ahp-star-anise][^pmc-bhutan-toxicity]

---
[^icraf-illicium]: Orwa, C. et al. (2009). Agroforestree Database: *Illicium verum* Hook.f. (CIFOR-ICRAF). https://apps.worldagroforestry.org/treedb/AFTPDFS/Illicium_verum.PDF
[^prosea-illicium]: Vu Ngoc Lo. *Illicium verum* (PROSEA). Pl@ntUse. https://plantuse.plantnet.org/en/Illicium_verum_(PROSEA)
[^ncsu-illicium-anisatum]: NC State Extension Gardener Plant Toolbox. *Illicium anisatum* (Japanese Anise Tree). https://plants.ces.ncsu.edu/plants/illicium-anisatum/
[^pfaf-illicium]: Plants For A Future (PFAF). *Illicium verum* Hook.f. https://pfaf.org/user/Plant.aspx?LatinName=Illicium+verum
[^pmc-star-anise-10648513]: Zou, Q. et al. (2023). A Comprehensive Review of Pharmacology, Chemistry, Traditional Uses and Quality Control of Star Anise (*Illicium verum* Hook.f.). (PMC10648513). https://pmc.ncbi.nlm.nih.gov/articles/PMC10648513/
[^pmc-star-anise-11119909]: He, Z. et al. (2024). CiteSpace Insights into *Illicium verum* Hook.f. Trends and China Resources Distribution. (PMC11119909). https://pmc.ncbi.nlm.nih.gov/articles/PMC11119909/
[^pmc-bhutan-toxicity]: Wangdi, U. et al. (2024). Case series: star anise toxicity presenting to the emergency department in Bhutan. (PMC11391840). https://pmc.ncbi.nlm.nih.gov/articles/PMC11391840/
[^ahp-star-anise]: American Herbal Products Association (AHP). Star Anise Fruits (*Illicium verum*) Identity and Safety Monograph Summary. https://herbal-ahp.org/online-ordering-star-anise-fruits/
[^epmc-efsa-10388226]: EFSA FEEDAP Panel (2023). Safety and efficacy of star anise oil from *Illicium verum* Hook.f. (PMC10388226 EPMC REST fullTextXML). https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10388226/fullTextXML
[^fda-star-anise-oil]: U.S. FDA Food Substances Database. Anise Star Oil (*Illicium verum*, FEMA 2096). https://www.hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=FoodSubstances&id=ANISESTAROIL

---
type: Crop
title: Durian
description: Ultra-tropical cauliflorous fruit tree (Durio zibethinus L.) grown primarily as grafted clonal orchards requiring free drainage against Phytophthora palmivora, nocturnal cross-pollination, limb/fruit support, and stage-precise abscission or tree-cut harvesting.
status: draft
sources:
- id: grin-durian
  title: Taxon Durio zibethinus L. — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14755
- id: nparks-durian
  title: Durio zibethinus L. — Singapore National Parks Board Flora&FaunaWeb
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2865
- id: ctahr-fn53
  title: "Durian for Hawai'i (F_N-53) — Love, Gasik, & Paull (2019), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-53.pdf
- id: ctahr-fn27
  title: "Durian: Postharvest Quality-Maintenance Guidelines (F_N-27) — Paull & Ketsa (2014), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-27.pdf
- id: aciar-phytophthora
  title: "Diversity and Management of Phytophthora in Southeast Asia: Phytophthora Diseases of Durian (ACIAR Monograph 114) — O'Gara et al. (2004)"
  resource: https://era.dpi.qld.gov.au/id/eprint/10667/1/Phytophthora%20diseases%20of%20durian%2C%20and%20durian-decline%20syndrome%20in%20northern%20Queensland%2C%20Australia.pdf
- id: ng-2020
  title: Floral biology and pollination strategy of durian (Durio zibethinus) in Sarawak, Malaysian Borneo — Ng, Mohd-Azlan, & Wong (2020)
  resource: https://smujo.id/biodiv/article/download/6848/4407/31968
- id: bumrungsri-2009
  title: Pollination ecology of durian (Durio zibethinus, Bombacaceae) in southern Thailand — Bumrungsri et al. (2009)
  resource: https://www.cambridge.org/core/journals/journal-of-tropical-ecology/article/abs/pollination-ecology-of-durian-durio-zibethinus-bombacaceae-in-southern-thailand/49DC9193B3C660B03B500046998EA98E
- id: baqi-2022
  title: A review of durian plant-bat pollinator interactions — Baqi et al. (2022)
  resource: https://researchmgt.monash.edu/ws/portalfiles/portal/414461429/371699345_oa.pdf
- id: maninang-2009
  title: Alcohol-metabolizing enzyme inhibition by durian fruit extract and diethyl disulfide — Maninang, Lizada, & Gemma (2009)
  resource: https://phtnet.agri.cmu.ac.th/research/download/pdf/mh843.pdf
- id: lu-2018
  title: Aroma-active volatile sulfur compounds and odorants in durian pulp — Lu et al. (2018, PMC6100591)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6100591/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: botanical-identity
    kind: descriptive
    statement: 'Durio zibethinus L. (Malvaceae, subfam. Bombacoideae; 2n = 56) is a large tropical forest-margin evergreen tree native to Borneo and Sumatra whose unpruned canopy reaches up to 40 m, whereas grafted commercial orchard trees are maintained around 7.5–12 m.'
    evidence:
    - source_id: grin-durian
      relation: supports
      locator: Taxonomy and native range
    - source_id: nparks-durian
      relation: supports
      locator: Description and Plant Biology
    - source_id: ctahr-fn53
      relation: supports
      locator: Plant description and Tree training/pruning (pp. 2, 10–11)
  - id: ultra-tropical-climate-envelope
    kind: descriptive
    statement: 'Commercial Durio zibethinus is strictly ultra-tropical below 914 m elevation, thriving around 29 °C daytime temperatures, 70–85% relative humidity, and 2,540–3,810 mm annual rain punctuated by a 7–14 day to 2–3 month dry period for floral induction; temperatures around 7 °C trigger leaf drop and frost is lethal.'
    quantity:
      property: commercial_elevation_max
      unit: m
      value: 914
      basis: maximum Hawai'i/tropical elevation for productive durian flowering and fruit maturation (3,000 ft)
    evidence:
    - source_id: ctahr-fn53
      relation: supports
      locator: Ecological requirements and Water/climate (pp. 4–5)
  - id: grafted-stock-vs-marcotting
    kind: recommendation
    statement: 'Establish commercial durian orchards from clonally grafted or patch-budded named cultivars on seedling rootstocks (producing in ~4–6 years) rather than variable outcrossing seeds (~10 years to first crop) or air-layered marcotts whose shallow roots blow down in high winds.'
    evidence:
    - source_id: ctahr-fn53
      relation: supports
      locator: Propagation, Grafting, and Cultivars (pp. 5–9)
    - source_id: aciar-phytophthora
      relation: supports
      locator: Varietal resistance and rootstock selections
  - id: nocturnal-cross-pollination
    kind: descriptive
    statement: 'Durian bears pendulous ramiflorous clusters whose protogynous flowers open in mid-to-late afternoon with receptive sticky stigmas hours before evening anther dehiscence; most cultivars are predominantly self-incompatible (with partial self-compatibility reported in cultivars such as Monthong and Kradum Thong) and rely on nocturnal nectarivorous bats (Eonycteris spelaea, Pteropus spp.) or evening hand cross-pollination for symmetric multi-locule fruit set.'
    evidence:
    - source_id: ng-2020
      relation: supports
      locator: Anthesis timeline, self-incompatibility vs partial self-compatibility discussion
    - source_id: bumrungsri-2009
      relation: supports
      locator: Abstract (anthesis 16:00–16:30, dehiscence 19:30–20:00, bat visits 89%, hand-cross 12.2% vs open 5.1%)
    - source_id: baqi-2022
      relation: supports
      locator: Abstract and Table 1 pollinator taxa
    - source_id: ctahr-fn53
      relation: supports
      locator: Flowering and Pollination (pp. 12–13)
  - id: phytophthora-primary-threat
    kind: descriptive
    statement: 'The soilborne oomycete Phytophthora palmivora is the primary worldwide constraint on durian production, capable of causing feeder-root rot, basal collar rot, trunk patch canker oozing reddish-brown exudate, leaf blight, and pre- or postharvest fruit rot wherever soil stays saturated or mud splashes onto bark.'
    evidence:
    - source_id: aciar-phytophthora
      relation: supports
      locator: Phytophthora palmivora diseases of durian, symptoms, and disease cycle
    - source_id: ctahr-fn53
      relation: supports
      locator: Diseases and Pests — Phytophthora patch canker and root rot (p. 14)
  - id: alcohol-aldh-caution
    kind: recommendation
    statement: 'Advise against drinking alcoholic beverages together with durian pulp: durian fruit extract and its pungent volatile sulfur constituents (particularly diethyl disulfide) inhibit aldehyde dehydrogenase (ALDH) activity up to ~70% in vitro, explaining reports of adverse acetaldehyde-accumulation symptoms.'
    evidence:
    - source_id: maninang-2009
      relation: supports
      locator: Abstract and ALDH inhibition assay
    - source_id: lu-2018
      relation: supports
      locator: Volatile sulfur compound identification in fresh durian pulp
---

# Durian

<a id="botanical-identity"></a>
Durian (*Durio zibethinus* L., Malvaceae, subfam. Bombacoideae; `2n = 56`) is a buttressed evergreen tree native to Borneo and Sumatra and the preeminent thorny tropical fruit across Southeast Asia.[^grin-durian][^nparks-durian] Unpruned seedling forest trees climb up to `40 m`, whereas modern grafted orchard plantings are shaped into pyramidal `7.5–12 m` canopies bearing `1–4 kg` ovoid-to-globose spiny syncarps along sturdy lateral limbs rather than terminal twigs.[^nparks-durian][^ctahr-fn53]

<a id="ultra-tropical-climate-envelope"></a>
Strictly ultra-tropical, durian thrives in frost-free lowlands below `914 m` (`3,000 ft`) at daytime temperatures near `29 °C`, `70–85%` relative humidity, and `2,540–3,810 mm` of annual precipitation.[^ctahr-fn53] A brief `7–14 day` (or regional `2–3 month`) dry spell suppresses vegetative flush and stimulates flower bud initiation once rains resume, whereas temperatures dipping near `7 °C` cause defoliation and sustained waterlogging rapidly kills roots.[^ctahr-fn53]

<a id="grafted-stock-vs-marcotting"></a>
Because seed-grown durian trees segregate wildly and require roughly a decade before bearing—and because air-layered marcotts lack a deep anchor root and topple in windstorms—growers establish orchards from grafted or patch-budded named cultivars (`'Monthong'`, `'Chanee'`, `'Kradum Thong'`, `'Musang King'` / `D197`, `'D24'`, `'MDUR 78'`, `'MDUR 88'`) on vigorous, disease-tolerant `6–12 month` seedling rootstocks.[^ctahr-fn53][^aciar-phytophthora]

<a id="nocturnal-cross-pollination"></a>
Durian pollination is an evolutionary nocturnal ballet. Creamy to yellowish-white hermaphroditic flowers open in late afternoon with sticky stigmas already receptive several hours before stamens shed pollen after dusk (`~16:30` in Sarawak; `~19:30–20:00` in southern Thailand), releasing pungent nectar through midnight until petals shed before dawn.[^ng-2020][^bumrungsri-2009] Most cultivars exhibit self-incompatibility—though partial self-compatibility has been reported in `'Monthong'` and `'Kradum Thong'`—so cross-pollen delivered by nectarivorous bats (*Eonycteris spelaea*, *Pteropus* spp.) or manual dusk cross-pollination determines whether flowers abort or develop full five-locule fruit rather than distorted empty lobes.[^ng-2020][^bumrungsri-2009][^baqi-2022][^ctahr-fn53]

<a id="phytophthora-primary-threat"></a>
*Phytophthora palmivora* is the single gravest biological hazard in durian cultivation, capable of destroying feeder roots, ringing trunk bases via reddish-gum oozing patch canker, blighting low shoots, and rotting maturing husks whenever soil drainage falters or rain splashes soil onto lower bark.[^aciar-phytophthora][^ctahr-fn53]

<a id="alcohol-aldh-caution"></a>
Beyond field management, sharp pyramidal spines demand gloved handling, and fresh arils should **not** be paired with alcohol: in vitro assays show durian pulp extracts and volatile sulfur compounds such as diethyl disulfide inhibit aldehyde dehydrogenase (ALDH) up to `~70%`, consistent with adverse flushing and intolerance when eaten with liquor.[^maninang-2009][^lu-2018]

## Quick reference

| Field | Guidance |
| --- | --- |
| **Material** | Certified grafted or budded tree (`6–12 mo` rootstock, ideally tolerant selections such as `'MDUR 78'`, `'MDUR 88'`, or `'Sunan'` on wet sites) rather than seedling trees or topple-prone air-layers ([establish durian](../procedures/establish-durian.md#grafting-and-root-preservation)). |
| **Site, Soil & pH** | Ultra-tropical frost-free zone `<914 m` (`~29 °C`, `70–85% RH`), wind-sheltered gentle slope or deep well-drained sandy clay loam at **`pH 5.0–7.5`** (`6.0–6.5` preferred); zero tolerance for standing water ([site and drainage](../procedures/establish-durian.md#well-drained-hillside-ph)). |
| **Planting & Spacing** | Shade young transplants `30–50%` for `12–18 mo`; space `4.5–6 m` for pruned intensive blocks (`7.6–10.7 m` wide traditional; `3.7 m` Open Tatura Trellis); **never root-prune** at planting ([spacing & training](../procedures/establish-durian.md#spacing-shade-and-training)). |
| **Care, Pollination & Support** | Keep `72–87%` shallow surface roots cool with drip-line organic mulch/composted poultry manure **well clear of the trunk collar**; encourage bats (*E. spelaea*) or hand-pollinate emasculated receptive flowers at dusk (`~18:00–22:00`), thin to 1 fruit/panicle (`5–8 wk`), and prop limbs / tie heavy fruit overhead ([pollination & tying](../procedures/establish-durian.md#pollination-thinning-and-tying)). |
| **Diagnostics / Investigate** | **Dark wet basal bark oozing reddish-brown resin + yellowing/sudden leaf fall + cinnamon wood streaking under bark** -> *Phytophthora palmivora* patch canker/root rot (improve drainage, strip soil away from collar, apply potassium phosphonate trunk injection/drench; avoid metalaxyl monotherapy where resistance exists). **Lopsided few-seeded fruit** -> failed cross-pollination window ([Phytophthora IPM](../procedures/establish-durian.md#phytophthora-diagnostics-phosphonate)). |
| **Harvest & Postharvest** | `85–155 days` post-bloom (`>=32%` dry matter in `'Monthong'`, swollen abscission ring, hollow tap, prominent sutures, clear sweet stem sap). Gather natural abscissions `1–2x/day` over cushions/ropes (`2–3 d` peak) OR cut peduncles `3–4 cm` above abscission ring at `~85%` maturity & lower by rope (`7–8 d` shelf). Hold at **`>=15 °C`** (`85–95% RH`) to avoid chilling blackening ([harvest & ripening](../procedures/harvest-durian.md#abscission-vs-tree-cut-routes)). |
| **Safety & Cautions** | Heavy spiked fruit (`1–4+ kg`) pose falling-impact and puncture hazards under canopies—tie fruit and wear leather gloves; avoid pairing durian with alcohol due to sulfur-compound ALDH inhibition; note US prohibition on unapproved postharvest ethephon dips ([postharvest safety](../procedures/harvest-durian.md#handling-and-co-consumption-safety)). |
| **Sources & Gaps** | Grounded in UH-CTAHR `F_N-53` & `F_N-27`, ACIAR Monograph 114, USDA GRIN, NParks, Bumrungsri et al. (2009), Ng et al. (2020), Baqi et al. (2022), Maninang et al. (2009), Lu et al. (2018). Gaps remain on multi-year clonal cultivar NPK fertigation curves outside Asia ([durian research](../sources/durian-research.md)). |

Full guides: [establish and maintain durian](../procedures/establish-durian.md), [harvest and store durian](../procedures/harvest-durian.md), and [research summary](../sources/durian-research.md).

## Decisions needing more information

| Missing information | Affected decision | Next step |
| --- | --- | --- |
| Cultivar-specific drought-stress duration thresholds outside monsoon Southeast Asia | Precision irrigation scheduling to synchronize uniform flowering without aborting buds | Review multi-location Hawai'i, Queensland, and Malaysian fertigation/deficit-irrigation trials by cultivar. |
| Quantitative phosphonate trunk-injection residue decay & long-term rootstock *P. palmivora* resistance durability | Defining safe preharvest treatment intervals and selecting tolerant rootstocks across wet regions | Track ACIAR/MARDI/Thai Department of Agriculture orchard trials pairing rootstocks with soil microbiome suppression. |

[^grin-durian]: [USDA-ARS GRIN-Global — Taxon Durio zibethinus L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14755)
[^nparks-durian]: [NParks Flora&FaunaWeb — Durio zibethinus L.](https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2865)
[^ctahr-fn53]: [Love, Gasik, & Paull (2019) — Durian for Hawai'i, UH-CTAHR F_N-53](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-53.pdf)
[^aciar-phytophthora]: [O'Gara et al. (2004) — Phytophthora Diseases of Durian and Durian-Decline Syndrome, ACIAR Monograph 114](https://era.dpi.qld.gov.au/id/eprint/10667/1/Phytophthora%20diseases%20of%20durian%2C%20and%20durian-decline%20syndrome%20in%20northern%20Queensland%2C%20Australia.pdf)
[^ng-2020]: [Ng, Mohd-Azlan, & Wong (2020) — Floral biology and pollination strategy of durian in Sarawak, Biodiversitas 21(12)](https://smujo.id/biodiv/article/download/6848/4407/31968)
[^bumrungsri-2009]: [Bumrungsri et al. (2009) — Pollination ecology of durian in southern Thailand, J. Trop. Ecol.](https://www.cambridge.org/core/journals/journal-of-tropical-ecology/article/abs/pollination-ecology-of-durian-durio-zibethinus-bombacaceae-in-southern-thailand/49DC9193B3C660B03B500046998EA98E)
[^baqi-2022]: [Baqi et al. (2022) — A review of durian plant-bat pollinator interactions](https://researchmgt.monash.edu/ws/portalfiles/portal/414461429/371699345_oa.pdf)
[^maninang-2009]: [Maninang, Lizada, & Gemma (2009) — Durian extract & diethyl disulfide ALDH inhibition, Food Chem.](https://phtnet.agri.cmu.ac.th/research/download/pdf/mh843.pdf)
[^lu-2018]: [Lu et al. (2018) — Volatile sulfur compounds and odorants in durian pulp (PMC6100591)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6100591/)

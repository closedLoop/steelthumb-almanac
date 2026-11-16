---
type: Procedure
title: 'Harvest, De-Spine & Cook Nopal Pads: Diurnal CAM Acidity Windows, Clean-Joint Cutting, Glochid Trimming, and Oxalate Prep'
description: 'How to harvest 15-25 cm nopalitos at low-acid afternoon vs humid morning windows, prevent 53% base-cut postharvest rot, diagnose cochineal and rot, trim glochids before washing, and handle insoluble calcium oxalates and mucilage.'
status: draft
sources:
- id: fao_2001_phys
  title: 'Cactus (Opuntia spp.) as Forage - Nutritional & CAM Acidity Physiology (FAO Paper 169)'
  resource: 'https://www.fao.org/4/y2808e/y2808e0e.htm'
- id: fao_2017
  title: 'Crop Ecology, Cultivation and Uses of Cactus Pear (FAO / ICARDA 2017)'
  resource: 'https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content'
- id: scielo_nopal
  title: 'Production, Harvest, and Postharvest Rot of Milpa Alta Nopalitos (SciELO 2017)'
  resource: 'https://www.scielo.org.mx/scielo.php?script=sci_arttext&pid=S2007-09342017000501087&lng=es&nrm=iso&tlng=en'
- id: ucanr_ofi
  title: 'Prickly Pear Cactus Production - UC Small Farms Network'
  resource: 'https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus'
- id: usda_oxalate
  title: 'Oxalate Reduces Calcium Availability in Prickly Pear Pads (USDA-ARS / J. Agric. Food Chem. 2004)'
  resource: 'https://www.ars.usda.gov/research/publications/publication/?seqNo115=161211'
- id: uf_gd_ofi
  title: 'Prickly Pear - UF/IFAS Gardening Solutions'
  resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/ornamentals/prickly-pear/'
- id: ncsu_ofi
  title: 'Opuntia Genus Profile - North Carolina State Extension Plant Toolbox'
  resource: 'https://plants.ces.ncsu.edu/plants/opuntia/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/nopal-pads.md
  claims:
  - id: npad-harv-diurnal-cam-split
    kind: recommendation
    statement: 'Harvest tender young nopalitos 30-60 days after sprouting (15-25 cm, 80-120 g) either early morning (~2 h after sunrise) in calm humid air so glochids stay grounded and pads stay crisp (accepting high ~9.85 mg/g malic acid / pH 4.4 until ambient warming lowers acid), or mid-morning to afternoon (10:00-16:00/18:00) for tenfold lower ~0.95 mg/g malic acid (pH 5.2) when air is still.'
    applicability:
      conditions: 'Fresh garden consumption vs. windy field picking schedules'
    quantity:
      property: afternoon_pad_malic_acid
      unit: mg/g
      value: 0.95
    evidence:
    - source_id: fao_2001_phys
      relation: supports
      locator: 'Malic acid 9.85 mg/g (pH 4.4) 06:00 vs 0.95 mg/g (pH 5.2) 18:00'
    - source_id: ucanr_ofi
      relation: supports
      locator: 'Mid-morning to mid-afternoon lowest acidity harvest; to 6x/yr'
    - source_id: fao_2017
      relation: supports
      locator: '30-60 d (15-20 cm, 80-120 g); 2 h post-sunrise low windborne glochids + 20 C acid drop'
    - source_id: scielo_nopal
      relation: supports
      locator: '20-25 cm (90-100 g) harvest specification'
  - id: npad-harv-clean-joint-diag-chill
    kind: recommendation
    statement: 'Sever tender nopalitos cleanly at the basal constriction with a sharp knife rather than wrenching or bruising base cuts (since mechanical base-cut damage drives up to 53% postharvest rot), hold distant shipments near 10 C to prevent cold-storage chilling spots, and separate cottony Dactylopius cochineal from nitrogen-burn oxidation or soggy rot.'
    applicability:
      conditions: 'Field harvesting, packing, and short cold-chain holding'
    quantity:
      property: max_base_cut_rot_incidence
      unit: percent
      value: 53
    evidence:
    - source_id: scielo_nopal
      relation: supports
      locator: 'Mechanical base-cut bruising up to 53% rot; clean joint knife cut; 10 C transport'
    - source_id: fao_2017
      relation: supports
      locator: 'Excess N pad oxidation and glochid safety'
    - source_id: ncsu_ofi
      relation: supports
      locator: 'Cottony cochineal vs soggy root rot'
  - id: npad-harv-trim-boil-oxalate
    kind: recommendation
    statement: 'Use neoprene gloves and a thin sharp paring knife to shave every raised areole eye and slice off margins before rinsing glochid-laden nopalitos, then boil, blanch with cold shock, or brine to cut slippery mucilage and leach soluble oxalates without overestimating absorbable calcium (bound inside insoluble calcium oxalate crystals).'
    applicability:
      conditions: 'Kitchen prep for home meals and oxalate-sensitive diners'
    evidence:
    - source_id: fao_2017
      relation: supports
      locator: 'Neoprene gloves + knife cleaning, boiling + cold dip reducing mucilage, brine, 60-120 g/kg DM oxalates'
    - source_id: uf_gd_ofi
      relation: supports
      locator: 'De-spine/de-glochid completely before rinsing'
    - source_id: usda_oxalate
      relation: supports
      locator: 'Insoluble calcium oxalate crystal sequestration limits Ca availability'
---
This procedure details CAM harvest-hour trade-offs, clean-joint slicing, field diagnostics, glochid shaving, and mucilage/oxalate cooking prep for vegetable [nopal pads](../crops/nopal-pads.md).

## 1. Pick 15–25 cm Tender Pads at the Right Diurnal Hour

- <a id="npad-harv-diurnal-cam-split"></a>**Age & size target:** Cut tender glossy light-green cladodes **`30–60 days` after sprouting** (`15–25 cm` long, **`80–120 g`** / `90–100 g` table size; pliable, watery crispness before woody fiber toughens).[^fao_2017][^scielo_nopal] Productive bushes tolerate up to **`6` selective flush cuts/year** (`~20–40 half-pound pads/plant` outdoors).[^ucanr_ofi]
- **Choose your harvest hour intentionally:**
  1. **Afternoon mild-taste pick (`10:00–16:00/18:00`):** Sunlit photosynthesis burns off overnight vacuolar malic acid from **`9.85 mg/g` (`> 0.5%`, `pH 4.4`)** down to **`~0.95 mg/g` (`< 0.1%`, `pH 5.2`)**, producing noticeably sweeter green-bean mildness with little lemony tartness.[^fao_2001_phys][^ucanr_ofi] Harvest afternoon **only in calm wind** and wear safety glasses so dry micro-glochids do not drift into eyes.
  2. **Early-morning crisp/safe pick (`~2 hours after sunrise`):** Mexican commercial teams favor damp dawn humidity because brittle glochids stay pinned to pads and turgid sap lasts longer during transport; holding fresh pads briefly at cool room temp (`~20 °C`) allows daytime respiration to naturally drop malic sourness before cooking.[^fao_2017]

## 2. Cut Cleanly at the Joint, Diagnose Issues & Cool at 10 °C

- <a id="npad-harv-clean-joint-diag-chill"></a>**Prevent `53%` base-cut rot:** Slip a sharp thin knife squarely through the pinched basal constriction—never yank, twist violently, or drop pads into rough heaps, because **mechanical bruising around the cut base fuels up to `53%` postharvest fungal/bacterial rot**.[^scielo_nopal][^fao_2017] Hold clean cut pads shaded, vented (`avoid sweating wet sealed bags`), and refrigerate/ship near **`10 °C` (`50 °F`)** (`prolonged storage colder than ~8–10 °C invites chilling pitting`).[^scielo_nopal]
- **In-bed troubleshooting:**
  - **Edges curling brown & browning rapidly after cutting:** Excessive raw manure/nitrogen fertilization causing salt burn and fast enzymatic oxidation.[^fao_2017]
  - **White fluffy tufts smearing bright crimson when wiped:** Cottony cochineal (*Dactylopius* spp.) sucking moisture—wash off with targeted jet or strip infested starter pad.[^ncsu_ofi]
  - **Limpy wilted pads in wet ground:** Root rot (`poor clay drainage / overwatering`); stop irrigation immediately.[^ncsu_ofi]

## 3. Shave Glochids Dry First & Manage Mucilage + Oxalates

- <a id="npad-harv-trim-boil-oxalate"></a>**Safe knife cleaning (gloves ON, water OFF first!):** Never rinse an uncleaned nopalito under the tap—floating barbed glochids scatter into sponges, fingernails, and sink drains.[^uf_gd_ofi] Put on **neoprene or rubber dishwashing gloves**, brace the stem end with tongs or finger grip away from blade travel, slide a sharp paring knife flat away from yourself to **pare off every raised areole bump on both broad faces**, and trim a `2–3 mm` ribbon completely around the outer rim.[^fao_2017] Rinse cleaned smooth pads thoroughly under cold running water and inspect in bright light.
- **Boiling, mucilage & oxalates:** Cut into strips or dice:
  - **Grilling / quick sauté (`for low-sour afternoon pads`):** Cooks firm with mild lemony snap and visible glossy mucilage.
  - **Scalding/boiling + cold shock or brining:** Simmering chopped nopalitos **`10–15 min`** and plunging immediately into cold drained water (or curing in brine) strips slippery **mucilage** and leaches away water-soluble **oxalates** cleanly in the discarded boil water.[^fao_2017]
  - **Nutritional nuance (`USDA-ARS`):** Do not treat nopalitos as a primary bioavailable calcium source—while pads test high in mineral calcium, USDA microanalysis demonstrates most calcium sits locked inside **insoluble calcium oxalate crystals** (`60–120 g total oxalate/kg DM`, higher in spiny vs. spineless lines).[^usda_oxalate][^fao_2017] People prone to **calcium-oxalate kidney stones** should favor boiled-and-drained culinary prep in moderate portions.

[^fao_2001_phys]: FAO Plant Production and Protection Paper 169, *Cactus (Opuntia spp.) as Forage — Ch. Physiological & Nutritional Properties* (`https://www.fao.org/4/y2808e/y2808e0e.htm`).
[^fao_2017]: P. Inglese et al. (eds.), *Crop Ecology, Cultivation and Uses of Cactus Pear*, FAO/ICARDA (2017) (`https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content`).
[^scielo_nopal]: *Characterization of Nopalito Production and Postharvest Losses in Milpa Alta*, SciELO Mexico (2017) (`https://www.scielo.org.mx/scielo.php?script=sci_arttext&pid=S2007-09342017000501087&lng=es&nrm=iso&tlng=en`).
[^ucanr_ofi]: UC Small Farms Network, *Prickly Pear Cactus Production* (`https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus`).
[^usda_oxalate]: M. M. McConn and P. A. Nakata, *Oxalate Reduces Calcium Availability in the Pads of the Prickly Pear Cactus Through Formation of Calcium Oxalate Crystals*, USDA-ARS / *J. Agric. Food Chem.* 52(5):1371–1374 (2004) (`https://www.ars.usda.gov/research/publications/publication/?seqNo115=161211`).
[^uf_gd_ofi]: UF/IFAS Gardening Solutions, *Prickly Pear* (`https://gardeningsolutions.ifas.ufl.edu/plants/ornamentals/prickly-pear/`).
[^ncsu_ofi]: North Carolina State Extension Plant Toolbox, *Opuntia* spp. (`https://plants.ces.ncsu.edu/plants/opuntia/`).

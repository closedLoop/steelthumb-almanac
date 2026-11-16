---
type: Crop
title: Jackfruit
description: Cauliflorous tropical tree crop (Artocarpus heterophyllus Lam.) bearing huge trunk- and scaffold-borne syncarps harvested either young green for savory dishes or ripe golden-sweet, requiring fast taproot establishment, Rhizopus artocarpi airflow sanitation, and oiled-blade latex handling.
status: draft
sources:
- id: grin-jackfruit
  title: Taxon Artocarpus heterophyllus Lam. — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70095
- id: elevitch-2006
  title: "Artocarpus heterophyllus (jackfruit) — Elevitch & Manner (2006), Species Profiles for Pacific Island Agroforestry"
  resource: https://www.growables.org/information/TropicalFruit/documents/Jackfruit.pdf
- id: ctahr-fn19
  title: "Jackfruit (F_N-19) — Love & Paull (2011), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-19.pdf
- id: ctahr-pd29
  title: "Rhizopus Rot of Jackfruit (PD-29) — Nelson (2005), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-29.pdf
- id: stfc-jackfruit
  title: "Jackfruit (Artocarpus heterophyllus) — Sub-Tropical Fruit Club of Queensland"
  resource: https://stfc.org.au/articles/jackfruit-artocarpus-heterophyllus/
- id: morton-1965
  title: "The Jackfruit (Artocarpus heterophyllus Lam.): Its Culture, Varieties and Utilization — Morton (1965), FSHS"
  resource: https://journals.flvc.org/fshs/en/article/download/100549/96504
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: botanical-identity
    kind: descriptive
    statement: 'Jackfruit (Artocarpus heterophyllus Lam., Moraceae) is a monoecious tropical evergreen tree reaching 8–25 m unpruned, bearing glossy ovate-oblong adult leaves (often deeply lobed on young seedlings) and producing the largest tree-borne syncarp fruits among cultivated plants.'
    evidence:
    - source_id: grin-jackfruit
      relation: supports
      locator: Accepted taxonomy Artocarpus heterophyllus Lam.
    - source_id: elevitch-2006
      relation: supports
      locator: Botanical description and height (pp. 2–3)
    - source_id: ctahr-fn19
      relation: supports
      locator: Description and foliage (p. 1)
  - id: cauliflorous-habit
    kind: descriptive
    statement: 'Flowers are functionally separate on the same tree: slender pale-green male spikes emerge on new upper shoot tips, whereas heavy stout female spikes develop cauliflorously on the main trunk, primary scaffold branches, and even surface roots on old trees, maturing into 4.5–20+ kg (occasionally 35–50 kg) syncarps.'
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Flowering and fruiting habit (pp. 3–4)
    - source_id: stfc-jackfruit
      relation: supports
      locator: Flowers and cauliflorous trunk fruiting
    - source_id: ctahr-fn19
      relation: supports
      locator: Fruit weight and trunk-borne habit (pp. 1–2)
  - id: tropical-lowland-climate
    kind: descriptive
    statement: 'Commercial jackfruit grows best below 1,000 m elevation in warm humid lowlands averaging 24–28 °C and 1,000–2,400+ mm annual rainfall (reaching 1,600 m near the equator), tolerating brief chilling better than durian or breadfruit yet suffering leaf scorch near 0 °C, death at -2 °C, and rapid tree mortality after 1–2 days of waterlogging.'
    quantity:
      property: commercial_elevation_max
      unit: m
      value: 1000
      basis: optimal commercial fruiting ceiling in tropical lowlands
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Climate, temperature limits (0 °C / -2 °C), and drainage (pp. 4–6)
    - source_id: ctahr-fn19
      relation: supports
      locator: Environmental requirements (p. 2)
  - id: propagation-and-cultivar-groups
    kind: recommendation
    statement: 'Distinguish crisp-fleshed dessert cultivars (e.g., Black Gold, Gold Nugget, Honey Gold, Lemon Gold, Dang Rasimi, NS1) from soft/melting types, and establish orchards via cleft/side-veneer grafting, patch budding, or IBA/NAA air-layering (~100 days)—planting container stock before 3–4 months or direct-seeding so brittle taproots never coil.'
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Cultivars, seedling outplanting limits, grafting, and air-layering (pp. 6–8)
    - source_id: ctahr-fn19
      relation: supports
      locator: Cultivars and Propagation (pp. 1–3)
    - source_id: stfc-jackfruit
      relation: supports
      locator: Soft vs crisp cultivars and rooting hormones
  - id: rhizopus-and-drainage-risks
    kind: descriptive
    statement: 'Dense unpruned canopies and rainy humid weather favor Rhizopus artocarpi rot on drooping male spikes and young or ripening syncarps, producing watery brown-black lesions tufted with whiskery black fungal sporangia, while poorly drained flats cause rapid anoxic root dieback.'
    evidence:
    - source_id: ctahr-pd29
      relation: supports
      locator: Symptoms, Pathogen, and Disease Cycle
    - source_id: elevitch-2006
      relation: supports
      locator: Pests and diseases — Rhizopus fruit rot and drainage sensitivity (pp. 6, 10)
  - id: latex-and-seed-caution
    kind: recommendation
    statement: 'Exuded resinous white latex bonds stubbornly to skin and steel; cut fruit from mid-morning to late afternoon, coat blades, hands, and work boards with edible cooking oil (such as coconut or olive oil) or wear gloves cleaned with oil, and crack, score, or boil starchy 2–3 cm seeds rather than roasting intact sealed husks that can burst.'
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Food uses, seed preparation, and coconut-oil latex cleaning (pp. 11–12)
    - source_id: stfc-jackfruit
      relation: supports
      locator: Latex drainage cuts, olive oil, gloves, and sun-cracking seeds before cooking
    - source_id: morton-1965
      relation: supports
      locator: Latex properties and seed cooking utility
---

# Jackfruit

<a id="botanical-identity"></a>
Jackfruit (*Artocarpus heterophyllus* Lam., Moraceae)—distinct from the smaller, strongly musky *chempedak* (*A. integer*)—is a monoecious evergreen tropical tree cultivated from South and Southeast Asia across Hawai'i, Queensland, Brazil, and East Africa for both immature starchy vegetable dishes and sweet golden dessert arils.[^grin-jackfruit][^elevitch-2006][^morton-1965] Left unpruned, vigorous seedling trees rise `8–25 m` with glossy oblong adult leaves (`10–20 cm`; juveniles frequently `3`-lobed).[^elevitch-2006][^ctahr-fn19]

<a id="cauliflorous-habit"></a>
Tree architecture defines every orchard step. Slender pale-green male flower spikes appear on new outer growth and often debut a year or two before female flowering, whereas thick stout female heads erupt **cauliflorously** along the main trunk, heavy lower scaffold limbs, and occasionally exposed surface roots on mature trees, swelling into `4.5–20+ kg` (exceptional specimens `35–50 kg`) prickly multiple syncarps.[^elevitch-2006][^ctahr-fn19][^stfc-jackfruit]

<a id="tropical-lowland-climate"></a>
Jackfruit flourishes below `1,000 m` elevation (surviving to `~1,600 m` near the equator) in humid frost-free climates (`24–28 °C` mean temperature, `1,000–2,400+ mm` rain).[^elevitch-2006][^ctahr-fn19] Slightly more cold-tolerant than durian or breadfruit, mature wood still suffers leaf burn at `0 °C`, young trees die around `-2 °C`, and **stagnant waterlogging for even `1–2 days` kills roots quickly**.[^elevitch-2006]

<a id="propagation-and-cultivar-groups"></a>
Selections divide cleanly between soft, melting, heavily scented types (`kapa`/`muli`) and crisp, crunchy, mildly aromatic dessert clones (`var. khaja`, including `'Black Gold'`, `'Gold Nugget'`, `'Honey Gold'`, `'Lemon Gold'`, `'Dang Rasimi'`, `'NS1'`, and `'Cochin'`).[^elevitch-2006][^ctahr-fn19][^stfc-jackfruit] Because seedlings segregate widely and develop long delicate taproots that kink fatally in small pots, graft (`cleft` or `side-veneer`), patch/chip bud, or IBA/NAA air-layer clonal selections (`~100 days`) and outplant container trees younger than `3–4 months` (`~20 cm` tall) or direct-seed rootstocks in place.[^elevitch-2006][^ctahr-fn19][^stfc-jackfruit]

<a id="rhizopus-and-drainage-risks"></a>
Poor airflow in damp canopies triggers *Rhizopus artocarpi* rot on spent male spikes and developing female syncarps, transforming young or ripening husks into soft water-soaked black blotches tufted with grey-black spore whiskers.[^ctahr-pd29][^elevitch-2006]

<a id="latex-and-seed-caution"></a>
Throughout growth and processing, gummy white resinous latex flows freely from peduncles, rinds, and central cores: pick from mid-morning to late afternoon when sap pressure drops, slick knife blades, hands, and prep tables with **edible cooking oil** (such as coconut or olive oil) or wear disposable gloves cleaned with oil, and always **sun-crack, score, or boil** the chestnut-like `2–3 cm` seeds before dry roasting so pressurized seed coats never pop.[^elevitch-2006][^stfc-jackfruit][^morton-1965]

## Quick reference

| Field | Guidance |
| --- | --- |
| **Material** | True-to-type grafted, patch-budded, or air-layered dessert cultivar (`'Black Gold'`, `'Gold Nugget'`, `'Honey Gold'`, `'Lemon Gold'`, `'Dang Rasimi'`, `'NS1'`) on vigorous rootstock—outplanted before `3–4 mo` (`~20 cm`) or topworked onto direct-sown taproot seedlings ([propagation & grafting](../procedures/establish-jackfruit.md#recalcitrant-seed-and-cloning)). |
| **Site, Soil & pH** | Full sun, wind-sheltered deep well-drained sandy/alluvial loam at **`pH 5.0–7.5`** (`6.0–6.5` ideal) `<1,000 m`; zero tolerance for standing water (`>1–2 days` kills trees) or frosts `<=0 °C` ([site & drainage](../procedures/establish-jackfruit.md#site-soil-drainage)). |
| **Planting & Spacing** | Direct-seed fresh rinsed seeds within `1 mo` (`24 h` soak speeds `1–3 wk` germination) OR transplant unwound `3–4 mo` deep-pot trees without disturbing taproots; space `7.5–12 m` standard (`4.6–7.6 × 6.1–7.6 m` compact grafted cultivars) and cap height at `3–5 m` ([spacing & topping](../procedures/establish-jackfruit.md#spacing-and-canopy-topping)). |
| **Care & Pruning** | Top leader by Yr 2–3 to maintain `3–5 m` picking height and keep stout lower scaffolds clear for cauliflorous trunk/limb fruit; thin overloaded young clusters and prune interior dead wood for canopy ventilation ([crop load & training](../procedures/establish-jackfruit.md#pollination-and-crop-load)). |
| **Diagnostics / Investigate** | **Soft brown-to-black watery patches covered in coarse grey/black whiskery sporangiophores on drooping male spikes or young syncarps** -> *Rhizopus artocarpi* rot (prune out fading male spikes, strip and bury infected fruit, open crowded canopies). **Lopsided small fruit** -> patchy wind/beetle pollination on young solitary trees ([Rhizopus IPM](../procedures/establish-jackfruit.md#rhizopus-rot-diagnostics-ipm)). |
| **Harvest & Postharvest** | **Young green vegetable stage:** cut small fibrous immature fruit (`~2–3 mo`) for savory curries/brining. **Ripe sweet stage (`90–180 days`):** verify `>=2` cues—yellow-brown skin, flattened/widened spines giving slightly under thumb pressure, yellowing last leaf on peduncle, hollow dull tap; cut & lower heavy fruit by rope mid-morning to afternoon. Store `11–13 °C` / `85–95% RH` (`3–6 wk`) ([maturity & cutting](../procedures/harvest-jackfruit.md#multi-cue-ripeness-test)). |
| **Safety & Prep** | **Copious sticky white latex:** drain via `3` shallow pre-cuts, oil hands/blades/boards with cooking oil (`coconut`/`olive`), or use gloves; **starchy seeds (`100–500`/fruit):** sun-crack/score or boil rather than roasting sealed dry husks; **massive hanging fruit (`4.5–30+ kg`)** warrant overhead rope lowering ([oiled-knife latex handling](../procedures/harvest-jackfruit.md#oiled-knife-and-latex-drain)). |
| **Sources & Gaps** | Grounded in Elevitch & Manner (2006), UH-CTAHR `F_N-19` & `PD-29`, STFC Queensland, Morton (1965), USDA GRIN. Gaps remain on cultivar-specific cold-tolerance minima and dry-climate drip-irrigation coefficients ([jackfruit research](../sources/jackfruit-research.md)). |

Full guides: [establish and train jackfruit](../procedures/establish-jackfruit.md), [harvest and clean jackfruit](../procedures/harvest-jackfruit.md), and [research summary](../sources/jackfruit-research.md).

## Decisions needing more information

| Missing information | Affected decision | Next step |
| --- | --- | --- |
| Cultivar-level chilling and freeze survival differentials (`'Black Gold'` vs `'Dang Rasimi'`) | Extending marginal subtropical orchard boundaries around frost-dip belts | Compile multi-year UF/IFAS and Queensland subtropical cold-injury cultivar evaluations. |
| Quantitative thinning targets (`kg` fruit per trunk cross-sectional area) by dwarf vs vigorous clone | Preventing biennial bearing and scaffold fracture under peak crop load | Track controlled tropical orchard thinning trials comparing fruit size vs return bloom. |

[^grin-jackfruit]: [USDA-ARS GRIN-Global — Taxon Artocarpus heterophyllus Lam.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70095)
[^elevitch-2006]: [Elevitch & Manner (2006) — Artocarpus heterophyllus (jackfruit), Species Profiles for Pacific Island Agroforestry](https://www.growables.org/information/TropicalFruit/documents/Jackfruit.pdf)
[^ctahr-fn19]: [Love & Paull (2011) — Jackfruit, UH-CTAHR F_N-19](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-19.pdf)
[^ctahr-pd29]: [Nelson (2005) — Rhizopus Rot of Jackfruit, UH-CTAHR PD-29](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-29.pdf)
[^stfc-jackfruit]: [Sub-Tropical Fruit Club of Queensland — Jackfruit (Artocarpus heterophyllus)](https://stfc.org.au/articles/jackfruit-artocarpus-heterophyllus/)
[^morton-1965]: [Morton (1965) — The Jackfruit: Its Culture, Varieties and Utilization, Proc. Fla. State Hort. Soc. 78](https://journals.flvc.org/fshs/en/article/download/100549/96504)

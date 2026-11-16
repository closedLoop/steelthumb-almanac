---
type: Crop
title: 'Scented Geranium (Pelargonium spp.)'
description: 'Evidence-linked horticultural profile for culinary scented-leaved pelargoniums (Pelargonium graveolens, P. crispum, P. tomentosum), separating tender frost-free Pelargonium from hardy Geranium, detailing softwood propagation, sharp drainage, frost-free overwintering routes, physiological oedema vs. rust/bacterial blight diagnostics, and zero non-food systemic pesticide boundaries.'
status: draft
sources:
  - id: iowa_geraniums
    title: 'Iowa State University Extension — Growing Annual Geraniums (Pelargonium vs. Geranium, Xanthomonas blight, overwintering)'
    resource: 'https://yardandgarden.extension.iastate.edu/how-to/growing-annual-geraniums'
  - id: iowa_cuttings
    title: 'Iowa State University Extension — How Do I Take Geranium Cuttings?'
    resource: 'https://yardandgarden.extension.iastate.edu/faq/how-do-i-take-geranium-cuttings'
  - id: rhs_pelargonium_guide
    title: 'Royal Horticultural Society — Pelargonium Growing Guide (drainage, hardiness, overwintering methods)'
    resource: 'https://www.rhs.org.uk/plants/pelargonium/growing-guide'
  - id: rhs_pelargonium_collection
    title: 'Royal Horticultural Society — RHS Rosemoor Scented-Leaved & Variegated Pelargonium National Collection'
    resource: 'https://www.rhs.org.uk/plants/horticulture-hub/national-plant-collections/pelargonium-scented-leaved-and-variegated-zonal'
  - id: rhs_scented_leaf
    title: 'Royal Horticultural Society — Scented-Leaf Pelargoniums'
    resource: 'https://www.rhs.org.uk/plants/pelargonium/scented-leaf'
  - id: rhs_graveolens
    title: 'Royal Horticultural Society — Pelargonium graveolens Details'
    resource: 'https://www.rhs.org.uk/plants/83793/pelargonium-graveolens-sc/details'
  - id: rhs_crispum
    title: 'Royal Horticultural Society — Pelargonium crispum Details'
    resource: 'https://www.rhs.org.uk/plants/43379/pelargonium-crispum-sc/details'
  - id: grin_graveolens
    title: 'USDA GRIN-Global — Pelargonium graveolens L’Hér. Taxonomy (ID 317549)'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=317549'
  - id: grin_tomentosum
    title: 'USDA GRIN-Global — Pelargonium tomentosum Jacq. Taxonomy (ID 27141)'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=27141'
  - id: illinois_scented
    title: 'University of Illinois Extension — Scented Geranium'
    resource: 'https://extension.illinois.edu/herbs/scented-geranium'
  - id: cornell_geraniums
    title: 'Cornell Cooperative Extension Nassau — Geraniums Cultivation & Diagnostics'
    resource: 'https://ccenassau.org/resources/-geraniums'
  - id: wisc_overwinter
    title: 'University of Wisconsin-Madison Extension — Overwintering Tender Geraniums'
    resource: 'https://hort.extension.wisc.edu/overwintering-tender-geraniums/'
  - id: csu_overwinter
    title: 'Colorado State University Extension — Overwintering Geraniums'
    resource: 'https://sam.extension.colostate.edu/wp-content/uploads/sites/44/2018/09/Sept-8-2018-Overwintering-geraniums.pdf'
  - id: wsu_oedema
    title: 'WSU Hortsense — Geranium Oedema (physiological management)'
    resource: 'https://hortsense.cahnrs.wsu.edu/fact-sheet/geranium-oedema/'
  - id: rhs_oedema
    title: 'Royal Horticultural Society — Oedema Disorder Guidance'
    resource: 'https://www.rhs.org.uk/problems/oedema'
  - id: rhs_rust
    title: 'Royal Horticultural Society — Pelargonium Rust (Puccinia pelargonii-zonalis)'
    resource: 'https://www.rhs.org.uk/disease/pelargonium-rust'
  - id: rhs_viruses
    title: 'Royal Horticultural Society — Pelargonium Viruses'
    resource: 'https://www.rhs.org.uk/problems/pelargonium-viruses'
  - id: ncsu_pelargonium
    title: 'NC State Extension Gardener Plant Toolbox — Pelargonium'
    resource: 'https://plants.ces.ncsu.edu/plants/pelargonium/'
  - id: rhs_edible_flowers
    title: 'Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)'
    resource: 'https://www.rhs.org.uk/herbs/edible-flowers'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: pelargonium-tender-identity
      kind: descriptive
      statement: 'Culinary scented geraniums are frost-tender South African Pelargonium perennials (especially P. graveolens and P. capitatum × radens rose types, P. crispum lemon types, and shade-tolerant P. tomentosum peppermint types) distinct from hardy temperate cranesbills (Geranium spp.).'
      evidence:
        - source_id: iowa_geraniums
          relation: supports
          locator: 'Taxonomic and hardiness distinction between tender Pelargonium and hardy Geranium'
        - source_id: grin_graveolens
          relation: supports
          locator: 'Food flavoring status and P. capitatum × P. radens hybrid clarification'
        - source_id: grin_tomentosum
          relation: supports
          locator: 'Accepted taxon Pelargonium tomentosum Jacq.'
        - source_id: rhs_crispum
          relation: supports
          locator: 'Pelargonium crispum compact 0.1–0.5 m lemon cultivar traits'
        - source_id: rhs_graveolens
          relation: supports
          locator: 'Pelargonium graveolens syn. P. asperum profile'
    - id: zero-pesticide-edible-foliage-boundary
      kind: recommendation
      statement: 'Enforce a zero non-food systemic ornamental pesticide boundary on culinary Pelargonium plants: hold bedding-nursery stock spray-free for at least 90 days (or propagate fresh unsprayed cuttings), discarding pre-purchase foliage and flowers before culinary harvest.'
      quantity:
        property: clean_hold_period_minimum
        unit: days
        value: 90
      evidence:
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Zero home pesticide rule and >=3-month hold on ornamental nursery purchases'
        - source_id: rhs_pelargonium_collection
          relation: supports
          locator: 'Edible leaf and flower culinary status and aphid predator-masking on aromatic foliage'
    - id: fast-drainage-dry-cycle
      kind: recommendation
      statement: 'Grow in porous, fast-draining containers or neutral-to-alkaline beds with unrestricted drainage holes, letting top substrate dry slightly between waterings to prevent root rot and physiological oedema.'
      evidence:
        - source_id: rhs_pelargonium_guide
          relation: supports
          locator: 'Neutral-to-alkaline drainage and allow drying slightly between waterings'
        - source_id: illinois_scented
          relation: supports
          locator: 'Drainage-hole container discipline and between-watering surface drydown'
        - source_id: wsu_oedema
          relation: supports
          locator: 'Oedema prevention through reduced substrate saturation and improved air circulation'
        - source_id: ncsu_pelargonium
          relation: qualifies
          locator: 'Full sun general rule vs. partial shade tolerance for velvety species like P. tomentosum'
    - id: softwood-cutting-rooting-window
      kind: recommendation
      statement: 'Propagate true cultivar aromas vegetatively from 7.5–12.5 cm non-flowering softwood or semi-ripe terminal stem cuttings in porous mineral media, allowing 4–8 weeks for rooting with clean sterilized blades.'
      quantity:
        property: cutting_rooting_duration
        unit: weeks
        min: 4
        max: 8
      evidence:
        - source_id: iowa_cuttings
          relation: supports
          locator: '3–4 in terminal cuttings rooting cleanly in 6–8 weeks'
        - source_id: cornell_geraniums
          relation: supports
          locator: '4–5 in calloused cuttings rooting over 4–6 weeks in perlite/sand'
        - source_id: rhs_viruses
          relation: qualifies
          locator: 'Tool-sanitation necessity to avoid transmitting latent viruses between mother stock and cuttings'
    - id: frost-free-overwintering-temperature
      kind: recommendation
      statement: 'Bring container-grown or cut-back scented geraniums indoors before freezing temperatures, maintaining cool frost-free glasshouse storage around 7–10 °C with minimal winter moisture or resetting clean stock as bright windowsill cuttings (avoiding damp Botrytis crowding).'
      quantity:
        property: cool_overwinter_minimum
        unit: degC
        min: 7
        max: 10
      evidence:
        - source_id: rhs_pelargonium_guide
          relation: supports
          locator: 'Three overwintering routes: bright cuttings, 10 cm cut-back pots at 7–10 °C, or unreliable bare-root dry storage'
        - source_id: wisc_overwinter
          relation: supports
          locator: 'Pre-frost indoor transition strategies for tender Pelargonium'
        - source_id: csu_overwinter
          relation: qualifies
          locator: 'Bare-root dry overwintering failure and dehydration caveat vs. potted indoor care'
        - source_id: rhs_scented_leaf
          relation: supports
          locator: 'Winter glasshouse Botrytis avoidance via ventilation and low winter moisture'
    - id: oedema-vs-blight-diagnostics
      kind: recommendation
      statement: 'Separate physiological oedema (corky non-sporulating underside blisters worsened if symptomatic leaves are stripped) from powdery brown rust spores, uncureable Xanthomonas bacterial blight (destroy whole plant), and winter-expressed viral ringspots.'
      evidence:
        - source_id: rhs_oedema
          relation: supports
          locator: 'Do not pick oedema leaves or confuse with infectious pathogens'
        - source_id: wsu_oedema
          relation: supports
          locator: 'Do not apply fungicides to oedema blisters; correct humidity and watering'
        - source_id: rhs_rust
          relation: supports
          locator: 'Powdery concentric urediniospore rings and 2-week new-plant quarantine'
        - source_id: iowa_geraniums
          relation: supports
          locator: 'Zero chemical cure for Xanthomonas pelargonii bacterial blight — discard affected plants'
  relations: []
---

# Scented Geranium (*Pelargonium* spp.)

**Scented geraniums** are aromatic, frost-tender South African perennial subshrubs in genus ***Pelargonium*** (family Geraniaceae) grown for culinary leaves — and clean unsprayed petals — that impart rose, lemon, peppermint, nutmeg, or citrus-spice fragrances to baked goods, sugars, syrups, custards, vinegars, and teas.[^iowa_geraniums][^rhs_pelargonium_collection][^illinois_scented] Despite the common name, they are **not** winter-hardy cranesbills (*Geranium* spp.): frost kills outdoor stands, demanding sharp drainage outdoors and frost-free indoor overwintering or annual replacement via clean softwood stem cuttings.[^iowa_geraniums][^rhs_pelargonium_guide]

## Quick reference

| Facet | Verified Guidance | Key Sources |
| --- | --- | --- |
| **Material** | Tender perennial *Pelargonium* culinary types: **rose** (*P. graveolens* / common *P. capitatum × P. radens* cultivars), **lemon** (*P. crispum*, compact `0.1–0.5 m`), and **peppermint** (*P. tomentosum*); NOT hardy temperate *Geranium* | [^grin_graveolens][^rhs_crispum][^grin_tomentosum][^iowa_geraniums] |
| **Site, soil & pH** | Full sun (`P. tomentosum` accepts partial shade); neutral-to-alkaline porous soil or John Innes No. 2 / peat-free multipurpose with crisp **drainage holes**; allow top substrate to dry slightly between waterings | [^rhs_pelargonium_guide][^illinois_scented][^ncsu_pelargonium][^rhs_graveolens] |
| **Planting & propagation** | Harden off after frost danger (late May–early June in cool maritime climates); propagate via **`7.5–12.5 cm` (`3–5 in`) non-flowering softwood/semi-ripe terminal stem cuttings** rooting **`4–8 weeks`**; sanitize blades between mother plants | [^rhs_pelargonium_guide][^iowa_cuttings][^cornell_geraniums][^rhs_viruses] |
| **Care & overwintering** | Moderate summer feeding, taper nitrogen indoors; bring inside before frost via **(1) bright windowsill rooted cuttings**, **(2) containers cut back to `~10 cm` (`1/3–1/2`) at `7–10 °C` cool ventilated glasshouse or `16–21 °C` (`60–70 °F`) indoor sun** with scarce water, or **(3) cool `7–13 °C` (`45–55 °F`) bare-root dry storage** *(least reliable)* | [^rhs_pelargonium_guide][^iowa_geraniums][^illinois_scented][^wisc_overwinter][^csu_overwinter] |
| **Diagnostics & investigate** | Separate **(a) Physiological oedema** (corky non-powdery underside blisters from wet substrate/humid air — **do NOT pick leaves or spray fungicides**), **(b) *Puccinia* rust** (powdery concentric brown spores; 2-wk quarantine), **(c) *Xanthomonas pelargonii* bacterial blight** (black stem/water-soaked rot — **no cure, discard**), **(d) *Botrytis*** (cool damp fuzz), and **winter-unmasked viruses** | [^wsu_oedema][^rhs_oedema][^rhs_rust][^iowa_geraniums][^rhs_scented_leaf][^rhs_viruses] |
| **Harvest & preparation** | Dry-morning snip of clean fresh foliage (and edible blossoms per Rosemoor collection) used fresh for infusions/sugars/baked linings or shade-dried gently; store dry crisp leaves airtight | [^illinois_scented][^rhs_pelargonium_collection][^rhs_edible_flowers] |
| **Safety & boundaries** | **Zero non-food systemic ornamental pesticide boundary**: quarantine bedding stock `>= 90 d` (or propagate new pesticide-free cuttings) and harvest only fresh clean regrowth; concentrated essential oils carry mild human GI upset & contact dermatitis warnings + toxic to cats, dogs, horses | [^rhs_edible_flowers][^ncsu_pelargonium] |
| **Sources & gaps** | Strong extension diagnostics, overwintering comparisons, and taxonomic clarity; cultivar-specific frost lethality (`0 °C` vs. `-2 °C`) and quantitative edible essential-oil limits remain light | [^rhs_pelargonium_guide][^grin_graveolens] |

---

## Taxonomic clarity & species fit

<a id="pelargonium-tender-identity"></a>Scented geraniums marketed in herb nurseries belong botanically to African ***Pelargonium*** (`Geraniaceae`), completely distinct from temperate cold-hardy perennial *Geranium* ("cranesbills") grown in winter borders.[^iowa_geraniums] Culinary aroma hinges on choosing true aromatic species rather than unscented ornamental bedding zonals:

- **Rose-scented (*Pelargonium graveolens* / hybrid lines):** USDA GRIN notes *P. graveolens* L’Hér. (`syn. P. asperum` in ornamental trade) provides commercial geraniol-citronellol food flavoring, while many garden "rose" selections are actually sterile or clonal *P. capitatum × P. radens* hybrids.[^grin_graveolens][^rhs_graveolens]
- **Lemon-scented (*Pelargonium crispum*):** Compact woody-based subshrub (`0.1–0.5 m` in RHS profiles) bearing crinkled fan-shaped citronella-lemon leaves ideal for syrups, shortbread, and fruit teas.[^rhs_crispum]
- **Peppermint-scented (*Pelargonium tomentosum*):** Spreading, velvety grey-green soft foliage prized in chocolate desserts and iced infusions (`grin_tomentosum`), thriving better in **partial summer shade** than scorching midday heat.[^grin_tomentosum][^ncsu_pelargonium]

## Zero non-food systemic ornamental pesticide boundary

<a id="zero-pesticide-edible-foliage-boundary"></a>Beddding nurseries frequently treat ornamental pelargoniums with systemic neonicotinoids, insect growth regulators, or fungicides labeled strictly for non-food ornamentals. Enforce a **zero non-food systemic ornamental pesticide boundary** before culinary use: no synthetic home-garden pesticides carry approval for edible *Pelargonium* leaves or blossoms (`rhs_edible_flowers`).[^rhs_edible_flowers] When buying conventional ornamental transplants, quarantine plants for at least **90 days (`>= 3 months`)** away from prohibited sprays, discard pre-existing foliage and buds, and either harvest strictly **fresh pesticide-free new growth** or propagate clean daughter clones via softwood cuttings.[^rhs_edible_flowers] Note RHS Rosemoor observes scented foliage often carries persistent **aphids** because foliar essential oils disguise aphids from natural predators — rinse clean outdoor colonies with plain water jets or hand-wipe rather than turning to systemic sprays.[^rhs_pelargonium_collection]

## Fast drainage, light & softwood cutting propagation

<a id="fast-drainage-dry-cycle"></a>*Pelargonium* stems and roots rot quickly in waterlogged compost or poor pots without open bottom holes.[^iowa_geraniums][^illinois_scented] Plant into porous, neutral-to-alkaline mineral-amended garden beds or aerated containers (such as John Innes No. 2 or gritty peat-free mix) in full sun (`P. tomentosum` tolerates part afternoon shade), hardening plants off only after spring frost passes (late May–early June in cool regions) and allowing top substrate to **dry slightly between thorough waterings**.[^rhs_pelargonium_guide][^illinois_scented][^ncsu_pelargonium]

<a id="softwood-cutting-rooting-window"></a>Because many fragrant selections are clonal hybrids, propagate vegetatively rather than from seed.[^grin_graveolens] Take **`7.5–12.5 cm` (`3–5 in`) non-flowering softwood or semi-ripe terminal stem cuttings**, strip lower leaves cleanly, let cut stems air-callous several hours if sappy (`cornell_geraniums`), and insert into damp, aerated perlite, vermiculite, or perlite-sand media under bright indirect light; expect strong roots within **`4–8 weeks`** (`4–6 wk` Cornell; `6–8 wk` Iowa State).[^iowa_cuttings][^cornell_geraniums][^rhs_pelargonium_guide] **Sterilize pruning shears or razor blades between mother plants** — over 20 *Pelargonium* viruses and bacterial stem blight pass immediately on contaminated sap.[^rhs_viruses][^iowa_geraniums]

## Frost-free overwintering routes

<a id="frost-free-overwintering-temperature"></a>Before autumn frost strikes, select one of three frost-free winter pathways (`illinois_scented`, `rhs_pelargonium_guide`, `wisc_overwinter`):[^illinois_scented][^rhs_pelargonium_guide][^wisc_overwinter]

1. **Late-summer rooted softwood cuttings (recommended pest/virus reset):** Strike clean tip cuttings in late summer and overwinter compact young pots on a bright frost-free windowsill (`rhs_pelargonium_guide`).[^rhs_pelargonium_guide]
2. **Active or cool semi-dormant container maintenance:** Cut woody outdoor stock back neatly to **`~10 cm` (`4 in`)** (or reduce stems by `1/3–1/2` per Iowa State) and hold indoors frost-free — either cool ventilated glass at **`7–10 °C`** watering only enough to keep stems plump (`rhs_pelargonium_guide`), or sunny warm windows (`65–70 °F` day / `60–65 °F` night per Iowa State) withholding winter fertilizer (`illinois_scented`).[^rhs_pelargonium_guide][^iowa_geraniums][^illinois_scented]
3. **Dry bare-root dormant hanging/paper storage (`45–55 °F` / `7–13 °C`):** Retained explicitly as a **least reliable** emergency fallback — RHS warns dry bare-root dormancy frequently fails (`rhs_pelargonium_guide`), and extension bulletins caution delicate thin-stemmed scented pelargoniums desiccate faster bare-root than thick zonal stems (`csu_overwinter`, `wisc_overwinter`, `iowa_geraniums`).[^rhs_pelargonium_guide][^csu_overwinter][^wisc_overwinter][^iowa_geraniums]

## Diagnostics: oedema vs. rust, blight, *Botrytis* & viruses

<a id="oedema-vs-blight-diagnostics"></a>Never spray fungicides or rip leaves off blindly when spots appear on indoor or humid-summer pelargoniums:

- **Physiological Oedema (NOT infectious):** Dark translucent spots becoming raised, **corky, rusty-brown scabs under leaves** when warm wet roots push sap faster than cool stagnant air evaporates it.[^wsu_oedema][^rhs_oedema][^cornell_geraniums] **Do NOT strip symptomatic leaves** (removing leaves raises root-pressure load on remaining foliage and worsens blisters) and **do NOT apply fungicides** — space plants, ventilate, increase light, and water only when upper substrate dries.[^wsu_oedema][^rhs_oedema]
- ***Puccinia* Rust:** Pale upper spots paired with **powdery cinnamon-brown concentric urediniospore rings** that rub off under leaves; quarantine new stock `>= 2 weeks` and prune/destroy infected tissue (`rhs_rust`).[^rhs_rust]
- ***Xanthomonas pelargonii* Bacterial Blight:** Water-soaked wilting spots and soft black rot spreading through vascular stems — **there is NO chemical cure**; discard infected plants cleanly to save healthy stock (`iowa_geraniums`, `cornell_geraniums`).[^iowa_geraniums][^cornell_geraniums]
- ***Botrytis* Grey Mold & Masked Viruses:** Damp stagnant winter glasshouses trigger grey fungal fuzz (`rhs_scented_leaf`); over `20` pelargonium viruses vanish in bright summer heat only to reveal leaf mottling/deformity in cool winter light via cutting tools, aphids, or thrips — discard infected mother plants (`rhs_viruses`).[^rhs_scented_leaf][^rhs_viruses]

## Culinary harvest & safety notes

Snip young, unblemished aromatic leaves (or unsprayed blossoms per Rosemoor edible records) **fresh on a dry morning** as recipes demand, removing tough mature petioles and whole leaves after steeping syrups, creams, or cake liners; excess leaves dry out of direct sun in warm moving air.[^illinois_scented][^rhs_pelargonium_collection][^rhs_edible_flowers] Keep quantities modest for flavoring: concentrated essential-oil constituents pose low-severity human GI upset and mild skin contact-dermatitis cautions on sensitive handlers, and plants are **toxic to cats, dogs, and horses**.[^ncsu_pelargonium]

## Procedures & sources

- Softwood cuttings, porous container setup, and frost-free overwintering: [Propagate, Pot, and Overwinter Scented Geraniums](../procedures/establish-scented-geranium.md)
- Disease/oedema triage, morning picking, and infusion preparation: [Inspect, Harvest, and Prepare Culinary Scented Geranium Leaves](../procedures/harvest-scented-geranium.md)
- Evidence audit, overwintering trade-offs, and gaps: [Scented Geranium Research](../sources/scented-geranium-research.md)

---

## References

[^iowa_geraniums]: [Iowa State University Extension — Growing Annual Geraniums (Pelargonium vs. Geranium, Xanthomonas blight, overwintering)](https://yardandgarden.extension.iastate.edu/how-to/growing-annual-geraniums)
[^iowa_cuttings]: [Iowa State University Extension — How Do I Take Geranium Cuttings?](https://yardandgarden.extension.iastate.edu/faq/how-do-i-take-geranium-cuttings)
[^rhs_pelargonium_guide]: [Royal Horticultural Society — Pelargonium Growing Guide (drainage, hardiness, overwintering methods)](https://www.rhs.org.uk/plants/pelargonium/growing-guide)
[^rhs_pelargonium_collection]: [Royal Horticultural Society — RHS Rosemoor Scented-Leaved & Variegated Pelargonium National Collection](https://www.rhs.org.uk/plants/horticulture-hub/national-plant-collections/pelargonium-scented-leaved-and-variegated-zonal)
[^rhs_scented_leaf]: [Royal Horticultural Society — Scented-Leaf Pelargoniums](https://www.rhs.org.uk/plants/pelargonium/scented-leaf)
[^rhs_graveolens]: [Royal Horticultural Society — Pelargonium graveolens Details](https://www.rhs.org.uk/plants/83793/pelargonium-graveolens-sc/details)
[^rhs_crispum]: [Royal Horticultural Society — Pelargonium crispum Details](https://www.rhs.org.uk/plants/43379/pelargonium-crispum-sc/details)
[^grin_graveolens]: [USDA GRIN-Global — Pelargonium graveolens L’Hér. Taxonomy (ID 317549)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=317549)
[^grin_tomentosum]: [USDA GRIN-Global — Pelargonium tomentosum Jacq. Taxonomy (ID 27141)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=27141)
[^illinois_scented]: [University of Illinois Extension — Scented Geranium](https://extension.illinois.edu/herbs/scented-geranium)
[^cornell_geraniums]: [Cornell Cooperative Extension Nassau — Geraniums Cultivation & Diagnostics](https://ccenassau.org/resources/-geraniums)
[^wisc_overwinter]: [University of Wisconsin-Madison Extension — Overwintering Tender Geraniums](https://hort.extension.wisc.edu/overwintering-tender-geraniums/)
[^csu_overwinter]: [Colorado State University Extension — Overwintering Geraniums](https://sam.extension.colostate.edu/wp-content/uploads/sites/44/2018/09/Sept-8-2018-Overwintering-geraniums.pdf)
[^wsu_oedema]: [WSU Hortsense — Geranium Oedema (physiological management)](https://hortsense.cahnrs.wsu.edu/fact-sheet/geranium-oedema/)
[^rhs_oedema]: [Royal Horticultural Society — Oedema Disorder Guidance](https://www.rhs.org.uk/problems/oedema)
[^rhs_rust]: [Royal Horticultural Society — Pelargonium Rust (Puccinia pelargonii-zonalis)](https://www.rhs.org.uk/disease/pelargonium-rust)
[^rhs_viruses]: [Royal Horticultural Society — Pelargonium Viruses](https://www.rhs.org.uk/problems/pelargonium-viruses)
[^ncsu_pelargonium]: [NC State Extension Gardener Plant Toolbox — Pelargonium](https://plants.ces.ncsu.edu/plants/pelargonium/)
[^rhs_edible_flowers]: [Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)](https://www.rhs.org.uk/herbs/edible-flowers)

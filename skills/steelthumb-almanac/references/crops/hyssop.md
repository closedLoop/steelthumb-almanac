---
type: Crop
title: 'Hyssop: Crop Profile'
description: 'Hyssopus officinalis Mediterranean woody calcareous subshrub distinct from Agastache foeniculum, requiring sharp drainage over wet clay, spring pruning, early-bloom trimming, and pinocamphone seizure precautions.'
status: draft
sources:
  - id: itis-hyssop
    title: 'ITIS Report: Hyssopus officinalis L. (TSN 32536)'
    resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=32536
  - id: ncsu-hyssop
    title: 'NC State Extension Gardener Plant Toolbox: Hyssopus officinalis'
    resource: https://plants.ces.ncsu.edu/plants/hyssopus-officinalis/
  - id: cornell-hyssop
    title: 'Cornell Home Gardening Growing Guide: Hyssop (Hyssopus officinalis)'
    resource: https://gardening.cornell.edu/homegardening/scene825e.html
  - id: pfaf-hyssop
    title: 'Plants For A Future: Hyssopus officinalis'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Hyssopus+officinalis
  - id: uw-anise-hyssop
    title: 'UW-Madison Horticulture Extension: Anise Hyssop, Agastache foeniculum'
    resource: https://hort.extension.wisc.edu/articles/anise-hyssop-agastache-foeniculum/
  - id: purdue-ho28
    title: 'Purdue Extension HO-28-W: Growing Herbs'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html
  - id: pmc-hyssop-review
    title: 'Hyssopus officinalis L.: Agronomy, Yield, Flower Forms, and Phytochemistry (PMC12899879)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12899879/
  - id: pmc-hyssop-genus
    title: 'Taxonomy, Morphology, and Chemotypes of Genus Hyssopus (PMC11207324)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11207324/fullTextXML
  - id: pmc-eo-epilepsy
    title: 'Essential Oils and Epilepsy: Pinocamphone Neurotoxicity of Hyssopus officinalis (PMC6556313)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6556313/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: mediterranean-subshrub-identity
      kind: descriptive
      statement: 'True hyssop is Hyssopus officinalis L. (Lamiaceae, TSN 32536), a woody-based Mediterranean subshrub 30-70 cm (1-2 ft) tall with narrow entire camphor-sage leaves and June-October flower whorls in blue-violet, pink, or white, botanically distinct from herbaceous North American anise hyssop (Agastache foeniculum).'
      quantity:
        property: mature_plant_height
        unit: cm
        min: 30
        max: 70
      evidence:
        - source_id: itis-hyssop
          relation: supports
          locator: TSN 32536 Lamiaceae accepted taxonomy and introduced distribution
        - source_id: pmc-hyssop-review
          relation: supports
          locator: Morphology (30-70 cm), flower forms (f. cyaenus, f. ruber, f. albus), June-Oct bloom
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Botanical distinction from herbaceous broad-leaved Agastache foeniculum
    - id: calcareous-sharp-drainage-requirement
      kind: recommendation
      statement: 'Grow hyssop in full sun on lean, fast-draining sandy, gravelly, or rocky neutral-to-calcareous soil (tolerating pH 5.0-8.0+ when dry); heavy soggy clay causes rapid winter crown and root rot.'
      evidence:
        - source_id: pfaf-hyssop
          relation: supports
          locator: Dry calcareous soil and winter wet rot avoidance
        - source_id: ncsu-hyssop
          relation: supports
          locator: Cultural Conditions (Neutral 6.0-8.0 / Alkaline >8.0, sharp drainage, root rot)
        - source_id: cornell-hyssop
          relation: qualifies
          locator: Prefers alkaline soil but tolerates pH 5.0-7.5 in well-drained sites
    - id: spacing-and-productive-stand-life
      kind: descriptive
      statement: 'Home plantings space subshrubs 12-36 in apart (12-18 in for dwarf culinary hedges) and renew leggy woody crowns every few years, while well-drained commercial stands stay productive around 10 years at 30-50 cm rows yielding 5-32 t/ha fresh (0.67-3.26 t/ha dry) herb and 200-400 kg/ha honey.'
      quantity:
        property: commercial_productive_stand_life
        unit: yr
        value: 10
      evidence:
        - source_id: ncsu-hyssop
          relation: supports
          locator: Spacing and spread (1-1.5 ft typical, up to 3 ft)
        - source_id: pmc-hyssop-review
          relation: supports
          locator: Agronomic spacing (30 vs 50 cm), ~10 yr productive span, 5-32 t/ha yield, 200-400 kg/ha honey
        - source_id: cornell-hyssop
          relation: qualifies
          locator: Replant/replace woody aging garden shrubs every few years
    - id: spring-pruning-not-fall
      kind: recommendation
      statement: 'Leave semi-evergreen foliage intact over winter to insulate crowns and avoid hard autumn cutbacks; shear lightly after summer flowering and perform restorative spring trimming only as new green shoots break above woody bases.'
      evidence:
        - source_id: pfaf-hyssop
          relation: supports
          locator: Semi-evergreen winter protection and avoid cutting dead-looking old wood blindly
        - source_id: cornell-hyssop
          relation: supports
          locator: Spring cutback of winter-damaged wood and summer trimming for compactness
        - source_id: ncsu-hyssop
          relation: supports
          locator: Regular light pruning to prevent woody sprawling
    - id: early-bloom-culinary-infusion-trimming
      kind: recommendation
      statement: 'Pinch tender shoot tips anytime for seasoning and trim upper leafy flowering tops at early bloom (up to 1/3 foliage per cut, shaded drying) for mild culinary herbs and infusions, noting essential oil concentration (0.3-1.8%, up to 7%) peaks slightly later at full bloom.'
      evidence:
        - source_id: purdue-ho28
          relation: supports
          locator: General herb cutting at early-to-just-before bloom, <=1/3 top cut, shade drying
        - source_id: pfaf-hyssop
          relation: supports
          locator: Culinary leaf/tip use and dried flower harvest
        - source_id: pmc-hyssop-review
          relation: qualifies
          locator: Essential oil (0.3-1.8%, max 7%) peaking at full-bloom stage
    - id: pinocamphone-neurotoxicity-caution
      kind: recommendation
      statement: 'Never ingest distilled hyssop essential oil and keep dried herb or infusion doses moderate—avoiding medicinal doses in pregnancy and seizure disorders—because Hyssopus officinalis oil concentrates proconvulsant ketones cis-pinocamphone (4.68-65.40%) and trans-pinocamphone (1.30-53.0%) that have caused tonic-clonic convulsions in humans internally and topically.'
      evidence:
        - source_id: pmc-eo-epilepsy
          relation: supports
          locator: Human internal/topical tonic-clonic seizure reports and animal 0.13 g/kg convulsive / 1.25 g/kg lethal pinocamphone data
        - source_id: pmc-hyssop-review
          relation: supports
          locator: cis-pinocamphone (4.68-65.40%) and trans-pinocamphone (1.30-53.0%) chemotype ranges
        - source_id: pmc-hyssop-genus
          relation: supports
          locator: Subspecies and flower-form pinocamphone chemotype variation
        - source_id: pfaf-hyssop
          relation: supports
          locator: Contraindication in pregnancy and excess essential oil toxicity
---

# Hyssop (*Hyssopus officinalis*)

**True hyssop** (*Hyssopus officinalis* L.) is an aromatic, semi-evergreen Mediterranean woody subshrub in the mint family (Lamiaceae), grown for dry rockeries and culinary edges, pollinator-rich summer spikes (`200–400 kg/ha` honey potential), savory camphoraceous leaves used sparingly in stews or *za'atar*, and traditional herbal infusions and liqueurs such as Chartreuse.[^itis-hyssop][^pmc-hyssop-review][^pfaf-hyssop]

## Botanical identity vs. anise hyssop

<a id="mediterranean-subshrub-identity"></a>Although garden catalogs list both plants near "hyssop," *Hyssopus officinalis* is completely separate botanically and culinarily from North American **[anise hyssop](anise-hyssop.md)** (*Agastache foeniculum*):[^uw-anise-hyssop]
- **Growth habit & foliage**: *H. officinalis* builds woody basal stems `30–70 cm` (`1–2 ft`) tall bearing narrow, linear-lanceolate, **smooth-edged (entire)** dark green opposite leaves with an intense warm camphor, sage, and faint mint bitterness, whereas *A. foeniculum* is an herbaceous prairie perennial with broad coarsely toothed white-backed leaves tasting of sweet licorice.[^pmc-hyssop-review][^uw-anise-hyssop]
- **Flower color forms**: One-sided terminal whorls bloom from June through October across three horticultural color forms—standard violet-blue (*f. cyaenus*), rose-pink (*f. ruber* / `'Rosea'`), and white (*f. albus* / `'Alba'`).[^pmc-hyssop-review][^cornell-hyssop]

## Quick reference

| Topic | Operational Summary |
| --- | --- |
| **Material** | *Hyssopus officinalis* L. (Lamiaceae); true perennial subshrub (`f. cyaenus` blue, `f. ruber` pink, `f. albus` white). Distinct from *Agastache foeniculum*.[^itis-hyssop][^pmc-hyssop-review][^uw-anise-hyssop] |
| **Site, Soil & pH** | Full sun (`>=6 hr`; afternoon shade tolerated in very hot zones), hardy Zones `4a–9b` (to `-25 °C` dormant; semi-evergreen Zone 6+). Lean, fast-draining sandy/rocky neutral-to-calcareous soil (tolerates `pH 5.0–8.0+` if sharply drained); **no soggy clay**.[^pfaf-hyssop][^ncsu-hyssop][^cornell-hyssop] |
| **Planting & Spacing** | Space **`12–18 in`** for dense hedging (`18–36 in` for specimen shrubs; `30–50 cm` in commercial field rows). Sow seed shallowly in spring, divide crowns spring/autumn, or root Apr–Jul greenwood/semi-ripe cuttings.[^ncsu-hyssop][^cornell-hyssop][^pfaf-hyssop][^pmc-hyssop-review] |
| **Care & Pruning** | Minimal water and zero rich manure once established. **Do not hard-prune in autumn**; trim lightly during summer and wait until **spring budbreak** to cut frost-killed tips without cutting bare old wood.[^pfaf-hyssop][^cornell-hyssop][^ncsu-hyssop] |
| **Diagnostics** | Blackened mushy basal stems/roots after winter rain -> **crown/root rot in poor drainage** (move to raised sandy/gravelly bed). Stunted yellowed shrubs with beaded root galls -> **soil/root-knot nematodes** (replace site cleanly). Leggy sprawling open crown -> unpruned old wood or excess shade/nitrogen.[^pfaf-hyssop][^ncsu-hyssop][^cornell-hyssop] |
| **Harvest & Prep** | Pinch fresh young leaves anytime for seasoning; trim leafy flowering tops at **early bloom** (`<=1/3` canopy) for pleasant mild dried tea/culinary herb, noting total oil concentration peaks at full bloom; dry shaded and avoid fresh-herb-in-oil bottling.[^purdue-ho28][^pfaf-hyssop][^pmc-hyssop-review] |
| **Safety & Toxins** | Essential oil rich in neurotoxic ketones ***cis*-/`trans`-pinocamphone (`4.68–65.4%` / `1.30–53.0%`)**; human seizures triggered by internal or topical EO. **Never ingest hyssop EO**; avoid medicinal doses during **pregnancy** or **epilepsy**.[^pmc-eo-epilepsy][^pmc-hyssop-review][^pfaf-hyssop] |
| **Related Guides** | [Establish hyssop](../procedures/establish-hyssop.md) · [Harvest & prune hyssop](../procedures/harvest-hyssop.md) · [Source notes](../sources/hyssop-research.md) |

## Soil drainage, calcareous chemistry, and stand life

<a id="calcareous-sharp-drainage-requirement"></a>Drainage decides survival far more than winter cold. Dormant plants endure `-25 °C` (USDA Zones `4a–9b`, semi-evergreen in Zone `6+`), yet wet, heavy winter clay suffocates crowns and causes rapid rot.[^pfaf-hyssop][^ncsu-hyssop] Give hyssop Mediterranean conditions: full sun (`>=6 hr`) and lean sandy, gravelly, or rocky soil that dries fast after rain.[^ncsu-hyssop][^pfaf-hyssop] Notice a documented pH flexibility rather than a rigid number: NC State classifies hyssop for `Neutral (6.0–8.0)` to `Alkaline (>8.0)` and PFAF emphasizes "dry calcareous soil," whereas Cornell notes that while plants *prefer* alkaline soil they still grow cleanly across **`pH 5.0–7.5`** whenever drainage is razor-sharp.[^ncsu-hyssop][^pfaf-hyssop][^cornell-hyssop] Watch for root-knot/soil nematodes in warm sandy Southern beds, where yellowed stunting warrants inspection of root swellings.[^ncsu-hyssop][^cornell-hyssop]

<a id="spacing-and-productive-stand-life"></a>Plant `12–18 in` apart for clipped low knot-garden hedges (`12–36 in` for uncrowded culinary shrubs).[^ncsu-hyssop][^cornell-hyssop] Well-sited field plantings remain productive around **`10` years** (`30–50 cm` rows yielding `5–32 t/ha` fresh herb and `0.67–3.26 t/ha` dried herb in agronomic studies), though home gardeners frequently renew woody, sprawling clumps every `3–5` years from rooted cuttings or outer divisions.[^pmc-hyssop-review][^cornell-hyssop][^pfaf-hyssop]

## Pruning, early-bloom trimming, and pinocamphone safety

<a id="spring-pruning-not-fall"></a>Never cut hyssop hard in late autumn: retained semi-evergreen twigs insulate the woody basal crown against freezing wet spells.[^pfaf-hyssop][^cornell-hyssop] Wait until **early spring** as fresh green shoots break from the base before trimming winter-damaged tips and shaping last year's wood—and avoid sawing down into thick bare stems devoid of visible green buds, which rarely sprout cleanly.[^pfaf-hyssop][^cornell-hyssop] Lightly shearing back spent flowering tips in summer keeps shrubs compact and lush.[^ncsu-hyssop]

<a id="early-bloom-culinary-infusion-trimming"></a>For food use, snip tender non-woody young leaves sparingly anytime to season fatty meats, lentil soups, and stews (`pfaf-hyssop`), and clip upper flowering tops at **early bloom** (`<=1/3` top growth per mid-season harvest per Purdue HO-28) when stems remain succulent and pleasant for drying.[^purdue-ho28][^pfaf-hyssop] Commercial field data show total essential oil (`0.3–1.8%` dry weight, rarely reaching `7%`) actually peaks slightly later at **full bloom**, though full-bloom spikes carry drier, woodier bracts that must be garbled more aggressively after drying.[^pmc-hyssop-review][^purdue-ho28]

<a id="pinocamphone-neurotoxicity-caution"></a>**Safety warning (`pinocamphone` neurotoxicity)**: *H. officinalis* essential oil is dominated across most culinary and medicinal chemotypes by bicyclic monoterpene ketones ***cis*-pinocamphone (`4.68–65.40%`)** and ***trans*-pinocamphone (`1.30–53.0%`)**, known convulsants.[^pmc-hyssop-review][^pmc-hyssop-genus] Peer-reviewed toxicology review `PMC6556313` records human **tonic-clonic epileptic seizures after either ingesting or heavily applying hyssop essential oil topically**, backed by experimental animal convulsive (`0.13 g/kg`) and lethal (`1.25 g/kg`) thresholds.[^pmc-eo-epilepsy] **Do not ingest distilled hyssop essential oil**, avoid hyssop preparations during **pregnancy** or in individuals with **epilepsy or seizure risk**, and restrict whole dried or fresh culinary herb to modest seasoning or occasional light infusions.[^pmc-eo-epilepsy][^pfaf-hyssop]

## Sources and references

[^itis-hyssop]: ITIS Report: *Hyssopus officinalis* L. (TSN 32536) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=32536>
[^ncsu-hyssop]: NC State Extension Gardener Plant Toolbox: *Hyssopus officinalis* — <https://plants.ces.ncsu.edu/plants/hyssopus-officinalis/>
[^cornell-hyssop]: Cornell Home Gardening Growing Guide: Hyssop (*Hyssopus officinalis*) — <https://gardening.cornell.edu/homegardening/scene825e.html>
[^pfaf-hyssop]: Plants For A Future: *Hyssopus officinalis* — <https://pfaf.org/user/Plant.aspx?LatinName=Hyssopus+officinalis>
[^uw-anise-hyssop]: UW-Madison Horticulture Extension: Anise Hyssop, *Agastache foeniculum* — <https://hort.extension.wisc.edu/articles/anise-hyssop-agastache-foeniculum/>
[^purdue-ho28]: Purdue Extension HO-28-W: Growing Herbs — <https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html>
[^pmc-hyssop-review]: *Hyssopus officinalis* L.: Agronomy, Yield, Flower Forms, and Phytochemistry (PMC12899879) — <https://pmc.ncbi.nlm.nih.gov/articles/PMC12899879/>
[^pmc-hyssop-genus]: Taxonomy, Morphology, and Chemotypes of Genus *Hyssopus* (PMC11207324) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11207324/fullTextXML>
[^pmc-eo-epilepsy]: Essential Oils and Epilepsy: Pinocamphone Neurotoxicity of *Hyssopus officinalis* (PMC6556313) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6556313/fullTextXML>

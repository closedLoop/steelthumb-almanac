---
type: Procedure
title: Establish and Maintain Bitter Orange Trees
description: Goal-based cultivar and rootstock choice, low-disturbance planting on heavy/calcareous soils or in containers, CTV/scab diagnostics, and thorny canopy care for bitter orange.
status: draft
sources:
- id: morton-sour-orange
  title: 'Morton (1987), Sour Orange, Fruits of Warm Climates (Purdue NewCROP)'
  resource: https://hort.purdue.edu/newcrop/morton/sour_orange.html
- id: ucr-smooth-flat-seville
  title: 'UCR Givaudan Citrus Variety Collection: Smooth Flat Seville (CRC 4079)'
  resource: https://citrusvariety.ucr.edu/crc4079
- id: ncsu-aurantium
  title: 'NC State Extension Gardener Plant Toolbox: Citrus × aurantium'
  resource: https://plants.ces.ncsu.edu/plants/citrus-x-aurantium/
- id: frontiers-bowman-2021
  title: 'Bowman et al. (2021), SuperSour Citrus Rootstock Hybrids and Sour Orange Context, Front. Plant Sci.'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2021.741009/pdf
- id: pmc-ctv-2731079
  title: 'Citrus tristeza virus characterization and sour orange decline (PMC2731079 EPMC XML)'
  resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2731079/fullTextXML
- id: rhs-citrus
  title: 'RHS: How to grow citrus'
  resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
- id: ucipm-fertilizing
  title: 'UC IPM Home and Landscape: Fertilizing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/fertilizing-citrus/
- id: ucipm-pruning
  title: 'UC IPM Home and Landscape: Training, Pruning, and Thinning Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/training-pruning-and-thinning-citrus/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/bitter-orange.md
  claims:
  - id: choose-propagule-by-goal-and-ctv-risk
    kind: recommendation
    statement: Plant budded named scions ('Seville' or 'Oklawaha' for marmalade, 'Bouquet' for neroli/ornamental flowers) on CTV-tolerant rootstocks wherever Citrus tristeza virus is endemic rather than uncertified standard sour orange rootstocks; if propagating sour orange rootstock itself from seed in CTV-free zones, bud apomictic polyembryonic seedlings 1–2 years after sowing, noting that CTV-tolerant 'Smooth Flat Seville' shows <=60% nucellar seed uniformity.
    quantity:
      property: seedling age at rootstock budding
      min: 1
      max: 2
      unit: years
    evidence:
    - source_id: morton-sour-orange
      relation: supports
      locator: Cultivar selection ('Oklawaha', 'Bouquet') and 1–2 yr seedling rootstock budding
    - source_id: frontiers-bowman-2021
      relation: supports
      locator: Nucellar uniformity vs CTV quick decline warning
    - source_id: ucr-smooth-flat-seville
      relation: supports
      locator: Smooth Flat Seville CTV tolerance and <=60% nucellar rate
  - id: transplant-without-root-disturbance
    kind: recommendation
    statement: Set bitter orange in full sun (6+ hours daily) across acid (<6.0) to alkaline (>8.0) clay, loam, or silt soils with minimal teasing or disturbance of the rootball during transplanting, keep grafted trees' bud union above grade, or grow in frost-free overwintered containers (5–13 °C winter shelter, potting mix with ~20% sharp sand/grit) watered with rainwater where temperatures drop below USDA Zone 8.
    quantity:
      property: minimum direct daily sunlight outdoors
      value: 6
      unit: hours
    evidence:
    - source_id: ncsu-aurantium
      relation: supports
      locator: Full sun >=6 hr, acid-to-alkaline clay/loam/silt tolerance, Zones 8a–11b, and dislike of root disturbance
    - source_id: rhs-citrus
      relation: supports
      locator: 5–13 °C winter protection, +20% grit/sand mix, and rainwater irrigation
  - id: prune-thorny-canopy-and-monitor-ctv-scab
    kind: recommendation
    statement: Wear heavy gauntlets to manage 2.5–8 cm spines during February/summer shaping, split outdoor nitrogen in January/February, May, and June (applying spring chelated Zn/Fe if interveinal chlorosis develops), strip below-union rootstock suckers on grafted specimens, and screen any abrupt wilt by cutting across the bud union for CTV honeycombing and checking new shoots for sour orange scab lesions.
    quantity:
      property: typical branch spine length requiring glove protection
      min: 2.5
      max: 8
      unit: cm
    evidence:
    - source_id: morton-sour-orange
      relation: supports
      locator: 2.5–8 cm thorn hazard and sour orange scab susceptibility
    - source_id: ucipm-fertilizing
      relation: supports
      locator: Split Jan/Feb-May-June N and foliar Zn/Fe micronutrients
    - source_id: ucipm-pruning
      relation: supports
      locator: Rootstock sucker removal, late-pruning avoidance, and 50:50 whitewash
    - source_id: pmc-ctv-2731079
      relation: supports
      locator: Bud-union pinholing/honeycombing check for CTV decline
---
Use this procedure to establish [Bitter Orange](../crops/bitter-orange.md) for marmalade fruit, neroli flowers, or calcareous-adapted citrus growing while managing thorny growth and Citrus tristeza virus (CTV) risk.

## 1. Choose Scion, Propagule, and Rootstock Safely

<a id="choose-propagule-by-goal-and-ctv-risk"></a>- **Select by harvest goal:** Pick **'Seville'** or **'Oklawaha'** (thick high-pectin rind) for marmalade, **'Bouquet' ('Riche Défouille')** for dense neroli blossom production (remembering it is true sour orange, not Calabrian bergamot), or **'Smooth Flat Seville'** / **'Fraser Seville'** where CTV tolerance is required.[^morton-sour-orange][^ucr-smooth-flat-seville]
- **Match propagule to disease pressure:** Avoid planting standard *C. aurantium* as a CTV-susceptible rootstock wherever CTV or brown citrus aphid (*Toxoptera citricida*) occurs.[^frontiers-bowman-2021][^pmc-ctv-2731079] Where grown intentionally for CTV-free rootstock propagation, select uniform nucellar seedlings from fresh polyembryonic seed and bud at **1–2 years**; note that CTV-tolerant **'Smooth Flat Seville'** yields `<=60%` nucellar uniformity, requiring roguing of variable zig-zag zygotic seedlings.[^morton-sour-orange][^ucr-smooth-flat-seville]

## 2. Plant with Minimal Root Disturbance

<a id="transplant-without-root-disturbance"></a>1. **Outdoors (USDA Zones 8a–11b):** Choose a sunny spot receiving **at least 6 hours of direct sun**. Sour orange adapts from acidic (`<6.0`) to alkaline (`>8.0`) clay, loam, or silt soils and handles higher water tables better than sweet orange, yet still dislikes torn roots—slide the rootball intact into a hole no deeper than the nursery soil line without aggressively teasing circling roots.[^ncsu-aurantium][^morton-sour-orange] Keep any graft union well clear of soil and mulch.[^ucipm-pruning]
2. **Potted trees (colder regions):** Pot in spring one size larger in free-draining peat-free citrus compost or loam compost blended with **~20%** horticultural grit or sharp sand, water with rainwater, keep winter holding at **5–13 °C** in bright frost-free light away from central radiators, and site shrubs/trees out of reach of **dogs, cats, and horses**.[^rhs-citrus][^ncsu-aurantium]

## 3. Feed, Prune Spines, and Diagnose CTV vs. Scab

<a id="prune-thorny-canopy-and-monitor-ctv-scab"></a>- **Nutrition:** Split outdoor nitrogen across **January/February, May, and June** (Year 1 ~1 tbsp per date scaling to ~1 lb actual N/year by Year 5), stopping nitrogen after summer to prevent frost-tender growth; apply foliar chelated zinc and iron on spring flush if interveinal yellowing persists.[^ucipm-fertilizing] Potted trees receive high-N citrus feed March–October and winter citrus feed November–mid-March.[^rhs-citrus]
- **Thorny canopy & suckers:** Always wear thick gauntlets when pruning **2.5–8 cm** spines; pinch out thorny below-union suckers on grafted trees immediately, prune minimally in February or summer, and brush exposed bark with **50:50 interior white latex paint and water** to block sunscald.[^morton-sour-orange][^ucipm-pruning][^rhs-citrus]
- **Diagnostic triage:**
  1. *Sudden wilting + heavy small-fruit load + scarce trunk sprouts on grafted trees:* Slice a small bark flap across the graft union; **pinholing ("honeycombing")** and brown staining directly below the union indicate **CTV quick decline** (especially if sour orange was used as the rootstock), not *Phytophthora* foot rot.[^pmc-ctv-2731079]
  2. *Raised corky tan/gray warts on young shoots, leaves, and fruit:* Suspect **sour orange scab (*Elsinoe fawcettii*)**, which attacks sour orange strongly unlike sweet orange; improve airflow and remove infected shoot tips.[^morton-sour-orange]

---
[^morton-sour-orange]: Morton, J. F. (1987). Sour Orange (*Citrus aurantium*). In *Fruits of Warm Climates* (Purdue NewCROP). https://hort.purdue.edu/newcrop/morton/sour_orange.html
[^ucr-smooth-flat-seville]: University of California Riverside Givaudan Citrus Variety Collection. Smooth Flat Seville (CRC 4079). https://citrusvariety.ucr.edu/crc4079
[^ncsu-aurantium]: NC State Extension Gardener Plant Toolbox. *Citrus × aurantium*. https://plants.ces.ncsu.edu/plants/citrus-x-aurantium/
[^frontiers-bowman-2021]: Bowman, K. D. et al. (2021). SuperSour: A new strategy for breeding superior citrus rootstocks. *Frontiers in Plant Science*, 12, 741009. https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2021.741009/pdf
[^pmc-ctv-2731079]: Citrus tristeza virus characterization on sour orange rootstock (PMC2731079 EPMC REST fullTextXML). https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2731079/fullTextXML
[^rhs-citrus]: Royal Horticultural Society (RHS). How to grow citrus. https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^ucipm-fertilizing]: University of California IPM. Fertilizing Citrus. https://ipm.ucanr.edu/home-and-landscape/fertilizing-citrus/
[^ucipm-pruning]: University of California IPM. Training, Pruning, and Thinning Citrus. https://ipm.ucanr.edu/home-and-landscape/training-pruning-and-thinning-citrus/

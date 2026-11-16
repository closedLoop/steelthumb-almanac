---
type: Crop
title: Olive
status: draft
sources:
  - id: grin_olive
    title: "USDA-ARS GRIN-Global: Olea europaea L."
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25555
  - id: pmc_olive_chill
    title: "Engelen et al. 2023 (PMC10143890): Studying Parameters Affecting Accumulation of Chilling Units Required for Olive Winter Flower Induction"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10143890/
  - id: ucanr_189831
    title: "UC ANR: Olive Phenology, Alternate Bearing, Cold Injury, and Olive Knot (189831)"
    resource: https://ucanr.edu/sites/default/files/2014-06/189831.pdf
  - id: ucanr_64468
    title: "UC ANR: Olive Flowering and Fruiting Cycle (64468)"
    resource: https://ucanr.edu/sites/default/files/2011-05/64468.pdf
  - id: ucanr_el_dorado_olive
    title: "UCCE El Dorado County: Olives - Growing and Preserving"
    resource: https://ucanr.edu/sites/default/files/2017-10/272285.pdf
  - id: uc_ipm_olive_home
    title: "UC IPM Home and Landscape: Olive"
    resource: https://ipm.ucanr.edu/home-and-landscape/olive/
  - id: ncsu_olive
    title: "NC State Extension Plant Toolbox: Olea europaea"
    resource: https://plants.ces.ncsu.edu/plants/olea-europaea/
  - id: uc_ipm_verticillium
    title: "UC IPM Agriculture: Olive Verticillium Wilt"
    resource: https://ipm.ucanr.edu/agriculture/olive/verticillium-wilt/
  - id: az_verticillium
    title: "University of Arizona Cooperative Extension AZ1034: Verticillium Wilt"
    resource: https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1034.pdf
  - id: uc_ipm_phytophthora
    title: "UC IPM Agriculture: Phytophthora Root and Crown Rot on Olive"
    resource: https://ipm.ucanr.edu/agriculture/olive/phytophthora-root-and-crown-rot/
  - id: uc_ipm_off
    title: "UC IPM Agriculture: Olive Fruit Fly"
    resource: https://ipm.ucanr.edu/agriculture/olive/olive-fruit-fly/
  - id: uc_ipm_olive_knot
    title: "UC IPM Agriculture: Olive Knot"
    resource: https://ipm.ucanr.edu/agriculture/olive/olive-knot/
  - id: ucanr_8267_curing
    title: "UC ANR Publication 8267: Olives - Safe Methods for Home Pickling"
    resource: https://my.ucanr.edu/repository/fileaccess.cfm?article=54319&p=%20IWWAOQ
steelthumb:
  ontology_version: '0.2'
  license: MIT
  category: fruit-and-nut
  taxon: Olea europaea
  notes: "Evergreen Mediterranean drupe tree requiring winter chill induction on 1-year-old shoots, well-drained Verticillium-clean soil, active olive fruit fly sanitation, and mandatory oleuropein debittering before table consumption."
  claims:
    - id: olive-chill-induction
      kind: descriptive
      statement: Olive (Olea europaea) requires cool winter temperatures (roughly 13 to 15 weeks between 5 C and 15.5 C, or approximately 2 months at 40 to 50 F) to induce flowering via leaf FT expression rather than daylength or winter drought, whereas heavy prior fruit load suppresses winter induction and drives alternate bearing.
      quantity:
        property: winter flower-inductive chill window
        min: 13
        max: 15
        unit: weeks
      evidence:
        - source_id: pmc_olive_chill
          relation: supports
          locator: Controlled and multi-winter 13-15 wk / 5-15.5 C FT induction and load inhibition
        - source_id: ncsu_olive
          relation: supports
          locator: 2 months at 40-50 F dormant cool requirement
        - source_id: ucanr_64468
          relation: supports
          locator: Annual winter induction and alternate bearing phenology
    - id: olive-cold-injury-bounds
      kind: descriptive
      statement: Fruiting olive trees suffer leaf, twig, and bark-split cold injury below 25 F (-4 C) and lethal freeze mortality below 15 F (-9 C).
      quantity:
        property: cold injury threshold
        value: 25
        unit: F
      evidence:
        - source_id: ucanr_189831
          relation: supports
          locator: Cold injury below 25 F, -5 C freeze damage, mortality below 15 F
        - source_id: grin_olive
          relation: supports
          locator: Accepted species taxonomy and subtropical Mediterranean adaptation
    - id: olive-soil-drainage-ph
      kind: recommendation
      statement: Plant olives in full sun on sharply well-drained soils across pH 5.6 to 8.5 (ideal near 6.5), keeping irrigation emitters off the root crown and avoiding heavy clay or saturated lawn sites prone to Phytophthora root rot.
      quantity:
        property: soil pH tolerance
        min: 5.6
        max: 8.5
        unit: pH
      evidence:
        - source_id: ncsu_olive
          relation: supports
          locator: Full sun and soil pH 5.6-8.5 tolerance
        - source_id: ucanr_el_dorado_olive
          relation: supports
          locator: Optimal pH 6.5 and free drainage requirement
        - source_id: uc_ipm_phytophthora
          relation: supports
          locator: Berms, no trunk wetting, avoid clay, no Phytophthora-resistant rootstocks
        - source_id: uc_ipm_olive_home
          relation: supports
          locator: Saturated soil and lawn intolerance, 25-30 ft tree height
    - id: olive-verticillium-site-susceptibility
      kind: recommendation
      statement: Avoid planting olives on land recently cropped to cotton, solanaceous vegetables, or melons because Verticillium dahliae microsclerotia persist for years in soil, infect roots best at 70 to 85 F soil temperatures, and cause sudden unilateral branch collapse without root rot.
      evidence:
        - source_id: uc_ipm_verticillium
          relation: supports
          locator: Verticillium susceptibility, site history, and cultivar/rootstock notes
        - source_id: az_verticillium
          relation: supports
          locator: 70-85 F active range, sapwood flecking, and no-root-rot distinction
    - id: olive-fruit-fly-sanitation
      kind: recommendation
      statement: Monitor fruit from pit hardening through harvest for ovipositor stings and exit holes of olive fruit fly (Bactrocera oleae), and strip or destroy all unharvested and fallen fruit after harvest to break rapid 20-day breeding cycles.
      evidence:
        - source_id: uc_ipm_off
          relation: supports
          locator: Olive fruit fly biology, trapping, and postharvest sanitation
        - source_id: ucanr_el_dorado_olive
          relation: supports
          locator: 20-day summer emergence and off-flavor spoilage
    - id: olive-knot-diagnostic-prune
      kind: recommendation
      statement: Distinguish Pseudomonas savastanoi olive knot galls (0.5 to 2 in woody swellings entering freeze cracks, leaf scars, and harvest wounds) from vascular wilts, and prune galls only in dry summer (July-August) with sanitized tools.
      evidence:
        - source_id: uc_ipm_olive_knot
          relation: supports
          locator: Gall identification, dry-summer pruning, Manzanillo/Koroneiki sensitivity
        - source_id: ucanr_189831
          relation: supports
          locator: Summer pruning advantage over wet winter cuts
    - id: olive-raw-oleuropein-curing
      kind: descriptive
      statement: Freshly picked olives are inedibly bitter due to water-soluble oleuropein and must be pressed for oil or cured by water leaching, brine fermentation, dry salting, or controlled sodium hydroxide (lye) hydrolysis before eating.
      evidence:
        - source_id: ucanr_8267_curing
          relation: supports
          locator: Water-soluble oleuropein chemistry and four home curing processes
    - id: olive-curing-safety-botulism-lye
      kind: descriptive
      statement: Lye-cured non-fermented olives are low-acid foods (>pH 4.6) that pose fatal Clostridium botulinum risk unless refrigerated/frozen safely or sterilized in a pressure canner (>=240 F), and 100% pure NaOH lye causes severe burns and reacts dangerously with aluminum, tin, lead, or zinc-galvanized containers.
      evidence:
        - source_id: ucanr_8267_curing
          relation: supports
          locator: Lye PPE/metal restrictions, pressure-canning mandate, 30-min spoilage detox
---

# Olive

Olive (*Olea europaea* L.) is a long-lived Mediterranean evergreen drupe tree grown for cured table fruit and pressed oil [^grin_olive] [^ucanr_8267_curing]. Productive fruiting depends on matching winter chill hours, safeguarding poorly forgiving roots against *Verticillium dahliae* wilt and *Phytophthora* rot, managing olive fruit fly, and properly debittering bitter raw fruit before consumption [^pmc_olive_chill] [^uc_ipm_verticillium] [^uc_ipm_off] [^ucanr_8267_curing].

## Quick reference

| Facet | Summary | Details |
| :--- | :--- | :--- |
| **Material** | Evergreen *Olea europaea* table, oil, or fruitless (`Swan Hill`, `Wilsonii`) cultivars on own roots or clonal rootstock | [Home IPM](#olive-soil-drainage-ph), [Establish procedure](../procedures/establish-olive.md) |
| **Site, soil, and pH** | Full sun; pH 5.6-8.5 (6.5 ideal); cold injury <25 F, mortality <15 F; 13-15 wk chill (5-15.5 C) | [Chill](#olive-chill-induction), [Cold](#olive-cold-injury-bounds), [Soil](#olive-soil-drainage-ph) |
| **Planting, spacing, and propagules** | Standard spacing 30 x 30 ft; plant on berms on clean non-cotton/non-solanaceous land | [Verticillium risk](#olive-verticillium-site-susceptibility), [Establish procedure](../procedures/establish-olive.md) |
| **Care, pruning, and training** | Wind-pollinated; thin overloaded sets 12-18 d post-bloom; prune in dry summer where knot threatens | [Knot](#olive-knot-diagnostic-prune), [Harvest procedure](../procedures/harvest-olive.md) |
| **Diagnostics & Investigate** | Separate unilateral wilting + vascular browning with **sound roots** (*Verticillium*) from dark wet-rotted crown/roots (*Phytophthora*), 0.5-2 in knot galls, or fruit-fly sting holes | [Verticillium](#olive-verticillium-site-susceptibility), [Fruit fly](#olive-fruit-fly-sanitation), [Knot](#olive-knot-diagnostic-prune) |
| **Harvest & Postharvest** | Pick green-ripe (creamy white juice) to black-ripe (41-50 F fresh hold); **never eat raw** -> debitter via water, brine, dry salt, or lye | [Oleuropein](#olive-raw-oleuropein-curing), [Cure procedure](../procedures/cure-olive.md) |
| **Safety & Handling** | 100% NaOH lye burns + no Al/Zn/tin/Pb contact; pressure-can only (>=240 F) for low-acid lye olives vs. botulism; allergenic pollen | [Curing safety](#olive-curing-safety-botulism-lye), [Cure procedure](../procedures/cure-olive.md) |
| **Sources & Gaps** | 15 USDA/UC/AZ/RHS/peer-reviewed sources verified; commercial oil-mill extraction timing and home curing pH-meter validation logs remain open | [Research notes](../sources/olive-research.md) |

## Chill biology, climate, and soil health

<a id="olive-chill-induction"></a>Unlike deciduous stone fruits that break endodormancy, evergreen olives accumulate cool winter exposure (about 13 to 15 weeks between 5°C and 15.5°C, near an 11°C optimum, or ~2 months at 40–50°F in extension guidance) to induce *OeFT1*/*OeFT2* flowering signals in leaves on 1-year-old shoots—independent of daylength or mild winter drought [^pmc_olive_chill] [^ncsu_olive] [^ucanr_64468]. Warm minimum winter temperatures (>=15.5°C) or short chill periods (<=49 days at 13°C) yield little or no bloom, while heavy current-year fruit load hormonally suppresses winter induction and locks trees into alternate bearing [^pmc_olive_chill]. <a id="olive-cold-injury-bounds"></a>Conversely, freezes below 25°F (-4°C) split bark and injure shoots, and temperatures below 15°F (-9°C) kill fruiting trees [^ucanr_189831] [^grin_olive].

<a id="olive-soil-drainage-ph"></a>Olives tolerate lean, calcareous, or mildly acidic soils from pH 5.6 to 8.5 (with pH ~6.5 optimal) and reach 25 to 30 ft tall (or 12 ft in dwarf selections), **except** they rapidly decline in waterlogged clay or turfgrass over-irrigation where *Phytophthora* root and crown rot flourish—and **no Phytophthora-resistant olive rootstocks have been identified** [^ncsu_olive] [^ucanr_el_dorado_olive] [^uc_ipm_olive_home] [^uc_ipm_phytophthora].

<a id="olive-verticillium-site-susceptibility"></a>Prioritize soil disease history equally with drainage: *Verticillium dahliae* microsclerotia survive for years after susceptible cotton, tomato, pepper, eggplant, or cucurbit crops, invading roots actively when soil runs 70 to 85°F and causing one-sided spring or fall branch death with sapwood brown flecking while roots remain unrotted (diagnosing it apart from *Phytophthora* crown rot) [^uc_ipm_verticillium] [^az_verticillium]. See [Establish olive trees](../procedures/establish-olive.md).

## Key pests, diseases, harvest, and debittering safety

<a id="olive-fruit-fly-sanitation"></a>Monitor fruit from pit hardening onward for olive fruit fly (*Bactrocera oleae*) oviposition dimples and tunnel exit holes; adults can emerge in as little as 20 days in warm weather, ruining table cures and tainting oil quality, so complete postharvest removal of hanging and dropped fruit is mandatory [^uc_ipm_off] [^ucanr_el_dorado_olive]. <a id="olive-knot-diagnostic-prune"></a>Prune 0.5-to-2-inch bacterial olive knot galls (*Pseudomonas savastanoi*) only during dry summer weather (July–August), sanitizing shears between cuts because winter rain spreads bacteria rapidly into fresh pruning cuts, leaf scars, and freeze cracks (with `Manzanillo` and `Koroneiki` especially susceptible) [^uc_ipm_olive_knot] [^ucanr_189831]. See [Manage, thin, and harvest olives](../procedures/harvest-olive.md).

<a id="olive-raw-oleuropein-curing"></a>All harvested table olives contain bitter water-soluble oleuropein and require structured debittering via daily water changes, salt brine fermentation, dry salting, or 100% pure sodium hydroxide (lye) hydrolysis before consumption [^ucanr_8267_curing]. <a id="olive-curing-safety-botulism-lye"></a>Follow strict chemical and food-safety boundaries during curing: handle pure NaOH lye only with eye protection, intact rubber gloves, and food-safe glass, stainless steel, cast iron, enamel, or HDPE/PP plastic (never aluminum, tin, lead, or zinc-galvanized ware, which evolve hydrogen gas and toxic zinc); and because non-fermented lye-cured olives are low-acid (>pH 4.6), **never water-bath or steam-can them**—only pressure-can whole olives at >=240°F, and boil any moldy, soft, bad-smelling, or bulging spoiled jars submerged for 30 minutes before disposal so *Clostridium botulinum* toxin cannot endanger humans or scavenging animals [^ucanr_8267_curing]. See [Cure and safely preserve table olives](../procedures/cure-olive.md).

[^grin_olive]: USDA-ARS GRIN-Global taxon detail for *Olea europaea* L. (https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25555)
[^pmc_olive_chill]: Engelen et al. 2023 (PMC10143890): *Studying Parameters Affecting Accumulation of Chilling Units Required for Olive Winter Flower Induction* (https://pmc.ncbi.nlm.nih.gov/articles/PMC10143890/)
[^ucanr_189831]: UC ANR: *Olive Phenology, Alternate Bearing, Cold Injury, and Olive Knot* (https://ucanr.edu/sites/default/files/2014-06/189831.pdf)
[^ucanr_64468]: UC ANR: *Olive Flowering and Fruiting Cycle* (https://ucanr.edu/sites/default/files/2011-05/64468.pdf)
[^ucanr_el_dorado_olive]: UCCE El Dorado County: *Olives - Growing and Preserving* (https://ucanr.edu/sites/default/files/2017-10/272285.pdf)
[^uc_ipm_olive_home]: UC IPM Home and Landscape: *Olive* (https://ipm.ucanr.edu/home-and-landscape/olive/)
[^ncsu_olive]: NC State Extension Plant Toolbox: *Olea europaea* (https://plants.ces.ncsu.edu/plants/olea-europaea/)
[^uc_ipm_verticillium]: UC IPM Agriculture: *Olive Verticillium Wilt* (https://ipm.ucanr.edu/agriculture/olive/verticillium-wilt/)
[^az_verticillium]: University of Arizona Cooperative Extension AZ1034: *Verticillium Wilt* (https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1034.pdf)
[^uc_ipm_phytophthora]: UC IPM Agriculture: *Phytophthora Root and Crown Rot on Olive* (https://ipm.ucanr.edu/agriculture/olive/phytophthora-root-and-crown-rot/)
[^uc_ipm_off]: UC IPM Agriculture: *Olive Fruit Fly* (https://ipm.ucanr.edu/agriculture/olive/olive-fruit-fly/)
[^uc_ipm_olive_knot]: UC IPM Agriculture: *Olive Knot* (https://ipm.ucanr.edu/agriculture/olive/olive-knot/)
[^ucanr_8267_curing]: UC ANR Publication 8267: *Olives: Safe Methods for Home Pickling* (https://my.ucanr.edu/repository/fileaccess.cfm?article=54319&p=%20IWWAOQ)

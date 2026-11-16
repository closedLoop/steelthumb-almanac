---
type: Crop
title: 'Sapodilla: Salt- and Wind-Hardy Latex Tree (Manilkara zapota)'
description: >-
  Cultivation, propagation, fertility, scratch-test maturity harvesting, chilling-sensitive
  postharvest holding, latex/seed safety, and South Florida invasiveness guidance for sapodilla
  (Manilkara zapota, Sapotaceae).
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  botanical: >-
    Manilkara zapota (L.) P. Royen (syn. Achras zapota L., Manilkara achras (Mill.) Fosberg,
    Lucuma zapota), Sapotaceae
  classification: Fruit and nut trees (slow-growing tropical/warm-subtropical evergreen berry tree)
  cultivar_note: >-
    Grafted clones include Florida-selected 'Prolific', 'Brown Sugar', 'Alano', 'Hasyá', 'Makok'
    (compact/dwarf), 'Modello', 'Molix', 'Morena', 'Oxkutzcab', 'Tikal', 'Russell', and
    'Gonzalez', plus 'Betawi' (Indonesia), 'Kalipatti'/'Cricket Ball' (India), and 'Sao Manila'
    (Philippines); some clones are self-incompatible.
  claims:
    - id: sapodilla-family-chicle-contrast
      kind: descriptive
      statement: >-
        Sapodilla (Manilkara zapota) belongs to the milky-latex family Sapotaceae—sharing resinous
        laticifers with canistel (Pouteria campechiana) while differing fundamentally in family,
        latex exudate, climate range, and harvest indicators from non-latex white sapote (Casimiroa
        edulis, Rutaceae) and chocolate-pulped black sapote (Diospyros nigra, Ebenaceae).
      evidence:
        - source_id: grin_sapodilla
          relation: supports
          locator: Taxon Manilkara zapota (L.) P. Royen; Sapotaceae
        - source_id: edis_sapodilla
          relation: supports
          locator: HS1 p.1-2 (Family Sapotaceae, chicle latex, berry morphology)
        - source_id: pmc_sapotaceae_review
          relation: supports
          locator: Sec. 3.1 & 3.2.2 (Sapotaceae laticifers & Manilkara zapota chicle)
    - id: sapodilla-salt-wind-freeze-limits
      kind: descriptive
      statement: >-
        Adapted to warm tropical and coastal subtropical belts (mature trees withstand brief hours
        at ~-3 °C / 26 °F, whereas young trees are injured or killed at -1 to 0 °C / 30–32 °F),
        sapodilla exhibits exceptional coastal wind stability, drought resilience once established,
        sea-salt spray hardiness, and soil salinity tolerance rated up to ECe 14.20 dS/m.
      quantity:
        property: mature tree brief freeze survival threshold
        value: -3.0
        unit: °C
      applicability:
        conditions: >-
          Established mature canopies in coastal South/Central Florida or calcareous tropical loam;
          young stems below -1 to 0 °C require soil banking or burlap protection.
      evidence:
        - source_id: edis_sapodilla
          relation: supports
          locator: HS1 p.2-3 (Climate, Drought, Flood, Cold, Wind & Salt Stress)
        - source_id: morton_sapodilla
          relation: supports
          locator: Sections Climate & Soil (26-28 °F mature, 30 °F young, ECe 14.20)
        - source_id: nparks_sapodilla
          relation: supports
          locator: Rootzone Tolerance (Saline Soils / Salt Spray, Alkaline high pH)
    - id: sapodilla-propagation-regional-divergence
      kind: recommendation
      statement: >-
        Avoid home seedling propagation (5-8+ yr juvenile lag and variable fruit); propagate
        grafted cultivars spaced >=7.6 m (25 ft) in yards (9-13.5 m commercial), noting Florida
        extension guidance relies on late-summer/early-fall veneer/cleft grafts or chip budding on
        sapodilla seedlings because air-layering fails there, whereas Indian and Philippine growers
        use Mimusops hexandra rootstocks, inarching, and air-layering (fruiting in ~2 yr).
      quantity:
        property: home landscape minimum spacing
        value: 7.6
        unit: m
      applicability:
        conditions: >-
          Standard grafted scions unless restricted to naturally dwarfing selections such as 'Makok';
          account for Florida South/Central invasive restrictions before planting.
      evidence:
        - source_id: edis_sapodilla
          relation: supports
          locator: HS1 p.3 (Propagation & Spacing; grafted bearing 2-4 yr vs seedling 6-7+ yr)
        - source_id: morton_sapodilla
          relation: qualifies
          locator: Sections Propagation & Culture (India Mimusops hexandra, Philippines air-layering)
        - source_id: ctahr_fn49
          relation: qualifies
          locator: Table 1 (Marks general Seed XX vs Air Layer/Grafting X)
    - id: sapodilla-autumn-nitrogen-cutoff-and-iron
      kind: recommendation
      statement: >-
        Provide modest N-P-K-Mg nutrition (6-6-6 or 8-3-9) to bearing trees from spring through
        August and withhold all nitrogen fertilizer after August so late flushes do not suppress
        spring flowering; correct interveinal chlorosis with soil-applied ferrous sulfate on acid
        sand or chelated iron soil drenches on high-pH calcareous limestone rather than foliar Fe.
      quantity:
        property: mature tree canopy height limit
        min: 3.7
        max: 4.6
        unit: m
      evidence:
        - source_id: edis_sapodilla
          relation: supports
          locator: HS1 p.4-6 & Tables 2-3 (August N cutoff, Table 3 Fe drench vs spray, 12-15 ft cap)
        - source_id: morton_sapodilla
          relation: supports
          locator: Section Culture (4-7-5-3 FL limestone & Indian N-P-K trials)
    - id: sapodilla-scratch-test-chilling-safety
      kind: recommendation
      statement: >-
        Harvest mature-hard fruit rather than immature chicle-rich berries by verifying tan/amber
        flesh under rubbed brown scurf with minimal or zero oozing skin latex (backed by first
        drops, dark seeds, and clean stem separation), drain/dry cut stems, ripen off-tree at
        15-30 °C (59-86 °F) without calcium carbide (CaC2) adulteration or unripe cold below 15 °C
        (59 °F), and prevent ingestion of saponin-bearing hooked seeds.
      quantity:
        property: ambient off-tree ripening temperature window
        min: 15
        max: 30
        unit: °C
      evidence:
        - source_id: edis_sapodilla
          relation: supports
          locator: HS1 p.6 (Harvest, scratch test, 4-10 d ripening)
        - source_id: ctahr_fn36
          relation: qualifies
          locator: p.10-11 & Table 1 (Scurf reliability caveat, stalk water drain, <59 °F chilling injury)
        - source_id: morton_sapodilla
          relation: supports
          locator: Sections Harvesting, Keeping Quality, Toxicity (50 vs 35 °F, >6 seeds saponin)
        - source_id: pmc_sapodilla_ripening
          relation: supports
          locator: Results & Table 3-5 (100 ppm ethylene 24.23 °Brix vs CaC2 As/Cd cancer risk)
    - id: sapodilla-invasive-regulatory-status
      kind: descriptive
      statement: >-
        While UF/IFAS classifies sapodilla as Not a Problem Species in North Florida, the IFAS
        Assessment designates Manilkara zapota Invasive and not recommended for planting across
        Central and South Florida (counties including Miami-Dade, Broward, Palm Beach, Collier,
        Lee, and Monroe Keys), requiring growers to check local invasive ordinances first.
      evidence:
        - source_id: ifas_assessment_sapodilla
          relation: supports
          locator: Conclusions by Zone (Central & South Invasive; North Not a problem species)
        - source_id: edis_sapodilla
          relation: supports
          locator: HS1 p.1 (Invasive potential section citing IFAS Working Group)
sources:
  - id: grin_sapodilla
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102614
  - id: edis_sapodilla
    resource: https://journals.flvc.org/edis/en/article/download/116064/114247
  - id: ifas_assessment_sapodilla
    resource: https://assessment.ifas.ufl.edu/assessments/manilkara-zapota/
  - id: morton_sapodilla
    resource: https://hort.purdue.edu/newcrop/morton/sapodilla.html
  - id: nparks_sapodilla
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3014
  - id: ctahr_fn36
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
  - id: ctahr_fn49
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: pmc_sapodilla_ripening
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13745804/
  - id: pmc_sapodilla_review
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13257147/
  - id: pmc_sapotaceae_review
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12609538/
---

# Sapodilla: Salt- and Wind-Hardy Latex Tree (*Manilkara zapota*)

<a id="sapodilla-family-chicle-contrast"></a>
Sapodilla (*Manilkara zapota* (L.) P. Royen; syn. *Achras zapota*, *M. achras*), known regionally as chiku, naseberry, dilly, or chicozapote, is a slow-growing, long-lived evergreen tree native to southern Mexico (especially the Yucatán Peninsula), Belize, and Guatemala[^grin_sapodilla][^morton_sapodilla][^pmc_sapotaceae_review]. Across horticultural literature, the shared culinary name **"sapote" spans three unrelated plant families** with distinct latex chemistry, cold hardiness, flowering systems, and harvest cues:

- **Sapotaceae** (milky-latex trees): *Manilkara zapota* (sapodilla, source of chewing-gum chicle latex) and [Canistel](canistel.md) (*Pouteria campechiana*, eggfruit)[^edis_sapodilla][^pmc_sapotaceae_review].
- **Rutaceae** (non-latex citrus family): [White Sapote](white-sapote.md) (*Casimiroa edulis*), an upland subtropical relative with oil-glanded leaves and fruit rather than latex[^grin_sapodilla].
- **Ebenaceae** (tropical persimmon family): [Black Sapote](black-sapote.md) (*Diospyros nigra*), a chocolate-pulped dioecious/polygamous relative lacking chicle latex[^nparks_sapodilla].

Unripe sapodilla berries (`5–10 cm`, `75–1000 g`) are hard, densely astringent (`proanthocyanidin` tannins), and loaded with sticky chicle latex; only full-maturity fruit ripened off-tree soften into sweet (`17.4–24 °Brix`), brown pear-scented dessert flesh[^edis_sapodilla][^morton_sapodilla][^pmc_sapodilla_review].

## Quick Reference

| Aspect | Practice / Threshold | Source |
| :--- | :--- | :--- |
| **Material** | *Manilkara zapota* (Sapotaceae milky chicle tree); grafted `'Prolific'`, `'Brown Sugar'`, `'Alano'`, `'Hasyá'`, `'Makok'` (dwarf), `'Modello'`, `'Molix'`, `'Morena'`, `'Oxkutzcab'`, `'Tikal'`, `'Betawi'`, `'Kalipatti'`, `'Cricket Ball'`; cross-pollinate self-incompatible clones | [^grin_sapodilla][^edis_sapodilla][^morton_sapodilla] |
| **Site / Soil / pH** | Full sun; well-drained calcareous limestone/marl, sandy loam, light clay, or `0.6–0.9 m` mound above shallow water table; coastal sea-salt spray & saline soil hardy (`ECe 14.20`); young chill kill `-1 to 0 °C` (`30–32 °F`), mature brief `-3 °C` (`26 °F`) | [^edis_sapodilla][^morton_sapodilla][^nparks_sapodilla] |
| **Planting / Spacing / Propagules** | `>=7.6 m` (`25 ft`) yard spacing (`9–13.5 m` grove); reject taproot-bound small pots; late-summer/fall veneer/cleft graft or chip bud on sapodilla stock in FL (`2–4 yr` bearing) vs Indian *Mimusops hexandra*/inarching & Philippine air-layering (`~2 yr`); skip slow `5–8+ yr` seed | [^edis_sapodilla][^morton_sapodilla][^ctahr_fn49] |
| **Care / Pruning / Nutrition** | Stop watering mature trees except severe drought (avoid lawn timer rot); **withhold all nitrogen after August** so winter flushes do not curb spring bloom; keep `0.6–1.5 m` grass-free ring; tip-pinch `0.9 m` shoots and cap height at `3.7–4.6 m` (`12–15 ft`) with wide crotches | [^edis_sapodilla][^morton_sapodilla] |
| **Diagnostics / Investigate** | Yellow leaf blade + green veins -> soil iron drench (`acid FeSO4` vs calcareous chelate; foliar sprays fail); leaf drop + wet ground -> sprinkler root decline; flower drop -> *Barnisia* bloom moth or lacking cross-pollinator; honeydew + black sooty mold -> scale/*Capnodium*; tan peel + zero/trace latex = mature | [^edis_sapodilla][^morton_sapodilla][^ctahr_fn36] |
| **Harvest & Storage** | Rub scurf & scratch peel for **tan/amber (NOT green)** with zero/minimal skin latex; note scurf color varies by cultivar so confirm first drops & black seeds; trim/drain stem latex; ripen `4–10 d` at `15–30 °C` (`59–86 °F`); hold unripe `>=15 °C` (`59 °F`, else chilling injury) or already firm-ripe `35 °F`; NO `CaC2` | [^edis_sapodilla][^ctahr_fn36][^morton_sapodilla][^pmc_sapodilla_ripening] |
| **Safety & Invasiveness** | Hooked glossy seeds (choking hazard) contain `1% saponin` + `0.08% sapotinin` (`>6 seeds` cause pain/vomiting); unripe fruit high in tannins/chicle; **UF/IFAS lists *M. zapota* Invasive / Not Recommended in Central & South Florida**; reject `CaC2`-ripened fruit (As/Cd cancer risk) | [^morton_sapodilla][^nparks_sapodilla][^ifas_assessment_sapodilla][^pmc_sapodilla_ripening] |
| **Sources / Gaps** | Deep FL EDIS, CTAHR, Morton, GRIN, NParks, and PMC postharvest/toxicology basis (`sources/sapodilla-research.md`); dry-saline rootstock trials & cultivar self-incompatibility matrix remain open | — |

<a id="sapodilla-salt-wind-freeze-limits"></a>
## Climate, Salinity Tolerance & Hurricane Wind Stability

Sapodilla stands apart from most tropical tree fruits for **storm anchorage and coastal salinity**: mature trees withstand coastal wind and sea-salt spray cleanly, and soil salinity tolerance reaches `ECe 14.20 dS/m`—approaching date palm—while fruiting well on calcareous limestone marl, acid sand, diabase, or well-drained clay (`pH` tolerance extending into high-pH rockland)[^edis_sapodilla][^morton_sapodilla][^nparks_sapodilla]. However, sustained waterlogging reduces yields and over-irrigated lawn sprinklers trigger root rot decline[^edis_sapodilla]. Cold limits separate juveniles from established trees: young plants are injured or killed at `-1 to 0 °C` (`30–32 °F`) unless banked or wrapped, whereas mature trees survive `-3 °C` (`26 °F`) for several hours (`-3.3 to -2.2 °C` in Morton), yet cool nights outside tropical lowlands often prevent regular fruiting in coastal California[^edis_sapodilla][^morton_sapodilla].

<a id="sapodilla-propagation-regional-divergence"></a>
<a id="sapodilla-invasive-regulatory-status"></a>
## Propagation Contrast & South Florida Invasive Caution

**Check local invasiveness status first**: UF/IFAS Assessment classifies *Manilkara zapota* as **Invasive and not recommended for planting in Central and South Florida** (documented across Miami-Dade, Broward, Palm Beach, Collier, Lee, and Monroe Keys), though **Not a problem species in North Florida**[^ifas_assessment_sapodilla][^edis_sapodilla].

Where permitted and desirable, propagation methods diverge noticeably across regions:
- **Florida nursery standard**: Seeds take `6–7+ yr` (`5–8 yr` per Morton) with unpredictable fruit; air-layering (`marcottage`) has proven ineffective in Florida, so nurseries side-veneer graft, cleft graft, or chip bud terminal shoots onto year-old sapodilla seedlings in late summer–early fall (`2–4 yr` to first crop)[^edis_sapodilla][^morton_sapodilla].
- **Indian, Philippine & Hawaiian records**: Indian orchards graft and inarch onto vigorous heavy-bearing *Mimusops hexandra* rootstocks (plus *Bassia* and sapodilla), while Philippine homeowners routinely air-layer (`marcotting`, bearing in `~2 yr`)[^morton_sapodilla][^nparks_sapodilla]. Hawaiian general propagation tables mark Seed `XX` vs Grafting/Air Layer `X` broadly across literature[^ctahr_fn49], making named grafted clones safer whenever true-to-type pulp texture (`smooth` vs `gritty`) and lower Caribbean fruit fly vulnerability matter (`'Modello'` and `'Tikal'` show low CFF infestation vs high susceptibility on `'Prolific'` and `'Russell'`)[^edis_sapodilla].

## Core Workflows

- **[Establish and Care for Sapodilla](../procedures/establish-sapodilla.md)** — Avoiding rootbound containers, sandy vs calcareous rockland vs flood-mound hole prep, August nitrogen cutoff, soil iron chlorosis treatment, canopy tipping to `3.7–4.6 m`, and pollination planning.
- **[Harvest, Ripen, and Troubleshoot Sapodilla](../procedures/harvest-sapodilla.md)** — Scratch-test color + stem-latex checks, cultivar scurf reliability warnings, water/shade stem-latex draining, unripe `<15 °C` chill-injury prevention vs firm-ripe fridge holding, banning `CaC2`, and saponin/chicle safety.

<a id="sapodilla-autumn-nitrogen-cutoff-and-iron"></a>
<a id="sapodilla-scratch-test-chilling-safety"></a>
## Management & Postharvest Essentials

Sapodilla needs surprisingly modest inputs after establishment: halt nitrogen fertilizer completely **after August** in subtropics so winter vegetative flushes do not suppress spring flowering, protect trunks from mowers within a `0.6–1.5 m` grass-free ring, and hold canopy height to `3.7–4.6 m` (`12–15 ft`) by selective postharvest thinning of upper limbs and narrow crotches[^edis_sapodilla]. At harvest, avoid trusting peeled scurf color blindly—combine skin scratch (`tan` not `bright green`), minimal/zero skin latex ooze, first natural fruit drops, and black seed checks; store unripe fruit warm (`15–30 °C` / `59–86 °F`, never chilling below `15 °C` before softening), refrigerate only once firm-soft, and discard all hooked seeds whose kernels carry toxic `1% saponin` and `0.08% sapotinin`[^edis_sapodilla][^ctahr_fn36][^morton_sapodilla].

[^grin_sapodilla]: USDA-ARS GRIN-Global Taxonomy, *Manilkara zapota* (L.) P. Royen (Taxon 102614), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102614
[^edis_sapodilla]: Balerdi, C.F., Crane, J.H., & Maguire, I. (rev. Oct 2005), *Sapodilla Growing in the Florida Home Landscape*, UF/IFAS Extension HS1 (MG057), https://journals.flvc.org/edis/en/article/download/116064/114247
[^ifas_assessment_sapodilla]: UF/IFAS Assessment of Non-Native Plants in Florida's Natural Areas (2007, 2017, 2022), *Manilkara zapota*, https://assessment.ifas.ufl.edu/assessments/manilkara-zapota/
[^morton_sapodilla]: Morton, J.F. (1987), *Sapodilla* (*Manilkara zapota*), Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/sapodilla.html
[^nparks_sapodilla]: Singapore National Parks Board (NParks) Flora & Fauna Web, *Manilkara zapota*, https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3014
[^ctahr_fn36]: Love, K., Chen, N., & Paull, R.E. (July 2014), *Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life*, UH-CTAHR F_N-36, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
[^ctahr_fn49]: Love, K., Paull, R.E., Cho, A., & Kawabata, A. (July 2017), *Tropical Fruit Tree Propagation Guide*, UH-CTAHR F_N-49, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
[^pmc_sapodilla_ripening]: Nasir, A. et al. (2026), *Quality Attributes and Health Risk Assessment of Sapodilla (Manilkara zapota) Subjected to Artificial Ripening Practices*, PMC13745804, https://pmc.ncbi.nlm.nih.gov/articles/PMC13745804/
[^pmc_sapodilla_review]: Siddiqa, A. et al. (2026), *Manilkara zapota: From Phytochemistry to Therapeutics, and Relevance to Food Industries*, PMC13257147, https://pmc.ncbi.nlm.nih.gov/articles/PMC13257147/
[^pmc_sapotaceae_review]: Ibarra-Manzanares, Z.G. et al. (2025), *Sapotaceae Family Fruits from Central America: Botanical, Phytochemical and Nutraceutical Insights—A Review*, PMC12609538, https://pmc.ncbi.nlm.nih.gov/articles/PMC12609538/

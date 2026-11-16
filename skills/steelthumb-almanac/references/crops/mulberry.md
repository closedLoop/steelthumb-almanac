---
type: Crop
title: Mulberry
status: draft
sources:
  - id: grin_morus_alba
    title: 'USDA ARS GRIN-Global Taxon: Morus alba L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24607
  - id: grin_morus_rubra
    title: 'USDA ARS GRIN-Global Taxon: Morus rubra L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24621
  - id: grin_morus_nigra
    title: 'USDA ARS GRIN-Global Taxon: Morus nigra L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24619
  - id: rhs_mulberry_grow
    title: 'RHS Grow Your Own: Mulberries'
    resource: https://www.rhs.org.uk/fruit/mulberries/grow-your-own
  - id: rhs_bleeding
    title: 'RHS Advice: Bleeding from pruning cuts'
    resource: https://www.rhs.org.uk/pruning/bleeding-from-cuts
  - id: nmsu_wetwood
    title: 'NMSU Extension: Dormant pruning and bacterial wetwood/slime flux'
    resource: https://swyg.nmsu.edu/2005/111905.html
  - id: ncsu_morus_alba
    title: 'NC State Extension Gardener Plant Toolbox: Morus alba'
    resource: https://plants.ces.ncsu.edu/plants/morus-alba/
  - id: ncsu_morus_rubra
    title: 'NC State Extension Gardener Plant Toolbox: Morus rubra'
    resource: https://plants.ces.ncsu.edu/plants/morus-rubra/
  - id: uconn_morus_alba
    title: 'University of Connecticut Plant Database: Morus alba'
    resource: https://plantdatabase.uconn.edu/detail.php?pid=291
  - id: mofga_mulberry
    title: 'MOFGA: Grow Your Own Mulberries'
    resource: https://www.mofga.org/resources/mulberries/mulberries/
  - id: uaex_popcorn
    title: 'University of Arkansas Extension Plant Health Clinic Newsletter Issue 14: Popcorn Disease'
    resource: https://www.uaex.uada.edu/yard-garden/plant-health-clinic/docs/2011_Plant_Health_Clinic_Newsletters/Plant%20Health%20Clinic%20Newsletter-Issue%2014.pdf
  - id: pmc8057602_ciboria
    title: 'Lv et al. (2021): Ciboria carunculoides and mulberry sclerotial disease (Frontiers in Plant Science)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8057602/
  - id: epmc_pmc12858321_ppd
    title: 'Kim & Lee (2026): Severe Phytophotodermatitis Caused by Mulberry Tree (Europe PMC)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12858321/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: mulberry-cultivated-species-overview
      kind: descriptive
      statement: Cultivated edible mulberries center on white mulberry (Morus alba, hardy to Zone 4-5), native North American red mulberry (Morus rubra), black mulberry (Morus nigra, prized for sweet-tart fruit), hybrids such as 'Illinois Everbearing', and compact container selections such as 'Charlotte Russe' (to 1.5 m).
      evidence:
        - source_id: grin_morus_alba
          relation: supports
          locator: Taxon Morus alba L.
        - source_id: grin_morus_rubra
          relation: supports
          locator: Taxon Morus rubra L.
        - source_id: grin_morus_nigra
          relation: supports
          locator: Taxon Morus nigra L.
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: Choosing a mulberry and 'Charlotte Russe' container culture
        - source_id: mofga_mulberry
          relation: supports
          locator: The Big Trees Are Worth Growing & Hardy varieties
    - id: mulberry-alba-invasiveness-hybridization
      kind: descriptive
      statement: Morus alba is documented as invasive or noxious in parts of North America because bird-dispersed seed naturalizes readily, and it hybridizes asymmetrically with native Morus rubra.
      evidence:
        - source_id: ncsu_morus_alba
          relation: supports
          locator: Problems and Wisconsin noxious weed note
        - source_id: uconn_morus_alba
          relation: supports
          locator: Habitat Special Note on invasiveness
        - source_id: grin_morus_alba
          relation: supports
          locator: Burgess et al. 2005/2006 hybridization references
    - id: mulberry-tree-spacing-standard
      kind: recommendation
      statement: Space standard-sized fruiting mulberry trees 25 to 30 ft (7.5 to 9 m) apart in full sun, well away from sidewalks, driveways, decks, and vehicles to avoid permanent dark purple fruit stains.
      quantity:
        property: tree spacing
        unit: ft
        min: 25
        max: 30
      evidence:
        - source_id: mofga_mulberry
          relation: supports
          locator: Planting and Tending
        - source_id: uconn_morus_alba
          relation: supports
          locator: Habit, Fruit, and Liabilities
    - id: mulberry-compact-container-size
      kind: recommendation
      statement: Grow compact cultivar 'Charlotte Russe' (mature height about 1.5 m) in containers at least 50 cm wide using soil-based compost (John Innes No. 3) where yard space is constrained.
      quantity:
        property: minimum container diameter
        unit: cm
        value: 50
      evidence:
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: Growing in containers
    - id: mulberry-nigra-time-to-fruit
      kind: descriptive
      statement: Standard Morus nigra trees establish slowly and often take around 8 years after planting to begin reliable fruiting.
      quantity:
        property: time to first significant fruiting
        unit: yr
        value: 8
      evidence:
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: Choosing and Fruiting time
    - id: mulberry-bleeding-safe-pruning-window
      kind: recommendation
      statement: Prune mulberry trees only while fully dormant between autumn and mid-winter (early winter in UK RHS guidance; November through February in NMSU warm-climate wetwood guidance) to prevent severe milky sap bleeding, and do not coat cuts with wound sealants.
      evidence:
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: Pruning and training
        - source_id: rhs_bleeding
          relation: supports
          locator: Bleed-prone genera & wound sealant caution
        - source_id: nmsu_wetwood
          relation: supports
          locator: Dormant pruning Nov-Feb and bacterial slime flux
    - id: mulberry-popcorn-disease-sanitation
      kind: recommendation
      statement: Inspect swollen whitish or greenish kernel-like fruit drupelets for popcorn disease (Ciboria carunculoides / Scleromitrula shiraiana), most common on Morus alba and hybrids; pick affected berries off the tree and remove all fallen mummies rather than composting them.
      evidence:
        - source_id: uaex_popcorn
          relation: supports
          locator: Mulberry Popcorn Disease section
        - source_id: mofga_mulberry
          relation: supports
          locator: An Abundant Harvest disease control
        - source_id: pmc8057602_ciboria
          relation: supports
          locator: Abstract & floral ascospore infection pathway
    - id: mulberry-sap-skin-oral-caution
      kind: recommendation
      statement: "Wear gloves and long sleeves when pruning or brushing wet stems and never eat unripe fruit or milky sap: while NC State marks M. alba non-irritant and M. rubra as a contact dermatitis risk, clinical evidence confirms furocoumarins in Morus alba, M. rubra, and M. nigra sap can trigger UVA-activated phytophotodermatitis peaking 24 to 72 hours after sunlight exposure, and sap plus unripe fruit cause low-severity gastrointestinal and CNS toxicity if ingested."
      evidence:
        - source_id: ncsu_morus_rubra
          relation: supports
          locator: Poisonous to Humans & Causes Contact Dermatitis Yes
        - source_id: ncsu_morus_alba
          relation: qualifies
          locator: Poisonous to Humans Low severity (Contact Dermatitis No)
        - source_id: epmc_pmc12858321_ppd
          relation: supports
          locator: Table 1 & Discussion on Morus PPD mechanism and onset
    - id: mulberry-tarp-shake-harvest
      kind: recommendation
      statement: Harvest ripe mulberries over their 2 to 4 week ripening window by spreading a clean sheet or tarpaulin under the canopy and gently shaking branches rather than pulling unripe berries, wearing gloves to prevent staining.
      evidence:
        - source_id: rhs_mulberry_grow
          relation: supports
          locator: Harvesting with sheet and gloves
        - source_id: mofga_mulberry
          relation: supports
          locator: An Abundant Harvest ripening and shaking
---

# Mulberry

Mulberries cultivated for fruit span three primary species and their compact cultivars or hybrids: Asian white mulberry (*Morus alba*)[^grin_morus_alba], eastern North American red mulberry (*Morus rubra*)[^grin_morus_rubra], and sweet-tart black mulberry (*Morus nigra*)[^grin_morus_nigra]. <a id="mulberry-cultivated-species-overview"></a>Among these, *M. alba* tolerates extreme cold down to USDA Zones 4–5 (-25°F) and yields white, pink, or purple-black fruit[^uconn_morus_alba][^mofga_mulberry]; *M. rubra* contributes cold hardiness and disease tolerance to hybrids such as `'Illinois Everbearing'`[^ncsu_morus_rubra][^mofga_mulberry]; *M. nigra* is self-fertile and prized for rich subacid flavor[^rhs_mulberry_grow]; and compact selections include weeping `'Pendula'` (6–10 ft on low standards)[^ncsu_morus_alba] and container-suited `'Charlotte Russe'` (to 1.5 m)[^rhs_mulberry_grow].

<a id="mulberry-alba-invasiveness-hybridization"></a>Where native woodlands adjoin the garden, prefer sterile fruitless clones, *M. nigra*, or documented native *M. rubra* / compact cultivars rather than uncontained *M. alba*: white mulberry escapes readily via bird-dispersed seed, is restricted or flagged invasive in several U.S. states, and asymmetrically introgresses into wild *M. rubra* populations[^ncsu_morus_alba][^uconn_morus_alba][^grin_morus_alba].

## Key growing, pruning, disease, and harvest guidance

- **Siting & spacing:** <a id="mulberry-tree-spacing-standard"></a>Give standard fruiting mulberries full sun, well-drained fertile soil, and 25 to 30 ft (7.5 to 9 m) between trees, strictly clear of driveways, patios, and walkways because crushed berries stain concrete and vehicles dark purple[^mofga_mulberry][^uconn_morus_alba]. <a id="mulberry-compact-container-size"></a>For small spaces or patios, train compact `'Charlotte Russe'` in a container at least 50 cm wide filled with soil-based compost (John Innes No. 3)[^rhs_mulberry_grow]. <a id="mulberry-nigra-time-to-fruit"></a>Standard *M. nigra* trees establish slowly and frequently take about 8 years before yielding meaningfully[^rhs_mulberry_grow].
- **Establishment & care guide:** See [Establish Mulberry](../procedures/establish-mulberry.md).
- **Bleeding-safe dormant pruning:** <a id="mulberry-bleeding-safe-pruning-window"></a>*Morus* is strongly bleed-prone when cut during active sap flow; prune structural branches only in full dormancy from autumn through mid-winter (early winter per UK RHS guidance, or November through February in U.S. dormant windows), never smear cuts with wound paint/sealant, and disinfect shears with 1:9 bleach or alcohol when cutting suspect wetwood or cankers[^rhs_mulberry_grow][^rhs_bleeding][^nmsu_wetwood]. See [Prune Mulberry](../procedures/prune-mulberry.md).
- **Diagnostics — Popcorn disease vs. bark cankers:** <a id="mulberry-popcorn-disease-sanitation"></a>Swollen, distorted greenish or white popcorn-like individual drupelets ("mummies") on maturing fruit—with leaves remaining normal—indicate popcorn disease (*Ciboria carunculoides* / *Scleromitrula shiraiana*), to which *M. alba* and hybrids are most susceptible; pick infected berries from branches and clean up all fallen mummies from the ground, disposing of them off-site rather than composting so overwintering sclerotia cannot release spring ascospores[^uaex_popcorn][^mofga_mulberry][^pmc8057602_ciboria].
- **Latex sap & ingestion safety:** <a id="mulberry-sap-skin-oral-caution"></a>Broken shoots exude milky white latex sap containing low-severity oral toxins alongside unripe berries (causing stomach upset and mild hallucinations if eaten; ripe fruit is safe)[^ncsu_morus_alba][^ncsu_morus_rubra]. Skin hazard reporting differs by species trait database (*M. rubra* is flagged for contact dermatitis while *M. alba* is not in NC State's traits), yet clinical dermatology case reviews confirm furocoumarins/psoralens in *M. alba*, *M. rubra*, and *M. nigra* sap can trigger UVA-activated phytophotodermatitis with erythema and blistering peaking 24–72 hours after sunlit sap contact—wear gloves and long sleeves and wash exposed skin immediately[^ncsu_morus_rubra][^ncsu_morus_alba][^epmc_pmc12858321_ppd].
- **Tarp-shake harvest & postharvest:** <a id="mulberry-tarp-shake-harvest"></a>Ripe berries detach cleanly over a 2–4 week window; spread a clean sheet or tarpaulin under the tree and shake branches gently while wearing gloves, leaving unripe sour berries on the twigs[^rhs_mulberry_grow][^mofga_mulberry]. See [Harvest and Handle Mulberry](../procedures/harvest-mulberry.md) and the full source catalog at [Mulberry Research Sources](../sources/mulberry-research.md).

## Quick reference

| Field | Guidance |
| :--- | :--- |
| Material | *Morus alba*, *M. rubra*, *M. nigra*, hybrids (*'Illinois Everbearing'*), or dwarf container cultivars (*'Charlotte Russe'* to 1.5 m; *'Pendula'* weeping)[^grin_morus_alba][^grin_morus_rubra][^grin_morus_nigra][^rhs_mulberry_grow][^ncsu_morus_alba] |
| Site / Soil / pH | Full sun; moist, well-drained loamy soil; pH adaptable (avoids waterlogged soil); site well clear of paving and driveways due to purple stains[^rhs_mulberry_grow][^mofga_mulberry][^uconn_morus_alba] |
| Planting / Spacing / Propagules | Standard trees 25–30 ft (7.5–9 m) apart; dwarf `'Charlotte Russe'` in >=50 cm containers; propagate via dormant hardwood or summer softwood cuttings or grafting[^mofga_mulberry][^rhs_mulberry_grow][^uconn_morus_alba] |
| Care / Pruning / Training & Sanitation | Water weekly year 1 unless >=1 in/wk rain; minimal fertility needed outdoors; prune strictly dormant (autumn–mid-winter / Nov–Feb) to limit sap bleed and wetwood; never apply wound paints; sanitize shears if cutting cankers[^mofga_mulberry][^rhs_bleeding][^nmsu_wetwood] |
| Diagnostics / Investigate | Hard, swollen greenish-white kernel-like fruit drupelets on otherwise normal foliage = popcorn disease (*Ciboria carunculoides*, common on *M. alba*) vs. sour seeping trunk cuts = bacterial wetwood/slime flux; strip and trash all fruit mummies, do not compost[^uaex_popcorn][^pmc8057602_ciboria][^nmsu_wetwood] |
| Harvest & Postharvest / Preparation | Harvest ripe berries over 2–4 weeks by shaking limbs onto a clean tarp/sheet; berries do not sweeten off the tree; eat fresh, freeze, dry, or cook into jams/syrups quickly[^rhs_mulberry_grow][^mofga_mulberry] |
| Safety / Toxins / Lookalikes | Milky sap + unripe fruit cause mild GI/CNS toxicity if eaten (ripe fruit safe); wear gloves & long sleeves while pruning/brushing foliage because *Morus* sap psoralens + sunlight (UVA) can cause delayed blistering phytophotodermatitis (24–72 h); *M. alba* escapes and hybridizes with native *M. rubra*[^ncsu_morus_rubra][^ncsu_morus_alba][^epmc_pmc12858321_ppd][^uconn_morus_alba] |
| Sources / Gaps | Verified via GRIN, RHS, NMSU, NC State, UConn, UAEX, MOFGA, and Europe PMC / PMC peer-reviewed articles. Gap: quantitative orchard fertilizer/N rates and postharvest refrigerated shelf-life days across cultivars need controlled extension data. |

## References

[^grin_morus_alba]: USDA ARS GRIN-Global Taxon: *Morus alba* L., https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24607
[^grin_morus_rubra]: USDA ARS GRIN-Global Taxon: *Morus rubra* L., https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24621
[^grin_morus_nigra]: USDA ARS GRIN-Global Taxon: *Morus nigra* L., https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24619
[^rhs_mulberry_grow]: RHS Grow Your Own: Mulberries, https://www.rhs.org.uk/fruit/mulberries/grow-your-own
[^rhs_bleeding]: RHS Advice: Bleeding from pruning cuts, https://www.rhs.org.uk/pruning/bleeding-from-cuts
[^nmsu_wetwood]: NMSU Extension: Dormant pruning and bacterial wetwood/slime flux, https://swyg.nmsu.edu/2005/111905.html
[^ncsu_morus_alba]: NC State Extension Gardener Plant Toolbox: *Morus alba*, https://plants.ces.ncsu.edu/plants/morus-alba/
[^ncsu_morus_rubra]: NC State Extension Gardener Plant Toolbox: *Morus rubra*, https://plants.ces.ncsu.edu/plants/morus-rubra/
[^uconn_morus_alba]: University of Connecticut Plant Database: *Morus alba*, https://plantdatabase.uconn.edu/detail.php?pid=291
[^mofga_mulberry]: MOFGA: Grow Your Own Mulberries, https://www.mofga.org/resources/mulberries/mulberries/
[^uaex_popcorn]: University of Arkansas System Division of Agriculture Extension Plant Health Clinic Newsletter Issue 14: Popcorn Disease of Mulberry, https://www.uaex.uada.edu/yard-garden/plant-health-clinic/docs/2011_Plant_Health_Clinic_Newsletters/Plant%20Health%20Clinic%20Newsletter-Issue%2014.pdf
[^pmc8057602_ciboria]: Lv et al. (2021), *Frontiers in Plant Science*, https://pmc.ncbi.nlm.nih.gov/articles/PMC8057602/
[^epmc_pmc12858321_ppd]: Kim & Lee (2026), Severe Phytophotodermatitis Caused by Mulberry Tree, Europe PMC Full Text XML, https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12858321/fullTextXML

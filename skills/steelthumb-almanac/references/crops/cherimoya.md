---
type: Crop
title: 'Cherimoya (Annona cherimola Mill.): Cool Subtropical Growing Profile'
description: 'Highland Andean and coastal cool-subtropical fruit crop requiring protogynous dichogamy management, well-drained soil, hand pollination where nitidulid or staphylinid beetles are scarce, chilling-safe storage, and strict exclusion of toxic black seeds.'
status: draft
sources:
  - id: grin-cherimola
    title: 'USDA-ARS GRIN-Global: Annona cherimola Mill. Taxonomy'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3479
  - id: ucanr-cherimoya
    title: 'UC ANR Cooperative Extension Ventura County: Cherimoya'
    resource: https://ucanr.edu/county/cooperative-extension-ventura-county/cherimoya
  - id: icraf-cherimola
    title: 'ICRAF Agroforestree Database 4.0: Annona cherimola'
    resource: https://apps.worldagroforestry.org/treedb2/AFTPDFS/Annona_cherimola.PDF
  - id: morton-cherimoya
    title: 'Morton (1987) Fruits of Warm Climates: Cherimoya'
    resource: https://hort.purdue.edu/newcrop/morton/cherimoya.html
  - id: pmc-cherimoya-progamic
    title: 'Lora et al. (2010): Timing of Protogynous Dichogamy and Hand Pollination in Annona cherimola'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC2814751/
  - id: pmc-cherimoya-diversity
    title: 'van Zonneveld et al. (2012): Diversity and Origin of Cherimoya in Andean South America'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC3253804/
  - id: pmc-cherimoya-chilling
    title: 'Medina-Santamarina et al. (2023): Chilling Injury and Cold Storage Limits in Cherimoya'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9960509/
  - id: pmc-mex-annona
    title: 'Hernández Fuentes et al. (2022): Fruit Annonaceae in Mexico — Agronomy, Nutrition, and Acetogenins'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/
  - id: pmc-cap-dose
    title: 'Cleret de Langavant et al. (2022): Cumulative Annonaceae Acetogenin Exposure and Atypical Parkinsonism'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: cherimoya-taxonomy-origin
      kind: descriptive
      statement: 'Cherimoya (Annona cherimola Mill., Annonaceae) is a cool-subtropical fruit tree native to inter-Andean valleys of southern Ecuador and northern Peru at 1,200 to 2,500 m elevation.'
      applicability:
        conditions: 'Global taxonomic baseline and native center of genetic diversity.'
      quantity:
        property: native_elevation_range
        unit: m
        min: 1200
        max: 2500
      evidence:
        - source_id: grin-cherimola
          relation: supports
          locator: 'Taxon details and native Ecuador/Peru distribution'
        - source_id: pmc-cherimoya-diversity
          relation: supports
          locator: 'Introduction and geographical origin discussion'
    - id: cherimoya-chill-heat-separation
      kind: descriptive
      statement: 'Unlike strictly lowland tropical soursop and dry-tropical sugar apple, cherimoya requires mild winter coolth (roughly 50 to 100 hours between 0 and 7 degrees C reported in coastal southern California) and drops blossoms or suffers fruit scald in hot dry inland air or continuous humid lowland tropics.'
      applicability:
        conditions: 'Coastal cool-subtropical California, southern Spain, and 1,200 to 2,500 m tropical highlands.'
      quantity:
        property: winter_chill_requirement
        unit: hours_0_to_7C
        min: 50
        max: 100
      evidence:
        - source_id: ucanr-cherimoya
          relation: supports
          locator: 'Climate, coastal zone, and chilling sections'
        - source_id: icraf-cherimola
          relation: supports
          locator: 'Biophysical limits (17-20 C highlands, lowland failure)'
    - id: cherimoya-soil-ph-drainage
      kind: recommendation
      statement: 'Plant only in fast-draining sandy loam, decomposed granite, or gravel-subsoil profiles where roots escape standing water; ICRAF lists optimal soil pH 6.5 to 7.6 whereas coastal California extension notes broader tolerance across pH 5.0 to 8.0 when drainage prevents Armillaria and Verticillium root rot.'
      applicability:
        conditions: 'Mineral orchard soils; avoid poorly drained clay pans and former stone-fruit or tomato Verticillium ground.'
      quantity:
        property: optimal_soil_ph_icraf
        unit: pH
        min: 6.5
        max: 7.6
      evidence:
        - source_id: icraf-cherimola
          relation: supports
          locator: 'Soil pH 6.5-7.6 and calcium sensitivity in sand culture'
        - source_id: ucanr-cherimoya
          relation: qualifies
          locator: 'Broad pH 5-8 tolerance in well-drained granitic loams'
    - id: cherimoya-protogyny-hand-pollination
      kind: recommendation
      statement: 'Cherimoya exhibits synchronous protogynous dichogamy in which flowers open in the female stage roughly 30 hours before anthers shed pollen late the following afternoon, requiring timed morning paintbrush pollination (or resident nitidulid/staphylinid beetle populations) for symmetrical high-yield fruit set.'
      applicability:
        conditions: 'Orchards and home gardens lacking abundant nitidulid sap beetles or Santa Barbara trash/rove beetles.'
      quantity:
        property: female_to_male_interval
        unit: hours
        value: 30
      evidence:
        - source_id: pmc-cherimoya-progamic
          relation: supports
          locator: 'Progamic phase kinetics in cv. Campas at CSIC La Mayora'
        - source_id: ucanr-cherimoya
          relation: supports
          locator: 'Pollination and Staphylinidae beetle management'
    - id: cherimoya-chilling-storage-floor
      kind: recommendation
      statement: 'Harvest full-grown cherimoya firm while skin turns pale light green or yellowish green for 3 to 4 day room ripening; UC ANR recommends keeping unripe fruit above 10 degrees C (50 degrees F), whereas cultivar trials on Fino de Jete report 8 to 15 degrees C viability and severe chilling injury at 7 degrees C.'
      applicability:
        conditions: 'Unripe postharvest storage prior to climacteric softening.'
      quantity:
        property: safe_unripe_storage_temp
        unit: degC
        min: 8
        max: 15
      evidence:
        - source_id: ucanr-cherimoya
          relation: qualifies
          locator: 'Harvest and storage above 50 F (10 C)'
        - source_id: pmc-cherimoya-chilling
          relation: supports
          locator: 'Chilling injury threshold at 7 C vs 8-15 C storage'
        - source_id: morton-cherimoya
          relation: supports
          locator: '3-4 day ambient softening window'
    - id: cherimoya-seed-and-acetogenin-safety
      kind: descriptive
      statement: 'Discard all bitter black cherimoya seeds without biting or crushing them: seeds contain emetic/cathartic alkaloids and annonaceous acetogenins (including annonacin and bullatacin), crushed seed sap causes severe eye irritation or blindness on contact, and leaves, bark, and fruit pulp carry measurable acetogenins warranting avoidance of Annonaceae herbal infusions and moderation in heavy chronic consumption.'
      applicability:
        conditions: 'Fresh consumption, puree preparation, seed handling, and home herbal preparations.'
      evidence:
        - source_id: icraf-cherimola
          relation: supports
          locator: 'Toxicology (ocular blindness from crushed seeds, alkaloid resin)'
        - source_id: ucanr-cherimoya
          relation: supports
          locator: 'Seed and limb toxicity warning'
        - source_id: pmc-mex-annona
          relation: supports
          locator: 'Table 3 acetogenins (bullatacin, annonacin) across plant tissues'
        - source_id: pmc-cap-dose
          relation: qualifies
          locator: 'Cumulative Annonaceae fruit/tea exposure and neurotoxicity risk'
---
# Cherimoya (*Annona cherimola* Mill.)

Cherimoya (*Annona cherimola* Mill.) is the cool-climate member of the cultivated *Annona* complex — a semi-deciduous, spreading Andean highland tree grown for custard-textured, aromatic white flesh containing up to 29% soluble carbohydrates and high potassium.[^grin-cherimola][^pmc-mex-annona] In commercial horticulture it anchors coastal cool-subtropical belts such as southern Spain (~3,000 to 3,600 ha) and coastal California rather than humid equatorial lowlands.[^pmc-cherimoya-diversity][^ucanr-cherimoya]

<a id="cherimoya-taxonomy-origin"></a>
Native diversity centers in inter-Andean valleys of southern Ecuador and northern Peru between **1,200 and 2,500 m** elevation, where outcrossing populations evolved distinct regional landraces such as Peruvian `'Cumbe'`.[^grin-cherimola][^pmc-cherimoya-diversity] Compared with strictly tropical lowland [soursop](soursop.md) (*A. muricata*) and warm dry-tropical [sugar apple](sugar-apple.md) (*A. squamosa*), cherimoya needs gentle spring warmth paired with cool winters and moderate coastal humidity.[^ucanr-cherimoya][^icraf-cherimola]

<a id="cherimoya-chill-heat-separation"></a>
## Climate Separation Within *Annona*

Whereas soursop suffers chilling decline below roughly 10 to 15 °C and sugar apple thrives in hot dry lowland savannas, cherimoya drops blossoms, fails pollen germination, and develops misshapen or sun-scalded fruit when hot dry winds push temperatures excessively high during bloom.[^ucanr-cherimoya][^icraf-cherimola] Conversely, mature trees withstand brief frosts near **-3 °C (26 °F)** — similar to lemons — and coastal California guidance cites roughly **50 to 100 winter chill hours** (0 to 7 °C) before spring budbreak.[^ucanr-cherimoya][^icraf-cherimola]

## Quick Reference

| Aspect | Practical Standard | Source Anchor |
| :--- | :--- | :--- |
| **Material** | *Annona cherimola* Mill. grafted cultivars (`'Bays'`, `'Booth'`, `'El Bumpo'`, `'Pierce'`, `'White'`, `'Fino de Jete'`, `'Cumbe'`) | [^grin-cherimola][^ucanr-cherimoya][^pmc-cherimoya-diversity] |
| **Site / Soil / pH** | Coastal subtropical or 1,200–2,500 m frost-free highland; fast-draining sandy loam or decomposed granite; pH 6.5–7.6 optimal (5.0–8.0 tolerated) | [^icraf-cherimola][^ucanr-cherimoya] |
| **Planting / Spacing / Propagules** | Grafted nursery stock (3.5–5 yr to bear); standard 6.1–7.6 m (20–25 ft), tighter 3.6–4.5 m under annual canopy heading | [^ucanr-cherimoya][^icraf-cherimola] |
| **Care / Pruning / Pollination** | Open vase on 2 scaffolds (~60°); spring leaf-drop heading cut; morning brush pollination using refrigerated overnight male pollen where beetles are scarce | [^ucanr-cherimoya][^pmc-cherimoya-progamic] |
| **Diagnostics / Investigate** | **Lopsided bumpy fruit**: incomplete unilateral carpel pollination. **Sudden scorch/wilting**: *Armillaria* or *Verticillium* root rot. **Exit holes / mummies**: *Bephrata* seed borer | [^ucanr-cherimoya][^icraf-cherimola] |
| **Harvest & Postharvest** | Pick firm, plump pale-green fruit (avoid early GA₃ cracking); soften 3–4 d at ~20 °C; store unripe above 8–10 °C (never <=7 °C) | [^ucanr-cherimoya][^morton-cherimoya][^pmc-cherimoya-chilling] |
| **Safety / Toxins / Lookalikes** | Discard bitter black seeds unchewed (emetic alkaloids, annonacin, bullatacin); crushed seed sap risks severe eye damage/blindness; avoid leaf teas | [^icraf-cherimola][^ucanr-cherimoya][^pmc-mex-annona][^pmc-cap-dose] |
| **Sources / Gaps** | Needs local cultivar bloom-synchrony & beetle-density logs; regional chilling-injury curve between 7 and 10 °C varies by cultivar | [Research notes](../sources/cherimoya-research.md) |

## Cultivation & Workflow

<a id="cherimoya-soil-ph-drainage"></a>
Root oxygenation overrides fertility: heavy wet clay or old *Verticillium*-infested solanaceous ground quickly kills establishing trees, while sand-trial work identifies calcium as an early limiting nutrient alongside zinc/magnesium in leached coastal profiles.[^icraf-cherimola][^ucanr-cherimoya] Follow [Establish and Prune Cherimoya](../procedures/establish-cherimoya.md) for planting, winter irrigation dormancy, and scaffold training.

<a id="cherimoya-protogyny-hand-pollination"></a>
Because cherimoya flowers exhibit **protogynous dichogamy** — opening Day 1 in a receptive female stage roughly **30 hours** before anthers shed pollen tetrads late on Day 2 — single-cultivar backyard trees rarely set well without sap/rove beetles (*Staphylinidae* / *Nitidulidae*) or manual pollen transfer.[^pmc-cherimoya-progamic][^ucanr-cherimoya] Follow [Hand-Pollinate Cherimoya Flowers](../procedures/pollinate-cherimoya.md) for anther harvest, overnight chilling, and morning brush technique.

<a id="cherimoya-chilling-storage-floor"></a>
Do not wait for tree-softening: harvest full-grown firm fruit as skin pales light green or yellowish-tan, ripen 3 to 4 days at ambient room temperature, and refrigerate only after softening or hold unripe fruit at **8 to 15 °C** (keeping strictly at or above **10 °C / 50 °F** on cold-sensitive cultivars to prevent chilling peel browning and ion leakage seen at 7 °C).[^ucanr-cherimoya][^morton-cherimoya][^pmc-cherimoya-chilling] Follow [Harvest and Ripen Cherimoya](../procedures/harvest-cherimoya.md) for maturity cues and cold-chain handling.

<a id="cherimoya-seed-and-acetogenin-safety"></a>
## Safety: Seeds, Eye Contact, and Acetogenins

Treat seeds, bark, and leaves as non-edible toxic plant fractions: crushed cherimoya seeds have been documented to cause painful inflammation and blindness on eye contact and violent emesis/catharsis upon ingestion due to alkaloids and resinous toxins.[^icraf-cherimola][^ucanr-cherimoya] Modern phytochemical assays also confirm mitochondrial complex-I inhibitor acetogenins (**annonacin** and **bullatacin**) across *A. cherimola* seeds, leaves, bark, and trace fruit pulp, reinforcing strict seed removal before blending smoothies/purees and avoiding concentrated Annonaceae leaf teas or chronic high-dose exposure.[^pmc-mex-annona][^pmc-cap-dose]

## Linked Resources

- [Establish and Prune Cherimoya](../procedures/establish-cherimoya.md)
- [Hand-Pollinate Cherimoya Flowers](../procedures/pollinate-cherimoya.md)
- [Harvest and Ripen Cherimoya](../procedures/harvest-cherimoya.md)
- [Cherimoya Research Notes](../sources/cherimoya-research.md)

## References

[^grin-cherimola]: USDA-ARS GRIN-Global Taxonomy — *Annona cherimola* Mill. (https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3479)
[^ucanr-cherimoya]: UC ANR Cooperative Extension Ventura County — Cherimoya (https://ucanr.edu/county/cooperative-extension-ventura-county/cherimoya)
[^icraf-cherimola]: ICRAF Agroforestree Database 4.0 — *Annona cherimola* (https://apps.worldagroforestry.org/treedb2/AFTPDFS/Annona_cherimola.PDF)
[^morton-cherimoya]: Morton (1987), *Fruits of Warm Climates* — Cherimoya (https://hort.purdue.edu/newcrop/morton/cherimoya.html)
[^pmc-cherimoya-progamic]: Lora et al. (2010), *Annals of Botany* — Progamic phase kinetics in *Annona cherimola* (https://pmc.ncbi.nlm.nih.gov/articles/PMC2814751/)
[^pmc-cherimoya-diversity]: van Zonneveld et al. (2012), *PLoS ONE* — Diversity and Andean origin of cherimoya (https://pmc.ncbi.nlm.nih.gov/articles/PMC3253804/)
[^pmc-cherimoya-chilling]: Medina-Santamarina et al. (2023), *Frontiers in Plant Science* — Chilling injury and CA storage of cherimoya (https://pmc.ncbi.nlm.nih.gov/articles/PMC9960509/)
[^pmc-mex-annona]: Hernández Fuentes et al. (2022), *Plants* — Mexican *Annona* agronomy and acetogenins (https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/)
[^pmc-cap-dose]: Cleret de Langavant et al. (2022), *Movement Disorders* — Annonaceae exposure and atypical parkinsonism (https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/)

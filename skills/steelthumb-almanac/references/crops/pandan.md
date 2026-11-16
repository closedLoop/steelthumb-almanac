---
type: Crop
title: Pandan
description: Sterile, vegetatively propagated tropical aromatic screwpine (Pandanus amaryllifolius) prized for 2-acetyl-1-pyrroline rice-scented leaves under partial shade; cut outer blades while guarding hands against sharp leaf margins.
status: draft
sources:
- id: grin-pandan
  title: 'USDA ARS GRIN-Global Taxon: Pandanus amaryllifolius Roxb.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=26399
- id: prosea-pandan
  title: 'PROSEA / Pl@ntUse Monograph: Pandanus amaryllifolius Roxb.'
  resource: https://plantuse.plantnet.org/en/Pandanus_amaryllifolius_(PROSEA)
- id: nparks-ffw-pandan
  title: 'NParks Flora & Fauna Web: Pandanus amaryllifolius Roxb.'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/2/2299
- id: nparks-gsg-pandan
  title: 'NParks GardeningSG: Growing and Caring for Pandan'
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/pandan/
- id: pmc-pandan-intercrop
  title: 'Zhang et al. (2023), Effects of Hevea brasiliensis Intercropping on Pandanus amaryllifolius Volatiles (PMC9957087)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9957087/
- id: epmc-pandan-leafpos
  title: 'Leaf-position volatile organic compound changes in Pandanus amaryllifolius (PMC11741041 EPMC XML)'
  resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11741041/fullTextXML
- id: pmc-pandan-thermal
  title: 'Liu et al. (2025), Temperature Effects on Pandan Leaf Aroma and Composition (PMC12721051)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12721051/
- id: biorxiv-pandan-shade
  title: 'Genome assembly and shading regulation of leaf aroma in Pandanus amaryllifolius (bioRxiv preprint)'
  resource: https://www.biorxiv.org/content/10.64898/2026.03.12.711272v1.full
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pandan-sterile-vegetative-propagation
    kind: recommendation
    statement: Propagate fragrant pandan exclusively by dividing rooted basal rhizome/stem offsets (suckers) or obliquely inserting nodal stem cuttings into moist sandy or loamy medium, because female inflorescences, fruit, and viable seed are unknown in cultivation.
    evidence:
    - source_id: nparks-ffw-pandan
      relation: supports
      locator: Zero fruit/seed and sucker/stem-cutting propagation
    - source_id: prosea-pandan
      relation: supports
      locator: Ancient sterile cultigen; suckers or oblique stem cuttings in sandy medium
    - source_id: pmc-pandan-thermal
      relation: supports
      locator: Commercial cultivation relies on stem cuttings
  - id: pandan-two-growth-phases
    kind: descriptive
    statement: Continued leaf cutting maintains a compact 1–1.6 m shrub form (leaves 25–75 cm × 2–5 cm) that suppresses aerial woody trunking, whereas abandoned unharvested stands slowly transition into a 2–4.5 m prop-root tree form bearing 150–220 cm × 7–9 cm blades; stems persist productively for over 10 years in tropical stands.
    quantity:
      property: harvested compact shrub height
      min: 1
      max: 1.6
      unit: m
    evidence:
    - source_id: prosea-pandan
      relation: supports
      locator: Small growth form 1–1.6 m vs large unharvested prop-root form 2–4.5 m
    - source_id: nparks-ffw-pandan
      relation: supports
      locator: Habit notes keeping shrub compact by harvest
    - source_id: biorxiv-pandan-shade
      relation: supports
      locator: Multi-year harvesting period exceeding 10 years
  - id: pandan-shade-moisture-soil
    kind: recommendation
    statement: Grow pandan in semi-shade (<4 hours direct sun or 6–8 hours bright indirect light; ~30–60% canopy shade) in moisture-retentive fertile loamy soil (Hainan field trial pH 6.0, 22 °C mean annual temperature, 2100–2200 mm rainfall), watering abundantly because drought stunts clumps while tolerant wet soils or waterlogged clay margins are well tolerated; outdoors space plants around 50 cm apart, or give potted plants at least 10 cm soil depth.
    quantity:
      property: outdoor experimental field spacing
      value: 50
      unit: cm
    applicability:
      conditions: Tropical lowland/monsoon conditions and Singapore/Hainan trials; indoor wintered pots outside the tropics must avoid frost and chilling drafts.
    evidence:
    - source_id: nparks-gsg-pandan
      relation: supports
      locator: Semi-shade (<4 h direct / 6–8 h indirect), >=10 cm container soil depth, waterlogging tolerance, drought stunting
    - source_id: pmc-pandan-intercrop
      relation: supports
      locator: Hainan pH 6.0, 22 °C, 50 cm spacing, and rubber-canopy intercropping enhancing pyrroles/2AP
    - source_id: biorxiv-pandan-shade
      relation: qualifies
      locator: Pre-peer-review synthesis citing low light saturation (550–600 µmol/m²/s) and 30–60% shade optimal vs heavy shade quality drop
  - id: pandan-diagnostics-rootbound-pests
    kind: recommendation
    statement: 'When sap-sucking pests (aphids, spider mites, whiteflies, or Pandanus mealybug Laminococcus pandani) cluster in leaf axils or blades turn dull and crowded, check beneath the rootball for a severely root-bound pot before relying solely on sprays: prune heavily infested outer foliage as a short-term fix and repot or divide the clump into fresh loamy mix for long-term recovery.'
    evidence:
    - source_id: nparks-gsg-pandan
      relation: supports
      locator: Pests as indicator of root-bound pot stress; short-term pruning vs long-term repotting
    - source_id: nparks-ffw-pandan
      relation: supports
      locator: Pandanus mealybug (Laminococcus pandani) and chewing-insect susceptibility
  - id: pandan-harvest-position-and-frequency
    kind: recommendation
    statement: Begin harvesting outer lower leaves 6–10 months after planting (targeting blades >40 cm at leaf positions L4–L25 rather than the topmost central L1–L3 whorl), cutting cleanly at the base while always preserving at least the central 3–4 apical leaves intact so the shoot keeps generating new foliage for continuous cut-and-come-again harvest.
    quantity:
      property: months after planting to initial leaf harvest
      min: 6
      max: 10
      unit: months
    applicability:
      conditions: PROSEA cites ~6 months to first cut in warm equatorial conditions, whereas Hainan field harvests start around 10 months; commercial plantations yield roughly 6 t/ha/yr under twice-weekly cutting.
    evidence:
    - source_id: prosea-pandan
      relation: supports
      locator: ~6 months to harvest, keeping top 3–4 crown leaves, ~6 t/ha/yr intercrop yield
    - source_id: nparks-gsg-pandan
      relation: supports
      locator: Cut-and-come-again outer bottom leaves while leaving center shoot intact
    - source_id: epmc-pandan-leafpos
      relation: supports
      locator: L1–L3 highest 2AP vs balanced commercial L4–L25 (>40 cm) window and 10-month field cycle
  - id: pandan-postharvest-and-culinary-prep
    kind: descriptive
    statement: Pandan leaves derive their sweet glutinous-rice vanilla aroma chiefly from 2-acetyl-1-pyrroline (2AP, over tenfold higher than in aromatic rice); because leaf fibers are tough, knot whole blades in simmering dishes and discard before serving or blend and strain green chlorophyll/aroma juice, and keep harvested leaves cool and shaded because excessive heat drives enzymatic browning and 2AP volatile loss.
    evidence:
    - source_id: nparks-ffw-pandan
      relation: supports
      locator: 2AP aroma, tying/discarding whole leaves, and cold-blended juice extraction
    - source_id: pmc-pandan-thermal
      relation: supports
      locator: High thermal treatment degrades 2AP and causes browning
    - source_id: prosea-pandan
      relation: supports
      locator: Culinary rice/dessert flavoring, chlorophyll coloring, and 2AP ~10% of trace volatile oil
  - id: pandan-leaf-edge-handling-safety
    kind: recommendation
    statement: Wear gardening gloves and long sleeves when reaching inside dense clumps to cut older outer pandan leaves or divide suckers, because mature leaf margins can be sharp and skin-irritating and bear fine apical prickles (<1 mm) that slice bare forearms.
    evidence:
    - source_id: nparks-gsg-pandan
      relation: supports
      locator: Sharp irritating older leaf edges; wear gloves and sleeves
    - source_id: prosea-pandan
      relation: supports
      locator: Minute <1 mm antrorse prickles near leaf apex
---
Pandan (*Pandanus amaryllifolius* Roxb.; Pandanaceae) is a tropical, strictly clonal herbaceous screwpine grown across Southeast Asia—probably domesticated in the Maluku Islands[^grin-pandan][^prosea-pandan]—for its W-pleated blades scented with **2-acetyl-1-pyrroline (2AP)**, the "Oriental Vanilla" aroma of jasmine rice and Southeast Asian sweets.[^nparks-ffw-pandan][^epmc-pandan-leafpos] **Because female flowers, fruits, and seeds are unknown in cultivation, all propagation relies vegetatively on dividing basal suckers or rooting nodal stem cuttings.**<a id="pandan-sterile-vegetative-propagation"></a>[^nparks-ffw-pandan][^prosea-pandan][^pmc-pandan-thermal]

| Aspect | Practical Pandan Summary | Go Deeper / Next Action |
|---|---|---|
| **Material & Growth Habit** | Propagate solely from rooted basal offsets or woody nodal stem cuttings. Regular cutting holds plants as compact **1–1.6 m** clumps (blades **25–75 × 2–5 cm**), whereas abandoned clumps bolt into **2–4.5 m** prop-root trunks (leaves 150–220 cm); stands produce **>10 years**.<a id="pandan-two-growth-phases"></a>[^prosea-pandan][^nparks-ffw-pandan][^biorxiv-pandan-shade] | [Establishment & Propagation SOP](../procedures/establish-pandan.md#divide-suckers-and-root-stem-cuttings) |
| **Site, Climate & Soil/pH** | Semi-shade (**<4 hr direct sun** or **6–8 hr indirect**; ~**30–60% shade** boosts 2AP vs. excessive sun/deep shade). Tropical warm-humid climate (Hainan trial **22 °C** mean, 2100–2200 mm rain, **pH 6.0** fertile moist loam). Tolerates wet soils/waterlogged clay; drought stunts growth. Space beds **~50 cm** apart or pot in **>=10 cm** soil depth (hard-prune ground clumps so they do not smother neighbors).<a id="pandan-shade-moisture-soil"></a>[^nparks-gsg-pandan][^pmc-pandan-intercrop][^biorxiv-pandan-shade] | [Establishment & Shade Setup](../procedures/establish-pandan.md#plant-in-partial-shade-and-moist-loam) |
| **Care & Propagation Renewal** | Keep potting soil evenly moist (rainwater or filtered water if mineral deposits appear), fertilize during active tropical/summer flush, and cut back overly leggy stems or divide congested clumps into fresh pots/beds to trigger young leafy side shoots.[^nparks-gsg-pandan][^prosea-pandan] | Harvest outer blades regularly to prevent large prop-root bolting[^prosea-pandan] |
| **Diagnostics & Investigate** | **If aphids, whiteflies, spider mites, or *Laminococcus pandani* mealybugs colonize leaf bases:** unpot or probe the root zone to check whether the plant is **root-bound** before relying solely on sprays—prune heavily infested outer leaves short-term, then up-pot/divide into fresh aerated loam long-term.<a id="pandan-diagnostics-rootbound-pests"></a>[^nparks-gsg-pandan][^nparks-ffw-pandan] **If leaf tips brown/stunt in pots:** check whether drought occurred between waterings.[^nparks-gsg-pandan] | Always inspect the central crown shoot for vigor before cutting outer blades[^nparks-gsg-pandan] |
| **Harvest & Postharvest** | Start cutting outer lower leaves **6–10 months** post-planting (**>40 cm**, mid-canopy **L4–L25** blades), leaving **at least 3–4 top central leaves** intact.<a id="pandan-harvest-position-and-frequency"></a>[^prosea-pandan][^nparks-gsg-pandan][^epmc-pandan-leafpos] Blades are fibrous—tie knots to infuse rice/curries and discard, or blend fresh with cool water and strain juice; avoid high-heat drying which degrades 2AP and browns pigment.<a id="pandan-postharvest-and-culinary-prep"></a>[^nparks-ffw-pandan][^pmc-pandan-thermal][^prosea-pandan] | [Harvest & Leaf-Cut SOP](../procedures/harvest-pandan.md#cut-outer-leaves-preserving-crown) |
| **Safety (Leaf Margins)** | **Handling caution:** Wear thick gardening gloves and long sleeves when harvesting older leaves or dividing offsets—aged blade edges become sharp/skin-irritating and bear fine apical prickles (`<1 mm`) that cut forearms inside dense clumps.<a id="pandan-leaf-edge-handling-safety"></a>[^nparks-gsg-pandan][^prosea-pandan] | [Safety & PPE Checklist](../procedures/harvest-pandan.md#guard-arms-and-preserve-2ap-aroma) |
| **Sources & Known Gaps** | *Gaps:* Controlled chilling-injury and lethal-frost temperature thresholds (`<10 °C` vs. `0 °C`) -> sets winter indoor bring-in triggers outside the tropics -> growth-chamber cold trial on clonal suckers; quantitative pot-fertilizer N:P:K trials tying phosphorus nutrition to 2AP -> informs organic/soluble pot feeding -> controlled P-rate assay; validated postharvest chilled shelf life (days) -> prevents kitchen waste -> cold-storage 2AP decay study. | [Source & Gap Dossier](../sources/pandan-research.md) |

## Light, Shade, and Harvest-Position Aroma Trade-offs

Unusual among culinary herbs, pandan reaches photosynthetic light saturation at only **550–600 µmol/(m²·s)** (`biorxiv-pandan-shade`, pre-peer-review preprint), so intense exposed sun bleaches foliage whereas heavy understory intercropping under tree canopies (e.g., *Hevea* rubber in Hainan or Singapore `<4 h direct` semi-shade) boosts relative 2AP pyrrole volatiles and soil phosphorus availability without scorching.[^nparks-gsg-pandan][^pmc-pandan-intercrop][^biorxiv-pandan-shade] At harvest, chemical profiling shows **2AP concentrates highest in topmost L1–L3 blades**, declines gradually with leaf age while squalene increases, and balances cleanly across **L4–L25** (`>40 cm` length)—making selective removal of mature outer-lower blades (`L4–L25`) both horticulturally regenerative (preserving top 3–4 leaves) and chemically sound.[^epmc-pandan-leafpos][^prosea-pandan][^nparks-gsg-pandan]

---
[^grin-pandan]: USDA ARS GRIN-Global. Taxon: *Pandanus amaryllifolius* Roxb. https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=26399
[^prosea-pandan]: Setyowati, F. M. & Siemonsma, J. S. *Pandanus amaryllifolius* (PROSEA). Pl@ntUse. https://plantuse.plantnet.org/en/Pandanus_amaryllifolius_(PROSEA)
[^nparks-ffw-pandan]: Singapore National Parks Board (NParks). Flora & Fauna Web: *Pandanus amaryllifolius* Roxb. https://www.nparks.gov.sg/florafaunaweb/flora/2/2/2299
[^nparks-gsg-pandan]: Singapore National Parks Board (NParks) GardeningSG. Pandan. https://gardeningsg.nparks.gov.sg/gardening-resource-library/pandan/
[^pmc-pandan-intercrop]: Zhang, A. et al. (2023). Effects of *Hevea brasiliensis* Intercropping on the Volatiles of *Pandanus amaryllifolius* Leaves. (PMC9957087). https://pmc.ncbi.nlm.nih.gov/articles/PMC9957087/
[^epmc-pandan-leafpos]: Changes in key volatile components associated with leaf quality of *Pandanus amaryllifolius* Roxb. alongside growth duration (PMC11741041 EPMC REST fullTextXML). https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11741041/fullTextXML
[^pmc-pandan-thermal]: Liu et al. (2025). Temperature treatments and metabolomic/structural changes in *Pandanus amaryllifolius* leaf powder. (PMC12721051). https://pmc.ncbi.nlm.nih.gov/articles/PMC12721051/
[^biorxiv-pandan-shade]: Preprint: Telomere-to-telomere genome assembly and shading-mediated regulation of leaf aroma in *Pandanus amaryllifolius* (pre-peer-review). https://www.biorxiv.org/content/10.64898/2026.03.12.711272v1.full

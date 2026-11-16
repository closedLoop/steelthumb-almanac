---
type: Crop
title: Hardy Kiwi (Actinidia arguta)
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: hk-taxonomy-scope
      kind: descriptive
      statement: >-
        Hardy kiwi (Actinidia arguta, also sold as kiwiberry, baby kiwi, or tara vine)
        is a vigorous deciduous twining woody vine native to East Asia that produces
        smooth, hairless edible-skinned berries typically 5 to 14 g each.
      evidence:
        - source_id: usda-grin-arguta
          relation: supports
        - source_id: osu-pnw507
          relation: supports
        - source_id: kabaluk-1997
          relation: supports
    - id: hk-cold-spring-paradox
      kind: descriptive
      statement: >-
        Although dormant A. arguta vines withstand midwinter temperatures of -23 to -32 C
        (-10 to -25 F, and up to -30 F in cold-continental selections), their low chilling
        requirement triggers early late-winter budbreak, and young shoots and flower buds
        are killed in roughly 30 minutes at or below -1 C (30 F).
      quantity:
        property: midwinter_hardiness_temperature
        unit: degC
        min: -32
        max: -23
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: umn-kiwiberry
          relation: supports
        - source_id: cornell-hardy-kiwi
          relation: qualifies
          note: Cornell reports winter survival down to -30 F for hardy selections.
    - id: hk-trellis-load
      kind: recommendation
      statement: >-
        Support mature hardy kiwi vines on heavy-duty T-bar or overhead pergola trellises
        built with 10 to 15 cm (4 to 6 in) treated wood posts, braced end assemblies, and
        12-gauge high-tensile wire rated for perennial woody vine weight and high fruit loads.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: umn-kiwiberry
          relation: supports
    - id: hk-dioecious-issai
      kind: descriptive
      statement: >-
        Most A. arguta cultivars are functionally dioecious and require 1 male pollinizer per
        6 to 10 female vines (with Wisconsin extension citing 1:4 and Oregon/Minnesota recommending
        1:6 to 1:8), whereas the self-fertile cultivar 'Issai' sets fruit alone but is less
        vigorous, less cold hardy (-18 to -23 C / 0 to -10 F), ripens unevenly within clusters,
        and yields larger fruit when cross-pollinated.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: umn-kiwiberry
          relation: supports
        - source_id: uw-kiwifruit
          relation: qualifies
          note: Wisconsin recommends up to 1 male per 4 females to maximize pollination overlap.
    - id: hk-cultivar-ananasnaya-split
      kind: descriptive
      statement: >-
        The commercial Oregon hardy kiwi cultivar 'Ananasnaya' ('Anna') belongs to A. arguta,
        whereas the Russian cultivar sold under the same name is Actinidia kolomikta; nurseries
        and growers must verify species identity before assuming identical hardiness or pollination
        compatibility.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: kabaluk-1997
          relation: qualifies
    - id: hk-drainage-salinity-sensitivity
      kind: recommendation
      statement: >-
        Plant A. arguta in deep, well-drained soil (optimal pH 5.5 to 6.0 in maritime Oregon,
        tolerating pH 5.5 to 7.5 in Minnesota, but performing poorly above pH 7.2); avoid
        standing water exceeding 3 days and avoid potassium chloride (KCl) fertilizers because
        roots are highly susceptible to Phytophthora waterlogging and chloride toxicity.
      quantity:
        property: soil_ph_range
        unit: pH
        min: 5.5
        max: 6.0
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: umn-kiwiberry
          relation: qualifies
          note: Minnesota home-garden guidance tolerates soil pH up to 7.5, whereas PNW 507 observes poor vigor above pH 7.2.
sources:
  - id: osu-pnw507
    title: 'Growing Kiwifruit (PNW 507)'
    resource: 'https://ir.library.oregonstate.edu/downloads/0p096724p'
  - id: umn-kiwiberry
    title: 'Growing kiwiberry in the home garden — University of Minnesota Extension'
    resource: 'https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/kiwiberry'
  - id: cornell-hardy-kiwi
    title: 'Hardy Kiwi (Actinidia arguta) Crop Fact Sheet — Cornell Cooperative Extension'
    resource: 'http://hwwff.cce.cornell.edu/content/crop-fact-sheets/hardy-kiwi.pdf'
  - id: uw-kiwifruit
    title: 'Kiwifruit, Actinidia spp. — University of Wisconsin-Madison Horticulture'
    resource: 'https://hort.extension.wisc.edu/articles/kiwifruit-actinidia-spp/'
  - id: psu-hardy-kiwi
    title: 'Hardy Kiwi for Hearty Climes — Penn State Extension'
    resource: 'https://extension.psu.edu/programs/master-gardener/counties/adams/news/hardy-kiwi-for-hearty-climes'
  - id: kabaluk-1997
    title: 'Actinidia arguta — Characteristics Relevant to Commercial Production (Fruit Varieties Journal 51:117-122)'
    resource: 'https://journal.americanpomological.org/index.php/jofaps/article/download/2252/2256'
  - id: usda-grin-arguta
    title: 'GRIN-Global Taxon Profile: Actinidia arguta'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1389'
---

<a id="hk-taxonomy-scope"></a>Hardy kiwi (*Actinidia arguta*, commonly marketed as kiwiberry, baby kiwi, cocktail kiwi, or tara vine) is a vigorous, deciduous twining woody vine native to East Asia that yields grape-sized, smooth, hairless berries consumed whole without peeling.[^usda-grin-arguta][^osu-pnw507][^kabaluk-1997] Unlike the subtropical [fuzzy kiwi](./fuzzy-kiwi.md) (*A. deliciosa* / *A. chinensis*), <a id="hk-cold-spring-paradox"></a>dormant *A. arguta* vines tolerate severe midwinter cold from -23 to -32 °C (-10 to -25 °F, with cold-hardy selections surviving -30 °F), yet their low chilling requirement promotes early budbreak in warm late-winter weather, leaving young green shoots and flower buds vulnerable to total kill within roughly 30 minutes at or below -1 °C (30 °F).[^osu-pnw507][^umn-kiwiberry][^cornell-hardy-kiwi]

<a id="hk-trellis-load"></a>Mature hardy kiwi vines develop heavy woody trunks and dense canopies that will collapse light garden fencing; commercial and backyard growers must build heavy-duty T-bar trellises or stout pergolas using 10 to 15 cm (4 to 6 in) treated wood posts, deeply anchored end braces, and 12-gauge high-tensile galvanized wire.[^osu-pnw507][^umn-kiwiberry] <a id="hk-dioecious-issai"></a>Most cultivars are dioecious and require planting 1 staminate (male) pollinizer per 6 to 8 pistillate (female) vines (with Wisconsin extension recommending up to 1:4 and Oregon up to 1:8–10); the self-fertile cultivar `'Issai'` sets fruit alone, but exhibits weaker vigor, lower winter hardiness (0 to -10 °F / -18 to -23 °C), uneven ripening within clusters, and smaller berry size unless cross-pollinated.[^osu-pnw507][^umn-kiwiberry][^uw-kiwifruit] <a id="hk-cultivar-ananasnaya-split"></a>Confirm nursery species labeling carefully: the productive Oregon cultivar `'Ananasnaya'` ('Anna') is *A. arguta*, whereas the Russian cultivar bearing the same name is *Actinidia kolomikta*.[^osu-pnw507][^kabaluk-1997]

<a id="hk-drainage-salinity-sensitivity"></a>Site selection requires deep, well-drained soil (optimal pH 5.5 to 6.0 in Oregon; 5.5 to 7.5 tolerated in Minnesota, though growth declines above pH 7.2) free of standing water, because waterlogging for more than 3 days kills roots and invites *Phytophthora* crown rot, and chloride-containing fertilizers (such as potassium chloride) burn sensitive foliage.[^osu-pnw507][^umn-kiwiberry][^psu-hardy-kiwi]

## Lifecycle procedures

- [Establish and trellis hardy kiwi](../procedures/establish-hardy-kiwi.md): site preparation, 1 ft raised-bed drainage on heavy soils, industrial T-bar vs pergola specs, dioecious layout, and 1–3 year trunk training.
- [Prune hardy kiwi](../procedures/prune-hardy-kiwi.md): dormant winter/autumn timing before sap bleed, 70% wood removal, 8–12 bud lateral heading, male post-bloom pruning, and summer shoot control.
- [Harvest and store hardy kiwi](../procedures/harvest-hardy-kiwi.md): Brix harvest windows (firm vs vine-ripe), stem picking, and cold clamshell storage limits.
- [Hardy kiwi research synthesis](../sources/hardy-kiwi-research.md): primary extension and trial references and knowledge gaps.

## Quick reference

| Dimension | Practical summary |
| --- | --- |
| Material & cultivars | Vigorous *A. arguta* dioecious females (`'Ananasnaya'`, `'Geneva'`, `'Dumbarton Oaks'`, `'Ken's Red'`, `'Michigan State'`) + male pollinizers (`'Meader'`, `'74-75'`), or less hardy self-fertile `'Issai'`. Separate *A. arguta* `'Ananasnaya'` from *A. kolomikta* `'Ananasnaya'`.[^osu-pnw507][^kabaluk-1997] |
| Site, soil & pH | Full sun to light shade in northern cold-sink-free slopes (north/east aspects reduce early budbreak risk); well-drained loam, pH 5.5–6.0 optimal (pH 5.5–7.5 tolerated in MN, poor >7.2); mound into 1 ft high raised beds where drainage is slow; keep clear of black walnut (*Juglans nigra*) root zones.[^osu-pnw507][^umn-kiwiberry][^cornell-hardy-kiwi] |
| Planting & layout | Plant dormant container or bareroot vines after hard freezes, spacing 10–15 ft in-row and ~15 ft between rows; interplant 1 male per 6–8 females within 30–50 ft (up to 1:4 in short rows); provide 3–4 honeybee hives/acre at >=10% female bloom where commercial yield is desired.[^osu-pnw507][^umn-kiwiberry][^uw-kiwifruit] |
| Trellis & training | Heavy-duty T-bar (4–6 in treated posts 8–9 ft long sunk 2–3 ft, 6 ft high, 5–6 ft 2×6 cross-arm, 3–5 12-gauge high-tensile wires, braced end posts) or 6 ft pergola. Train single straight trunk to center wire, then bilateral permanent cordons; tie and protect young trunks with wraps against sunscald/frost splitting.[^osu-pnw507][^cornell-hardy-kiwi][^psu-hardy-kiwi] |
| Pruning & summer control | Prune ~70% of prior growth in Dec–Jan (Pacific Northwest) or mid-to-late autumn after soil freezes (cold continental MN) to avoid heavy spring sap bleed. Leave 8–12 buds on fruiting laterals; renew *A. arguta* cordons every 3–4 years. Summer-prune suckers and cut vigorous shoots 4–6 leaves past last fruit; prune males mainly after bloom.[^osu-pnw507][^umn-kiwiberry] |
| Diagnostics & investigate | **Blackening shoot tips (~6 in) after bloom:** normal self-termination of shoots in *A. arguta*, NOT disease.[^osu-pnw507] **Leaf-edge scorching/blackening:** excess dry fertilizer burn or chloride salt injury (avoid KCl).[^osu-pnw507] **Sudden wilting/root rot:** >3 days standing water or *Phytophthora*.[^osu-pnw507] **Frayed bark/chewed young shoots:** cats attracted to *Actinidia* volatiles (cage young trunks) or spring frost damage at <=30 °F.[^umn-kiwiberry][^osu-pnw507] |
| Harvest & postharvest | Smooth skin eaten whole. Pick commercially firm at 8–14 °Brix (reaches 18–25 °Brix if vine-ripened soft in home gardens for peak flavor); refrigerate promptly in vented clamshells at 0–2 °C (32–35.5 °F), high RH for under 2 months.[^osu-pnw507][^kabaluk-1997][^umn-kiwiberry] |
| Safety & cautions | Avoid KCl/high-chloride inputs and concentrated root-zone fertilizer bands; protect shallow surface roots from cultivation; no cyanogenic or major foliar human toxicity reported in ripe berries, though cats damage young stems if unguarded.[^osu-pnw507][^umn-kiwiberry] |
| Sources & gaps | Strong extension coverage (OSU PNW 507, UMN, Cornell, UW, PSU) and BC trial data (Kabaluk et al. 1997). Key gaps: cultivar-specific chill-hour thresholds across *A. arguta* and standardized home-garden Brix harvest tables by cultivar.[^osu-pnw507][^kabaluk-1997] |

[^osu-pnw507]: Strike, B.C. (2005). Growing Kiwifruit (PNW 507). Oregon State University Extension. https://ir.library.oregonstate.edu/downloads/0p096724p
[^umn-kiwiberry]: University of Minnesota Extension. Growing kiwiberry in the home garden. https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/kiwiberry
[^cornell-hardy-kiwi]: Cornell Cooperative Extension. Hardy Kiwi (Actinidia arguta) Crop Fact Sheet. http://hwwff.cce.cornell.edu/content/crop-fact-sheets/hardy-kiwi.pdf
[^uw-kiwifruit]: University of Wisconsin-Madison Horticulture Extension. Kiwifruit, Actinidia spp. https://hort.extension.wisc.edu/articles/kiwifruit-actinidia-spp/
[^psu-hardy-kiwi]: Penn State Extension. Hardy Kiwi for Hearty Climes. https://extension.psu.edu/programs/master-gardener/counties/adams/news/hardy-kiwi-for-hearty-climes
[^kabaluk-1997]: Kabaluk, J.T., Kempler, C., & Toivonen, P.M.A. (1997). Actinidia arguta — Characteristics Relevant to Commercial Production. Fruit Varieties Journal 51(2):117–122. https://journal.americanpomological.org/index.php/jofaps/article/download/2252/2256
[^usda-grin-arguta]: USDA-ARS GRIN-Global. Actinidia arguta Taxon Profile. https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1389

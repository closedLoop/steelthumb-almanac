---
type: Procedure
title: 'Establish and Trellis Hardy Kiwi (Actinidia arguta)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/hardy-kiwi.md
  claims:
    - id: est-hk-drainage-raised-bed
      kind: recommendation
      statement: >-
        On heavy or imperfectly drained soils, plant hardy kiwi vines on raised mounds
        or berms approximately 30 cm (1 ft) tall and 0.9 to 1.2 m (3 to 4 ft) wide because
        more than 3 days of standing water kills roots and promotes Phytophthora root rot.
      quantity:
        property: raised_bed_height
        unit: m
        value: 0.3
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: cornell-hardy-kiwi
          relation: supports
    - id: est-hk-tbar-specs
      kind: recommendation
      statement: >-
        Construct a sturdy T-bar trellis using 10 to 15 cm (4 to 6 in) pressure-treated wood
        posts 2.4 to 2.7 m (8 to 9 ft) long set 0.6 to 0.9 m (2 to 3 ft) deep and 4.6 to 6.1 m
        (15 to 20 ft) apart, topped at 1.8 m (6 ft) height with a braced 1.5 to 1.8 m (5 to 6 ft)
        cross-arm stringing 12-gauge high-tensile galvanized wire tensioned to braced 15 cm+
        angled end posts.
      quantity:
        property: trellis_height
        unit: m
        value: 1.8
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: kabaluk-1997
          relation: supports
          note: BC commercial trial used a 1.8 m high x 2.1 m wide 7-wire winged T-bar with 5.5 m post spacing.
    - id: est-hk-pergola-tradeoff
      kind: descriptive
      statement: >-
        Overhead pergolas (~1.8 m / 6 ft high with perpendicular wires spaced 0.3 to 0.9 m /
        1 to 3 ft apart) suit backyard shade structures and maximize canopy area, but require up to
        7 years to fill completely, reduce bee flight across rows compared to T-bars, and promote
        excessive shading and premature fruit softening if summer-pruned inadequately.
      evidence:
        - source_id: osu-pnw507
          relation: supports
    - id: est-hk-male-female-layout
      kind: recommendation
      statement: >-
        Interplant 1 male vine per 6 to 8 females (or 1:4 in short backyard rows) distributed evenly
        within 12 to 15 m (40 to 50 ft) of females so wind- and bee-borne pollen overlaps receptive
        female blooms; avoid relegating males solely to sheltered row ends.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: umn-kiwiberry
          relation: supports
        - source_id: uw-kiwifruit
          relation: qualifies
    - id: est-hk-trunk-cordon-training
      kind: recommendation
      statement: >-
        In years 1 to 2, select the strongest upright shoot tied loosely to a bamboo or steel
        stake to form a single straight trunk up to the center wire, pinch just above the wire
        to develop two permanent opposite bilateral cordons, wrap trunks against sunscald/frost
        splitting and hardware-cloth-guard young stems from cats, and keep plantings away from
        black walnut (Juglans nigra).
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: umn-kiwiberry
          relation: supports
        - source_id: psu-hardy-kiwi
          relation: supports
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
---

Establishing [hardy kiwi](../crops/hardy-kiwi.md) (*Actinidia arguta*) centers on permanent soil drainage, industrial-strength structural support, and synchronized dioecious pollination layout prior to planting.

## Site selection, frost avoidance, and soil preparation

1. **Choose frost-safe air drainage:** Select an elevated slope (ideally north- or east-facing in late-frost regions to delay spring budbreak) with free cold-air drainage, avoiding frost pockets; keep away from black walnut (*Juglans nigra*) root zones due to juglone sensitivity.[^osu-pnw507][^umn-kiwiberry]
2. **Test and adjust pH:** Target soil pH 5.5 to 6.0 (Minnesota gardens tolerate up to 7.5; vigor declines above pH 7.2).[^osu-pnw507][^umn-kiwiberry] Do not add potassium chloride (KCl) preplant amendments or high-chloride manures.[^osu-pnw507]
3. **Eliminate standing water:** <a id="est-hk-drainage-raised-bed"></a>Because more than 3 days of saturated root zone conditions kills *Actinidia* roots and invites *Phytophthora* root/crown rot, construct raised berms or beds ~30 cm (1 ft) tall by 0.9 to 1.2 m (3 to 4 ft) wide on heavy or imperfectly drained soils before installing trellis posts.[^osu-pnw507][^cornell-hardy-kiwi]

## Heavy-duty T-bar vs. pergola construction

<a id="est-hk-tbar-specs"></a>Build the trellis before or immediately at planting so vigorous woody vines never collapse temporary stakes:
- **Industrial T-bar (preferred for yield & bee access):** Set 10 to 15 cm (4 to 6 in) pressure-treated posts (2.4–2.7 m / 8–9 ft long) 0.6 to 0.9 m (2 to 3 ft) deep at 4.6 to 6.1 m (15 to 20 ft) in-row intervals, leaving ~1.8 m (6 ft) height above ground. Anchor heavier >=15 cm (6+ in) end posts at a 45° batter or with deadman tiebacks. Bolt braced 2×6 in treated wood cross-arms 1.5 to 1.8 m (5 to 6 ft) wide across post tops and string 3 to 5 lines of 12-gauge high-tensile galvanized wire tensioned with in-line strainers (British Columbia commercial trials used a 1.8 m high × 2.1 m wide 7-wire winged T-bar on 5.5 m post spacing).[^osu-pnw507][^kabaluk-1997]
- **Overhead pergola:** <a id="est-hk-pergola-tradeoff"></a>Supports a solid canopy ~1.8 m (6 ft) high on perpendicular wires spaced 0.3 to 0.9 m (1 to 3 ft) apart. Pergolas work well over patios, but take up to 7 years to fill completely, discourage honeybees from crossing between adjacent canopies compared with single-row T-bars, and easily overshade lower buds or cause premature fruit softening if summer pruning lapses.[^osu-pnw507]

## Planting, spacing, and dioecious male:female layout

1. **Spacing:** Plant container or dormant bareroot vines after hard spring freezes at 3.0 to 4.6 m (10 to 15 ft) apart in-row (2.75 m / 9 ft used in higher-density commercial BC trials) and 4.6 to 4.8 m (~15 ft) between rows, setting crowns at nursery soil depth without circling roots.[^osu-pnw507][^umn-kiwiberry][^kabaluk-1997][^cornell-hardy-kiwi]
2. **Male:female ratio and spatial distribution:** <a id="est-hk-male-female-layout"></a>Except for lower-vigor self-fertile `'Issai'`, interplant 1 male vine (e.g., `'Meader'` or `'74-75'`) for every 6 to 8 female vines (up to 1:4 in small home plots; OSU notes up to 1:8–10 in commercial blocks), spaced so no female is farther than 12 to 15 m (40 to 50 ft) from a matching-bloom male.[^osu-pnw507][^umn-kiwiberry][^uw-kiwifruit][^kabaluk-1997] Evenly scatter males throughout rows rather than tucking them on row edges; place 3 to 4 honeybee hives per acre once female vines reach >=10% bloom because nectarless flowers rely on high bee density.[^osu-pnw507]
3. **Frost and wind protection:** Install overhead micro-sprinklers or prepare frost covers if sited where February–March warming precedes freezing nights (<= -1 °C / 30 °F), and site windbreaks on exposed plains.[^osu-pnw507][^psu-hardy-kiwi]

## Years 1–3 trunk and bilateral cordon training

<a id="est-hk-trunk-cordon-training"></a>Train a clean permanent framework rather than letting shoots twine tightly around stakes or wires:
1. Drive a smooth metal or wood stake right beside each newly planted vine. Select the single most vigorous shoot (pinch or remove competing basal shoots) and tie it loosely up the stake without strangling as it grows—keep leaves and tendrils cleared off the lowest trunk.[^osu-pnw507]
2. Wrap young trunks with white corrugated wraps or tree guards over the first 2–3 winters to prevent southwest winter sunscald and freeze-splitting, and add welded hardware-cloth cylinders at ground level where cats chew tender stems and roots.[^osu-pnw507][^umn-kiwiberry][^psu-hardy-kiwi]
3. When the single trunk reaches the central wire (~1.8 m / 6 ft), pinch the tip just above the wire to force two opposing permanent horizontal leaders (bilateral cordons) trained along the center wire in opposite directions down the row, tying loosely to avoid girdling as trunks thicken.[^osu-pnw507]
4. In year 2 and 3 dormant seasons, cut back permanent cordons to pencil-thick healthy wood and allow lateral fruiting canes to grow outward over the outer T-bar wires at 20 to 30 cm (8 to 12 in) spacing.[^osu-pnw507]

## Fertilization and watering precautions during establishment

- Keep newly planted root zones uniformly moist with drip or micro-sprinklers without saturating clay subsoils, especially during shallow early rooting.[^osu-pnw507][^psu-hardy-kiwi]
- Scatter modest slow-release or split low-rate nitrogen in tiny widely broadcast circles during spring growth—never pile concentrated granular fertilizer near crowns or against shallow surface roots, which causes rapid root burn and leaf-edge necrosis.[^osu-pnw507]

[^osu-pnw507]: Strike, B.C. (2005). Growing Kiwifruit (PNW 507). Oregon State University Extension. https://ir.library.oregonstate.edu/downloads/0p096724p
[^umn-kiwiberry]: University of Minnesota Extension. Growing kiwiberry in the home garden. https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/kiwiberry
[^cornell-hardy-kiwi]: Cornell Cooperative Extension. Hardy Kiwi (Actinidia arguta) Crop Fact Sheet. http://hwwff.cce.cornell.edu/content/crop-fact-sheets/hardy-kiwi.pdf
[^uw-kiwifruit]: University of Wisconsin-Madison Horticulture Extension. Kiwifruit, Actinidia spp. https://hort.extension.wisc.edu/articles/kiwifruit-actinidia-spp/
[^psu-hardy-kiwi]: Penn State Extension. Hardy Kiwi for Hearty Climes. https://extension.psu.edu/programs/master-gardener/counties/adams/news/hardy-kiwi-for-hearty-climes
[^kabaluk-1997]: Kabaluk, J.T., Kempler, C., & Toivonen, P.M.A. (1997). Actinidia arguta — Characteristics Relevant to Commercial Production. Fruit Varieties Journal 51(2):117–122. https://journal.americanpomological.org/index.php/jofaps/article/download/2252/2256

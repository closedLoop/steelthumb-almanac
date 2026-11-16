---
type: Crop
title: 'Fuzzy Kiwi (Actinidia deliciosa and Actinidia chinensis)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: fk-taxonomy-species
      kind: descriptive
      statement: >-
        Commercial fuzzy and golden kiwifruit belong to the Actinidia chinensis complex:
        green-fleshed fuzzy kiwifruit (Actinidia deliciosa, such as 'Hayward') and
        smooth-to-soft-haired yellow-fleshed golden kiwifruit (Actinidia chinensis, such
        as 'AU Golden Dragon' and 'AU Gulf Coast Gold').
      evidence:
        - source_id: usda-grin-chinensis
          relation: supports
        - source_id: osu-pnw507
          relation: supports
        - source_id: auburn-kiwi-flyer
          relation: supports
    - id: fk-climate-chill-season
      kind: descriptive
      statement: >-
        Conventional A. deliciosa ('Hayward') requires 225 to 240 frost-free growing days,
        more than 950 winter chill hours, and tolerates dormant winter lows near -12 C (10 F),
        making it suited to mild-winter regions (USDA Zones 7b-9), whereas Auburn low-chill
        selections ('AU Fitzgerald', 'AU Golden Sunshine', 'AU Gulf Coast Gold') crop in
        700 to 800 chill hours across Zones 8-9; A. chinensis is generally less cold-hardy
        than 'Hayward'.
      quantity:
        property: frost_free_growing_days
        unit: day
        min: 225
        max: 240
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: auburn-kiwi-flyer
          relation: qualifies
          note: Auburn low-chill selections require ~700-800 chill hours vs >950 hours for 'Hayward'.
        - source_id: brantley-2016
          relation: supports
    - id: fk-dioecious-pollination
      kind: recommendation
      statement: >-
        Fuzzy and golden kiwifruit are predominantly dioecious and bear nectarless flowers;
        interplant 1 male pollinizer per 6 to 10 females with synchronized bloom (and supply
        3 to 4 honeybee hives per acre at 10% female bloom in commercial blocks), recognizing
        that although effective pollination lasts 4 to 6 days after anthesis, early pollination
        in days 1 to 3 maximizes seed count and fruit size.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: brantley-2016
          relation: supports
        - source_id: rhs-kiwi
          relation: qualifies
          note: Self-fertile 'Jenny' (RHS) and 'Blake' (OSU) set without males, but 'Blake' yields smaller 60-70 g fruit with inferior flavor.
    - id: fk-trellis-load
      kind: recommendation
      statement: >-
        Support mature fuzzy kiwi vines on engineered T-bar trellises (10-15 cm treated posts
        set 1.8 m high with 1.5-1.8 m cross-arms and 12-gauge high-tensile wire attached to
        braced end posts) or sturdy 1.8 m pergolas capable of carrying heavy perennial woody
        trunks and fruit loads without sagging.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: rhs-kiwi
          relation: supports
    - id: fk-drymatter-brix-harvest
      kind: recommendation
      statement: >-
        Harvest 'Hayward' fuzzy kiwifruit firm before autumn freezes once soluble solids reach
        at least 6.2 to 6.5 percent Brix (minimum 6.2% required to prevent cold-storage flesh
        breakdown) and California dry matter targets reach at least 15.1% (or 16.1% when ripe
        titratable acidity is >=1.2%), then ripen off-vine through starch-to-sugar conversion
        to 12 to 18 percent Brix.
      quantity:
        property: harvest_minimum_soluble_solids
        unit: Brix
        min: 6.2
        max: 6.5
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: ucanr-calag-2012
          relation: supports
    - id: fk-waterlogging-actinidin
      kind: descriptive
      statement: >-
        Keep fuzzy kiwi roots out of standing water exceeding 3 days and avoid chloride
        fertilizers (KCl); note also that A. chinensis and A. deliciosa fruit contains the
        commercial protease enzyme actinidin.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: usda-grin-chinensis
          relation: supports
sources:
  - id: osu-pnw507
    title: 'Growing Kiwifruit (PNW 507)'
    resource: 'https://ir.library.oregonstate.edu/downloads/0p096724p'
  - id: ucanr-calag-2012
    title: 'California Agriculture (2012): Consumer-based dry matter and acidity quality standards for Hayward kiwifruit'
    resource: 'https://my.ucanr.edu/repository/fileaccess.cfm?article=93540&p=TJSLNJ'
  - id: auburn-kiwi-flyer
    title: 'Auburn University Green and Golden Kiwifruit Cultivars Release Flyer'
    resource: 'https://cws.auburn.edu/shared/files?id=159&filename=Gold-Green-Kiwi-Fruit-Cultivars-IAC-Flyer.pdf'
  - id: brantley-2016
    title: 'Brantley, A.K. (2016). Effective Pollination Period and Influence of Crop Load Management on AU Kiwifruit Cultivars (MS Thesis, Auburn University)'
    resource: 'https://auetd.auburn.edu/bitstream/handle/10415/5058/Ashley%20Brantley%20thesis.pdf?sequence=2&isAllowed=y'
  - id: rhs-kiwi
    title: 'How to grow kiwi fruit — Royal Horticultural Society'
    resource: 'https://www.rhs.org.uk/fruit/kiwi/grow-your-own'
  - id: usda-grin-chinensis
    title: 'GRIN-Global Taxon Profile: Actinidia chinensis Planch.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1405'
---

<a id="fk-taxonomy-species"></a>Fuzzy and golden kiwifruit belong to the *Actinidia chinensis* botanical complex: the widely traded green-fleshed fuzzy kiwifruit (*Actinidia deliciosa*, led by `'Hayward'`) and finer-haired or smoother yellow-fleshed selections (*Actinidia chinensis*, such as `'AU Golden Dragon'` and `'AU Gulf Coast Gold'`).[^usda-grin-chinensis][^osu-pnw507][^auburn-kiwi-flyer] Unlike the cold-hardy [hardy kiwi](./hardy-kiwi.md) (*A. arguta*), <a id="fk-climate-chill-season"></a>standard `'Hayward'` vines require 225 to 240 frost-free growing days and >950 chill hours, tolerating only about -12 °C (10 °F) in full midwinter dormancy (with *A. chinensis* even less cold-tolerant), whereas Auburn University low-chill releases (`'AU Fitzgerald'`, `'AU Golden Sunshine'`, `'AU Gulf Coast Gold'`) crop reliably with 700 to 800 chill hours in USDA Zones 8–9.[^osu-pnw507][^auburn-kiwi-flyer][^brantley-2016]

<a id="fk-dioecious-pollination"></a>Plants are predominantly dioecious and produce nectarless blooms requiring 1 synchronized male per 6 to 10 females plus 3 to 4 honeybee hives per acre placed at 10% female bloom; although stigma receptivity spans 4 to 6 days after anthesis (DAA), early pollination in days 1 to 3 maximizes seed set and marketable berry size (`'Blake'` and `'Jenny'` are self-fertile exceptions, though `'Blake'` yields smaller 60–70 g fruit with inferior flavor).[^osu-pnw507][^brantley-2016][^rhs-kiwi] <a id="fk-trellis-load"></a>Mature canopies require engineered T-bar trellises or stout pergolas built with 10–15 cm treated timber posts, braced end anchors, and 12-gauge high-tensile wire.[^osu-pnw507][^rhs-kiwi]

<a id="fk-drymatter-brix-harvest"></a>Unlike berries eaten off the bush, `'Hayward'` is picked **firm** once soluble solids hit >=6.2 to 6.5% °Brix (and California dry matter reaches >=15.1%, or >=16.1% at higher acidity), cold-stored 3 to 6 months, and softened off-vine via starch-to-sugar hydrolysis to 12–18% °Brix.[^osu-pnw507][^ucanr-calag-2012] <a id="fk-waterlogging-actinidin"></a>Keep roots out of standing water exceeding 3 days and avoid potassium chloride; note also that *A. chinensis* and *A. deliciosa* fruit contains the commercial proteolytic enzyme actinidin (which prevents unheated gelatin setting and degrades dairy over time).[^osu-pnw507][^usda-grin-chinensis]

## Lifecycle procedures

- [Establish and trellis fuzzy kiwi](../procedures/establish-fuzzy-kiwi.md): drainage berms, heavy-duty T-bar vs pergola engineering, 1:6–10 dioecious pollinizer matching + bee stocking, and trunk wrapping.
- [Prune fuzzy kiwi](../procedures/prune-fuzzy-kiwi.md): winter spur pruning to 2–4 buds before sap bleed (~70% wood removal), post-bloom male cutting, and summer shading control.
- [Harvest, store, and ripen fuzzy kiwi](../procedures/harvest-fuzzy-kiwi.md): >=6.2–6.5% SSC and dry matter firmness harvest, 0 °C ethylene-free storage for 3–6 months, and postharvest starch-to-sugar softening.
- [Fuzzy kiwi research synthesis](../sources/fuzzy-kiwi-research.md): primary extension, California postharvest, and Southeastern low-chill trial sources.

## Quick reference

| Dimension | Practical summary |
| --- | --- |
| Material & cultivars | *A. deliciosa* `'Hayward'` (>950 chill hr, 225–240 frost-free d), earlier `'Saanichton 12'`, lower-chill `'AU Fitzgerald'` (700–800 chill hr + `'AU Arthur'` male), self-fertile `'Blake'` (small, lower flavor) and `'Jenny'`; *A. chinensis* `'AU Golden Dragon'` (`'CK3'`/`'Meteor'` male), `'AU Golden Sunshine'`, `'AU Gulf Coast Gold'` (`'AU Golden Tiger'` male).[^osu-pnw507][^auburn-kiwi-flyer][^rhs-kiwi] |
| Site, soil & pH | Warm, wind-sheltered, frost-free slope (225–240 frost-free days for `'Hayward'`); deep well-drained soil pH 5.5–6.0 optimal (poor >7.2); build 1 ft raised berms where water drains slowly; keep clear of >3 days waterlogging.[^osu-pnw507] |
| Planting & layout | Space ~15 ft in-row by 15 ft between rows (~1.5–1.8 m pergola/wall spacing for restrained garden vines in UK); plant 1 matched-bloom male per 6–10 females throughout rows; stock 3–4 honeybee hives/acre at 10% female bloom.[^osu-pnw507][^rhs-kiwi][^brantley-2016] |
| Trellis & training | Engineered T-bar (10–15 cm treated posts, 1.8 m tall, 1.5–1.8 m cross-arm, 12-gauge high-tensile wire, braced end posts) or 1.8 m overhead pergola (7 yr to fill, lowers bee row crossing). Train straight wrapped single trunk to center wire with two permanent bilateral cordons.[^osu-pnw507][^rhs-kiwi] |
| Pruning & summer control | Prune dormant females Dec–Jan before sap bleed removing ~70% of prior growth; cut fruiting laterals tight to **2–4 buds** (vs 8–12 in *A. arguta*); prune males mainly after bloom; summer-head shoots 4–6 leaves past fruit while leaving shade canopy against sunburn.[^osu-pnw507] |
| Diagnostics & investigate | **Trunks splitting in autumn/winter:** rapid warm-to-cold temperature swings on unwrapped young trunks.[^osu-pnw507] **Undersized misshapen fruit:** poor nectarless bee pollination or pollination past 1–5 DAA.[^osu-pnw507][^brantley-2016] **Watery flesh breakdown after cold storage:** harvested below 6.2% SSC or exposed to ethylene.[^osu-pnw507] **Leaf-edge scorching / sudden wilt:** chloride (KCl) / fertilizer burn or >3-day *Phytophthora* waterlogging.[^osu-pnw507] |
| Harvest & postharvest | Harvest rock-firm before hard freeze at >=6.2–6.5% SSC (°Brix) and California dry matter >=15.1% (or >=16.1% if RTA >=1.2%); snap cleanly without tearing stems; store at 0 °C (32 °F), 90–95% RH, strictly ethylene-free for 3–6 months; soften off-vine to 12–18% SSC.[^osu-pnw507][^ucanr-calag-2012] |
| Safety & processing | Contains **actinidin** protease (breaks down gelatin and certain dairy proteins; note potential cross-reactive fruit allergy sensitivity in sensitive individuals); avoid KCl chloride fertilizers.[^usda-grin-chinensis][^osu-pnw507] |
| Sources & gaps | Anchored by OSU PNW 507, UC ANR California dry matter standards, Auburn low-chill theses/releases, RHS UK, and GRIN-Global. Open gaps: dry matter maturity cutoffs outside California `'Hayward'` and Psa bacterial canker regional cultivar susceptibility tables.[^osu-pnw507][^ucanr-calag-2012][^auburn-kiwi-flyer] |

[^osu-pnw507]: Strike, B.C. (2005). Growing Kiwifruit (PNW 507). Oregon State University Extension. https://ir.library.oregonstate.edu/downloads/0p096724p
[^ucanr-calag-2012]: Crisosto, C.H. et al. (2012). Consumer-based quality standards for California kiwifruit (California Agriculture). https://my.ucanr.edu/repository/fileaccess.cfm?article=93540&p=TJSLNJ
[^auburn-kiwi-flyer]: Auburn University Horticulture. Gold and Green Kiwi Fruit Cultivars. https://cws.auburn.edu/shared/files?id=159&filename=Gold-Green-Kiwi-Fruit-Cultivars-IAC-Flyer.pdf
[^brantley-2016]: Brantley, A.K. (2016). Effective Pollination Period and Influence of Crop Load Management on AU Kiwifruit Cultivars. Auburn University MS Thesis. https://auetd.auburn.edu/bitstream/handle/10415/5058/Ashley%20Brantley%20thesis.pdf?sequence=2&isAllowed=y
[^rhs-kiwi]: Royal Horticultural Society. How to grow kiwi fruit. https://www.rhs.org.uk/fruit/kiwi/grow-your-own
[^usda-grin-chinensis]: USDA-ARS GRIN-Global. Actinidia chinensis Planch. Taxon Profile. https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1405

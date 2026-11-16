---
type: Source
title: 'Fuzzy Kiwi (Actinidia deliciosa and Actinidia chinensis) Research Register'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: src-fk-cultivar-thinning-divergence
      kind: descriptive
      statement: >-
        Commercial 'Hayward' management relies on aggressive fruiting-spur pruning and often
        selective fruit thinning, whereas multi-year Auburn University trials on yellow-fleshed
        A. chinensis ('AU Golden Sunshine', 'AU Golden Dragon') found no marketable yield or
        quality improvement from removing lateral buds or lateral fruitlets.
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: brantley-2016
          relation: qualifies
    - id: src-fk-open-gaps
      kind: descriptive
      statement: >-
        Existing verified sources establish California dry-matter/acidity targets for 'Hayward'
        and chill/pollination windows for Auburn southeastern releases, leaving dry-matter harvest
        standards for A. chinensis golden cultivars outside California and Psa bacterial canker
        cultivar resistance ratings as active research gaps.
      evidence:
        - source_id: ucanr-calag-2012
          relation: supports
        - source_id: auburn-kiwi-flyer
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

Source catalog backing [fuzzy kiwi](../crops/fuzzy-kiwi.md) (*Actinidia deliciosa* and *A. chinensis*), its [establishment and trellising](../procedures/establish-fuzzy-kiwi.md), [dormant and summer pruning](../procedures/prune-fuzzy-kiwi.md), and [dry-matter harvest and ripening](../procedures/harvest-fuzzy-kiwi.md) procedures.

## Inspected primary sources

- **OSU Extension PNW 507** (*Growing Kiwifruit*, B.C. Strike, 2005): Core horticultural handbook detailing `'Hayward'` 225–240 frost-free days and -12 °C hardiness, young-trunk freeze splitting wraps, 1 ft raised-bed *Phytophthora* prevention, KCl chloride avoidance, T-bar vs. pergola load design, 1:8 male ratio + 3–4 honeybee hives/acre at 10% bloom, 2–4 bud dormant lateral pruning vs. *A. arguta*, >=6.2–6.5% SSC harvest threshold, 0 °C ethylene-free 3–6 mo storage, and 12–18% SSC ripe softening.[^osu-pnw507]
- **UC ANR *California Agriculture* (2012)** (Crisosto et al.): Establishes quantitative consumer dry-matter harvest indices for `'Hayward'` (>=15.1% DM when ripe titratable acidity <1.2%; >=16.1% DM when RTA >=1.2%).[^ucanr-calag-2012]
- **Auburn University Kiwifruit Release Flyer**: Documents low-chill *A. chinensis* (`'AU Golden Dragon'`, `'AU Golden Sunshine'`, `'AU Gulf Coast Gold'`) and *A. deliciosa* (`'AU Fitzgerald'`) cultivars (~700–800 chill hr, Zones 8–9), matched male pollinizers (`'CK3'`/`'Meteor'`, `'AU Golden Tiger'`, `'AU Arthur'`), and Gulf Coast bloom/harvest timing.[^auburn-kiwi-flyer]
- **Brantley (2016)** (Auburn University MS Thesis): Quantifies effective pollination periods (4–6 DAA; optimal seed number/fruit weight in 1–3 DAA) and demonstrates lack of yield/quality benefit from lateral bud or fruit thinning in `'AU Golden Sunshine'` and `'AU Golden Dragon'`.[^brantley-2016]
- **RHS Guide** (*How to grow kiwi fruit*): Covers UK sheltered-wall/pergola cultivation, self-fertile `'Jenny'`, winter pruning before sap flow, and summer canopy thinning.[^rhs-kiwi]
- **USDA-ARS GRIN-Global** (*Actinidia chinensis* profile): Taxonomic synonymy/varietal recognition and commercial **actinidin** protease annotation.[^usda-grin-chinensis]

## Divergence and open research gaps

- <a id="src-fk-cultivar-thinning-divergence"></a>**Crop-load thinning:** Commercial `'Hayward'` routines emphasize winter spur discipline and selective fruit thinning, whereas Auburn experiments on *A. chinensis* (`'AU Golden Sunshine'`, `'AU Golden Dragon'`) showed no marketable gain from thinning lateral buds/fruit.[^osu-pnw507][^brantley-2016]
- <a id="src-fk-open-gaps"></a>**Remaining gaps:** Specific minimum dry-matter harvest standards for yellow-fleshed *A. chinensis* cultivars outside California and peer-reviewed *Pseudomonas syringae* pv. *actinidiae* (Psa) management/resistance guidance across North American regions remain open targets.[^ucanr-calag-2012][^auburn-kiwi-flyer]

[^osu-pnw507]: Strike, B.C. (2005). Growing Kiwifruit (PNW 507). Oregon State University Extension. https://ir.library.oregonstate.edu/downloads/0p096724p
[^ucanr-calag-2012]: Crisosto, C.H. et al. (2012). Consumer-based quality standards for California kiwifruit (California Agriculture). https://my.ucanr.edu/repository/fileaccess.cfm?article=93540&p=TJSLNJ
[^auburn-kiwi-flyer]: Auburn University Horticulture. Gold and Green Kiwi Fruit Cultivars. https://cws.auburn.edu/shared/files?id=159&filename=Gold-Green-Kiwi-Fruit-Cultivars-IAC-Flyer.pdf
[^brantley-2016]: Brantley, A.K. (2016). Effective Pollination Period and Influence of Crop Load Management on AU Kiwifruit Cultivars. Auburn University MS Thesis. https://auetd.auburn.edu/bitstream/handle/10415/5058/Ashley%20Brantley%20thesis.pdf?sequence=2&isAllowed=y
[^rhs-kiwi]: Royal Horticultural Society. How to grow kiwi fruit. https://www.rhs.org.uk/fruit/kiwi/grow-your-own
[^usda-grin-chinensis]: USDA-ARS GRIN-Global. Actinidia chinensis Planch. Taxon Profile. https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1405

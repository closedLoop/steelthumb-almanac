# American persimmon initial author review

2026-11-14, Wave 1 cluster `w1-c5-kiwis-chaenomeles-american-persimmon`. Authored OKF v0.2 crop hub (`crops/persimmon-american.md`), two linked procedures (`establish-persimmon-american.md`, `harvest-persimmon-american.md`), and research register (`sources/persimmon-american-research.md`) grounded exclusively in inspected HTTP 200 USDA NRCS/ARS/FS, Purdue, KSU, UKY, Penn State, NC State, ACES, NCHFP, and Extension Horses sources.

## Evidence and tasks

All botanical, cytotype, establishment, pathogen, food-safety, and equine veterinary claims trace directly to fetched primary documents. Differences across generalist vs. ploidy extension sources (seed stratification temperatures, 60- vs. 90-chromosome parthenocarpy vs. seeded dioecious pollination, and 3-day fully soft vs. 2–3-week firm-cold storage) are retained as scoped claims rather than flattened.

Five practical tasks walked and verified:
1. **Species & ploidy cultivar choice:** Distinguishes hardy *D. virginiana* (Zones 4–9, `-29 to -32 C`) from tender *D. kaki* (`< -12 C`), contrasts seeded/dioecious pollination (60-chromosome / 1:20–23 males) against parthenocarpic 90-chromosome cultivars (`'Meader'`, `'Prok'`, `'Yates'`), and notes clean-pulp cultivars lacking black flecks.
2. **Deep taproot establishment:** Specifies 1–2 yr bare-root or deep-pot nursery liners planted straight down into deep holes without bending or drying the fragile taproot.
3. **Orchard care & wilt diagnostics:** Covers `6.1 x 6.1 m` to `6.1 x 8.2 m` spacing, minimal pruning, heavy-year June thinning against biennial bearing, twig girdler management, and southern *Cephalosporium diospyri* wilt burning + wound sealing.
4. **Jelly-soft harvest & de-astringency:** Explains extreme soluble tannin astringency until jelly-soft ripeness, debunks the biological frost myth, and details calyx-on single-layer picking (`16–34 kg/tree`).
5. **Non-metallic sieving, freezing & safety bans:** Encodes stainless/non-metallic sieving, NCHFP freezing (`375 mg` ascorbic acid/qt), strict prohibition on home canning persimmon puree (pH ~4.6 & uneven heat penetration), and equine phytobezoar pasture exclusion.

## Rubric

I/S/F/C/Q/T/D/G/O/N order (`10/10/15/5/10/15/10/5/10/10` weights, max 4 per dimension). Draft literature baseline without live field outcome logs yet.

| Concept | Ratings | Score | Deductions and next action |
| --- | --- | --- | --- |
| Persimmon hub | 4/4/4/3/3/4/4/4/2/4 | 91.25 | Full *D. kaki* split, taproot rule, 60/90-chr ploidy, canning ban, and equine hazard; deducted on sparse replicated multi-state cultivar yield/fertility data (`C=3, Q=3`) and absent field observations (`O=2`). |
| Establish & train | 4/4/4/3/3/3/4/4/2/4 | 87.5 | Solid taproot planting, spacing, June thinning, and *C. diospyri* wilt protocol; deducted where KSU flags weak empirical orchard training/fertilizer norms (`C=3, Q=3, T=3`) and zero field outcomes (`O=2`). |
| Harvest & process | 4/4/4/4/4/4/4/4/2/4 | 95.0 | Complete frost-myth correction, jelly-soft check, yield, calyx-on cooling contrast, NCHFP 375 mg ascorbic protocol, canning warning, and horse hazard; lacks direct home outcome logs (`O=2`). |
| Research register | 4/4/4/4/4/4/4/4/3/4 | 97.5 | Eleven inspected HTTP 200 sources reconcile regional stratification, ploidy, and food-safety nuances cleanly; replicated cultivar trials flagged transparently. |

## Validation note

Passed `audit_crop.py hardy-kiwi fuzzy-kiwi japanese-quince persimmon-american` (exit 0; 18 cached concepts checked), confirming YAML validity, quoted strings, claim/anchor/footnote parity, valid quantities, and internal link containment. Running `check_bundle.py skills/steelthumb-almanac/references` across the full multi-worker bundle reported zero errors on `persimmon-american` (exit 1 due only to unrelated files outside this cluster). Structural checks do not establish local orchard efficacy.

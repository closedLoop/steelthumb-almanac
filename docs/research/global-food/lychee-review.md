# Lychee Knowledge Quality Review

## Scope & Files Audited

- Crop hub: [crops/lychee.md](../../../skills/steelthumb-almanac/references/crops/lychee.md)
- Establishment procedure: [procedures/establish-lychee.md](../../../skills/steelthumb-almanac/references/procedures/establish-lychee.md)
- Harvest & postharvest procedure: [procedures/harvest-lychee.md](../../../skills/steelthumb-almanac/references/procedures/harvest-lychee.md)
- Source log: [sources/lychee-research.md](../../../skills/steelthumb-almanac/references/sources/lychee-research.md)

## Five Reader Tasks Walked

1. **Selecting Material**: Botanical profile distinguishes *Litchi chinensis* flowering types (`M1`, `F`, `M2`), recalcitrant short-lived seeds (`<=4 d`), 10+-year juvenile seedling delay, and clonal propagation via air-layering or compatible wedge grafting (`'Mauritius'`, `'Brewster'`, `'Kaimana'`, `'Hak Ip'`, `'Bosworth 3'`).
2. **Establishing**: Covers marcot girdling (`2.5–3.75 cm`), cambium scraping, sphagnum/foil wrapping, 50–75% defoliation, `10–15 min` soaking for brittle roots, 50–70% shade hardening through 2 flushes, spacing from `6×6 m` to high-density `300–1,500 trees/ha`, mounding (`0.6–0.9 m`) over high water tables, and delayed fertilization after first flush.
3. **Maintaining**: Explains the defining subtropical rule—post-harvest summer feeding followed by August–October nitrogen and irrigation cutoff to mature shoots before winter chill (`<15 °C`) so trees flower instead of pushing vegetative flushes; separates regional pH practices (`5.0–5.5` HI vs `6.0–7.0` China vs `Fe-EDDHA` limestone FL).
4. **Harvesting & Food Safety**: Stopping water `2–3 wk` pre-harvest, clipping full-color non-climacteric panicles, `15–30 cm` dragon-head pruning, `2–5 °C` / `90–95% RH` polyethylene storage (`3–5 wk`), and explicit biomedical safety warnings on unripe aril/seed hypoglycin A and MCPG toxicity in fasted/malnourished children plus fresh-produce $SO_2$ prohibition.
5. **Investigating Problems**: Concrete diagnostics separate winter vegetative flush failure (`>1.8%` leaf N / late pruning / warm winter), fruit splitting (erratic irrigation / hot dry wind), calcareous Fe chlorosis, *Dolabra nepheliae* corky bark (`10%` bleach tool sanitation & avoid intercropping with rambutan), anthracnose on `'Mauritius'`, and lychee webworm.

## Rubric Assessment (OKF v0.2)

Rating summary: `3.5/3.5/3.5/3.5/3.5/3.5/3.5/3.5/3.5/3.5` (Total `87.5 / 100`)

| Dim | Criterion | Weight | Rating (/4) | Score | Assessment Notes |
| --- | --- | --- | --- | --- | --- |
| `I` | Independent Sources | 10 | 3.5 | 8.75 | 12 inspected HTTP 200 primary sources (USDA GRIN, UH-CTAHR, UF/IFAS, FAO, Morton, FSHS, PMC). |
| `S` | Specificity | 10 | 3.5 | 8.75 | Exact air-layer girdle widths, temperatures, pH regimes, leaf-N thresholds, and toxin concentrations. |
| `F` | Factual Accuracy & Citations | 15 | 3.5 | 13.13 | Every claim anchored to direct read-verified `FINAL_URL`s; no fabricated figures or fields. |
| `C` | Disagreement & Uncertainty | 5 | 3.5 | 4.38 | Preserves Hawaii (`5.0–5.5`) vs China (`6.0–7.0`) vs Florida limestone soil pH and Mauritius winter-chilling exception separately. |
| `Q` | Quick Reference Usefulness | 10 | 3.5 | 8.75 | Complete seed-packet style quick-reference table with cross-links to procedures and diagnostics. |
| `T` | Procedure & Task Actionability | 15 | 3.5 | 13.13 | Both air-layering/wedge-graft establishment and panicle-cut/storage workflows are concrete and sequenced. |
| `D` | Diagnostics & Troubleshooting | 10 | 3.5 | 8.75 | Distinguishes winter vegetative flush failure, cracking, limestone Fe chlorosis, and *D. nepheliae* corky bark. |
| `G` | Actionable Gaps | 5 | 3.5 | 4.38 | Specific remaining cultivar/rootstock and regional pest gaps documented below. |
| `O` | Ontology & Bundle Hygiene | 10 | 3.5 | 8.75 | Clean OKF `0.2` frontmatter, quoted scalars, one-owner procedures (`applies_to`), valid `quantity` bounds. |
| `N` | Navigation & Clarity | 10 | 3.5 | 8.75 | Hub `lychee.md` delegates procedures cleanly without duplication or broken bundle-relative links. |

**Release-blocker check:** None triggered; zero unverified sources, zero `verified` / `reviews` placeholders, no outside-bundle links.

## Actionable Remaining Gaps

- **Missing fact:** Standardized commercial cultivar rootstock-scion compatibility matrix beyond `'Wai Chee'` vs `'Tai So'` for `'Salathiel'` and modern Asian dwarfing stocks. **Affected decision:** Rootstock selection where grafted trees replace shallow-rooted air-layers in cyclone-prone sites. **Next evidence:** Search Taiwan TARI and Guangdong Academy of Agricultural Sciences grafted rootstock trials.
- **Missing fact:** Unripe vs. ripe cultivar-level paired quantification of MCPG and HGA across commercial Florida/Hawaii cultivars (`'Mauritius'`, `'Brewster'`, `'Kaimana'`). **Affected decision:** Quantitative harvest-stage safety margins for home/fresh-market growers beyond general unripe-fruit exclusion. **Next evidence:** Query peer-reviewed Sapindaceae food chemistry studies building on Isenberg et al. (2016).
- **Missing fact:** Current EPA/Hawaii/Florida registered biopesticide and IPM thresholds for lychee erinose mite (*Aceria litchii*)—note HS6 (2005) predates later Florida erinose mite detections. **Affected decision:** Current quarantine and mite control in Florida/Hawaii blocks. **Next evidence:** Inspect recent FDACS / UF-IFAS erinose mite EDIS updates.

## Validation Note

Passed `audit_crop.py lychee longan rambutan mangosteen` (`PASS`, 16 cached concepts checked) and `check_bundle.py skills/steelthumb-almanac/references` (`PASS: 2487 documents, 8155 claims, 15230 local references`).

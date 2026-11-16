# Sweet Cicely (`sweet-cicely`) Review

Narrative review of the OKF v0.2 collection (`crops/sweet-cicely.md`, `procedures/establish-sweet-cicely.md`, `procedures/harvest-sweet-cicely.md`, and `sources/sweet-cicely-research.md`).

## Walkthrough

- **Identity & Deadly Lookalike Safety (`I`, `S`):** Correctly isolates European *Myrrhis odorata* (L.) Scop. (Zones `3–7`, `0.9–1.8 m` perennial) from native North American *Osmorhiza* "sweet cicely" homonyms, highlights natural anethole sweetness for tart fruit cooking, and builds a four-trait safety matrix separating *M. odorata* (`sweet aniseed smell + downy-hairy green unspotted stems + hairy leaves often splashed with white paint-blotches + 12–25 mm deeply ribbed spindle mericarps`) from lethal *Conium maculatum* (`mousy odor + smooth hairless purple-spotted stems + unblotched glossy leaves + small ovoid wavy-ribbed fruits`) backed by NC State, USDA ARS, and ISU poison-hemlock toxicology records.
- **Cold Stratification, Taproot Division & Harvest (`F`, `C`, `Q`, `T`):** Reconciles fresh autumn outdoor sowing vs `60–120 d` (`2–4 mo`) refrigerated cold-moist stratification at `1–5°C` (`~18°C` / `65°F` emergence in `14–42 d`), covers careful crown-eye division (`>= 1` eye) avoiding mature woody taproots, `60–150 cm` spacing in `pH 4.5–7.4` damp partial shade, umbel deadheading for continuous sweet leaf growth and self-seed control, and green `12–25 mm` pod harvest.
- **Evidence Rigor & Gaps (`D`, `G`, `O`, `N`):** Deliberately excludes empty/truncated/403 fetches (`mobot 302`, `ox.ac.uk` truncated nav, `plantatlas2020`, `MDPI 403`) and documents morphophysiological dormancy laboratory curves, secondary umbellifer lookalike keys (*Aethusa cynapium*, *Anthriscus sylvestris*), and Zone `7b–8` summer melt limits cleanly as open work.

## 10-Dimension Rubric Score

Ratings (`I/S/F/C/Q/T/D/G/O/N`): `4/4/4/4/4/4/4/3/4/4`

| Group | Dimension | Weight | Rating (0–4) | Weighted | Rationale |
| --- | --- | --- | --- | --- | --- |
| Coverage (40) | **I** Identity & Context | 10 | 4 | 10.0 | Crisp European *M. odorata* vs North American *Osmorhiza* framing, Zones `3–7` deep taproot biology, and anethole culinary history. |
| Coverage (40) | **S** Scope & Cultivated Types | 10 | 4 | 10.0 | Distinguishes autumn outdoor vs refrigerated stratification routes, young division eyes vs whole-root failure, and leaf/green-pod/root uses. |
| Coverage (40) | **F** Lifecycle & Procedures | 15 | 4 | 15.0 | Covers `60–120 d` cold stratification, `14–42 d` emergence, `60–150 cm` spacing, umbel deadheading, and `12–25 mm` green seed harvest. |
| Coverage (40) | **C** Companion & Troubleshooting | 5 | 4 | 5.0 | Prominent four-trait *Conium maculatum* safety warning, dry/sun stress check, and self-seeding containment. |
| Knowledge (40) | **Q** Quantity & Applicability | 10 | 4 | 10.0 | Quantifies soil `pH 4.5–7.4`, cold stratification `60–120 d`, spacing `60–150 cm`, and deeply ribbed spindle fruit length `12–25 mm`. |
| Knowledge (40) | **T** Terminology & Atomicity | 15 | 4 | 15.0 | Clean separation between taxon/lookalike safety (`crops/`), stratification/division (`establish-`), and deadheading/culinary picking (`harvest-`). |
| Knowledge (40) | **D** Traceability & Evidence | 10 | 4 | 10.0 | Strict adherence to verified HTTP 200 URLs; incomplete/blocked URLs rejected cleanly in dossier. |
| Knowledge (40) | **G** Uncertainty & Gaps | 5 | 3 | 3.75 | Explicitly flags laboratory MPD embryo-growth curve, secondary umbellifer lookalikes (`Aethusa`/`Anthriscus`), and southern heat limits. |
| Corpus (20) | **O** Layout & Formatting | 10 | 4 | 10.0 | Valid OKF v0.2 YAML frontmatter, high-visibility `CAUTION` callout, Quick Reference table, and clean internal relative links. |
| Corpus (20) | **N** Source Grounding & Diversity | 10 | 4 | 10.0 | 11 verified sources bridging USDA GRIN, USDA ARS, 4 US universities (Cornell, MU, UAF, NC State, ISU), Native Plant Trust, BotSoc Scotland, RHS, and UK ID guides. |
| **Total** | | **100** | | **98.75** | **Coverage: 40.0/40 \| Knowledge: 38.75/40 \| Corpus: 20.0/20** |

## Deductions & Next Work

- **Deductions (-1.25 pt on `G`):** Quantitative morphophysiological dormancy embryo-growth temperature curves (blocked behind MDPI HTTP 403) and explicit Zone `8` upper heat thresholds remain unverified from primary papers.
- **Next Work:** Inspect an open-access *Myrrhis odorata* MPD stratification kinetics study and expand the Apiaceae lookalike matrix with cow parsley (*Anthriscus sylvestris*) and fool's parsley (*Aethusa cynapium*).

## Validation

- Checked with `audit_crop.py sweet-cicely` and standalone `check_bundle.py`.

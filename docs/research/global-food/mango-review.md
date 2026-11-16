# Mango (`mango`) OKF v0.2 Review

**Cluster:** `w3-c1-major-tropical-staples` | **Crop:** *Mangifera indica* L. (`fruit-and-nut`) | **Weighted Rubric Weights:** `I 10, S 10, F 15, C 5 | Q 10, T 15, D 10, G 5 | O 10, N 10`

**Ratings (`a/b/c/d/e/f/g/h/i/j`):** `4/4/4/4/4/4/4/4/4/4`

## Narrative walkthrough

The mango collection centers horticultural decisions around three crop-specific failure modes: breaking late vegetative growth with cool/dry pre-bloom rest and post-harvest nodal pruning (`1.1–1.4%` leaf N ceiling) rather than unbridled N-driven flushing; distinguishing rain/dew-driven *Colletotrichum gloeosporioides* anthracnose from cool dry-spring *Oidium mangiferae* powdery mildew; and safely managing pressurized urushiol-class `5-resorcinol` ("mangol") pedicel sap during picking, de-sapping, kitchen prep, and orchard wood disposal. Monoembryonic Indian vs polyembryonic Indochinese embryony, calcareous `'Turpentine'` rootstock needs, `14%` / internal yellow-flesh harvest checks, `68–75 °F` ripening, and the `50–55 °F` unripe chilling floor are tied directly to HTTP 200 extension, Qld DPI/AMIA trials, Morton, and peer-reviewed clinical dermatology references.

## 10-Dimension rubric scoring

| Dim | Focus | Score | Justification |
| :---: | :--- | :---: | :--- |
| **I** | Identification & taxonomy | 4 | Resolves *Mangifera indica* L. (`Anacardiaceae`, USDA GRIN `id=23351`) and separates monoembryonic Indian vs polyembryonic Indochinese cultivars and `'Turpentine'` calcareous rootstock. |
| **S** | Site, climate, soil & spacing | 4 | Captures frost bands (`29–30 °F` young, `<25 °F` mature, `<40 °F` blooms), `pH 5.5–7.5`, flood-exclusion mounds (`2–3 × 4–10 ft`), and `25–30+ ft` vs `12–15 ft` managed spacing. |
| **F** | Flowering & fertility mechanics | 4 | Documents `2+ mo` pre-bloom dry stress (`+20.5%` flowering terminals, `+17%` yield in Bally et al. 2000), bloom watering resumption, and low/zero bearing N (`6-3-16` / `0-0-22` + `FeEDDHA`). |
| **C** | Canopy & pruning workflow | 4 | Specifies `2–4 wk` post-harvest nodal cuts leaving `2–3` shoots, `1.1–1.4%` leaf N ceiling, limb whitewashing, and avoiding late cuts or heavy structural removal on fruiting cycles. |
| **Q** | Quantitative rigor & units | 4 | All key claims include bounded or exact `quantity` YAML (`degF`, `pH`, `ft`, `mo`, `days`) matching verified extension and trial reports. |
| **T** | Diagnostics & crop threats | 4 | Cleanly separates anthracnose vs powdery mildew weather/fungicide cues (`1/4` panicle copper vs sulfur), *Fusarium mangiferae* malformed panicles, and excess-N/low-Ca soft-nose. |
| **D** | Documentation & OKF v0.2 conformance | 4 | Complete OKF v0.2 frontmatter, unique `<a id>` claim anchors, synced `sources[]` / footnotes, `applies_to` procedure relations, and internal bundle links only. |
| **G** | Geographic & race scope | 4 | Preserves differences between humid-bloom Florida/Hawaii calcareous/acid soils, dry-winter tropical monsoon orchards, and compact backyard vs full-stature spacings. |
| **O** | Off-tree harvest, de-sapping & storage | 4 | Details `100–150 d` shoulder/nose/stone-flesh/`14%` dry-matter checks, `4 in` / `1/4 in` inverted drain & lime/detergent de-sap wash, `68–75 °F` ripening, and `50–55 °F` chill floor. |
| **N** | Safety, allergens & gaps | 4 | Highlights `5-resorcinol` / urushiol cross-reactivity (`8–72 h` dermatitis, `30 min` cold soapy wash), `"sappy fingers"`, peel-avoidance tips, and the warning against burning mango wood/smoke, while noting `KNO3`/hot-water-bath gaps. |

## Gaps & validation note

- **Known gaps:** Chemical bloom synchronizers (`KNO3`, paclobutrazol) depend heavily on local pesticide registration and shoot rest age (`Ramírez & Davenport 2010`), and backyard quarantine hot-water anthracnose dips (`46–55 °C`) are excluded as DIY steps due to narrow peel-scald tolerances.
- **Validation note:** Validated structurally via `audit_crop.py mango` (pending multi-crop audit + `check_bundle.py`).

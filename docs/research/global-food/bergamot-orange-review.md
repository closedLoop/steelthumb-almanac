# Bergamot Orange Review

## Decision Walk

Can a grower complete end-to-end cultivation and harvest safely using only this collection?

- **Select material & rootstock:** Covered — specifies certified virus-tested grafted clones (`'Fantastico'`, `'Femminello'`, `'Castagnaro'`), explains why monoembryonic seed is slow (~10 yr) and risky, and preserves the Calabrian rootstock choice between sour orange and CTV-tolerant Volkamer lemon.
- **Site & establish (field or pot):** Covered — covers 5 × 5 m Calabria orchard geometry on calcareous sandy loam (pH 8.0, 1.2% active lime), container potting (+20% sharp sand/grit, rainwater), bud-union elevation, split nitrogen, and 5–13 °C frost-free winter shelter (scoped honestly as general RHS citrus overwintering guidance).
- **Diagnose a common failure:** Covered — distinguishes lower-trunk *Phytophthora* gummosis (crown inspection, inner-bark staining, mulch/emitter pull-back) from upper-scaffold frost/fungal gumming and winter dry-room mite/scale flare-ups or spring Fe/Zn chlorosis.
- **Harvest & handle safely:** Covered — gives 260 DAFB / Nov–Mar maturity cues, clipped short-stem harvest, dim-light cold zesting/rasping, and mandatory PPE/washing precautions for bergapten (5-MOP) UVA phytophotodermatitis plus IFRA/FCF distinctions.

## Rubric Ratings

Compact rubric vector: `10/9/14/5/9/14/9/5/10/10` (`95/100`)

| Code | Dimension | Rating | Notes |
|---|---|---|---|
| `I` (`a`) | Source Quality & Authority | `10/10` | USDA GRIN, UCR Citrus Variety Collection, RHS, CIRAD *Fruits*, EJFA Calabria review, EMA HMPC toxicological assessment, PMC clinical review, UC IPM. |
| `S` (`b`) | Evidence Traceability | `9/10` | Every YAML claim maps to an `<a id="..."></a>` anchor and verified HTTP 200 footnote; minor reliance on general UC IPM/RHS citrus rules for potted temperature/N timing where bergamot-specific trials do not exist. |
| `F` (`c`) | Fact & Agronomic Completeness | `14/15` | Propagation, cultivars, rootstocks, spacing, soil pH/lime, nutrition, pruning, *Phytophthora* diagnostics, harvest timing, essence yield, and furanocoumarin phototoxicity covered; cultivar-specific freeze floor remains open. |
| `C` (`d`) | Context & Conflict Retention | `5/5` | Preserves taxonomic disagreements (*C. bergamia* vs. *C. × limon* Bergamot Group) and sour orange vs. Volkamer lemon CTV trade-offs without averaging. |
| `Q` (`e`) | Quantitative Precision | `9/10` | Verified orchard spacing, pH, lime %, 260 DAFB, 130 g fruit weight, 0.55–0.65% oil yield, 0.2% bergapten, 320–380 nm UVA band, and IFRA 0.4% cap. |
| `T` (`f`) | Task-Completion Usefulness | `14/15` | Dedicated establishment and harvest SOPs step cleanly through clone selection, potting, training, diagnostics, and peel PPE. |
| `D` (`g`) | Diagnostic & Decision Rules | `9/10` | Concrete checks for lower-trunk *Phytophthora* vs. scaffold gumming, spring chlorosis, and indoor pests. |
| `G` (`h`) | Actionable Gap Statements | `5/5` | Cold-hardiness cutoff, low-pH pot fertilization, and small-batch culinary extraction gaps formatted as `missing fact → affected decision → next evidence`. |
| `O` (`i`) | OKF & Schema Conformance | `10/10` | Valid v0.2 YAML (`status: draft`, quoted `'0.2'`, `license: MIT`), typed `applies_to` links, valid `quantity` bounds, zero external escaping links. |
| `N` (`j`) | Safety & Clarity | `10/10` | Prominent UVA-activated bergapten / "berloque dermatitis" burn hazard and IFRA/FCF handling guidance. |

## Open Gaps

- Cultivar-specific freeze threshold for *C. bergamia* scions on Volkamer lemon -> sets safe unheated winter cutoffs outside coastal Reggio Calabria -> controlled freeze-chamber trial by rootstock-scion pair.
- Quantitative container substrate pH / low-lime nutrition curves -> optimizes potted citrus fertilization away from calcareous Mediterranean loam -> factorial potting-pH experiment on 'Fantastico'.
- Home-scale fresh zest yield and alcohol-maceration / tea-scenting recovery metrics -> calibrates kitchen harvests vs. industrial cold-pressed percentages -> standardized small-batch gravimetric peel yield measurement.

## Validation Note

- Bundle structure, OKF v0.2 frontmatter, claim-to-anchor integrity, footnote parity, and relation links verified with `audit_crop.py` and `check_bundle.py` (including an isolated temp-directory bundle check).
- Field outcomes and regional cold-tolerance trials remain unvalidated outside cited literature.

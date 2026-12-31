# Komatsuna nutrient-method audit — 2026-12-31

Previous turn: progress (5c91272, stage corrections pushed). This pass repairs the feeding instructions identified in that audit. Global scope remains active and incomplete.

Sources inspected:

- [Saito and Goto 2023](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1111338/full), title, aims and §2.1. This is a lighting/photosynthesis study. Its propagation and cultivation method is not an experiment comparing nutrient-start dates. The crop collection previously treated it as evidence for a feeding trigger and depletion of seed reserves.
- [Kyriacou et al. 2021](https://www.mdpi.com/2304-8158/10/5/1032), §2.1. Peat-based culture and daily fertigation were conflated with an inert-mat protocol. The displayed EC unit does not support the almanac's conversion. No replacement unit guessed.
- [UMD home microgreens](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors), updated May 8, 2026: suitable crops, growing media, sowing, light, temperature, moisture and airflow. Adopted only the scoped no-added-fertilizer and moisture guidance for the feeding correction.
- [Pannico et al. 2020 landing page](https://www.soihs.it/ItalusHortus/year_2020_volume_27_issue_3/nutritional_stress_suppresses_nitrate_content_and_posi.aspx), cited by Kyriacou. Full methods not accessed; abstract is insufficient to resolve the original EC unit. No lettuce result transferred to komatsuna.

Changes: removed the crop's nutrient-trigger recommendation and retained its anchor as navigation to the owning procedure. Replaced the procedure's composite recipe with supported general home-tray guidance; updated crop card and source identities. The source catalog records the two experiments' limits. Renamed establishment to reflect its actual scope, regenerated index, and updated the next action. Corrected the remaining Fahrenheit expression in the procedure body missed by the preceding pass.

Manual fidelity: no EC target remains in komatsuna's crop card or establishment recipe. No automatic day-seven shift, equivalent-yield guarantee, or seed-reserve mechanism is asserted. Historical anchors preserved. Source methods remain documentary evidence, not field outcomes. No source PDFs, diagrams or tables reproduced.

Rubric: corrected feeding claim and card agree with inspected passage; the collection's other dimensions remain NR. No collection-wide pass or normalized score. Establishment/maintenance improve for home soilless-mix trays; seed density, covering, lighting and sanitation still require review. The general guidance is not a verified optimum. Hydroponic, aquaponic and aeroponic routes remain incomplete. Next: audit the practical tray route, inspect yield/pigment tables, and resolve nutrient units and full system requirements before publishing a hydroponic recipe. Existing skill instructions already require separating settings from tested recommendations; no duplicate rule added.

Validation: repository and standalone-copy structural checks PASS — 2723 documents, 8973 claims, 16650 local references. Index regenerated (2722 concepts, seven types). Inventory PASS: 497 candidates, 485 linked profiles, 22 system queues. `git diff --check` passed. Targeted search confirms the withdrawn EC is retained only in the source correction note. Full OKF/PROV conformance, unreviewed claims and actual growing outcomes remain untested.

# Amaranth yield-model precision review — 2026-12-31

Previous goal turn: progress, identity/seed-test repair pushed in ef6bd45. Reviewer: assistant. This working-tree review tests numerical interpretation, not crop performance or a complete controlled-system route.

Retrieved the original [Silva 2025 PDF](https://mdpi-res.com/d_attachment/horticulturae/horticulturae-11-00870/article_deploy/horticulturae-11-00870.pdf) successfully after the article's PDF endpoint returned 403. Read methods and visually inspected Table 2 on PDF p. 11. Version-note and review-report endpoints were inaccessible; no correction status is asserted.

Spot check: coconut fiber, EC 1.0 dS/m, two-hour irrigation, density 75 g/m². The paired observed values, 23.54 g/tray and 1.17 kg/m², agree using the stated usable tray area, 201.25 cm². Printed mass and yield regression equations instead locate their peaks near 79 and 69 g/m². Scaling the mass equation's quadratic coefficient gives about 0.0002584, which rounds to the yield equation's printed 0.0003. Rounding therefore plausibly affects the peak; it does not prove the source of the discrepancy. Full-precision fits/raw data are needed; the paper offers data on request.

The following arithmetic reproduces this limited check. It is not a refit, independent experiment, validation of all table cells, or substitute for raw observations.

```python
area_m2 = 201.25 / 10000
print(23.54 / 1000 / area_m2)       # 1.16968944 kg/m²
print(0.8221 / (2 * 0.0052))        # 79.04807692 g/m²
print(0.0413 / (2 * 0.0003))        # 68.83333333 g/m²
print(0.0052 / 1000 / area_m2)      # 0.00025838509
```

Decision: retain the published observations as research context, but do not promote a fitted peak to a universal setting or silently replace the author's result with a recalculation. The bundle records the precision limitation beside the method scope. The earlier paired-paper provenance and irrigation-schedule questions remain unresolved. No authors were contacted, and no PDF assets were committed.

Rubric: collection I/S/F/C/Q/T/D/G/O/N = NR/NR/NR/4/NR/NR/NR/4/4/3; no normalized score. The inspected spot check narrows a concrete uncertainty but does not validate the complete result set. Global completeness remains unassessed. Existing skill requirements to distinguish estimates from observations apply; no new rule is necessary.

Validation: repository and standalone-copy structural checks PASS — 2724 documents, 8978 claims, 16739 local references. Inventory PASS — 497 candidates, 485 linked profiles, 22 system queues. Arithmetic snippet executed and outputs compared with printed table entries. `git diff --check` passed. Index titles/membership unchanged; full OKF/PROV conformance and field outcomes remain untested. Next available research: cultivar-specific storage evidence, including the source-discovery leads in Silva's bibliography; inspect originals before adopting a holding period.

## Storage evidence discovered

Opened Gudžinskaitė et al. (2025), [Light Modulation of Photosynthate Accumulation in Microgreens Grown in a Controlled Environment During Storage](https://www.mdpi.com/2311-7524/11/2/176), DOI 10.3390/horticulturae11020176, title and §§2.1–2.3. Lithuanian greenhouse-grown A. tricolor from CN Seeds, cultivar unspecified in the inspected methods, was sampled after harvest under refrigerated light/dark conditions. The analytical endpoint is dry-weight sugar content; statistical comparisons are within sampling days. Do not interpret the observation period or abstract's shelf-life language as a validated home holding duration. Next: inspect the remaining paper for an explicit sensory/microbial rejection endpoint and follow its primary storage references. No figure-derived response magnitude or storage recipe adopted.

# CARD9 loss-of-function in IBD — All of Us rare-variant analysis

Analysis code for: *Protective CARD9 Loss-of-Function Variants in IBD: Replication and
Ancestry-Specific Limitations in All of Us* (Research Letter).

## What this repo is (and is NOT)

This repository contains **analysis code only**. It contains **no participant-level data,
no cohort files, and no cell counts**. All of Us Controlled Tier data cannot be
redistributed under the Data Use Agreement and must be accessed through the
[All of Us Researcher Workbench](https://www.researchallofus.org/). The `.gitignore`
is configured to block all data file types from being committed.

## Pipeline

1. **Cohort & phenotype** — IBD cases/controls from the OMOP Controlled Tier CDR (BigQuery),
   WGS-intersected, relatedness-pruned. Covariates: age, sex, log condition count, EHR
   duration, 16 ancestry PCs.
2. **Qualifying variants** — rare (AF <= 1%) high-confidence protein-truncating (LOFTEE-HC);
   plus ClinVar P/LP and structural-variant arms.
3. **Association** — Firth penalized likelihood-ratio test, candidate-panel + genome-wide.
4. **Recompute / figures** — exact Firth CIs, CD-pure vs UC-pure heterogeneity, per-ancestry
   frequencies, founder-haplotype check, power curve (`code/`).

## Files

| file | purpose |
|---|---|
| `paths_template.py` | copy to `paths.py`, fill project/bucket IDs (gitignored) |
| `code/power_curve.py` | ancestry-stratified power (Figure 1C) |
| `code/forest_heterogeneity.py` | CARD9 forest + Cochran Q (Figure 1A) |
| `code/ancestry_founder.py` | per-ancestry frequencies + founder-haplotype check |
| `code/burden_firth.py` | (template) Firth burden on the exome split MT |

## Reproducing

Run on the All of Us Spark/Dataproc environment. `from paths import init_hail; init_hail()`
handles requester-pays billing for the controlled dataset bucket.

## Citation

Deshpande V. Protective CARD9 Loss-of-Function Variants in IBD. *Gastroenterology* 2026 (in review).

Dataset: All of Us Research Program. Controlled Tier Curated Data Repository (CDR) v9. NIH; 2024.

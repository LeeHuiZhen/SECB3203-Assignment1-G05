# Variant Triage Service (SECB3203 Assignment 1)

> Replace the text in this template. The README must let a stranger install, run and test the
> project with the exact commands below. All data are synthetic teaching data, not clinical data.

## Group

- Group ID: G05
- Members: Tey Xin Yi (A24CS0201), Tan Hui Shan (A24CS0197), Lee Hui Zhen (A24CS0259), Nur Syafiqah (A24CS0167)

## What this project does

This project is an automated variant triage service that evaluates synthetic clinical genetic variants against a set of predefined prioritization rules. It takes a CSV file of variant calls and a JSON configuration file of thresholds as inputs. It outputs a processed CSV containing classification decisions and a summary text report highlighting the top-ranked variants.

## Set up

```
python -m venv .venv
.venv\Scripts\activate (Windows)
pip install -r requirements.txt
```

## Run

python src/a1_triage.py data/variants.csv data/params.json results
Running this command generates two files in the results/ folder: triage.csv and report.txt

## Test and lint

```
python -m pytest
ruff check src
```

## Our parameters

Our thresholds, priority genes and top_k are in data/params.json (
  "min_depth": 12,
  "min_quality": 80,
  "priority_genes": [ "BRCA1", "MLH1", "TP53", "KRAS", "APC"
  ],
  "top_k": 5).
They are read at run time and passed to the functions; they are not typed into the rules.

## Design

See [docs/design.md] for our system decomposition, the six-rule `classify_variant` pseudocode and flowchart, and a manual hand trace of sample variants (`v1`–`v6`, `v8`, `v25`). It also outlines our boundary and edge-case test plan alongside our group's implementation and code-review workflow.

## Limitations

- **Synthetic data only:** All input variants in `data/variants.csv` are synthetic teaching data, so this service is strictly for educational use and cannot be used for real clinical diagnosis or medical decisions.
- **Simplified classification rules:** Triage decisions rely solely on read `depth`, `quality`, predicted `impact` labels, and a static `priority_genes` list, without accounting for population allele frequencies, clinical databases (such as ClinVar), or zygosity.
- **Fixed linear rule order:** The six rules evaluate sequentially and stop at the first match (`depth` before `quality`, and quality control before gene/impact), meaning a high-impact variant in a priority gene is immediately excluded if it falls slightly below `min_depth` (12) or `min_quality` (80).

## Who did what

| Member | Main contributions | Commits |
|---|---|---|
| Lee Hui Zhen | Implemented `classify_variant()` & `triage()` in `src/a1_triage.py`, normal/boundary tests in `tests/test_a1_triage.py`, Parts 1 & 2 (decomposition, pseudocode, flowchart) in `docs/design.md`, and repo/contract setup (`GROUP_CONTRACT.md`). | <number> |
| Tey Xin Yi | Implemented `decision_counts()`, `impact_counts()`, & `gene_summary()` in `src/a1_triage.py`, messy-text/empty/zero-count tests in `tests/test_a1_triage.py`, Part 3 Batch A hand-trace (`v1`–`v4`) in `docs/design.md` and `AI_USE_LOG.md` | <number> |
| Tan Hui Shan | Implemented `rank_variants()` in `src/a1_triage.py`, tie-breaker/boundary/`ValueError` tests in `tests/test_a1_triage.py`, Part 3 Batch B hand-trace (`v5`–`v6` + 2 extra rows) in `docs/design.md`, and `README.md` setup/run/parameter sections. | <number> |
| Nur Syafiqah |Implemented `results_to_csv()` & `build_report()` in `src/a1_triage.py`, output format & end-to-end CLI tests in `tests/test_a1_triage.py`, Parts 4 & 5 (test plan & work plan) in `docs/design.md`, and `README.md` limitations/final verification. | <number> |

## AI use

Our group used AI to assist with this assignment; see our detailed prompts and usage in AI_USE_LOG.md.

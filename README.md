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

Our thresholds, priority genes and top_k are in data/params.json ("min_depth": 12,
  "min_quality": 80,
  "priority_genes": [
    "BRCA1",
    "MLH1",
    "TP53",
    "KRAS",
    "APC"
  ],
  "top_k": 5).
They are read at run time and passed to the functions; they are not typed into the rules.

## Design

<Link to docs/design.md and say in two sentences what it contains.>

## Limitations

<At least two honest limitations, for example: rules use depth, quality and impact only; the data are synthetic.>

## Who did what

| Member | Main contributions | Commits |
|---|---|---|
| Lee Hui Zhen | <files or functions> | <number> |
| Tey Xin Yi | <files or functions> | <number> |
| Tan Hui Shan | <files or functions> | <number> |
| Nur Syafiqah | <files or functions> | <number> |

## AI use

Our group used AI to assist with this assignment; see our detailed prompts and usage in AI_USE_LOG.md.

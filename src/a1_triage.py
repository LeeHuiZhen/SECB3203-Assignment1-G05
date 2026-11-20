"""Assignment 1 - clinical variant triage service (synthetic teaching data only).

Reads variant calls, applies ordered triage rules with named thresholds, records a
reason for every decision and produces summaries, a ranked top-k list, a CSV text
and a short text report. Nothing here is clinical advice.
"""
import csv
import io
import json
import sys
from pathlib import Path

DECISIONS = ("prioritize", "review", "exclude")
IMPACT_ORDER = ("high", "moderate", "low", "modifier")
PRIORITY_IMPACTS = frozenset({"high", "moderate"})
CSV_COLUMNS = [
    "variant", "gene", "chrom", "pos", "depth", "quality", "impact", "decision", "reason",
]
CLI_ARGUMENTS = 3
DECIMALS = 1


def load_variants(path) -> list[dict]:
    """Read variants.csv into a list of dicts. Every value stays text (Week 6 explains how)."""
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def load_params(path) -> dict:
    """Read the group parameters (data/params.json) into a dict."""
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def classify_variant(row: dict, params: dict) -> tuple[str, str]:
    """Return (decision, reason) for one variant row.

    Rules run in this order and the first rule that fires decides:
      1. depth < params["min_depth"]                      -> exclude (low depth)
      2. quality < params["min_quality"]                  -> exclude (low quality)
      3. priority gene and impact high or moderate        -> prioritize
      4. priority gene and impact low or modifier         -> review
      5. other gene and impact high or moderate           -> review
      6. other gene and impact low or modifier            -> exclude
    Gene symbols and impact labels are compared after strip() and case folding.
    depth, quality and pos may arrive as text.
    """
    depth = int(row["depth"])
    quality = int(row["quality"])
    gene = row["gene"].strip().upper()
    impact = row["impact"].strip().lower()

    min_depth = int(params["min_depth"])
    min_quality = int(params["min_quality"])
    priority_genes = {g.strip().upper() for g in params["priority_genes"]}

    if depth < min_depth:
        return ("exclude", f"Rule 1: depth {depth} < min_depth {min_depth}")
    if quality < min_quality:
        return ("exclude", f"Rule 2: quality {quality} < min_quality {min_quality}")

    is_priority = gene in priority_genes
    is_high_or_mod = impact in PRIORITY_IMPACTS

    if is_priority and is_high_or_mod:
        return ("prioritize", f"Rule 3: priority gene {gene} with {impact} impact")
    if is_priority:
        return ("review", f"Rule 4: priority gene {gene} with {impact} impact")
    if is_high_or_mod:
        return ("review", f"Rule 5: non-priority gene {gene} with {impact} impact")
    return ("exclude", f"Rule 6: non-priority gene {gene} with {impact} impact")


def triage(rows: list[dict], params: dict) -> list[dict]:
    """Classify every row. Returns NEW dicts (row fields plus decision and reason), same order.

    The input rows and params are never modified.
    """
    results: list[dict] = []
    for row in rows:
        decision, reason = classify_variant(row, params)
        results.append({**row, "decision": decision, "reason": reason})
    return results

def decision_counts(results: list[dict]) -> dict[str, int]:
    """Number of results per decision; keys are always prioritize, review, exclude (in order)."""
    counts={"prioritize": 0, "review": 0, "exclude": 0}

    for row in results:
        decision = row["decision"].strip().lower()
        if decision in counts:
            counts[decision] += 1

    return counts

def impact_counts(results: list[dict]) -> dict[str, int]:
    """Impact counts over variants that were NOT excluded.
    Keys are always high, moderate, low, modifier (in that order), zeros included.
    """
    counts = {"high": 0, "moderate": 0, "low": 0, "modifier": 0}

    for row in results:
        if row["decision"].strip().lower() == "exclude":
            continue

        impact = row["impact"].strip().lower()
        if impact in counts:
            counts[impact] += 1

    return counts


def gene_summary(results: list[dict]) -> dict[str, dict]:
    """Per-gene summary, genes in alphabetical order.

    Each value is {"total": n, "prioritize": a, "review": b, "exclude": c, "mean_depth": d}
    where mean_depth is the mean depth of ALL the gene's variants, rounded to 1 decimal.
    """
    if not results:
        return {}
    grouped = {}
    for row in results:
        gene = row["gene"].strip().upper()
        decision = row["decision"].strip().lower()
        depth = int(row["depth"])
        if gene not in grouped:
            grouped[gene] = {"total": 0, "prioritize": 0, "review": 0, "exclude": 0, "depth_sum": 0}
        grouped[gene]["total"] += 1
        grouped[gene]["depth_sum"] += depth
        if decision in DECISIONS:
            grouped[gene][decision] += 1

    summary = {}
    for gene in sorted(grouped.keys()):

        stats = grouped[gene]
        mean_depth = round(stats["depth_sum"] / stats["total"], DECIMALS)
        summary[gene] = {
            "total": stats["total"],
            "prioritize": stats["prioritize"],
            "review": stats["review"],
            "exclude": stats["exclude"],
            "mean_depth": mean_depth}
    return summary





def rank_variants(results: list[dict], k: int) -> list[dict]:
    """Top k variants that were not excluded, best first.

    Sort by: prioritize before review, then impact (high first), then higher quality,
    then higher depth, then smaller pos. Fewer than k are returned if fewer qualify.

    Raises:
        ValueError: if k is negative.
    """
    if k < 0:
        raise ValueError("k must be non-negative")

    decision_rank = {dec: i for i, dec in enumerate(DECISIONS)}
    impact_rank = {imp: i for i, imp in enumerate(IMPACT_ORDER)}

    return sorted(
        (row for row in results if row["decision"].strip().lower() != "exclude"),
        key=lambda row: (
            decision_rank.get(row["decision"].strip().lower(), len(decision_rank)),
            impact_rank.get(row["impact"].strip().lower(), len(impact_rank)),
            -int(row["quality"]),
            -int(row["depth"]),
            int(row["pos"]),
        ),
    )[:k]


def results_to_csv(results: list[dict]) -> str:
    """CSV text: a header line (CSV_COLUMNS) and one line per result in the given order.

    Every line ends with a newline. Reason text contains no commas, so no quoting is needed.
    """
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(CSV_COLUMNS)

    for row in results:
        values = []
        for column in CSV_COLUMNS:
            values.append(row[column])
        writer.writerow(values)
    return output.getvalue()


def build_report(results: list[dict], params: dict) -> str:
    """Short text report; the line formats are fixed so the report can be checked.

    Lines: title, 'Thresholds: min_depth=D min_quality=Q', 'Priority genes: A, B, ...',
    'Variants: N', one 'decision: count' line per decision, a blank line,
    'Top K variants' and then 'rank. variant | gene | impact | decision' lines.
    """
    counts = decision_counts(results)

    min_depth = params["min_depth"]
    min_quality = params["min_quality"]
    priority_genes = ", ".join(params["priority_genes"])
    top_k = params["top_k"]
    ranked = rank_variants(results, top_k)

    lines = [
        "Variant triage report (synthetic teaching data)",
        f"Thresholds: min_depth={min_depth} min_quality={min_quality}",
        f"Priority genes: {priority_genes}",
        f"Variants: {len(results)}",
        f"prioritize: {counts['prioritize']}",
        f"review: {counts['review']}",
        f"exclude: {counts['exclude']}",
        "",
        f"Top {top_k} variants"
    ]

    for number, row in enumerate(ranked, start=1):
        line = (
            f"{number}. {row['variant']} | "
            f"{row['gene']} | "
            f"{row['impact']} | "
            f"{row['decision']}"
        )
        lines.append(line)
    return "\n".join(lines) + "\n"



def main(argv: list[str] | None = None) -> int:
    """Command line: python src/a1_triage.py VARIANTS_CSV PARAMS_JSON OUT_DIR."""
    args = sys.argv[1:] if argv is None else argv
    if len(args) != CLI_ARGUMENTS:
        print("usage: python src/a1_triage.py data/variants.csv data/params.json results")
        return 2
    variants_path, params_path, out_dir = args
    rows = load_variants(variants_path)
    params = load_params(params_path)
    results = triage(rows, params)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "triage.csv").write_text(results_to_csv(results), encoding="utf-8")
    report = build_report(results, params)
    (out / "report.txt").write_text(report, encoding="utf-8")
    print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

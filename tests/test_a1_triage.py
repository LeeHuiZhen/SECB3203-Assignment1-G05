import pytest

from a1_triage import (
    CSV_COLUMNS,
    build_report,
    classify_variant,
    decision_counts,
    impact_counts,
    gene_summary,
    rank_variants,
    results_to_csv,
    triage,
)

EXPECTED_LINE_COUNT = 2

G05_PARAMS = {
    "min_depth": 12,
    "min_quality": 80,
    "priority_genes": ["BRCA1", "MLH1", "TP53", "KRAS", "APC"],
    "top_k": 5,
}


def make_variant(
    variant="v1",
    gene="BRCA1",
    depth="30",
    quality="95",
    impact="high",
    pos="1000",
):
    return {
        "variant": variant,
        "gene": gene,
        "chrom": "17",
        "pos": pos,
        "ref": "A",
        "alt": "G",
        "depth": depth,
        "quality": quality,
        "impact": impact,
    }


def test_classify_variant_all_six_rules():
    """Normal cases covering Rules 1 to 6 and comma-free reasons."""
    cases = [
        (make_variant(depth="11"), "exclude"),
        (make_variant(depth="20", quality="79"), "exclude"),
        (make_variant(gene="TP53", impact="moderate"), "prioritize"),
        (make_variant(gene="BRCA1", impact="low"), "review"),
        (make_variant(gene="CFTR", impact="high"), "review"),
        (make_variant(gene="PTEN", impact="modifier"), "exclude"),
    ]
    for row, expected_decision in cases:
        decision, reason = classify_variant(row, G05_PARAMS)
        assert decision == expected_decision
        assert "," not in reason


def test_classify_variant_g05_boundaries():
    """Boundary cases at Group G05 thresholds: min_depth=12 and min_quality=80."""
    assert classify_variant(make_variant(depth="11", quality="90"), G05_PARAMS)[0] == "exclude"
    assert classify_variant(make_variant(depth="12", quality="90"), G05_PARAMS)[0] == "prioritize"
    assert classify_variant(make_variant(depth="13", quality="90"), G05_PARAMS)[0] == "prioritize"

    assert classify_variant(make_variant(depth="20", quality="79"), G05_PARAMS)[0] == "exclude"
    assert classify_variant(make_variant(depth="20", quality="80"), G05_PARAMS)[0] == "prioritize"
    assert classify_variant(make_variant(depth="20", quality="81"), G05_PARAMS)[0] == "prioritize"


def test_classify_variant_rule_order_and_messy_text():
    """Depth rule fires before quality rule; whitespace and case are normalized."""
    decision, reason = classify_variant(make_variant(depth="5", quality="20"), G05_PARAMS)
    assert decision == "exclude"
    assert "depth" in reason

    messy_row = make_variant(gene="  brca1 ", impact=" MODERATE ")
    assert classify_variant(messy_row, G05_PARAMS)[0] == "prioritize"


def test_triage_does_not_mutate_inputs():
    """triage returns new dicts and leaves original rows and params unchanged."""
    original_rows = [make_variant(variant="v1"), make_variant(variant="v2", depth="5")]
    snapshot = [dict(r) for r in original_rows]
    params_snapshot = dict(G05_PARAMS)

    results = triage(original_rows, G05_PARAMS)
    assert original_rows == snapshot
    assert G05_PARAMS == params_snapshot
    assert results[0] is not original_rows[0]


def test_summaries_empty_input():
    result = decision_counts([])
    assert result == {"prioritize": 0, "review": 0, "exclude": 0}
    assert list(result.keys()) == ["prioritize", "review", "exclude"]

    assert impact_counts([]) == {"high": 0, "moderate": 0, "low": 0, "modifier": 0}
    assert gene_summary([]) == {}


def test_summaries_zero_counts():
    sample1 = {"decision": "exclude", "impact": "high", "gene": "TP53", "depth": "20"}
    sample2 = {"decision": "exclude", "impact": "high", "gene": "TP53", "depth": "20"}
    rows = [sample1, sample2]
    assert decision_counts(rows) == {"prioritize": 0, "review": 0, "exclude": 2}
    assert impact_counts(rows) == {"high": 0, "moderate": 0, "low": 0, "modifier": 0}
    assert gene_summary(rows) == {
        "TP53": {
            "total": 2,
            "prioritize": 0,
            "review": 0,
            "exclude": 2,
            "mean_depth": 20.0,
        }
    }


def test_summaries_messy_text():
    sample1 = {"gene": " brca1 ", "depth": "10", "impact": " HIGH ", "decision": " PRIORITIZE "}
    sample2 = {"gene": "BRCA1", "depth": 15, "impact": "Moderate", "decision": " review "}
    rows = [sample1, sample2]
    assert decision_counts(rows) == {"prioritize": 1, "review": 1, "exclude": 0}
    assert impact_counts(rows) == {"high": 1, "moderate": 1, "low": 0, "modifier": 0}
    assert gene_summary(rows) == {
        "BRCA1": {
            "total": 2,
            "prioritize": 1,
            "review": 1,
            "exclude": 0,
            "mean_depth": 12.5,
        }
    }


def test_rank_variants_invalid_input():
    sample1 = {"decision": "review", "impact": "low", "quality": "95", "depth": "31", "pos": "85849005"}
    sample2 = {"decision": "review", "impact": "low", "quality": "95", "depth": "31", "pos": "85849006"}
    rows = [sample1, sample2]
    with pytest.raises(ValueError):
        rank_variants(rows, -1)


def test_rank_variants():
    sample1 = {"decision": "review", "impact": "low", "quality": "95", "depth": "31", "pos": "85849005"}
    sample2 = {"decision": "review", "impact": "low", "quality": "95", "depth": "31", "pos": "85849006"}
    rows = [sample1, sample2]
    assert rank_variants(rows, 0) == []
    assert rank_variants(rows, 2) == [sample1, sample2]
    assert rank_variants(rows, 10) == [sample1, sample2]


def test_results_to_csv_content():
    results = [
        {
            "variant": "v01",
            "gene": "BRCA1",
            "chrom": "17",
            "pos": "43044295",
            "depth": "30",
            "quality": "95",
            "impact": "high",
            "decision": "prioritize",
            "reason": "Rule 3: priority gene BRCA1 with high impact",
        }
    ]
    csv_text = results_to_csv(results)
    lines = csv_text.splitlines()

    assert lines[0] == ",".join(CSV_COLUMNS)
    assert len(lines) == EXPECTED_LINE_COUNT
    assert lines[1].startswith("v01,BRCA1,17,43044295")


def test_results_to_csv_empty_input():
    csv_text = results_to_csv([])
    assert csv_text == ",".join(CSV_COLUMNS) + "\n"


def test_build_report():
    results = [
        {
            "variant": "v01",
            "gene": "BRCA1",
            "chrom": "17",
            "pos": "43044295",
            "depth": "30",
            "quality": "95",
            "impact": "high",
            "decision": "prioritize",
            "reason": "Rule 3: priority gene BRCA1 with high impact",
        },
        {
            "variant": "v02",
            "gene": "CFTR",
            "chrom": "7",
            "pos": "117559590",
            "depth": "20",
            "quality": "90",
            "impact": "low",
            "decision": "exclude",
            "reason": "Rule 6: non-priority gene CFTR with low impact",
        },
    ]

    params = {
        "min_depth": 12,
        "min_quality": 80,
        "priority_genes": ["BRCA1", "TP53"],
        "top_k": 5,
    }

    report = build_report(results, params)

    assert "Thresholds: min_depth=12 min_quality=80" in report
    assert "Priority genes: BRCA1, TP53" in report
    assert "Variants: 2" in report
    assert "prioritize: 1" in report
    assert "review: 0" in report
    assert "exclude: 1" in report
    assert "Top 5 variants" in report
    assert "1. v01 | BRCA1 | high | prioritize" in report
    assert report.endswith("\n")

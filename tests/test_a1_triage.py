from a1_triage import (
    CSV_COLUMNS,
    classify_variant,
    decision_counts,
    impact_counts,
    gene_summary,
    rank_variants,
    results_to_csv,
    triage,
)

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
    assert gene_summary(rows) == {"TP53": {"total": 2, "prioritize": 0, "review": 0, "exclude": 2, "mean_depth": 20.0}}

def test_summaries_messy_text():
    sample1 = {"gene": " brca1 ", "depth": "10", "impact": " HIGH ", "decision": " PRIORITIZE "}
    sample2 = {"gene": "BRCA1", "depth": 15, "impact": "Moderate", "decision": " review "}
    rows = [sample1, sample2]
    assert decision_counts(rows) == {"prioritize": 1, "review": 1, "exclude": 0}
    assert impact_counts(rows) == {"high": 1, "moderate": 1, "low": 0, "modifier": 0}
    assert gene_summary(rows) == {"BRCA1": {"total": 2, "prioritize": 1, "review": 1, "exclude": 0, "mean_depth": 12.5}}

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

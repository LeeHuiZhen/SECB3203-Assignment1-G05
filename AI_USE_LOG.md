# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Assignment 1
- Student name: Lee Hui Zhen, Tey Xin Yi, Tan Hui Shan, Nur Syafiqah
- Matric no: A24CS0259, A24CS0201, A24CS0197, A24CS0167
- Group ID: G05
- AI level: 1
- Tools cited: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com; OpenAI (2026). ChatGPT. Retrieved 20 November 2026 from https://chatgpt.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 20 November 2026, 10:35 AM
- Tool: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com
- Purpose: hint
- Prompt: right now teach me how to complete decision_counts(), impact_counts(), gene_summary(), with their suitable syntaxes in a1_triangle.py, do not give any answers
- Output: Provided step-by-step conceptual guidance on initializing fixed-order dictionaries with zero counts, skipping excluded variants in impact_counts(), grouping by sorted gene keys, and rounding mean_depth across all variants per gene.
- Verified by: Tested the written functions with python -m pytest and read the function docstrings in src/a1_triage.py.
- My change: Wrote the Python implementations for decision_counts, impact_counts, and gene_summary myself based on the structural hints.
- Used in: src/a1_triage.py (decision_counts, impact_counts, gene_summary)

## Entry 2

- Date: 20 November 2026, 12:38 AM
- Tool: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com
- Purpose: review
- Prompt: Help me check whether my answer is correct, the constant at the top of the file is also given
- Output: Reviewed my code screenshots and identified bugs including variable shadowing (dict), string overwriting instead of integer incrementing, case mismatch on DECISIONS, dictionary vs. set syntax, indentation inside loops, and an unnecessary else after continue.
- Verified by: Ran python -m pytest -v to verify all visible tests for the summary functions passed.
- My change: Corrected variable names, fixed dictionary indexing and loop indentation, added DECIMALS = 1, and removed the redundant else block.
- Used in: src/a1_triage.py (decision_counts, impact_counts, gene_summary)

## Entry 3

- Date: 20 November 2026, 12:46 AM
- Tool: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com
- Purpose: debug
- Prompt: i cannot run pytest yet because my team mates havent finish their part yet, the attached photo is the error occured after i run ruff chekc src, is it because i have to wait for my teammates first
- Output: Explained how to invoke ruff via python -m ruff check src, what W293 (whitespace on blank lines) and E501 (line length > 110) mean, how to wrap long dictionary literals, and how to run pytest -v.
- Verified by: Ran python -m ruff check src --fix and python -m pytest -v in PowerShell.
- My change: Wrapped the long summary[gene] dictionary across multiple lines and removed trailing whitespace on blank lines.
- Used in: src/a1_triage.py (gene_summary formatting)

## Entry 4

- Date: 20 November 2026, 11:05 AM
- Tool: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com
- Purpose: tests-plan
- Prompt: Guide me how to write tests for Messy text (.strip(), .lower()), zero-count & empty input tests, do not give me answers.
- Output: Explained how to structure three pytest test functions in tests/test_a1_triage.py covering empty list inputs, zero-count preservation with excluded-variant filtering in impact_counts, and case/whitespace normalization in gene_summary.
- Verified by: Read the function specifications in src/a1_triage.py and ran pytest on the new test functions.
- My change: Wrote test_summaries_empty_input, test_summaries_zero_counts, and test_summaries_messy_text in tests/test_a1_triage.py myself using custom sample dictionaries.
- Used in: tests/test_a1_triage.py (test_summaries_empty_input, test_summaries_zero_counts, test_summaries_messy_text)

## Entry 5

- Date: 20 November 2026, 11:15 AM
- Tool: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com
- Purpose: debug
- Prompt: help me check whether my pytest functions are correct, and after i command powershell to execute my file it write there's no module named pytest, why and how to fix it
- Output: Explained how to invoke pytest using the virtual environment (.venv\Scripts\python.exe -m pytest) and identified test bugs including calling .keys() on results_to_csv instead of the returned dict, passing two dict arguments instead of a list, and mismatched expected counts in test_summaries_messy_text.
- Verified by: Executed .\.venv\Scripts\python.exe -m pytest tests/test_a1_triage.py -v in PowerShell and confirmed all tests passed.
- My change: Wrapped sample dictionaries into lists, fixed the keys() assertion and expected dictionary values, and ran pytest using the virtual environment interpreter.
- Used in: tests/test_a1_triage.py (test_summaries_empty_input, test_summaries_zero_counts, test_summaries_messy_text)

## Entry 6

- Date: 20 November 2026, 01:45 PM
- Tool: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com
- Purpose: hint
- Prompt: The json file listed top_k=5, any term or keyword I need to add for function rank_variants() to ensure variants are not excluded, best first, at most k?
- Output: Clarified that `[:k]` must use in `rank_variants()` so the function dynamically slices the sorted list according to the runtime `top_k` parameter read from `data/params.json`, while filtering out `"exclude"` decisions and ordering best-first via `sorted()`.
- Verified by: Checked the `rank_variants` docstring in `src/a1_triage.py` and verified `top_k = 5` in `data/params.json`.
- My change: Retained `[:k]` at the end of `rank_variants()` alongside the `"exclude"` filter and 5-level `sorted()` key, then verified dynamic slicing with `pytest`.
- Used in: src/a1_triage.py (rank_variants)

## Entry 7

- Date: 20 November 2026, 02:00 PM
- Tool: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com
- Purpose: tests-plan
- Prompt: How many sample variants I need to create here? Can I just take the data from the variants.csv given?
- Output: Explained that two sample variants from `data/variants.csv` (such as `v28`) are sufficient when formatted as minimal dictionaries containing only the keys used by `rank_variants()` (`decision`, `impact`, `quality`, `depth`, `pos`), wrapped in a list rather than a tuple, and used to test quality tie-breakers, `k = 0`, oversized `k`, and `pytest.raises(ValueError)` for negative `k`.
- Verified by: Executed `pytest tests/test_a1_triage.py` locally and confirmed all ranking and boundary tests passed.
- My change: Defined separate mock variant dictionaries (`sample1`, `sample2`) in `tests/test_a1_triage.py` to test tie-breaking, zero/large `k` boundaries, and negative `k` error raising.
- Used in: tests/test_a1_triage.py (test_rank_variants_quality_tiebreaker, test_rank_variants_boundaries)

## Entry 8

- Date: 20 November 2026, 02:20 PM
- Tool: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com
- Purpose: other
- Prompt: Review our design.md, summarize it in few sentences
- Output: Summarized `docs/design.md` into a concise overview covering system decomposition, the six-rule `classify_variant` pseudocode and flowchart, manual hand traces (`v1`–`v6`, `v8`, `v25`), and the test/work plan for the Design section of `README.md`.
- Verified by: Checked the summary against `docs/design.md` to ensure the thresholds (`min_depth = 12`, `min_quality = 80`, `top_k = 5`) and traced variant IDs matched accurately.
- My change: Added the concise design summary and markdown link to `docs/design.md` under the `## Design` section of `README.md`.
- Used in: README.md (Design)

## Entry 9

- Date: 20 November 2026, 10:15 AM
- Tool: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com
- Purpose: explain
- Prompt: for classify_variant, why need check depth and quality before priority_genes, and if depth == min_depth is pass or exclude?
- Output: Explained that QC thresholds must be checked first so low-depth or low-quality variants are excluded immediately even in priority genes, and that boundaries are inclusive (depth < min_depth excludes, so depth == 12 passes).
- Verified by: Checked the six-rule table in the Assignment 1 brief and hand-traced rows v1 to v6 from data/variants.csv with min_depth=12 and min_quality=80.
- My change: Implemented the six rules in strict order using < for min_depth and min_quality in docs/design.md and src/a1_triage.py.
- Used in: docs/design.md (Section 1 & 2), src/a1_triage.py (classify_variant)

## Entry 10

- Date: 20 November 2026, 11:30 AM
- Tool: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com
- Purpose: hint
- Prompt: how to convert depth and quality to int and normalize gene and impact safely if csv got space or capital letter, and in triage how to return new list without changing original rows?
- Output: Explained converting depth and quality with int(), normalizing gene via .strip().upper() and impact via .strip().lower(), and unpacking each row into a new dictionary ({**row, "decision": decision, "reason": reason}) inside a new list in triage.
- Verified by: Ran python -m pytest and ruff check src in PowerShell to confirm rules, type conversion, and input immutability passed.
- My change: Added normalization in classify_variant and dictionary unpacking into a new list in triage without mutating the input rows or params.
- Used in: src/a1_triage.py (classify_variant, triage)

## Entry 11

- Date: 20 November 2026, 03:00 PM
- Tool: OpenAI (2026). ChatGPT. Retrieved 20 November 2026 from https://chatgpt.com
- Purpose: hint
- Prompt: what should i consider when converting a list of processed variant dictionaries into CSV output? Explain how the CSV header, column order, row formatting, and report parameters should be handled according to the assignment specifications
- Output: Explained the relationship between the CSV column definitions and variant dictionary fields, the importance of maintaining the required column order, and the report components that should be generated using the supplied parameters
- Verified by: Executed the application using the provided CSV and JSON input files and inspected the generated triage.csv and report.txt
- My change: Implemented results_to_csv() and build_report() according to the required output specifications and verified their integration with the main application
- Used in: src/a1_triage.py (results_to_csv, build_report)

## Entry 12

- Date: 20 November 2026, 03:30 PM
- Tool: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com
- Purpose: tests-plan
- Prompt: what normal and boundary test cases i should add in test_a1_triage.py for classify_variant and triage using our group params?
- Output: Suggested testing all six rules with comma-free reasons, boundary values around min_depth=12 (11, 12, 13) and min_quality=80 (79, 80, 81), depth-before-quality rule precedence, whitespace/case normalization, and verifying triage() does not mutate input rows or params.
- Verified by: Ran python -m pytest and ruff check src tests after adding the four test functions to tests/test_a1_triage.py.
- My change: Wrote test_classify_variant_all_six_rules, test_classify_variant_g05_boundaries, test_classify_variant_rule_order_and_messy_text, and test_triage_does_not_mutate_inputs in tests/test_a1_triage.py.
- Used in: tests/test_a1_triage.py (classify_variant and triage tests)

## Entry 13

- Date: 20 November 2026, 03:50 PM
- Tool: OpenAI (2026). ChatGPT. Retrieved 20 November 2026 from https://chatgpt.com
- Purpose: explain
- Prompt: what is the difference between a test plan and a work plan in software development documentation? Explain what information should be included in each section and how test scenarios, member responsibilities, and development activities can be organised clearly
- Output: Explained the purpose of each section and suggested organising test cases, expected results, member responsibilities, verification methods, and development activities into structured markdown tables
- Verified by: Compared the completed sections with the assignment requirements and reviewed the markdown preview
- My change: Prepared the test plan and work plan for the group, including testing categories, assigned responsibilities, development sequence, and collaboration activities
- Used in: docs/design.md (Sections 4 and 5)


## Group signatures

- Signed: Lee Hui Zhen, A24CS0259, 20 Nov 2026
- 
- Signed: Tan Hui Shan, A24CS0197, 20 Nov 2026
- 
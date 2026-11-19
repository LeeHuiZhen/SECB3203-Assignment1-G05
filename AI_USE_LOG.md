# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Assignment 1
- Student name: Lim Hui Zhen, Tey Xin Yi, Tan Hui Shan, Nur Syafiqah
- Matric no: 
- Group ID: G05
- AI level: 1
- Tools cited: Google (2026). Gemini. Retrieved 20 November 2026 from https://gemini.google.com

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
<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->

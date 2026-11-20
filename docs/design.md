# Design - Variant Triage Service

Write this BEFORE you write the code, then keep it up to date. It is marked by the lecturer.
Use your own words, your own thresholds and your own data. Delete the guidance in italics.

Group ID: G05      Thresholds from data/params.json: min_depth = 12, min_quality = 80, top_k = 5

## 1. Decomposition

| Question | Our answer |
|---|---|
| Input | Variant rows from `data/variants.csv` (each row is a dict with `variant`, `gene`, `chrom`, `pos`, `ref`, `alt`, `depth`, `quality`, `impact` arriving as strings) and `params` from `data/params.json` (`min_depth`, `min_quality`, `priority_genes`, `top_k`). |
| Output | Per variant: `(decision, reason)` where `decision` is `"prioritize"`, `"review"`, or `"exclude"` and `reason` is a comma-free explanation string. Module outputs: triaged variant dicts, decision counts, non-excluded impact counts, alphabetical per-gene summary with mean depth, ranked top-k list, CSV text, and a plain-text report. |
| Constraints (named thresholds, what happens at exactly the threshold) | Thresholds come from `params` (`min_depth`, `min_quality`, `priority_genes`, `top_k`) with no hardcoded numbers in rules. Boundaries are inclusive: `depth == min_depth` (12) and `quality == min_quality` (80) both pass QC. Gene symbols and impact labels are compared after `.strip()` and case folding. Reasons must not contain commas. Input lists and dicts are never modified. |
| Rule order and why the order matters | Rules run strictly from Rule 1 to Rule 6, and the first matching rule decides. QC rules (`depth` first, then `quality`) run before gene/impact rules so low-confidence calls are excluded immediately even if they hit a priority gene with high impact; checking `depth` before `quality` ensures a variant failing both reports low `depth`. |
| Out of scope | Real clinical variant classification, published clinical guidelines, real patient data, and external libraries (NumPy, pandas, or classes). |

## 2. Pseudocode or flowchart of classify_variant

### Pseudocode

```text
FUNCTION classify_variant(row, params):
    SET depth = INT(row["depth"])
    SET quality = INT(row["quality"])
    SET gene = UPPER(STRIP(row["gene"]))
    SET impact = LOWER(STRIP(row["impact"]))

    SET min_depth = params["min_depth"]
    SET min_quality = params["min_quality"]
    SET priority_genes = SET of UPPER(STRIP(g)) for g in params["priority_genes"]
    SET priority_impacts = {"high", "moderate"}

    IF depth < min_depth THEN
        RETURN ("exclude", "Rule 1: depth " + depth + " < min_depth " + min_depth)
    ELSE IF quality < min_quality THEN
        RETURN ("exclude", "Rule 2: quality " + quality + " < min_quality " + min_quality)
    ELSE IF gene IN priority_genes AND impact IN priority_impacts THEN
        RETURN ("prioritize", "Rule 3: priority gene " + gene + " with " + impact + " impact")
    ELSE IF gene IN priority_genes THEN
        RETURN ("review", "Rule 4: priority gene " + gene + " with " + impact + " impact")
    ELSE IF impact IN priority_impacts THEN
        RETURN ("review", "Rule 5: non-priority gene " + gene + " with " + impact + " impact")
    ELSE
        RETURN ("exclude", "Rule 6: non-priority gene " + gene + " with " + impact + " impact")
    END IF
END FUNCTION
```

### Flowchart

```mermaid
flowchart TD
    Start([Start: classify_variant]) --> Parse[Convert depth & quality to int;<br>strip & normalize gene and impact]
    Parse --> R1{Rule 1:<br>depth < min_depth?}
    R1 -- Yes --> E1[Return 'exclude'<br>low depth]
    R1 -- No --> R2{Rule 2:<br>quality < min_quality?}
    R2 -- Yes --> E2[Return 'exclude'<br>low quality]
    R2 -- No --> IsPrio{Is gene in<br>priority_genes?}
    IsPrio -- Yes --> R3{Rule 3:<br>impact is high<br>or moderate?}
    R3 -- Yes --> P3[Return 'prioritize'<br>priority gene + high/moderate]
    R3 -- No --> Rev4[Rule 4: Return 'review'<br>priority gene + low/modifier]
    IsPrio -- No --> R5{Rule 5:<br>impact is high<br>or moderate?}
    R5 -- Yes --> Rev5[Return 'review'<br>non-priority gene + high/moderate]
    R5 -- No --> E6[Rule 6: Return 'exclude'<br>non-priority gene + low/modifier]
```

## 3. Hand trace

*Trace the first six rows of YOUR data/variants.csv (v1 to v6) with YOUR thresholds, then two more rows of your choice that reach rules 3 to 6. Do it by hand BEFORE you run your code, then compare with your code.*

| Variant | Gene | Depth | Quality | Impact | Rule that fires | Decision | Reason |
|---|---|---|---|---|---|---|---|
| v1 |ATM |9 |90 |modifier |Rule 1 |Exclude |depth 9 < min_depth 12 |
| v2 |KRAS |10 |90 |high |Rule 1 |Exclude |depth 10 < min_depth 12 |
| v3 |ATM |11 |90 |moderate |Rule 1 |Exclude |depth 11 < min_depth 12 |
| v4 |PTEN |30 |79 |high |Rule 2 |Exclude |quality 79 < min_quality 80 |
| v5 |CFTR |30  |80  |high |Rule 5 |Review |non-priority gene CFTR with impact high |
| v6 |PTEN |30 |81 |modifier |Rule 6 |Exclude |non-priority gene PTEN with impact modifier |
| v8 |BRCA1 |25 |100 |low |Rule 4 |review |priority gene BRCA1 with impact low |
| v25 |TP53 |27 |100 |high |Rule 3 |prioritize |priority gene TP53 with impact high |

## 4. Test plan

The following test cases are prepared to verify the correctness of the program. They cover normal inputs, boundary conditions, invalid inputs, and integration testing.

| Test Case | Input / Condition | Expected Result |
|---|---|---|
| Normal classification | BRCA1, depth 30, quality 95, high impact | prioritize |
| Priority gene with low impact | BRCA1, depth 30, quality 95, low impact | review |
| Non-priority gene with high impact | CFTR, depth 30, quality 95, high impact | review |
| Non-priority gene with low impact | PTEN, depth 30, quality 95, modifier impact | exclude |
| Minimum depth boundary | Depth = 12, other conditions valid | Passes depth check |
| Depth below threshold | Depth = 11 | exclude |
| Depth above threshold | Depth = 13, other conditions valid | Passes depth check |
| Minimum quality boundary | Quality = 80, other conditions valid | Passes quality check |
| Quality below threshold | Quality = 79 | exclude |
| Empty input | Empty result list | Returns appropriate empty results |
| Negative k | k = -1 | Raises ValueError |
| Zero k | k = 0 | Returns an empty list |
| k larger than input | k exceeds number of variants | Returns all available variants |
| Messy text input | Extra spaces or inconsistent letter cases | Normalizes values where applicable |
| CSV export | Pass results to results_to_csv() | Generates required CSV header and data rows |
| Report generation | Pass results and parameters to build_report() | Generates report with thresholds, counts, and top-k variants |
| End-to-end execution | Run application with provided CSV and JSON files | Generates triage.csv and report.txt |

| Verification | Command / Method | Expected Result |
|---|---|---|
| Automated testing | python -m pytest | All tests pass |
| Source-code checking | python -m ruff check src | No Ruff errors |
| Application execution | python src/a1_triage.py data/variants.csv data/params.json results | Application runs successfully |
| Output verification | Inspect results/triage.csv and results/report.txt | Both files contain expected output |


## 5. Work plan

The project is divided among four group members according to their assigned responsibilities. Each member implements and tests their assigned functions before integration.

### 5.1 Division of Responsibilities

| Member | Assigned Functions | Responsibilities | Verification |
|---|---|---|---|
| Lee Hui Zhen | classify_variant(), triage() | Implement classification rules and process variant records by attaching decisions and reasons. | Verify rule order, threshold conditions, and classification results. |
| Tey Xin Yi | decision_counts(), impact_counts(), gene_summary() | Generate decision counts, impact counts, and gene-based summaries. | Check summary values, gene grouping, alphabetical order, and mean depth. |
| Tan Hui Shan | rank_variants() | Rank variants and return the requested top-k results. | Check ranking order, tie handling, zero k, negative k, and k larger than input size. |
| Nur Syafiqah | results_to_csv(), build_report() | Export variant results into CSV format and generate the text-based report. Perform output verification and quality assurance. | Check CSV headers and rows, report contents, generated files, and end-to-end execution. |

### 5.2 Development Schedule

| Step | Activity | Description |
|---|---|---|
| 1 | Requirement analysis | Review assignment instructions, input data, and parameter settings. |
| 2 | Task allocation | Divide functions and responsibilities among the four members. |
| 3 | Design preparation | Prepare program decomposition, pseudocode, hand tracing, and test plan. |
| 4 | Function implementation | Each member implements their assigned functions. |
| 5 | Individual testing | Test functions using normal, boundary, invalid, and awkward inputs. |
| 6 | Code integration | Combine the completed functions into the main application. |
| 7 | Automated testing | Run the complete test suite and resolve test failures. |
| 8 | Code quality checking | Run Ruff to identify and resolve source-code issues. |
| 9 | Output verification | Execute the application and inspect the generated CSV and report files. |
| 10 | Final review | Check documentation, README, AI-use log, Git repository, and submission files. |

### 5.3 Collaboration and Code Review

| Activity | Description |
|---|---|
| Code review | Members review one another's implementations against the assignment requirements. |
| Testing | Members compare actual results with expected outputs and report issues. |
| Git collaboration | Each member commits their completed work to the shared Git repository. |
| Integration review | The group verifies that all functions work together correctly. |
| Final verification | The group checks the complete application and submission materials before submission. |
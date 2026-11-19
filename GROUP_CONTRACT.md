# Group contract - Assignment 1 (Variant Triage Service)

Complete this file in the first week, commit it, and do not delete the headings. Replace every
`<...>` placeholder with your own text. Delete the member and signature lines you do not need
(groups have 3 or 4 members). The marker checks that no `<...>` placeholder is left.

## 1. Group and members

- Group ID: G05
- Member 1: Lee Hui Zhen, A24CS0259, Designer & Core Rules Implementer (repo setup, decomposition/flowchart, classify_variant & triage)
- Member 2: Tey Xin Yi, A24CS0201, Coordinator & Summaries Implementer & Linting/Log Reviewer (hand trace v1-v4, summary functions, ruff check & AI log)
- Member 3: Tan Hui Shan, A24CS0197, Ranking Implementer & Documentation Lead (hand trace v5-v6 + 2 rows, rank_variants, ranking tests & README)
- Member 4: Nur Syafiqah binti Abdul Malek, A24CS0167, Export Implementer & QA Tester (test/work plan, CSV & report export, CLI output verification & final QA)

## 2. Roles

Suggested roles: coordinator (keeps the plan and the issue list), designer (docs/design.md and the
hand trace), implementer (src/a1_triage.py), tester (tests and ruff), reviewer (reads every change
before it is merged). Everybody writes code and everybody commits. Roles rotate after the first
two weeks. After the first week (once design and core functions are complete), members rotate into reviewer and tester duties so every member reviews at least one teammate's code, writes their own unit tests in tests/test_a1_triage.py, and understands all functions before the individual Q&A.

## 3. How we make decisions

We discuss face-to-face after class or in our WhatsApp group chat. We always try to reach a consensus first. If we have different opinions, we share our ideas and explain why, then take a group vote to decide. Any final decisions and task updates are noted down in our WhatsApp group chat so everyone stays updated.

## 4. Meetings and communication

We meet face-to-face after class to discuss our progress. If anyone cannot make it in person, we hold a quick Google Meet call at night when everyone is free. For daily updates and quick questions, we use our WhatsApp group chat, and every member replies within 4 hours normally.

## 5. Rules for Git and for code

- Every member works under their own name: `git config user.name` and `user.email` are set on every machine.
- Every member makes at least 3 commits of real work. Nobody commits for somebody else.
- Commit messages say what changed and why. Small commits are better than one big commit.
- Always run `git pull` before starting work, verify `python -m pytest` and `ruff check src` pass before pushing, and have at least one other member review changes to `src/a1_triage.py` or `docs/design.md` before final merge. Never edit `data/` or `ruff.toml`.

## 6. If someone does not contribute

We remind each other in our WhatsApp group chat so everyone finishes their assigned tasks on time or earlier. If a member is falling behind, we talk to them first to check if they are facing any problems with the code or Git and help them. If someone still does not contribute or make their commits, we will email the lecturer to inform her so she can adjust the marks fairly based on the commit history and individual Q&A.

## 7. Use of AI tools (see the Assignment 1 brief)

We keep ONE shared AI_USE_LOG.md. Each member writes their own entry immediately whenever they use an AI tool for tutoring (such as explaining concepts, debugging errors, or reviewing code under AI Level 1), and all four members cross-check the log together before final submission to ensure every prompt is accurate and follows Level 1 rules. Every member is responsible for the whole submission, including AI use by others, and
every member signs the log and this contract.

## 8. Signatures

- Signed: Tey Xin Yi, A24CS0201, 18 Nov 2026
- Signed: Lee Hui Zhen, A24CS0259, 19 Nov 2026
- Signed: <full name>, <matric number>, <date>
- Signed: Nur Syafiqah binti Abdul Malek, A24CS0167, 19 Nov 2026

# Mercury Store Security Assessment

**Submission folder:** `NOV_StudentID`  
**Scope:** Local analysis of the supplied fictional training fixtures only. No live target, database, DNS, or network connection was used. XSS is excluded.

## Contents
- `data/merged_urls.csv` — exact duplicate merge with original/canonical URL and source provenance.
- `data/excluded_urls.csv` — out-of-scope records and reasons.
- `data/triage.csv` — all matching project-specific review labels and matching keys/paths.
- `data/static_assets.csv` — retained static asset inventory.
- `results/count_summary.csv` — reconciled URL and category counts.
- `sqlmap_review.md` — interpretation of S01–S03 and safe parameterized query.
- `policies/` — pure local object, fetch, and authentication policy functions.
- `results/` — fixture outputs for all supplied cases and additional fail-closed tests.
- `tests/test_policies.py` — repeatable local acceptance checks.
- `final_report.pdf` — concise report (maximum two pages).

## Run locally
From this folder, run:

```bash
python tests/test_policies.py
```

Expected output: `All local fixture tests passed.`

## Evidence limitations
URL patterns are review leads, not findings. Scanner summaries are not raw scanner output. The supplied packet establishes no confirmed live vulnerability. The fetch policy evaluates supplied metadata labels only and does not resolve or contact destinations.

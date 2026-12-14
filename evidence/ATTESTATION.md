# Verified-data attestation

This document says, for everything CodeSentinel and its validation print, where the value comes from and whether anything checked it.
It is written so that a reader can open the named record and find the same value.

**Scope.** The Python rule engine, the validation harness in `scripts/`, the fix agent's offline evaluation, and the documents in this repository.
**Out of scope.** Rules for other languages (present, never measured) and the model pipeline (present, not run for this submission).

## 1. The seven kinds

| Kind | Meaning here |
|---|---|
| **record** | Read from a file in this repository that a person can open: a rule in `codesentinel/rules.py`, a passage in `codesentinel/rag/data/` |
| **script-output** | Counted or computed by a stored script; rerunning the script reproduces it |
| **local-evidence** | Copied from the user's own input at run time: a path, a line number, the text of a line |
| **external-source** | Published by someone else and pinned by commit or hash: the benchmark's answer key, OWASP's CWE lists, Bandit and Semgrep |
| **model-inference** | Produced by a language model. Plausible, not checked, unless a script-output row says otherwise |
| **your-input** | A value the author chose: a judgment, a threshold, a design decision |
| **missing** | Not measured, not run, or not knowable from here |

## 2. Verified versus inferred: every field a scan emits

| Field in a finding | Kind | What checks it | What does not |
|---|---|---|---|
| File path, line number, code snippet | local-evidence | Copied from the scanned file; receipts hash the file | Nothing confirms the line is reachable or exploitable |
| Rule id (for example `CS-PY-WEAKHASH`) | record | `codesentinel/rules.py`; a test asserts every rule is complete | |
| CWE number | record | On the benchmark: script-output against the external answer key (section 3) | On your code: nothing. The CWE is the rule's, not a judgment about your line |
| OWASP Top 10:2025 category | record, checked against external-source | `scripts/check_labels.py` compares it with OWASP's own CWE list | Two rules name CWEs that OWASP does not list; their category is **your-input** |
| Severity (CRITICAL to INFO) | your-input | Nothing | Set per rule by the author. Not measured, not calibrated |
| Rule confidence (for example 0.96) | your-input | Nothing | Set per rule by the author. It is **not** a probability and is labelled "author-set, not measured" wherever it prints |
| Fix text | your-input | A test asserts one exists | Nobody has verified that a fix is correct for any particular code |
| Citation (document and passage id) | record | A test asserts the passage exists in the knowledge base | The passages are the author's summaries of OWASP and CWE material, not quotations |
| Fingerprint, file hashes, receipt chain | script-output | `codesentinel verify` recomputes them; a break attempt edits a receipt and is rejected | |
| Counts in the summary, "files not checked" | script-output | Tests; a break attempt | |
| Engine label ("offline rules (no model)") | script-output | A test asserts the default scan uses the validated rule engine | |
| Findings from the model pipeline | model-inference | A script rejects a finding whose citation was never retrieved | Whether the finding is true. **Missing** for this submission: no model was run |

## 3. Verified versus inferred: every number in the documents

| Number | Kind | Depends on |
|---|---|---|
| Recall, false-positive rate, precision, per-category tables | script-output | external-source: the benchmark's answer key, pinned by SHA-256. The key itself is trusted, not checked |
| Wilson 95% intervals | script-output | A formula in `codesentinel/rig/stats.py` |
| Bandit and Semgrep results | script-output | external-source: each tool at the version named in the report, default rules. Neither was tuned on this benchmark; four CodeSentinel rules were |
| Label agreement | script-output | external-source: OWASP Top 10:2025 pages at a pinned commit |
| Findings on six real libraries | script-output | external-source: PyPI releases pinned by SHA-256. Unlabelled: the count is noise to review, not an error rate |
| Break-attempt results, test counts, fix-agent results | script-output | The fix agent's approver is a script, not a person |
| The split seed; the CWE families accepted as a match | your-input | Committed with the baseline (`851f002`), before any rule was tuned |
| The 0.2 bar for shipping a rule | your-input | A rule of thumb, stated in a comment beside the rules |
| Model-backed accuracy | **missing** | Not run. `reports/model/` is empty until someone runs `scripts/model_review.py` signed in to a model |
| Accuracy on real projects; accuracy in other languages | **missing** | No labelled data was used |
| Market and pricing figures in `docs/MARKET_ANALYSIS.md` and `docs/PRICING.md` | external-source and your-input | Cited analyst reports and the author's assumptions. Not results of this project |

## 4. Every headline number traces to a record

<!-- claims:trace -->
| Published number | Value | Record | Key in the record | Kind |
|---|---|---|---|---|
| Held-out vulnerable files caught (true positives) | 124 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.tp` | script-output |
| Held-out vulnerable files missed (false negatives) | 97 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.fn` | script-output |
| Held-out safe files flagged (false positives) | 22 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.fp` | script-output |
| Held-out safe files left alone (true negatives) | 397 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.tn` | script-output |
| Held-out recall | 0.5611 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.recall.value` | script-output |
| Held-out false-positive rate | 0.0525 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.false_positive_rate.value` | script-output |
| Held-out precision | 0.8493 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.precision.value` | script-output |
| Share of true positives naming the exact CWE | 1.0 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.exact_cwe_among_true_positives.value` | script-output |
| Held-out recall before tuning | 0.1855 | `reports/validation/baseline.json` | `splits.held_out.tools.codesentinel.family.overall.recall.value` | script-output |
| Held-out false-positive rate before tuning | 0.0382 | `reports/validation/baseline.json` | `splits.held_out.tools.codesentinel.family.overall.false_positive_rate.value` | script-output |
| Bandit held-out recall | 0.4253 | `reports/validation/current.json` | `splits.held_out.tools.bandit.family.overall.recall.value` | script-output |
| Bandit held-out false-positive rate | 0.0358 | `reports/validation/current.json` | `splits.held_out.tools.bandit.family.overall.false_positive_rate.value` | script-output |
| Semgrep held-out recall | 0.1674 | `reports/validation/current.json` | `splits.held_out.tools.semgrep.family.overall.recall.value` | script-output |
| Semgrep held-out false-positive rate | 0.0167 | `reports/validation/current.json` | `splits.held_out.tools.semgrep.family.overall.false_positive_rate.value` | script-output |
| Benchmark cases | 1230 | `reports/validation/current.json` | `benchmark.cases` | script-output |
| Python rules | 15 | `reports/validation/current.json` | `tools_meta.codesentinel.python_rules` | script-output |
| Rule labels checked | 37 | `reports/labels/latest.json` | `claims.rules_checked` | script-output |
| Rule labels that agree with OWASP | 35 | `reports/labels/latest.json` | `claims.agree` | script-output |
| Break attempts | 11 | `reports/breaks/latest.json` | `claims.attempts` | script-output |
| Break attempts that held | 9 | `reports/breaks/latest.json` | `claims.held` | script-output |
| Break attempts that broke it | 2 | `reports/breaks/latest.json` | `claims.broke` | script-output |
| Tests passed | 113 | `reports/tests/latest.json` | `claims.passed` | script-output |
| Fix agent, held-out cases fixed | missing | | | missing |
| Fix agent, held-out cases left for a person | missing | | | missing |
| Lines of real library source scanned | 60891 | `reports/realcode/latest.json` | `claims.lines` | script-output |
| Findings on real library source | 20 | `reports/realcode/latest.json` | `claims.findings` | script-output |

All 342 published numbers are listed in `reports/claims.json` with the same four fields.
<!-- /claims -->

`python scripts/claims.py --check` recomputes every one of them from the records and fails if a document disagrees.

## 5. The ethics gate, shown passing

The gate is `scripts/doctor.py`. Validation does not run unless it exits 0.

- **Privacy check:** a secret scan over every tracked file and, with `--history`, every commit; a check that private paths are git-ignored and nothing private is staged (git status against `.gitignore`); a check that no source file reads a model API key; a check for personal email addresses.
- **Honesty check:** every published number equals the value in the record it cites; no generated table is out of date; this attestation exists and is not signed by an AI.

<!-- claims:t_doctor -->
```text
$ python scripts/doctor.py --history
PRIVACY
  [PASS] no credential or key pattern in tracked files
         348 files scanned, 1 reviewed exception(s) in scripts/doctor_allowlist.json
  [PASS] no private file is tracked
         none; reviewed and allowed: deploy/helm/codesentinel/templates/secret.yaml
  [PASS] .gitignore covers private and generated paths
         .env, .cache/, data/private/, output/
  [PASS] nothing private is staged or untracked-and-unignored
         git status clean of private paths
  [PASS] no source file reads a model API key
         0 matches
  [PASS] no personal email address in tracked text
         0 found outside the allow-list
  [PASS] no *_API_KEY variable is set in this shell (claude -p would use it instead of your login)
         none set
  [PASS] no credential pattern in any past commit
         history scanned for 7 patterns
HONESTY
  [PASS] every published number equals the value in the record it cites
         342 claims checked against their records
  [PASS] generated tables match what the reports regenerate (no drift)
         README and case study blocks are current
  [PASS] the attestation exists and is not signed by an AI
         UNSIGNED: a person must sign it before submission
NOTE (not a failure): 38 author or committer entries on older commits use 3 personal address(es) of the repository owner, in git metadata only, not in any file. The owner decides whether to rewrite history.
ETHICS GATE: PASS
[exit 0]
```

Recorded terminal output, unedited: `reports/transcripts/doctor.txt`.
<!-- /claims -->

## 6. What this attestation does not claim

- It does not claim the scanner is accurate on real code. See the limitation in `README.md` and `reports/HONEST_RUN.md`.
- It does not claim a person reviewed each finding. Nobody did.
- It does not certify itself. The checks above are run by scripts the author wrote with AI assistance; the signature below is a person taking responsibility for having run them and read the output.

## 7. Signature

A person signs this. An AI assistant must not, and `scripts/doctor.py` fails if one does.

By signing I state that: I ran `python scripts/reproduce.py` on my own machine from a fresh clone at the commit below; I read its output;
the numbers in this repository are the ones my run produced; no API key, credential or private data is in this repository or its history;
and the parts of this work produced with AI assistance are named in `CONTRIBUTIONS.md`.

- Commit I ran:
- Date:
- Signed by:

# Validation report: current

Run 2026-12-18T08:16:04Z at code commit `2867198+uncommitted`. Benchmark: OWASP Benchmark for Python 0.1, commit `f1291485808b`, 1230 cases. Every number below is counted by `scripts/validate.py` from tool output and the benchmark's answer key.

## Gates

- G0 ethics: pass
- G1 data: pass (1230 cases, commit f1291485808b)
- G2 tools: pass (all tools ran)
- G3 plausibility: pass (4 scoring controls gave their known answers)

## Tools

- codesentinel: python_rules=15, rules_sha256=47f7938d87352cca0c2c2fc27680a83ca7b33fc586415d13ad400534da43f11c, data_flow=True, data_flow_rules=11, dismissed_by_data_flow=39, taint_sha256=1d1e3bcbbcaa20fca5be0ce11bcd54f146c4bc5348d6fc03d47aecb99767fe6d
- bandit: version=bandit 1.9.4, config=defaults, all severities, findings=533
- semgrep: version=1.190.0, config=p/python, findings=184

## Scoring controls (plausibility)

| Control | Expected recall, FPR | Observed | Precision | OK |
|---|---|---|---|---|
| flag_everything | [1.0, 1.0] | [1.0, 1.0] | 0.3675 | yes |
| flag_nothing | [0.0, 0.0] | [0.0, 0.0] | None | yes |
| oracle | [1.0, 0.0] | [1.0, 0.0] | 1.0 | yes |
| wrong_label | [0.0, 0.0] | [0.0, 0.0] | None | yes |

## development: 590 cases (231 vulnerable, 359 safe)

| Tool | Match | TP | FP | FN | TN | Recall | FPR | Precision | Recall minus FPR | Exact CWE among TP |
|---|---|---|---|---|---|---|---|---|---|---|
| codesentinel | family | 231 | 1 | 0 | 358 | 1.0 | 0.0028 | 0.9957 | 0.9972 | 1.0 |
| codesentinel | strict | 231 | 1 | 0 | 358 | 1.0 | 0.0028 | 0.9957 | 0.9972 | 1.0 |
| bandit | family | 85 | 10 | 146 | 349 | 0.368 | 0.0279 | 0.8947 | 0.3401 | 0.5882 |
| bandit | strict | 50 | 10 | 181 | 349 | 0.2165 | 0.0279 | 0.8333 | 0.1886 | 1.0 |
| semgrep | family | 35 | 8 | 196 | 351 | 0.1515 | 0.0223 | 0.814 | 0.1292 | 0.2286 |
| semgrep | strict | 8 | 8 | 223 | 351 | 0.0346 | 0.0223 | 0.5 | 0.0123 | 1.0 |

CodeSentinel vs bandit: disagree on 157 cases; CodeSentinel right on 156, bandit right on 1.

CodeSentinel vs semgrep: disagree on 205 cases; CodeSentinel right on 204, semgrep right on 1.

## held_out: 640 cases (221 vulnerable, 419 safe)

| Tool | Match | TP | FP | FN | TN | Recall | FPR | Precision | Recall minus FPR | Exact CWE among TP |
|---|---|---|---|---|---|---|---|---|---|---|
| codesentinel | family | 221 | 2 | 0 | 417 | 1.0 | 0.0048 | 0.991 | 0.9952 | 1.0 |
| codesentinel | strict | 221 | 2 | 0 | 417 | 1.0 | 0.0048 | 0.991 | 0.9952 | 1.0 |
| bandit | family | 94 | 15 | 127 | 404 | 0.4253 | 0.0358 | 0.8624 | 0.3895 | 0.617 |
| bandit | strict | 58 | 15 | 163 | 404 | 0.2624 | 0.0358 | 0.7945 | 0.2266 | 1.0 |
| semgrep | family | 37 | 7 | 184 | 412 | 0.1674 | 0.0167 | 0.8409 | 0.1507 | 0.2703 |
| semgrep | strict | 10 | 7 | 211 | 412 | 0.0452 | 0.0167 | 0.5882 | 0.0285 | 1.0 |

CodeSentinel vs bandit: disagree on 144 cases; CodeSentinel right on 142, bandit right on 2.

CodeSentinel vs semgrep: disagree on 193 cases; CodeSentinel right on 191, semgrep right on 2.

## all: 1230 cases (452 vulnerable, 778 safe)

| Tool | Match | TP | FP | FN | TN | Recall | FPR | Precision | Recall minus FPR | Exact CWE among TP |
|---|---|---|---|---|---|---|---|---|---|---|
| codesentinel | family | 452 | 3 | 0 | 775 | 1.0 | 0.0039 | 0.9934 | 0.9961 | 1.0 |
| codesentinel | strict | 452 | 3 | 0 | 775 | 1.0 | 0.0039 | 0.9934 | 0.9961 | 1.0 |
| bandit | family | 179 | 25 | 273 | 753 | 0.396 | 0.0321 | 0.8775 | 0.3639 | 0.6034 |
| bandit | strict | 108 | 25 | 344 | 753 | 0.2389 | 0.0321 | 0.812 | 0.2068 | 1.0 |
| semgrep | family | 72 | 15 | 380 | 763 | 0.1593 | 0.0193 | 0.8276 | 0.14 | 0.25 |
| semgrep | strict | 18 | 15 | 434 | 763 | 0.0398 | 0.0193 | 0.5455 | 0.0205 | 1.0 |

CodeSentinel vs bandit: disagree on 301 cases; CodeSentinel right on 298, bandit right on 3.

CodeSentinel vs semgrep: disagree on 398 cases; CodeSentinel right on 395, semgrep right on 3.

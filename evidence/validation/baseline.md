# Validation report: baseline

Run 2026-12-14T19:34:34Z at code commit `f230fae+uncommitted`. Benchmark: OWASP Benchmark for Python 0.1, commit `f1291485808b`, 1230 cases. Every number below is counted by `scripts/validate.py` from tool output and the benchmark's answer key.

## Gates

- G1 data: pass (1230 cases, commit f1291485808b)
- G2 tools: pass (all tools ran)
- G3 plausibility: pass (4 scoring controls gave their known answers)

## Tools

- codesentinel: python_rules=11, rules_sha256=dc3e01f7cb740e2cb0e30b5e50e79077fef44d69b1f5be1653e63de268359558
- bandit: version=bandit 1.9.4, config=defaults, all severities, findings=533
- semgrep: version=1.186.0, config=p/python, findings=184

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
| codesentinel | family | 31 | 19 | 200 | 340 | 0.1342 | 0.0529 | 0.62 | 0.0813 | 0.4194 |
| codesentinel | strict | 13 | 19 | 218 | 340 | 0.0563 | 0.0529 | 0.4062 | 0.0034 | 1.0 |
| bandit | family | 85 | 10 | 146 | 349 | 0.368 | 0.0279 | 0.8947 | 0.3401 | 0.5882 |
| bandit | strict | 50 | 10 | 181 | 349 | 0.2165 | 0.0279 | 0.8333 | 0.1886 | 1.0 |
| semgrep | family | 35 | 8 | 196 | 351 | 0.1515 | 0.0223 | 0.814 | 0.1292 | 0.2286 |
| semgrep | strict | 8 | 8 | 223 | 351 | 0.0346 | 0.0223 | 0.5 | 0.0123 | 1.0 |

CodeSentinel vs bandit: disagree on 85 cases; CodeSentinel right on 11, bandit right on 74.

CodeSentinel vs semgrep: disagree on 31 cases; CodeSentinel right on 8, semgrep right on 23.

## held_out: 640 cases (221 vulnerable, 419 safe)

| Tool | Match | TP | FP | FN | TN | Recall | FPR | Precision | Recall minus FPR | Exact CWE among TP |
|---|---|---|---|---|---|---|---|---|---|---|
| codesentinel | family | 41 | 16 | 180 | 403 | 0.1855 | 0.0382 | 0.7193 | 0.1473 | 0.5366 |
| codesentinel | strict | 22 | 16 | 199 | 403 | 0.0995 | 0.0382 | 0.5789 | 0.0613 | 1.0 |
| bandit | family | 94 | 15 | 127 | 404 | 0.4253 | 0.0358 | 0.8624 | 0.3895 | 0.617 |
| bandit | strict | 58 | 15 | 163 | 404 | 0.2624 | 0.0358 | 0.7945 | 0.2266 | 1.0 |
| semgrep | family | 37 | 7 | 184 | 412 | 0.1674 | 0.0167 | 0.8409 | 0.1507 | 0.2703 |
| semgrep | strict | 10 | 7 | 211 | 412 | 0.0452 | 0.0167 | 0.5882 | 0.0285 | 1.0 |

CodeSentinel vs bandit: disagree on 84 cases; CodeSentinel right on 15, bandit right on 69.

CodeSentinel vs semgrep: disagree on 31 cases; CodeSentinel right on 13, semgrep right on 18.

## all: 1230 cases (452 vulnerable, 778 safe)

| Tool | Match | TP | FP | FN | TN | Recall | FPR | Precision | Recall minus FPR | Exact CWE among TP |
|---|---|---|---|---|---|---|---|---|---|---|
| codesentinel | family | 72 | 35 | 380 | 743 | 0.1593 | 0.045 | 0.6729 | 0.1143 | 0.4861 |
| codesentinel | strict | 35 | 35 | 417 | 743 | 0.0774 | 0.045 | 0.5 | 0.0324 | 1.0 |
| bandit | family | 179 | 25 | 273 | 753 | 0.396 | 0.0321 | 0.8775 | 0.3639 | 0.6034 |
| bandit | strict | 108 | 25 | 344 | 753 | 0.2389 | 0.0321 | 0.812 | 0.2068 | 1.0 |
| semgrep | family | 72 | 15 | 380 | 763 | 0.1593 | 0.0193 | 0.8276 | 0.14 | 0.25 |
| semgrep | strict | 18 | 15 | 434 | 763 | 0.0398 | 0.0193 | 0.5455 | 0.0205 | 1.0 |

CodeSentinel vs bandit: disagree on 169 cases; CodeSentinel right on 26, bandit right on 143.

CodeSentinel vs semgrep: disagree on 62 cases; CodeSentinel right on 21, semgrep right on 41.

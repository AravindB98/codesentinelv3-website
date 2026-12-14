# Validation report: current

Run 2026-12-14T21:05:26Z at code commit `ce37784+uncommitted`. Benchmark: OWASP Benchmark for Python 0.1, commit `f1291485808b`, 1230 cases. Every number below is counted by `scripts/validate.py` from tool output and the benchmark's answer key.

## Gates

- G0 ethics: pass
- G1 data: pass (1230 cases, commit f1291485808b)
- G2 tools: pass (all tools ran)
- G3 plausibility: pass (4 scoring controls gave their known answers)

## Tools

- codesentinel: python_rules=15, rules_sha256=d73aae890dd7120db801a3e5acf4635e04f9774b5c7ba7dbf9bacddc058f6921
- bandit: version=bandit 1.9.4, config=defaults, all severities, findings=533
- semgrep: version=1.189.0, config=p/python, findings=184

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
| codesentinel | family | 118 | 20 | 113 | 339 | 0.5108 | 0.0557 | 0.8551 | 0.4551 | 1.0 |
| codesentinel | strict | 118 | 20 | 113 | 339 | 0.5108 | 0.0557 | 0.8551 | 0.4551 | 1.0 |
| bandit | family | 85 | 10 | 146 | 349 | 0.368 | 0.0279 | 0.8947 | 0.3401 | 0.5882 |
| bandit | strict | 50 | 10 | 181 | 349 | 0.2165 | 0.0279 | 0.8333 | 0.1886 | 1.0 |
| semgrep | family | 35 | 8 | 196 | 351 | 0.1515 | 0.0223 | 0.814 | 0.1292 | 0.2286 |
| semgrep | strict | 8 | 8 | 223 | 351 | 0.0346 | 0.0223 | 0.5 | 0.0123 | 1.0 |

CodeSentinel vs bandit: disagree on 59 cases; CodeSentinel right on 41, bandit right on 18.

CodeSentinel vs semgrep: disagree on 101 cases; CodeSentinel right on 86, semgrep right on 15.

## held_out: 640 cases (221 vulnerable, 419 safe)

| Tool | Match | TP | FP | FN | TN | Recall | FPR | Precision | Recall minus FPR | Exact CWE among TP |
|---|---|---|---|---|---|---|---|---|---|---|
| codesentinel | family | 124 | 22 | 97 | 397 | 0.5611 | 0.0525 | 0.8493 | 0.5086 | 1.0 |
| codesentinel | strict | 124 | 22 | 97 | 397 | 0.5611 | 0.0525 | 0.8493 | 0.5086 | 1.0 |
| bandit | family | 94 | 15 | 127 | 404 | 0.4253 | 0.0358 | 0.8624 | 0.3895 | 0.617 |
| bandit | strict | 58 | 15 | 163 | 404 | 0.2624 | 0.0358 | 0.7945 | 0.2266 | 1.0 |
| semgrep | family | 37 | 7 | 184 | 412 | 0.1674 | 0.0167 | 0.8409 | 0.1507 | 0.2703 |
| semgrep | strict | 10 | 7 | 211 | 412 | 0.0452 | 0.0167 | 0.5882 | 0.0285 | 1.0 |

CodeSentinel vs bandit: disagree on 55 cases; CodeSentinel right on 39, bandit right on 16.

CodeSentinel vs semgrep: disagree on 104 cases; CodeSentinel right on 88, semgrep right on 16.

## all: 1230 cases (452 vulnerable, 778 safe)

| Tool | Match | TP | FP | FN | TN | Recall | FPR | Precision | Recall minus FPR | Exact CWE among TP |
|---|---|---|---|---|---|---|---|---|---|---|
| codesentinel | family | 242 | 42 | 210 | 736 | 0.5354 | 0.054 | 0.8521 | 0.4814 | 1.0 |
| codesentinel | strict | 242 | 42 | 210 | 736 | 0.5354 | 0.054 | 0.8521 | 0.4814 | 1.0 |
| bandit | family | 179 | 25 | 273 | 753 | 0.396 | 0.0321 | 0.8775 | 0.3639 | 0.6034 |
| bandit | strict | 108 | 25 | 344 | 753 | 0.2389 | 0.0321 | 0.812 | 0.2068 | 1.0 |
| semgrep | family | 72 | 15 | 380 | 763 | 0.1593 | 0.0193 | 0.8276 | 0.14 | 0.25 |
| semgrep | strict | 18 | 15 | 434 | 763 | 0.0398 | 0.0193 | 0.5455 | 0.0205 | 1.0 |

CodeSentinel vs bandit: disagree on 114 cases; CodeSentinel right on 80, bandit right on 34.

CodeSentinel vs semgrep: disagree on 205 cases; CodeSentinel right on 174, semgrep right on 31.

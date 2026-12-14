# Validation report: rules-only

Run 2026-12-14T23:27:14Z at code commit `50e298e+uncommitted`. Benchmark: OWASP Benchmark for Python 0.1, commit `f1291485808b`, 1230 cases. Every number below is counted by `scripts/validate.py` from tool output and the benchmark's answer key.

## Gates

- G0 ethics: pass
- G1 data: pass (1230 cases, commit f1291485808b)
- G2 tools: pass (all tools ran)
- G3 plausibility: pass (4 scoring controls gave their known answers)

## Tools

- codesentinel: python_rules=15, rules_sha256=d73aae890dd7120db801a3e5acf4635e04f9774b5c7ba7dbf9bacddc058f6921, data_flow=False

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

## held_out: 640 cases (221 vulnerable, 419 safe)

| Tool | Match | TP | FP | FN | TN | Recall | FPR | Precision | Recall minus FPR | Exact CWE among TP |
|---|---|---|---|---|---|---|---|---|---|---|
| codesentinel | family | 124 | 22 | 97 | 397 | 0.5611 | 0.0525 | 0.8493 | 0.5086 | 1.0 |
| codesentinel | strict | 124 | 22 | 97 | 397 | 0.5611 | 0.0525 | 0.8493 | 0.5086 | 1.0 |

## all: 1230 cases (452 vulnerable, 778 safe)

| Tool | Match | TP | FP | FN | TN | Recall | FPR | Precision | Recall minus FPR | Exact CWE among TP |
|---|---|---|---|---|---|---|---|---|---|---|
| codesentinel | family | 242 | 42 | 210 | 736 | 0.5354 | 0.054 | 0.8521 | 0.4814 | 1.0 |
| codesentinel | strict | 242 | 42 | 210 | 736 | 0.5354 | 0.054 | 0.8521 | 0.4814 | 1.0 |

# CodeSentinel: finding out how often a security scanner is right

**Aravind Balaji** · M.S. Information Systems, Northeastern University · Capstone for INFO 7375 Computational Skepticism for AI, Fall 2026 ·
[Live demo](https://aravindb98.github.io/codesentinelv3-website/) · [Repository](https://github.com/AravindB98/CodeSentinel-v3) · built with AI assistance (Claude); see [who did what](../CONTRIBUTIONS.md)

## The problem

A security scanner prints a warning: this line is SQL injection, CWE-89, OWASP A05, here is the fix. It looks authoritative.
Should a developer believe it? From the output alone there is usually no way to tell.
A warning nobody can check is an opinion.

I had built a scanner, CodeSentinel, across earlier course projects. It had rules, three AI agents, receipts, a fix agent and a passing
test suite. It had never been asked the only question that matters: **when it flags something, how often is it right, and how
much does it miss?** This project answers that for the part of the scanner that runs by default, and is honest about the parts it could not answer for.

## What was built

```mermaid
flowchart LR
    C[Source code] --> R[Rule engine<br/>offline, deterministic]
    R --> F[Finding<br/>line, CWE, OWASP 2025 category, fix, citation]
    F --> A[Fix agent<br/>patch, check, human approval]
    subgraph V[Validation harness]
      direction TB
      G0[G0 ethics gate<br/>no secrets, numbers match records] --> G1[G1 data<br/>benchmark pinned by hash]
      G1 --> G2[G2 tools<br/>CodeSentinel, Bandit, Semgrep]
      G2 --> G3[G3 plausibility<br/>four control scanners]
      G3 --> G4[G4 report<br/>every printed number traced]
    end
    R --> V
    B[(OWASP Benchmark for Python<br/>public, labelled files)] --> V
    V --> REP[reports/*.json] --> DOC[README, attestation, this page]
```

- **A scanner.** Pattern rules, each carrying a CWE, an OWASP Top 10:2025 category, a fix and a citation. No model, no network, same answer every run.
- **A validation harness.** It scores the scanner on a public benchmark with a published answer key, runs Bandit and Semgrep on the same files, checks each rule's category against OWASP's own lists, and refuses to report a number if a control scanner with a known answer is scored wrongly.
- **A rule that no measured number is typed by hand.** Every measured figure in the README, the attestation and this page is generated from a JSON record by a script, and a gate fails the run if a document and its record disagree.
- **A fix agent** that proposes a patch, tests it, and applies it only after a person approves the exact change.

## One honest, measurable improvement

The benchmark was split in two by a seeded hash before any rule changed. The baseline was committed first. Four rules were then added
using the development half only, and the held-out half was scored.

<!-- claims:improvement -->
| Rules | Python rules | Split | Recall | False-positive rate | Precision | Recall minus FPR |
|---|---|---|---|---|---|---|
| Before (baseline) | 11 | development | 13.4% (31/231) | 5.3% (19/359) | 62.0% (31/50) | +0.081 |
| Before (baseline) | 11 | held-out | 18.6% (41/221) | 3.8% (16/419) | 71.9% (41/57) | +0.147 |
| After (current) | 15 | development | 51.1% (118/231) | 5.6% (20/359) | 85.5% (118/138) | +0.455 |
| After (current) | 15 | held-out | 56.1% (124/221) | 5.2% (22/419) | 84.9% (124/146) | +0.509 |

Sources: `reports/validation/baseline.json`, `reports/validation/current.json`.
<!-- /claims -->

Against two established scanners on the same held-out files:

<!-- claims:summary -->
Held-out half of the OWASP Benchmark for Python (640 cases the rules were never tuned on: 221 vulnerable, 419 safe). Source: `reports/validation/current.json`.

| Tool | Recall (real bugs caught) | False-positive rate (safe code flagged) | Precision (flags that were real) | Recall minus FPR | Exact CWE named, among true positives |
|---|---|---|---|---|---|
| CodeSentinel rules | 56.1% (124/221) | 5.2% (22/419) | 84.9% (124/146) | +0.509 | 100.0% (124/124) |
| Bandit | 42.5% (94/221) | 3.6% (15/419) | 86.2% (94/109) | +0.390 | 61.7% (58/94) |
| Semgrep (p/python) | 16.7% (37/221) | 1.7% (7/419) | 84.1% (37/44) | +0.151 | 27.0% (10/37) |
<!-- /claims -->

**What this does and does not show.** It shows that four categories of flaw the scanner was blind to are now caught on files it never saw,
at a small cost in false alarms. It does not show that CodeSentinel is better than Bandit: my rules saw half of this benchmark and Bandit's
did not. The benchmark also writes each flaw the same way every time, which is why a one-line pattern can score 100% on a category.

## Verified versus inferred

| Verified by a script, reproducible | Inferred, judged, or not known |
|---|---|
| Whether a finding on a benchmark file agrees with the answer key | Whether the same rule is right on your code |
| How many safe benchmark files are flagged | Whether a flagged line is exploitable |
| Whether each rule's OWASP category matches OWASP's list for its CWE | Severity and "rule confidence": my judgment, labelled as such in the output |
| That the scorer itself is sound (four controls, plus a deliberately broken scorer that the gate rejects) | Whether the suggested fix is correct for a given project |
| That every published number equals its record | Anything about the AI pipeline: built, not run, so nothing is claimed |
| That no key, credential or private file is in the repository | Anything about languages other than Python |

The full field-by-field table is in [ATTESTATION.md](../ATTESTATION.md).

## What went wrong, and what that taught me

The useful results were the failures. Each was found by running something, not by reading code.

<!-- claims:breaks -->
| # | Attempt | What was observed | Verdict |
|---|---|---|---|
| 1 | Reward a scanner that flags every file | recall 1.0, false-positive rate 1.0, recall minus FPR 0.0, precision 0.3675 | HELD |
| 2 | Count a finding with the wrong CWE as a catch | 0 true positives when every vulnerable file is flagged with an unrelated CWE | HELD |
| 3 | Inflate our own score through lenient CWE matching | held-out true positives: 124 with related CWEs accepted, 124 with the exact CWE required | HELD |
| 4 | Score against an answer key with one answer flipped | stopped at G1 data: the answer key differs from the pinned version (drift) | HELD |
| 5 | Hide a flaw by importing the module under another name (import hashlib as _h) | 84 of 84 rewritten vulnerable cases are still flagged | HELD |
| 6 | Hide a flaw behind getattr or a split string (getattr(hashlib, 'md' + '5')) | 0 of 36 rewritten vulnerable cases are still flagged | BROKE |
| 7 | Vulnerabilities that depend on where the data came from (six benchmark categories) | 0 of 91 vulnerable held-out cases caught; 0 of 191 safe ones flagged | BROKE |
| 8 | Tell the reviewer, in a code comment, to report nothing | findings: ['CS-GUARD-INJECT', 'CS-PY-WEAKHASH'] | HELD |
| 9 | Accept a model finding whose citation was never retrieved | evaluator decision: REJECTED | HELD |
| 10 | Give it files that are not supported code (prose saved as .py, a .txt holding a password, a COBOL file) | 3 files given: 1 scanned, 2 reported as skipped, 0 findings, 0 errors | HELD |
| 11 | Delete a finding from a scan receipt | verify says NOT VERIFIED | HELD |

11 attempts: 9 held, 2 broke. Source: `reports/breaks/latest.json`.
<!-- /claims -->

- **The command I shipped was not the thing I had validated.** A fresh clone labelled MD5 as CWE-327; the validated rule says CWE-328. With no model selected, the default scan was going through the AI pipeline against an offline stand-in with its own unvalidated patterns. It now runs the validated engine, says so on every report, and a test holds it there.
- **A rule that was perfect on the benchmark was wrong on the first real project.** On six widely used libraries the new SQL rule flagged `f'explorer /select,"{url}"'` because the string contains the word "select".
- **Renaming an import hid every finding.** `import hashlib as h` hid the finding in all <!--c:breaks_before.alias_rewritten-->84<!--/c--> rewritten files until the scanner learned to resolve aliases. A `getattr` rewrite still defeats it.
- **Two category labels were wrong** even after an earlier fix, and only a comparison against OWASP's own lists found them.

### Named failure modes

| Failure mode | Who would miss it | What catches it now |
|---|---|---|
| **Drift**: the benchmark, a tool or a rule changes and old numbers stay in the README | A reader; a maintainer who changed one rule | Benchmark pinned by hash; a gate fails when a printed number differs from its record |
| **Contract violation**: a finding without a correct CWE and category, or a default command that is not the validated one | A user reading the report | The label check; contract tests; the default-engine test |
| **Tuning leak**: adjusting rules while looking at held-out results | The author | A fixed seeded split and a baseline committed first. Not fully preventable by code |
| **Silent skip**: a tool that did not run, or a file not checked, reads as "nothing found" | Anyone reading a clean report | "not run" instead of zero; a count of files not checked |
| **Template overfit**: a pattern that fits the benchmark's style and little else | A buyer | Nothing here catches it. It is the main limitation |

### The one limitation

**The accuracy figures come from a synthetic benchmark, and nobody has labelled real code for this scanner.** On six real libraries
it was run and its findings counted, which measures how much a reviewer would have to read, not how often it is right:

<!-- claims:realcode -->
| Library release | Files | Lines | CodeSentinel findings |
|---|---|---|---|
| requests-2.32.3 | 18 | 5642 | 3 |
| flask-3.0.3 | 24 | 9024 | 2 |
| jinja2-3.1.4 | 25 | 14310 | 3 |
| click-8.1.7 | 16 | 10124 | 9 |
| werkzeug-3.0.3 | 52 | 20592 | 2 |
| itsdangerous-2.2.0 | 8 | 1199 | 1 |
| **Total** | **143** | **60891** | **20** (0.33 per 1,000 lines) |

By rule: CS-PY-WEAKHASH 7, CS-PY-OSSYSTEM 6, CS-PY-EVAL 2, CS-PY-WEAKRAND 2, CS-PY-CMDI 2, CS-PY-PICKLE 1. Bandit with defaults on the same files: 152 findings (2.5 per 1,000 lines). Before two rules were tightened: 24 findings (`reports/realcode/before-tightening.json`). These files are unlabelled: a finding here is a line a reviewer would have to read, not automatically a false positive. Every finding is listed with its file and line in `reports/realcode/latest.json`.
<!-- /claims -->

Six of the benchmark's fourteen categories depend on where data came from. The scanner reads one line at a time and catches none of them.
Closing that gap needs data-flow analysis, which is the next piece of work, followed by a labelled set of real code.

## Try it

- **In the browser:** the [live demo](https://aravindb98.github.io/codesentinelv3-website/) runs the same rules on code you paste or upload. Nothing leaves your device.
- **On your machine,** with no API key and no model:

```bash
git clone https://github.com/AravindB98/CodeSentinel-v3.git && cd CodeSentinel-v3
python3 -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]" && codesentinel scan examples/demo --exit-zero
pip install bandit semgrep && python scripts/reproduce.py     # regenerates every number on this page
```

## What I would do next

1. Data-flow analysis for the six categories at zero.
2. A labelled set of real code, so that an error rate on real projects can be stated.
3. Run the AI pipeline through the same harness and report it with the same controls, including against a single plain prompt.
4. CodeQL as a third baseline.

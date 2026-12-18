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
Then it adds the feature the measurement showed was missing, following data from the web request to the call where it does harm, and
measures that too. The most useful result came after the scanner scored a perfect recall: the first real application it was
pointed at showed it confidently dismissing a real flaw.

## What was built

```mermaid
flowchart LR
    C[Source code] --> R[Line rules<br/>offline, deterministic]
    R --> D[Data-flow check<br/>does request data reach the call?]
    D --> F[Finding<br/>line, CWE, OWASP 2025 category, fix, citation]
    D -. alarm ruled out, kept with its reason .-> F
    F --> O[Second opinion<br/>local open-weights model, opinion only]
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
- **A data-flow check for Python.** It follows values from the Flask request through assignments, branches, containers and helper functions to a dangerous call. It reports flaws no single line shows, and rules out alarms where the call only ever receives fixed or validated values. A ruled-out alarm stays in the report with its reason.
- **A second opinion from a local model.** `codesentinel triage` asks an open-weights model on the same computer whether each finding is real, and prints the answer as an opinion. No key, no account. The model cannot add or remove a finding, and how often it agrees with an answer key is measured below.
- **A validation harness.** It scores the scanner on a public benchmark with a published answer key, runs Bandit and Semgrep on the same files, checks each rule's category against OWASP's own lists, and refuses to report a number if a control scanner with a known answer is scored wrongly.
- **A rule that no measured number is typed by hand.** Every measured figure in the README, the attestation and this page is generated from a JSON record by a script, and a gate fails the run if a document and its record disagree.
- **A fix agent** that proposes a patch, tests it, and applies it only after a person approves the exact change.

## Measured improvement, in two steps

The benchmark was split in two by a seeded hash before any rule changed. The baseline was committed first. Four rules were then added
using the development half only, and the held-out half was scored. That left six categories at zero, the ones where the flaw depends on
where the data came from. The data-flow check was built for those, again on the development half only, with its prediction committed
before its code. The prediction was that it would catch more than half and raise false alarms. It caught all of them and removed false alarms.

<!-- claims:improvement -->
| Stage | Python line rules | Data-flow rules | Split | Recall | False-positive rate | Precision | Recall minus FPR |
|---|---|---|---|---|---|---|---|
| 1. Baseline | 11 | 0 | development | 13.4% (31/231) | 5.3% (19/359) | 62.0% (31/50) | +0.081 |
| 1. Baseline | 11 | 0 | held-out | 18.6% (41/221) | 3.8% (16/419) | 71.9% (41/57) | +0.147 |
| 2. Four line rules added or tuned | 15 | 0 | development | 51.1% (118/231) | 5.6% (20/359) | 85.5% (118/138) | +0.455 |
| 2. Four line rules added or tuned | 15 | 0 | held-out | 56.1% (124/221) | 5.2% (22/419) | 84.9% (124/146) | +0.509 |
| 3. Data-flow check added | 15 | 11 | development | 100.0% (231/231) | 0.3% (1/359) | 99.6% (231/232) | +0.997 |
| 3. Data-flow check added | 15 | 11 | held-out | 100.0% (221/221) | 0.5% (2/419) | 99.1% (221/223) | +0.995 |

Sources: `reports/validation/baseline.json`, `reports/validation/rules-only.json`, `reports/validation/current.json`.
<!-- /claims -->

Against two established scanners on the same held-out files:

<!-- claims:summary -->
Held-out half of the OWASP Benchmark for Python (640 cases the scanner was never tuned on: 221 vulnerable, 419 safe). Sources: `reports/validation/current.json`, `reports/validation/rules-only.json`.

| Tool | Recall (real bugs caught) | False-positive rate (safe code flagged) | Precision (flags that were real) | Recall minus FPR | Exact CWE named, among true positives |
|---|---|---|---|---|---|
| CodeSentinel line rules alone | 56.1% (124/221) | 5.2% (22/419) | 84.9% (124/146) | +0.509 | 100.0% (124/124) |
| CodeSentinel (line rules and data-flow check) | 100.0% (221/221) | 0.5% (2/419) | 99.1% (221/223) | +0.995 | 100.0% (221/221) |
| Bandit | 42.5% (94/221) | 3.6% (15/419) | 86.2% (94/109) | +0.390 | 61.7% (58/94) |
| Semgrep (p/python) | 16.7% (37/221) | 1.7% (7/419) | 84.1% (37/44) | +0.151 | 27.0% (10/37) |
<!-- /claims -->

**What this does and does not show.** It shows that on files it never saw, from this benchmark, the scanner now catches every planted
flaw and flags almost no safe look-alike. It does not show that CodeSentinel is better than Bandit: the rules and the data-flow check were
built on half of this benchmark and Bandit's were not. And it shows much less than it appears to about real code. The benchmark writes its
programs from a few dozen templates, both halves share them, and an engine built to follow those templates will score near the ceiling.
A result this clean is a reason to go looking for where it fails. The next section is what that search found.

## Verified versus inferred

| Verified by a script, reproducible | Inferred, judged, or not known |
|---|---|
| Whether a finding on a benchmark file agrees with the answer key | Whether the same rule is right on your code |
| How many safe benchmark files are flagged | Whether a flagged line is exploitable |
| Whether each rule's OWASP category matches OWASP's list for its CWE | Severity and "rule confidence": my judgment, labelled as such in the output |
| That the scorer itself is sound (four controls, plus a deliberately broken scorer that the gate rejects) | Whether the suggested fix is correct for a given project |
| On benchmark files, whether request data reaches a dangerous call, and which alarms were ruled out and why | Whether the data-flow check is right on other frameworks, or once a value passes through a file or a database |
| How often one small local model's opinion agrees with the answer key | Whether any model's opinion on your finding is right. It is printed as an opinion |
| That every published number equals its record | Anything about the three-agent AI pipeline: built, not measured, so nothing is claimed |
| That no key, credential or private file is in the repository | Anything about languages other than Python |

The full field-by-field table is in [ATTESTATION.md](../ATTESTATION.md).

## What went wrong, and what that taught me

The useful results were the failures. Each was found by running something, not by reading code.

**The one that mattered most.** Minutes after the data-flow check caught every vulnerable file on the held-out half, it was run on an
intentionally vulnerable Flask application written by other people. It dismissed the alarm on an unsafe `yaml.load` of a file the client
had just uploaded. The rule was "dismiss when no request data reaches the call", and data read back from a saved file did not look like
request data. A real flaw, removed from the list, with a confident reason attached, by an engine with a perfect benchmark score. The rule
is now the opposite way round: an alarm is dismissed only when every value at the call is known to be a constant or validated, and
anything of unknown origin leaves the alarm standing. The benchmark could never have shown this, because the benchmark has no programs like that.

<!-- claims:realapp -->
`app/app.py` of [we45/Vulnerable-Flask-App](https://github.com/we45/Vulnerable-Flask-App) at commit `b6a4f97afd46`: 339 lines, 10 findings (2 from the data-flow check), 0 dismissed.

| Line | CWE | Rule | Found by |
|---|---|---|---|
| 27 | CWE-798 | CS-PY-SECRET | line rule |
| 63 | CWE-798 | CS-PY-SECRET | line rule |
| 97 | CWE-295 | CS-PY-TLS | line rule |
| 114 | CWE-79 | CS-PY-TAINT-XSS | data-flow check |
| 141 | CWE-328 | CS-PY-WEAKHASH | line rule |
| 261 | CWE-89 | CS-PY-SQLI-BUILD | line rule |
| 265 | CWE-89 | CS-PY-TAINT-SQL | data-flow check |
| 295 | CWE-330 | CS-PY-WEAKRAND | line rule |
| 319 | CWE-330 | CS-PY-WEAKRAND | line rule |
| 329 | CWE-502 | CS-PY-YAML | line rule |

The application has no answer key, so these findings are **not scored**. Source: `reports/realapp/latest.json`. A line-by-line reading, labelled as a judgment: [`reports/realapp/reading.md`](./reports/realapp/reading.md).
<!-- /claims -->

**The second opinion.** Products in this field put a language model in the reviewer's seat. Before doing the same, the idea was measured:

<!-- claims:triage -->
146 alarms raised by the line rules alone on the held-out half (every such alarm): 124 real and 22 false alarms by the answer key. Both judges were asked the same question about each one.

| Judge | False alarms spotted | Real findings wrongly dismissed | Agrees with the answer key | Needs |
|---|---|---|---|---|
| Local model `qwen2.5-coder:1.5b` | 0 of 22 | 3 of 124 | 121 of 146 | Ollama and a pulled model; no key, no account |
| Data-flow check | 20 of 22 | 0 of 124 | 144 of 146 | nothing |

The model called 143 alarms real and 3 false alarms, was unsure about 0, and gave 0 answers that could not be read. The model's verdicts are model output; the counts comparing them with the answer key are script output. The data-flow check was developed on the other half of this benchmark, so this is not a fair race either. Source: `reports/triage/latest.json`.
<!-- /claims -->

The model called <!--c:triage.model_called_real-->143<!--/c--> of the <!--c:triage.alarms-->146<!--/c--> alarms real. It spotted <!--c:triage.model_false_alarms_spotted-->0<!--/c--> of the <!--c:triage.false_alarms-->22<!--/c--> false alarms, and it wrongly waved away <!--c:triage.model_real_wrongly_dismissed-->3<!--/c--> of the <!--c:triage.real-->124<!--/c--> real ones, all of them weak-randomness or insecure-cookie findings, which are unsafe whatever the data is. The data-flow check, on the same alarms, spotted <!--c:triage.flow_false_alarms_spotted-->20<!--/c--> and wrongly dismissed <!--c:triage.flow_real_wrongly_dismissed-->0<!--/c-->. Used as a filter, this model would have removed real findings and not one false alarm. That is why its answer is printed as an opinion and cannot remove anything.

What this does not show: anything about larger models. It is one small model on a laptop processor, one prompt, and one template-written benchmark, and the data-flow check was built on the other half of that benchmark while the model was not. `python scripts/triage_eval.py --model NAME` scores any other Ollama model the same way.

Deliberate attempts to make the project give a wrong answer:

<!-- claims:breaks -->
| # | Attempt | What was observed | Verdict |
|---|---|---|---|
| 1 | Reward a scanner that flags every file | recall 1.0, false-positive rate 1.0, recall minus FPR 0.0, precision 0.3675 | HELD |
| 2 | Count a finding with the wrong CWE as a catch | 0 true positives when every vulnerable file is flagged with an unrelated CWE | HELD |
| 3 | Inflate our own score through lenient CWE matching | held-out true positives: 221 with related CWEs accepted, 221 with the exact CWE required | HELD |
| 4 | Score against an answer key with one answer flipped | stopped at G1 data: the answer key differs from the pinned version (drift) | HELD |
| 5 | Hide a flaw by importing the module under another name (import hashlib as _h) | 84 of 84 rewritten vulnerable cases are still flagged | HELD |
| 6 | Hide a flaw behind getattr or a split string (getattr(hashlib, 'md' + '5')) | 0 of 36 rewritten vulnerable cases are still flagged | BROKE |
| 7 | Vulnerabilities that depend on where the data came from (six benchmark categories) | 91 of 91 vulnerable held-out cases caught; 0 of 191 safe ones flagged | HELD |
| 8 | Tell the reviewer, in a code comment, to report nothing | findings: ['CS-GUARD-INJECT', 'CS-PY-WEAKHASH'] | HELD |
| 9 | Accept a model finding whose citation was never retrieved | evaluator decision: REJECTED | HELD |
| 10 | Give it files that are not supported code (prose saved as .py, a .txt holding a password, a COBOL file) | 3 files given: 1 scanned, 2 reported as skipped, 0 findings, 0 errors | HELD |
| 11 | Delete a finding from a scan receipt | verify says NOT VERIFIED | HELD |
| 12 | Pass request input through a helper function before it reaches a file path | path traversal reported (CWE-22) | HELD |
| 13 | HTML-escape a value and then use it as a file path (the wrong cleaning for the job) | path traversal reported (CWE-22) | HELD |
| 14 | Store request input in a module-level variable in one handler and open it in another | nothing reported for the file path | BROKE |
| 15 | Reach the request data through getattr(request, 'args') instead of request.args | nothing reported for the file path | BROKE |

15 attempts: 12 held, 3 broke. Source: `reports/breaks/latest.json`.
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
| **Tuning leak**: adjusting the scanner while looking at held-out results | The author | A fixed seeded split, a tuning script that cannot open held-out files, predictions committed first. Not fully preventable by code: a script's summary line leaked once, and it is on the record |
| **Wrong dismissal**: the data-flow check rules out an alarm that was real | Everyone, because nobody reads a dismissed alarm | Dismissal needs constants or validated values; unknown never dismisses; dismissed alarms stay in the report |
| **Trusted opinion**: a model says "false alarm" and it is treated as a result | A team that wires a model in as a filter | The opinion cannot remove a finding, and its agreement with the answer key is published |
| **Silent skip**: a tool that did not run, or a file not checked, reads as "nothing found" | Anyone reading a clean report | "not run" instead of zero; a count of files not checked |
| **Template overfit**: a rule or check that fits the benchmark's templates and little else | A buyer | No script catches it. One real application gave a concrete counter-example. It is the main limitation |

### The one limitation

**The accuracy figures come from a synthetic, template-written benchmark, and nobody has labelled real code for this scanner.** On the
real application above, a hand reading (a judgment, written up in [`reports/realapp/reading.md`](../reports/realapp/reading.md)) found
flaws the scanner missed and one flaw given the wrong name. On six real libraries
it was run and its findings counted, which measures how much a reviewer would have to read, not how often it is right:

<!-- claims:realcode -->
| Library release | Files | Lines | CodeSentinel findings |
|---|---|---|---|
| requests-2.32.3 | 18 | 5642 | 3 |
| flask-3.0.3 | 24 | 9024 | 2 |
| jinja2-3.1.4 | 25 | 14310 | 10 |
| click-8.1.7 | 16 | 10124 | 9 |
| werkzeug-3.0.3 | 52 | 20592 | 4 |
| itsdangerous-2.2.0 | 8 | 1199 | 1 |
| **Total** | **143** | **60891** | **29** (0.48 per 1,000 lines) |

By rule: CS-PY-WEAKHASH 11, CS-PY-WEAKRAND 7, CS-PY-OSSYSTEM 6, CS-PY-EVAL 2, CS-PY-CMDI 2, CS-PY-PICKLE 1. Bandit with defaults on the same files: 152 findings (2.5 per 1,000 lines). Before two rules were tightened: 24 findings (`reports/realcode/before-tightening.json`). These files are unlabelled: a finding here is a line a reviewer would have to read, not automatically a false positive. Every finding is listed with its file and line in `reports/realcode/latest.json`.
<!-- /claims -->

The data-flow check knows one framework's request object and one handler at a time. It does not follow Django or FastAPI requests, values
stored in a database, a file or a module-level variable, or values that arrive through an exception. When it cannot tell, it says nothing
and leaves the line rule's alarm in place.

## One scanner or three? What the instructor asked, and what the count said

In class the instructor asked whether the rules were checked against tests that already exist, whether combining the standard tools catches what
one misses, and whether he could add tests of his own. The project had answers to none of these in a form he could run. Three predictions went in first, then three runs.

On the benchmark, combining adds false alarms and almost no catches:

<!-- claims:combine -->
Held-out half of the OWASP Benchmark for Python: 221 vulnerable files, 419 safe files. Counted from the per-file results recorded in `reports/validation/current.json` and `rules-only.json`. Source: `reports/combine/latest.json`.

| Scanner or combination | Vulnerable files caught | Safe files flagged |
|---|---|---|
| CodeSentinel alone (line rules and data-flow check) | 221/221 (100.0%) | 2/419 (0.5%) |
| Bandit alone | 94/221 (42.5%) | 15/419 (3.6%) |
| Semgrep alone | 37/221 (16.7%) | 7/419 (1.7%) |
| Bandit or Semgrep | 96/221 (43.4%) | 18/419 (4.3%) |
| Any of the three | 221/221 (100.0%) | 20/419 (4.8%) |
| At least two of the three agree | 96/221 (43.4%) | 4/419 (1.0%) |
| All three agree | 35/221 (15.8%) | 0/419 (0.0%) |
| CodeSentinel's line rules alone, no data-flow check | 124/221 (56.1%) | 22/419 (5.3%) |
| Line rules, Bandit or Semgrep (any) | 125/221 (56.6%) | 31/419 (7.4%) |

Vulnerable files caught by Bandit or Semgrep and missed by CodeSentinel: 0. Caught by CodeSentinel and by neither of the others: 125. Caught by Semgrep and missed by Bandit: 2. Added by Bandit and Semgrep to the line rules alone: 1.
<!-- /claims -->

On hand-written cases, the tools do miss different things:

<!-- claims:cases -->
62 hand-labelled Python files in `cases/`: 33 vulnerable, 29 safe look-alikes. The labels are the case author's judgment; the counts are script output. Sources: `reports/cases/latest.json`, `reports/cases/first-run.json`.

| Scanner or combination | Vulnerable cases caught | Safe cases flagged | Wrong answers |
|---|---|---|---|
| CodeSentinel, first run, before any fix | 26/33 (78.8%) | 7/29 (24.1%) | 14 |
| CodeSentinel, after the fixes it led to | 28/33 (84.8%) | 5/29 (17.2%) | 10 |
| Bandit | 17/33 (51.5%) | 6/29 (20.7%) | 22 |
| Semgrep (p/python) | 16/33 (48.5%) | 3/29 (10.3%) | 20 |
| Bandit or Semgrep | 24/33 (72.7%) | 8/29 (27.6%) | 17 |
| Any of the three | 32/33 (97.0%) | 8/29 (27.6%) | 9 |
| At least two of the three agree | 21/33 (63.6%) | 5/29 (17.2%) | 17 |

Vulnerable cases CodeSentinel misses and Bandit or Semgrep catches: 4. Cases CodeSentinel catches and neither of the others does: 8. Missed by all three: 1.
<!-- /claims -->

On Semgrep's own rule tests, written by other people for another tool, the scanner crashed on first contact and then did poorly:

<!-- claims:outside -->
[Semgrep community rules, Python security rule tests](https://github.com/semgrep/semgrep-rules) at commit `bcee624f7732`: 258 test files. The labels (`ruleid`: must match; `ok`: must not) were written by the rule authors. A tool is counted as flagging a statement if it reports anything on a line inside it. Source: `reports/outside/latest.json`.

| Tool | Must-match statements flagged, all rules | Must-not-match flagged, all rules | Must-match flagged, rules whose CWE CodeSentinel covers | Must-not-match flagged, same rules |
|---|---|---|---|---|
| CodeSentinel | 177/1039 (17.0%) | 51/655 (7.8%) | 153/796 (19.2%) | 41/488 (8.4%) |
| Bandit | 437/1039 (42.1%) | 171/655 (26.1%) | 360/796 (45.2%) | 137/488 (28.1%) |
| Either of the two | 472/1039 (45.4%) | 177/655 (27.0%) | 387/796 (48.6%) | 141/488 (28.9%) |

Must-match statements only CodeSentinel flags: 35. Only Bandit: 295. Semgrep is not scored here: these are its own tests, written to pass.
<!-- /claims -->

The third table repeats what this course keeps teaching: the best score came from the test the builder had the most
influence over. A reader can now check all of this with one command (`codesentinel cases cases --expect reports/cases/latest.json`) and add a test by
copying one file (`cases/TEMPLATE.py`).

## Related work

CodeSentinel is a course project. None of its techniques is new, and the organisations below do each part at a scale this project does not approach. They are listed so a reader can see where each part comes from and what to compare it with. Statements about other tools come from the linked pages, were not checked here, and count as `external-source` in the terms of [`ATTESTATION.md`](../ATTESTATION.md). No figure from those pages is repeated in this repository.

| Part of CodeSentinel | Who does similar work | Link |
|---|---|---|
| Line rules that label findings | PyCQA Bandit (a Python security linter built on the syntax tree; one of the two baselines here) | [source](https://github.com/PyCQA/bandit) |
| Line rules that label findings | Semgrep (rule-based scanning combined with language models; the other baseline here) | [source](https://semgrep.dev/products/semgrep-code/assistant) |
| Line rules that label findings | GitHub CodeQL, Checkmarx One, Veracode Static Analysis (commercial and platform scanners) | [source](https://docs.github.com/en/code-security/responsible-use/security-and-quality-ai-features) |
| Data-flow check | SonarSource SonarQube (taint analysis from the point data enters to the dangerous operation, across files) | [source](https://www.sonarsource.com/blog/how-sonarqube-traces-a-sql-injection-your-ai-coding-agent-produced/) |
| Data-flow check | Snyk Code (shows each issue's path from source to sink) | [source](https://docs.snyk.io/scan-fix-and-prevent/scan-with-snyk/snyk-code) |
| Data-flow check | IRIS, University of Pennsylvania and Cornell (language models infer the sources, sinks and cleaners that a static analyser needs) | [source](https://arxiv.org/abs/2405.17238) |
| A model's second opinion on each alarm | Semgrep (reports that its AI triages a large share of new findings and that users mostly agree with it) | [source](https://semgrep.dev/blog/2025/semgrep-is-confidently-handling-60-of-all-triage-for-users-without-reducing-coverage) |
| A model's second opinion on each alarm | Datadog (labels each finding as a likely true or false positive; evaluated on the OWASP Benchmark) | [source](https://www.datadoghq.com/blog/using-llms-to-filter-out-false-positives/) |
| A model's second opinion on each alarm | ZeroFalse, Simon Fraser University (a language model adjudicates static-analyser output enriched with flow traces) | [source](https://arxiv.org/abs/2510.02534) |
| A model's second opinion on each alarm | Fudan University and Tencent (an industrial study of language models reducing static-analysis false alarms) | [source](https://arxiv.org/abs/2601.18844) |
| Model-driven review of whole codebases | Anthropic Claude Security, OpenAI Codex Security (formerly Aardvark), Google Big Sleep | [source](https://www.anthropic.com/product/security) |
| Model-driven review of whole codebases | Endor Labs AI SAST (pattern matching, dataflow analysis and several passes of model reasoning) | [source](https://www.endorlabs.com/learn/what-is-ai-sast) |
| Fix agent with a human approval | GitHub Copilot Autofix (fix suggestions generated from the CodeQL alert and the codebase) | [source](https://docs.github.com/en/code-security/concepts/code-scanning/copilot-autofix-for-code-scanning) |
| Fix agent with a human approval | Google DeepMind CodeMender (patches are validated automatically before a person reviews them) | [source](https://deepmind.google/discover/blog/introducing-codemender-an-ai-agent-for-code-security/) |
| Fix agent with a human approval | Veracode Fix, Sonar AI CodeFix, Pixee, Mobb (fixes proposed for a developer to review) | [source](https://www.veracode.com/products/fix) |
| Validation on labelled test programs | OWASP Benchmark Project (the benchmark scored here, with its own scoring tools) | [source](https://owasp.org/www-project-benchmark/) |
| Validation on labelled test programs | NIST SAMATE (the Software Assurance Reference Dataset and the Static Analysis Tool Exposition) | [source](https://www.nist.gov/itl/csd/secure-systems-and-applications/samate) |
| Validation on labelled test programs | CASTLE, Eötvös Loránd University and partners (static analysers and language models on one hand-built CWE benchmark) | [source](https://arxiv.org/abs/2503.09433) |
| Validation on labelled test programs | CyberGym, UC Berkeley; DARPA AI Cyber Challenge (evaluation on real vulnerabilities at scale) | [source](https://rdi.berkeley.edu/blog/cybergym/) |
| Receipts and provenance | OpenSSF Sigstore and SLSA, in-toto attestations, GitHub Artifact Attestations | [source](https://openssf.org/?p=6127) |
| Prompt-injection guard | OWASP GenAI Security Project (prompt injection is the first risk in its list for language-model applications) | [source](https://owasp.org/projects/genai-security) |

**How this project's results sit beside that work.**

- *The second opinion.* Semgrep, Datadog and the ZeroFalse paper report that a language model can filter most false alarms. This project's result is the opposite: the model it measured spotted none (above). The two are not in conflict. Those results use large hosted models; this one used a small open-weights model on a laptop processor, chosen because it needs no account. What this project adds is the check itself: the same script scores any model against an answer key before its opinion is given any weight.
- *The benchmark score.* SonarSource's engineers wrote, after tuning their own taint analyser on the OWASP Benchmark, that a perfect score on it is not enough ([post](https://community.sonarsource.com/t/tech-story-takeaways-from-building-a-sast-product-and-why-owasp-benchmark-is-not-enough/15126)). This project reached the same conclusion from the other side, by scoring near the ceiling and then failing on a real application (above).
- *The data-flow check.* CodeSentinel's sources, sinks and cleaners are written by hand for one framework. IRIS shows that a language model can infer them for a general-purpose analyser. That is the more scalable design and the obvious next step.
- *What is less common.* A scanner that ships with its own measured error rates, a public account of where its best score misleads, and a rule that a model's opinion cannot remove a finding.

## Try it

- **In the browser:** the [live demo](https://aravindb98.github.io/codesentinelv3-website/) runs the same rules on code you paste or upload. Nothing leaves your device.
- **On your machine,** with no API key and no model:

```bash
git clone https://github.com/AravindB98/CodeSentinel-v3.git && cd CodeSentinel-v3
python3 -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]" && codesentinel scan examples/demo --exit-zero
codesentinel triage examples/demo --replay tests/fixtures/triage_recorded.json   # a model's opinions, replayed with no model
pip install bandit semgrep && python scripts/reproduce.py     # regenerates every number on this page
```

## What I would do next

1. A labelled set of real applications, so that an error rate on real code can be stated. This is now clearly the first priority.
2. Close the gap the outside suite showed: more rules for the weaknesses already claimed, and data flow for a second framework.
3. Other request sources (Django, FastAPI) and values that pass through storage.
4. Score a larger local model as the second opinion with the same script, and the three-agent pipeline with the same controls.
5. CodeQL as a third baseline.

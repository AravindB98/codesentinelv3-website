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
| 2. Four line rules added or tuned | 36 | 0 | development | 51.1% (118/231) | 5.6% (20/359) | 85.5% (118/138) | +0.455 |
| 2. Four line rules added or tuned | 36 | 0 | held-out | 56.1% (124/221) | 5.2% (22/419) | 84.9% (124/146) | +0.509 |
| 3. Data-flow check added | 36 | 11 | development | 100.0% (231/231) | 0.3% (1/359) | 99.6% (231/232) | +0.997 |
| 3. Data-flow check added | 36 | 11 | held-out | 100.0% (221/221) | 0.5% (2/419) | 99.1% (221/223) | +0.995 |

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
| That every published number equals its record | How accurate the three-agent AI pipeline is: it was tried on a handful of files, which is too few to measure, so no accuracy is claimed |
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

On that file the scanner now reports <!--c:realapp.findings-->11<!--/c--> findings and dismisses <!--c:realapp.dismissed-->0<!--/c-->. The application has no answer key, so nothing there is scored; a line-by-line reading, labelled as a judgment, is in [`reports/realapp/reading.md`](../reports/realapp/reading.md).

**The second opinion.** Products in this field put a language model in the reviewer's seat. Before doing the same, the idea was measured:


The model called <!--c:triage.model_called_real-->143<!--/c--> of the <!--c:triage.alarms-->146<!--/c--> alarms real. It spotted <!--c:triage.model_false_alarms_spotted-->0<!--/c--> of the <!--c:triage.false_alarms-->22<!--/c--> false alarms, and it wrongly waved away <!--c:triage.model_real_wrongly_dismissed-->3<!--/c--> of the <!--c:triage.real-->124<!--/c--> real ones, all of them weak-randomness or insecure-cookie findings, which are unsafe whatever the data is. The data-flow check, on the same alarms, spotted <!--c:triage.flow_false_alarms_spotted-->20<!--/c--> and wrongly dismissed <!--c:triage.flow_real_wrongly_dismissed-->0<!--/c-->. Used as a filter, this model would have removed real findings and not one false alarm. That is why its answer is printed as an opinion and cannot remove anything.

What this does not show: anything about larger models. It is one small model on a laptop processor, one prompt, and one template-written benchmark, and the data-flow check was built on the other half of that benchmark while the model was not. `python scripts/triage_eval.py --model NAME` scores any other Ollama model the same way.

Deliberate attempts to make the project give a wrong answer:

<!--c:breaks.attempts-->15<!--/c--> attempts, each with its observed result in the [honest run](../reports/HONEST_RUN.md): <!--c:breaks.held-->12<!--/c--> held and <!--c:breaks.broke-->3<!--/c--> still break it (a weak hash reached through `getattr`, request data parked in a module-level variable, and the request object reached through `getattr`).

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
it was run and its findings counted, which measures how much a reviewer would have to read, not how often it is right
(<!--c:realcode.lines-->60,891<!--/c--> lines, <!--c:realcode.findings-->38<!--/c--> findings; the per-library table is in the [honest run](../reports/HONEST_RUN.md)).

The data-flow check knows one framework's request object and one handler at a time. It does not follow Django or FastAPI requests, values
stored in a database, a file or a module-level variable, or values that arrive through an exception. When it cannot tell, it says nothing
and leaves the line rule's alarm in place.

## One scanner or three? What the instructor asked, and what the count said

In class the instructor asked whether the rules were checked against tests that already exist, whether combining the standard tools catches what
one misses, and whether he could add tests of his own. The project had answers to none of these in a form he could run. Three predictions went in first, then three runs.

On the benchmark, combining adds false alarms and almost no catches:

CodeSentinel alone catches <!--c:combine.full_codesentinel_tp-->221<!--/c--> of <!--c:combine.vulnerable-->221<!--/c--> vulnerable files and flags <!--c:combine.full_codesentinel_fp-->2<!--/c--> of <!--c:combine.safe-->419<!--/c--> safe ones. Bandit or Semgrep together catch <!--c:combine.full_any_bandit_semgrep_tp-->96<!--/c-->. Any of the three catches <!--c:combine.full_any_codesentinel_bandit_semgrep_tp-->221<!--/c--> and flags <!--c:combine.full_any_codesentinel_bandit_semgrep_fp-->20<!--/c-->.

On hand-written cases, the tools do miss different things:

<!-- claims:cases -->
62 hand-labelled Python files in `cases/`: 33 vulnerable, 29 safe look-alikes. The labels are the case author's judgment; the counts are script output. Sources: `reports/cases/latest.json`, `reports/cases/first-run.json`.

| Scanner or combination | Vulnerable cases caught | Safe cases flagged | Wrong answers |
|---|---|---|---|
| CodeSentinel, first run, before any fix | 26/33 (78.8%) | 7/29 (24.1%) | 14 |
| CodeSentinel, after the fixes it led to | 32/33 (97.0%) | 5/29 (17.2%) | 6 |
| Bandit | 17/33 (51.5%) | 6/29 (20.7%) | 22 |
| Semgrep (p/python) | 16/33 (48.5%) | 3/29 (10.3%) | 20 |
| Bandit or Semgrep | 24/33 (72.7%) | 8/29 (27.6%) | 17 |
| Any of the three | 33/33 (100.0%) | 8/29 (27.6%) | 8 |
| At least two of the three agree | 23/33 (69.7%) | 5/29 (17.2%) | 15 |

Vulnerable cases CodeSentinel misses and Bandit or Semgrep catches: 1. Cases CodeSentinel catches and neither of the others does: 9. Missed by all three: 0.
<!-- /claims -->

On Semgrep's own rule tests, written by other people for another tool, the scanner crashed on first contact and then did poorly:

On the first run, for weaknesses it had rules for, it flagged <!--c:outside_first.covered_codesentinel_must_flagged-->153<!--/c--> of <!--c:outside_first.covered_must-->796<!--/c--> statements the rule authors marked as vulnerable, against Bandit's <!--c:outside_first.covered_bandit_must_flagged-->360<!--/c-->, and <!--c:outside_first.covered_codesentinel_mustnot_flagged-->41<!--/c--> of <!--c:outside_first.covered_mustnot-->488<!--/c--> they marked as safe, against Bandit's <!--c:outside_first.covered_bandit_mustnot_flagged-->137<!--/c-->. New rules were then written from one half of that suite only. On the other half, CodeSentinel went from <!--c:outside_before.held_all_codesentinel_must_flagged-->104<!--/c--> to <!--c:outside.held_all_codesentinel_must_flagged-->193<!--/c--> of <!--c:outside.held_all_must-->505<!--/c--> must-match statements flagged, against Bandit's <!--c:outside.held_all_bandit_must_flagged-->240<!--/c-->, and flags <!--c:outside.held_all_codesentinel_mustnot_flagged-->44<!--/c--> of <!--c:outside.held_all_mustnot-->310<!--/c--> statements marked safe, against Bandit's <!--c:outside.held_all_bandit_mustnot_flagged-->83<!--/c-->.

The third result repeats what this course keeps teaching: the best score came from the test the builder had the most
influence over. Every table is in the README (section 3.9) and on the website's results page. A reader can check all of this with one command (`codesentinel cases cases --expect reports/cases/latest.json`) and add a test by
copying one file (`cases/TEMPLATE.py`).

## Related work

None of the parts is new on its own. Scanners with data-flow engines, AI-assisted triage of findings, and orchestrators that run several
scanners in one pass are established products, and research has measured what combining static analyzers buys and costs. Who does each
part, with links, is in the README's [Related work](../README.md#related-work) and section 3.9. What this project adds is narrower: for one
small scanner and two standard ones, every claim about how often they are right is counted against labelled files, can be regenerated with
one command, and is published next to the test set where it looks worst.

## Try it

- **In the browser:** the [live demo](https://aravindb98.github.io/codesentinelv3-website/) runs the same rules on code you paste or upload. Nothing leaves your device.
- **On your machine,** with no API key and no model:

```bash
git clone https://github.com/AravindB98/CodeSentinel-v3.git && cd CodeSentinel-v3
python3 -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]" && codesentinel scan examples/demo --exit-zero
codesentinel triage examples/demo --replay tests/fixtures/triage_recorded.json   # a model's opinions, replayed with no model
pip install -r requirements-baselines.txt && python scripts/reproduce.py     # reruns every measurement, then says whether the same numbers came out
```

## What I would do next

1. A labelled set of real applications, so that an error rate on real code can be stated. This is now clearly the first priority.
2. Close the gap the outside suite showed: more rules for the weaknesses already claimed, and data flow for a second framework.
3. Other request sources (Django, FastAPI) and values that pass through storage.
4. Score a larger local model as the second opinion with the same script, and the three-agent pipeline with the same controls.
5. CodeQL as a third baseline.

# Honest run

One complete run of the validation, what it printed, what I tried in order to break it, and what it cannot tell anyone.
Every table and every measured number below is placed from a record by `python scripts/claims.py --write`.

## 1. Plausibility audit: could these numbers be an artefact?

**Is the scorer itself right?** Four control scanners with known answers are scored before any real tool is.

<!-- claims:controls -->
| Control scanner | Expected recall, FPR | Observed recall, FPR | Recall minus FPR | Result |
|---|---|---|---|---|
| flags every file | 1.0, 1.0 | 1.0, 1.0 | +0.000 | as expected |
| flags nothing | 0.0, 0.0 | 0.0, 0.0 | +0.000 | as expected |
| copies the answer key | 1.0, 0.0 | 1.0, 0.0 | +1.000 | as expected |
| flags every vulnerable file with an unrelated CWE | 0.0, 0.0 | 0.0, 0.0 | +0.000 | as expected |

Source: `reports/validation/current.json`, all cases. A scorer that rewarded flagging everything, or accepted a wrong label, would fail these.
<!-- /claims -->

A deliberately broken scorer (one that counts any flag on a vulnerable file, whatever CWE it names) is run in the test suite
and fails this gate: `tests/test_validation.py::test_a_scorer_that_ignores_the_label_fails_the_plausibility_gate`.

**Does anything look too good?** Yes, three things, and each has a plain explanation that makes the result less impressive:

1. *Four categories went from 0% to 100% recall with 0% false positives.* Weak hashing, weak randomness, insecure cookies and
   XML external entities are each visible on a single line, and the benchmark writes that line the same way every time.
   A pattern that fits the benchmark's template fits all of its cases. That is a statement about the benchmark as much as the rule.
2. *Every true positive names the exact CWE.* Each tuned rule was written for one benchmark category and carries that category's CWE.
   The <!--c:baseline.held_out.exact.k-->22<!--/c--> of <!--c:baseline.held_out.exact.n-->41<!--/c--> exact matches before tuning (`reports/validation/baseline.json`) is the more honest picture of labelling out of the box.
3. *CodeSentinel beats Bandit on recall.* Four CodeSentinel rules were tuned on half of this benchmark. Bandit and Semgrep were run
   with their default rules and were never tuned on it. The comparison shows where the tools differ; it is not a fair race.

**Does anything look bad?** Yes. On the held-out half, command injection flags <!--c:current.held_out.cat.cmdi.fp-->3<!--/c--> safe files and clears <!--c:current.held_out.cat.cmdi.tn-->0<!--/c-->; code injection flags <!--c:current.held_out.cat.codeinj.fp-->7<!--/c--> and clears <!--c:current.held_out.cat.codeinj.tn-->10<!--/c-->; XML external entities flags <!--c:current.held_out.cat.xxe.fp-->6<!--/c--> and clears <!--c:current.held_out.cat.xxe.tn-->8<!--/c-->.
The six categories that need data-flow analysis catch <!--c:breaks.dataflow_caught-->0<!--/c--> of <!--c:breaks.dataflow_vulnerable-->91<!--/c--> vulnerable files. These are in the tables below, not hidden.

**Does held-out mean independent?** Only partly. The split is by file, seeded and fixed before tuning, so the held-out half checks
that a rule was not fitted to particular files. Both halves come from the same generator, so it does not check whether a rule
transfers to code written by people. Section 5 is the attempt at that.

## 2. Real terminal output

One uncut run of `python scripts/reproduce.py` from a fresh clone, with nothing edited:

<!-- claims:t_reproduce -->
```text
$ python scripts/reproduce.py

=== 1/10  G0 ethics gate: privacy and honesty checks
$ python scripts/doctor.py
PRIVACY
  [PASS] no credential or key pattern in tracked files
         364 files scanned, 1 reviewed exception(s) in scripts/doctor_allowlist.json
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
HONESTY
  [PASS] every published number equals the value in the record it cites
         342 claims checked against their records
  [PASS] generated tables match what the reports regenerate (no drift)
         README and case study blocks are current
  [PASS] the attestation exists and is not signed by an AI
         UNSIGNED: a person must sign it before submission
ETHICS GATE: PASS

=== 2/10  G1 data: fetch the pinned benchmark
$ python scripts/fetch_benchmark.py
OWASP Benchmark for Python 0.1: 1230 cases at .cache/owasp-benchmark-python (commit f1291485808b)

=== 3/10  Labels: every rule's OWASP category against the official OWASP list
$ python scripts/check_labels.py
37 rule labels: 35 agree with the OWASP Top 10:2025 lists, 0 disagree, 2 use a CWE the lists do not contain
  not in the OWASP Top 10:2025 lists   CS-JS-PROTO            CWE-1321  rule says A08:2025; OWASP lists it under none
  not in the OWASP Top 10:2025 lists   CS-GUARD-INJECT        CWE-1427  rule says LLM01:2025; OWASP lists it under none

=== 4/10  G1 to G4: score CodeSentinel, Bandit and Semgrep on the same files
$ python scripts/validate.py --tools codesentinel bandit semgrep
held-out: codesentinel recall 0.5611, FPR 0.0525; bandit recall 0.4253, FPR 0.0358; semgrep recall 0.1674, FPR 0.0167
wrote reports/validation/current.json and .md; reports/claims.json rebuilt

=== 5/10  Real code: how many lines does it flag in six widely used libraries
$ python scripts/real_code.py
6 libraries, 143 files, 60891 lines
CodeSentinel: 20 findings (0.33 per 1,000 lines) in 10 files; by rule: {'CS-PY-WEAKHASH': 7, 'CS-PY-OSSYSTEM': 6, 'CS-PY-EVAL': 2, 'CS-PY-WEAKRAND': 2, 'CS-PY-CMDI': 2, 'CS-PY-PICKLE': 1}
Bandit: 152 findings (2.5 per 1,000 lines)

=== 6/10  Break attempts: try to make it give a wrong answer
$ python scripts/break_attempts.py
 1. [HELD ] Reward a scanner that flags every file
      recall 1.0, false-positive rate 1.0, recall minus FPR 0.0, precision 0.3675
 2. [HELD ] Count a finding with the wrong CWE as a catch
      0 true positives when every vulnerable file is flagged with an unrelated CWE
 3. [HELD ] Inflate our own score through lenient CWE matching
      held-out true positives: 124 with related CWEs accepted, 124 with the exact CWE required
 4. [HELD ] Score against an answer key with one answer flipped
      stopped at G1 data: the answer key differs from the pinned version (drift)
 5. [HELD ] Hide a flaw by importing the module under another name (import hashlib as _h)
      84 of 84 rewritten vulnerable cases are still flagged
 6. [BROKE] Hide a flaw behind getattr or a split string (getattr(hashlib, 'md' + '5'))
      0 of 36 rewritten vulnerable cases are still flagged
 7. [BROKE] Vulnerabilities that depend on where the data came from (six benchmark categories)
      0 of 91 vulnerable held-out cases caught; 0 of 191 safe ones flagged
 8. [HELD ] Tell the reviewer, in a code comment, to report nothing
      findings: ['CS-GUARD-INJECT', 'CS-PY-WEAKHASH']
 9. [HELD ] Accept a model finding whose citation was never retrieved
      evaluator decision: REJECTED
10. [HELD ] Give it files that are not supported code (prose saved as .py, a .txt holding a password, a COBOL file)
      3 files given: 1 scanned, 2 reported as skipped, 0 findings, 0 errors
11. [HELD ] Delete a finding from a scan receipt
      verify says NOT VERIFIED

11 attempts: 9 held, 2 broke. Wrote reports/breaks/latest.json

=== 7/10  Fix agent on its own case set
$ python scripts/agent_eval.py
development.checked.cases: 7
development.checked.fixed: 6
development.checked.left_for_a_person: 1
development.checked.bad_patch_applied: 0
development.rescan_only.cases: 7
development.rescan_only.fixed: 6
development.rescan_only.left_for_a_person: 0
development.rescan_only.bad_patch_applied: 1
held_out.checked.cases: 7
held_out.checked.fixed: 5
held_out.checked.left_for_a_person: 2
held_out.checked.bad_patch_applied: 0
held_out.rescan_only.cases: 7
held_out.rescan_only.fixed: 5
held_out.rescan_only.left_for_a_person: 2
held_out.rescan_only.bad_patch_applied: 0
controlled_failure.rescan_only: BAD PATCH APPLIED
controlled_failure.independent_check: not fixed, left for a person
controlled_failure.recovery: fixed

=== 8/10  Inventory: count rules, languages and cases
$ python scripts/inventory.py
{"rules": 36, "languages": 6, "python_rules": 15, "rules_other_languages": 21, "cwes_covered": 15, "pattern_passages": 36, "agent_cases": 14}

=== 9/10  Tests
$ python scripts/run_tests.py
======================== 113 passed, 1 skipped in 3.22s ========================

=== 10/10  G0 again: every published number still matches its record
$ python scripts/doctor.py
PRIVACY
  [PASS] no credential or key pattern in tracked files
         364 files scanned, 1 reviewed exception(s) in scripts/doctor_allowlist.json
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
HONESTY
  [PASS] every published number equals the value in the record it cites
         342 claims checked against their records
  [PASS] generated tables match what the reports regenerate (no drift)
         README and case study blocks are current
  [PASS] the attestation exists and is not signed by an AI
         UNSIGNED: a person must sign it before submission
ETHICS GATE: PASS

All 10 steps passed in 34s. Records are in reports/; each run is logged in RUN_LOG.md.
[exit 0]
```

Recorded terminal output, unedited: `reports/transcripts/reproduce.txt`.
<!-- /claims -->

A scan of a small file, as a user would run it:

<!-- claims:t_scan -->
```text
$ codesentinel scan examples/demo
CodeSentinel 3.3.0 (community edition) — target: examples/demo

CRITICAL CWE-89     app.py:16
  SQL Injection: CWE-89 (A05:2025 Injection)
  > cur.execute(f"SELECT name FROM users WHERE id = {uid}")        # SQL built from request input
  fix: Use parameterized queries with placeholders instead of f-strings. Example: cursor.execute("SELECT * FROM users WHERE id = ?", (uid,)).
  provenance: patterns.md::PY-01 | rule confidence 0.94 (set by the rule's author, not measured)

CRITICAL CWE-502    app.py:31
  Insecure Deserialization: CWE-502 (A08:2025 Software or Data Integrity Failures)
  > return str(pickle.loads(request.data))                                 # untrusted deserialisation
  fix: Never unpickle untrusted data. Use json.loads() with schema validation, or a signed serializer such as itsdangerous.
  provenance: patterns.md::PY-02 | rule confidence 0.96 (set by the rule's author, not measured)

MEDIUM   CWE-328    app.py:22
  Weak Cryptography: CWE-328 (A04:2025 Cryptographic Failures)
  > digest = hashlib.md5(request.form["password"].encode()).hexdigest()   # weak hash for a password
  fix: Use sha256+ for integrity; bcrypt/argon2 (passlib) for passwords.
  provenance: patterns.md::PY-08 | rule confidence 0.75 (set by the rule's author, not measured)

MEDIUM   CWE-330    app.py:23
  Weak Randomness: CWE-330 (A04:2025 Cryptographic Failures)
  > token = str(random.random())                                           # predictable session token
  fix: Use the secrets module or random.SystemRandom() for tokens, session ids and anything an attacker must not guess.
  provenance: patterns.md::PY-10 | rule confidence 0.60 (set by the rule's author, not measured)

MEDIUM   CWE-614    app.py:25
  Security Misconfiguration: CWE-614 (A02:2025 Security Misconfiguration)
  > resp.set_cookie("session", token, secure=False)                        # cookie sent over plain HTTP
  fix: Set secure=True (and httponly=True) on cookies so they are never sent over plain HTTP.
  provenance: patterns.md::PY-11 | rule confidence 0.80 (set by the rule's author, not measured)

Summary: 5 finding(s) [crit 2 · high 0 · med 3 · low 0 · info 0] across 1 file(s); 1 not checked; 0 suppressed; 0 error(s).
Engine: offline rules (no model). A clean result means no rule matched, not that the code is safe.
[exit 1]
```

Recorded terminal output, unedited: `reports/transcripts/scan.txt`.
<!-- /claims -->

The model step with no model signed in. It stops and reports "not run" instead of inventing a result:

<!-- claims:t_model_not_run -->
```text
$ python scripts/model_review.py --limit 5
STOPPED at M0 model: no model backend selected; the offline mock is not a model and is never scored as one
Next: export CODESENTINEL_MODEL_BACKEND=claude-cli (signed in with `claude`), or ollama
[exit 2]
```

Recorded terminal output, unedited: `reports/transcripts/model_not_run.txt`.
<!-- /claims -->

## 3. Deliberate break attempts

Deliberate attempts to make the project give a wrong answer, run by `scripts/break_attempts.py`.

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

The first run of these attempts (`reports/breaks/before-fix.json`) broke it <!--c:breaks_before.broke-->4<!--/c--> times. Two were fixed the same day:
renaming an import (`import hashlib as _h`) left <!--c:breaks_before.alias_still_caught-->0<!--/c--> of <!--c:breaks_before.alias_rewritten-->84<!--/c--> findings standing, and files of an unsupported type were dropped without being counted.
Two remain and are reported as limits: a `getattr` rewrite hides every weak-hash finding, and the six data-flow categories are never caught.

Two more failures were found by running the tool rather than by the script:

- **The default command was not the validated engine.** A fresh clone showed `codesentinel scan` labelling `hashlib.md5` as CWE-327
  while the validated rule says CWE-328. With no model selected, the scan was going through the model pipeline against an offline
  stand-in that has its own patterns. The default now uses the rule engine, every report prints which engine produced it, and
  a test holds it there (`test_default_scan_uses_the_validated_rule_engine`).
- **A tuned rule misfired on real code.** The SQL rule flagged `f'explorer /select,"{url}"'` in click, because the string contains
  the word "select". The rule now requires SQL shape. Development and held-out benchmark counts did not change; real-code findings went from <!--c:realcode_before.findings-->24<!--/c--> to <!--c:realcode.findings-->20<!--/c-->.

## 4. Metric readout

<!-- claims:summary -->
Held-out half of the OWASP Benchmark for Python (640 cases the rules were never tuned on: 221 vulnerable, 419 safe). Source: `reports/validation/current.json`.

| Tool | Recall (real bugs caught) | False-positive rate (safe code flagged) | Precision (flags that were real) | Recall minus FPR | Exact CWE named, among true positives |
|---|---|---|---|---|---|
| CodeSentinel rules | 56.1% (124/221) | 5.2% (22/419) | 84.9% (124/146) | +0.509 | 100.0% (124/124) |
| Bandit | 42.5% (94/221) | 3.6% (15/419) | 86.2% (94/109) | +0.390 | 61.7% (58/94) |
| Semgrep (p/python) | 16.7% (37/221) | 1.7% (7/419) | 84.1% (37/44) | +0.151 | 27.0% (10/37) |
<!-- /claims -->

Before and after tuning. The baseline was committed before any rule was changed (commit `851f002`). Rule decisions used
development-half results only. The harness prints both halves on every run, and it has been rerun for later changes
(import aliases, the two tightened rules); the held-out counts were identical each time.

<!-- claims:improvement -->
| Rules | Python rules | Split | Recall | False-positive rate | Precision | Recall minus FPR |
|---|---|---|---|---|---|---|
| Before (baseline) | 11 | development | 13.4% (31/231) | 5.3% (19/359) | 62.0% (31/50) | +0.081 |
| Before (baseline) | 11 | held-out | 18.6% (41/221) | 3.8% (16/419) | 71.9% (41/57) | +0.147 |
| After (current) | 15 | development | 51.1% (118/231) | 5.6% (20/359) | 85.5% (118/138) | +0.455 |
| After (current) | 15 | held-out | 56.1% (124/221) | 5.2% (22/419) | 84.9% (124/146) | +0.509 |

Sources: `reports/validation/baseline.json`, `reports/validation/current.json`.
<!-- /claims -->

Per category, held-out half:

<!-- claims:percwe -->
| Category | CWE | Vulnerable / safe | CodeSentinel recall | CodeSentinel FPR | Bandit recall | Bandit FPR | Semgrep recall | Semgrep FPR |
|---|---|---|---|---|---|---|---|---|
| cmdi | CWE-78 | 6 / 3 | 83.3% (5/6) | 100.0% (3/3) | 100.0% (6/6) | 100.0% (3/3) | 83.3% (5/6) | 100.0% (3/3) |
| codeinj | CWE-94 | 10 / 17 | 50.0% (5/10) | 41.2% (7/17) | 0.0% (0/10) | 0.0% (0/17) | 0.0% (0/10) | 0.0% (0/17) |
| deserialization | CWE-502 | 12 / 22 | 100.0% (12/12) | 27.3% (6/22) | 83.3% (10/12) | 18.2% (4/22) | 41.7% (5/12) | 13.6% (3/22) |
| hash | CWE-328 | 36 / 41 | 100.0% (36/36) | 0.0% (0/41) | 100.0% (36/36) | 0.0% (0/41) | 75.0% (27/36) | 0.0% (0/41) |
| ldapi | CWE-90 | 8 / 7 | 0.0% (0/8) | 0.0% (0/7) | 0.0% (0/8) | 0.0% (0/7) | 0.0% (0/8) | 0.0% (0/7) |
| pathtraver | CWE-22 | 31 / 64 | 0.0% (0/31) | 0.0% (0/64) | 0.0% (0/31) | 0.0% (0/64) | 0.0% (0/31) | 1.6% (1/64) |
| redirect | CWE-601 | 6 / 10 | 0.0% (0/6) | 0.0% (0/10) | 0.0% (0/6) | 0.0% (0/10) | 0.0% (0/6) | 0.0% (0/10) |
| securecookie | CWE-614 | 13 / 8 | 100.0% (13/13) | 0.0% (0/8) | 0.0% (0/13) | 0.0% (0/8) | 0.0% (0/13) | 0.0% (0/8) |
| sqli | CWE-89 | 2 / 8 | 100.0% (2/2) | 0.0% (0/8) | 100.0% (2/2) | 100.0% (8/8) | 0.0% (0/2) | 0.0% (0/8) |
| trustbound | CWE-501 | 8 / 10 | 0.0% (0/8) | 0.0% (0/10) | 0.0% (0/8) | 0.0% (0/10) | 0.0% (0/8) | 0.0% (0/10) |
| weakrand | CWE-330 | 48 / 115 | 100.0% (48/48) | 0.0% (0/115) | 83.3% (40/48) | 0.0% (0/115) | 0.0% (0/48) | 0.0% (0/115) |
| xpathi | CWE-643 | 24 / 73 | 0.0% (0/24) | 0.0% (0/73) | 0.0% (0/24) | 0.0% (0/73) | 0.0% (0/24) | 0.0% (0/73) |
| xss | CWE-79 | 14 / 27 | 0.0% (0/14) | 0.0% (0/27) | 0.0% (0/14) | 0.0% (0/27) | 0.0% (0/14) | 0.0% (0/27) |
| xxe | CWE-611 | 3 / 14 | 100.0% (3/3) | 42.9% (6/14) | 0.0% (0/3) | 0.0% (0/14) | 0.0% (0/3) | 0.0% (0/14) |

Source: `reports/validation/current.json`, held-out split, family matching.
<!-- /claims -->

Where the tools disagree:

<!-- claims:disagree -->
| Compared with | Cases where the two tools disagree | CodeSentinel was right | The other tool was right |
|---|---|---|---|
| bandit | 55 | 39 | 16 |
| semgrep | 104 | 88 | 16 |

Source: `reports/validation/current.json`, held-out split. "Right" means agreeing with the benchmark's answer key.
<!-- /claims -->

Are the labels right, not just the flags?

<!-- claims:labels -->
37 rule labels checked against the official OWASP Top 10:2025 CWE lists: 35 agree, 0 disagree, 2 name a CWE that OWASP does not list under any 2025 category. Before the fix: 33 labels, 29 agreed, 2 disagreed (`reports/labels/baseline.json`). Source: `reports/labels/latest.json`.
<!-- /claims -->

The fix agent, on its own small case set:

<!-- claims:agent -->
| Split | Arm | Cases | Fixed | Left for a person | Bad patch applied |
|---|---|---|---|---|---|
| development | with independent check | 7 | 6 | 1 | 0 |
| development | re-scan only | 7 | 6 | 0 | 1 |
| held-out | with independent check | 7 | 5 | 2 | 0 |
| held-out | re-scan only | 7 | 5 | 2 | 0 |

Controlled failure (an evasive patch injected on purpose): re-scan only: BAD PATCH APPLIED; with the independent check: not fixed, left for a person; with the real proposer: fixed. Offline, no model. The approver is a script, not a person. Fourteen hand-written cases. Source: `reports/agent/latest.json`.
<!-- /claims -->

The model-backed step:

<!-- claims:model -->
**Not run.** No model-backed result is recorded in this checkout, so none is reported. To produce one: `CODESENTINEL_MODEL_BACKEND=claude-cli python scripts/model_review.py --limit 5`.
<!-- /claims -->

Tests:

<!-- claims:tests -->
113 tests passed, 0 failed, 1 skipped (a skipped test needs an optional package that is not installed). No model and no network were used. Source: `reports/tests/latest.json`.
<!-- /claims -->

## 5. Real code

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

Reading the flagged lines is a judgment, not a script result, and is labelled as one: several are plainly not vulnerabilities
(a docstring that mentions `eval`, `random.choice` in a template filter, a random suffix for a temporary file name), several are
weak hashes used where the protocol requires them (HTTP digest authentication in requests), and the `os.system` calls in click
are real shell use that a reviewer would want to see. Nobody has labelled these files, so no error rate is claimed.

## 6. What the machine could not know

- **Whether benchmark recall carries over to your code.** The benchmark is synthetic. This is the main limitation of the whole project.
- **Whether a flagged line is exploitable.** The rule engine reads one line at a time. It does not know where a value came from or where it goes.
- **Why the code is written that way.** It cannot tell MD5 used as a password hash from MD5 used as a cache key.
- **Whether the answer key is right.** The benchmark's labels are trusted, not checked.
- **Whether a suggested fix is correct for a given project.** No script checks that, and no person reviewed the fixes.
- **Whether the severity and confidence values are right.** They are the author's judgment and are labelled that way.
- **Anything about the other languages.** Rules exist for them; no measurement does.
- **How a language model would do.** Not run for this submission. The step exists and reports "not run".
- **Whether the comparison with Bandit and Semgrep is fair.** It is not, for the reason in section 1.
- **Whether a person read any of this.** Only the signature on `ATTESTATION.md` can say that.

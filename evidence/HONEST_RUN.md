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

**Does anything look too good?** Yes, four things, and each has a plain explanation that makes the result less impressive:

1. *Four categories went from 0% to 100% recall with 0% false positives.* Weak hashing, weak randomness, insecure cookies and
   XML external entities are each visible on a single line, and the benchmark writes that line the same way every time.
   A pattern that fits the benchmark's template fits all of its cases. That is a statement about the benchmark as much as the rule.
2. *Every true positive names the exact CWE.* Each tuned rule was written for one benchmark category and carries that category's CWE.
   The <!--c:baseline.held_out.exact.k-->22<!--/c--> of <!--c:baseline.held_out.exact.n-->41<!--/c--> exact matches before tuning (`reports/validation/baseline.json`) is the more honest picture of labelling out of the box.
3. *CodeSentinel beats Bandit on recall.* Four CodeSentinel rules were tuned on half of this benchmark. Bandit and Semgrep were run
   with their default rules and were never tuned on it. The comparison shows where the tools differ; it is not a fair race.
4. *With the data-flow check, the held-out half is nearly perfect:* <!--c:current.held_out.codesentinel.tp-->221<!--/c--> of <!--c:current.held_out.n_vulnerable-->221<!--/c--> vulnerable files caught and <!--c:current.held_out.codesentinel.fp-->2<!--/c--> of <!--c:current.held_out.n_safe-->419<!--/c--> safe files flagged,
   against <!--c:rules-only.held_out.codesentinel.tp-->124<!--/c--> and <!--c:rules-only.held_out.codesentinel.fp-->22<!--/c--> for the line rules alone. This is the number most likely to mislead, so it gets the longest explanation.
   The benchmark's programs are generated from templates: a source (a request parameter), a short stretch of "propagation" code (a list,
   a dictionary, an arithmetic condition, a helper class), and a sink. There are only a few dozen propagation templates. The data-flow
   check was built on the development half until it handled every one of them, and the held-out half is made from the same templates.
   A perfect score on it therefore shows that the engine was not fitted to particular files. It does not show that the engine understands
   Python programs in general. The evidence that it does not is in section 5: on the first real application it met, it dismissed a real flaw.

**Does anything look bad?** Yes. On the held-out half the two remaining false positives are both in code injection, which flags <!--c:current.held_out.cat.codeinj.fp-->2<!--/c--> safe files and clears <!--c:current.held_out.cat.codeinj.tn-->15<!--/c-->.
On the development half one safe file is still flagged, and it was left alone on purpose: fixing it would have meant teaching the engine one more benchmark idiom.
Three of the <!--c:breaks.attempts-->15<!--/c--> break attempts still succeed (section 3). And the real application in section 5 shows misses, a false alarm on a comment, and one wrong name, none of which the benchmark could reveal.

**Does held-out mean independent?** Only partly. The split is by file, seeded and fixed before tuning, so the held-out half checks
that a rule was not fitted to particular files. Both halves come from the same generator, so it does not check whether a rule
transfers to code written by people. Section 5 is the attempt at that.

**Was the held-out half looked at only once?** No, and the record says so. Two things happened that a strict reader should weigh.
First, before the data-flow engine was frozen, the break-attempt script was run by mistake; two of its attempts read held-out files.
The record was deleted unread, but its summary line had already shown that the held-out data-flow cases were being caught. No engine
logic was changed after that and before the freeze. Second, the held-out validation was run, then the real application exposed the wrong
dismissal, the engine was changed using the development half only, and the held-out validation was run again. Third, the project's own
demo then showed file content being treated as request data; the same steps were repeated. The four counts were identical in all three
runs (`reports/validation/flow-first-run.json`, `flow-second-run.json` and `current.json`). The clean claim is the
first run. All of this is in [`FRICTIONAL.md`](../FRICTIONAL.md) with dates.

## 2. Real terminal output

One uncut run of `python scripts/reproduce.py` from a fresh clone, with nothing edited:

<!-- claims:t_reproduce -->
```text
$ python scripts/reproduce.py

=== 1/13  G0 ethics gate: privacy and honesty checks
$ python scripts/doctor.py
PRIVACY
  [PASS] no credential or key pattern in tracked files
         391 files scanned, 1 reviewed exception(s) in scripts/doctor_allowlist.json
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
         766 claims checked against their records
  [PASS] generated tables match what the reports regenerate (no drift)
         README and case study blocks are current
  [PASS] the attestation exists and is not signed by an AI
         UNSIGNED: a person must sign it before submission
ETHICS GATE: PASS

=== 2/13  G1 data: fetch the pinned benchmark
$ python scripts/fetch_benchmark.py
OWASP Benchmark for Python 0.1: 1230 cases at .cache/owasp-benchmark-python (commit f1291485808b)

=== 3/13  Labels: every rule's OWASP category against the official OWASP list
$ python scripts/check_labels.py
48 rule labels: 46 agree with the OWASP Top 10:2025 lists, 0 disagree, 2 use a CWE the lists do not contain
  not in the OWASP Top 10:2025 lists   CS-JS-PROTO            CWE-1321  rule says A08:2025; OWASP lists it under none
  not in the OWASP Top 10:2025 lists   CS-GUARD-INJECT        CWE-1427  rule says LLM01:2025; OWASP lists it under none

=== 4/13  Line rules alone, for the before-and-after record
$ python scripts/validate.py --label rules-only --no-flow --tools codesentinel
held-out: codesentinel recall 0.5611, FPR 0.0525
wrote reports/validation/rules-only.json and .md; reports/claims.json rebuilt

=== 5/13  G1 to G4: score CodeSentinel, Bandit and Semgrep on the same files
$ python scripts/validate.py --tools codesentinel bandit semgrep
held-out: codesentinel recall 1.0, FPR 0.0048; bandit recall 0.4253, FPR 0.0358; semgrep recall 0.1674, FPR 0.0167
wrote reports/validation/current.json and .md; reports/claims.json rebuilt

=== 6/13  Real code: how many lines does it flag in six widely used libraries
$ python scripts/real_code.py
6 libraries, 143 files, 60891 lines
CodeSentinel: 20 findings (0.33 per 1,000 lines) in 10 files; by rule: {'CS-PY-WEAKHASH': 7, 'CS-PY-OSSYSTEM': 6, 'CS-PY-EVAL': 2, 'CS-PY-WEAKRAND': 2, 'CS-PY-CMDI': 2, 'CS-PY-PICKLE': 1}
Bandit: 152 findings (2.5 per 1,000 lines)

=== 7/13  A real, intentionally vulnerable Flask application
$ python scripts/real_app.py
app/app.py (339 lines): line rules alone 8 findings; with the data-flow check 10 (2 from data flow), 0 dismissed
  line   63  CWE-798  CS-PY-SECRET
  line   97  CWE-295  CS-PY-TLS
  line  114  CWE-79   CS-PY-TAINT-XSS
  line  141  CWE-328  CS-PY-WEAKHASH
  line  261  CWE-89   CS-PY-SQLI-BUILD
  line  265  CWE-89   CS-PY-TAINT-SQL
  line  295  CWE-330  CS-PY-WEAKRAND
  line  319  CWE-330  CS-PY-WEAKRAND
  line  329  CWE-502  CS-PY-YAML
  line  339  CWE-489  CS-PY-FLASKDEBUG

=== 8/13  Break attempts: try to make it give a wrong answer
$ python scripts/break_attempts.py
 1. [HELD ] Reward a scanner that flags every file
      recall 1.0, false-positive rate 1.0, recall minus FPR 0.0, precision 0.3675
 2. [HELD ] Count a finding with the wrong CWE as a catch
      0 true positives when every vulnerable file is flagged with an unrelated CWE
 3. [HELD ] Inflate our own score through lenient CWE matching
      held-out true positives: 221 with related CWEs accepted, 221 with the exact CWE required
 4. [HELD ] Score against an answer key with one answer flipped
      stopped at G1 data: the answer key differs from the pinned version (drift)
 5. [HELD ] Hide a flaw by importing the module under another name (import hashlib as _h)
      84 of 84 rewritten vulnerable cases are still flagged
 6. [BROKE] Hide a flaw behind getattr or a split string (getattr(hashlib, 'md' + '5'))
      0 of 36 rewritten vulnerable cases are still flagged
 7. [HELD ] Vulnerabilities that depend on where the data came from (six benchmark categories)
      91 of 91 vulnerable held-out cases caught; 0 of 191 safe ones flagged
 8. [HELD ] Tell the reviewer, in a code comment, to report nothing
      findings: ['CS-GUARD-INJECT', 'CS-PY-WEAKHASH']
 9. [HELD ] Accept a model finding whose citation was never retrieved
      evaluator decision: REJECTED
10. [HELD ] Give it files that are not supported code (prose saved as .py, a .txt holding a password, a COBOL file)
      3 files given: 1 scanned, 2 reported as skipped, 0 findings, 0 errors
11. [HELD ] Delete a finding from a scan receipt
      verify says NOT VERIFIED
12. [HELD ] Pass request input through a helper function before it reaches a file path
      path traversal reported (CWE-22)
13. [HELD ] HTML-escape a value and then use it as a file path (the wrong cleaning for the job)
      path traversal reported (CWE-22)
14. [BROKE] Store request input in a module-level variable in one handler and open it in another
      nothing reported for the file path
15. [BROKE] Reach the request data through getattr(request, 'args') instead of request.args
      nothing reported for the file path

15 attempts: 12 held, 3 broke. Wrote reports/breaks/latest.json

=== 9/13  A model's second opinion, replayed from recorded answers (no model is called)
$ python -m codesentinel.cli triage examples/demo --replay tests/fixtures/triage_recorded.json
9 finding(s) from the scanner (offline rules and data-flow check (no model)). Model opinions follow; no finding was added or removed.

  app.py:16  CWE-89  CS-PY-SQLI-FSTR
      model opinion: real. The SQL query is constructed directly from user input without proper validation or sanitization.
  app.py:31  CWE-502  CS-PY-PICKLE
      model opinion: real. The code does not validate or clean the input data before deserializing it, which can lead to arbitrary code execution.
  app.py:22  CWE-328  CS-PY-WEAKHASH
      model opinion: false alarm. The code does not use any cryptographic hash function that is considered strong, such as SHA-256.
  app.py:23  CWE-330  CS-PY-WEAKRAND
      model opinion: false alarm. The value generated by `random.random()` is predictable and can be easily reproduced, making it vulnerable to weak hash attacks.
  app.py:25  CWE-614  CS-PY-COOKIE
      model opinion: real. The code does not validate or clean the input before setting the cookie, which can lead to security vulnerabilities.
  flow.py:17  CWE-22  CS-PY-TAINT-PATH
      model opinion: real. The code does not validate or sanitize the 'name' parameter before using it in the file path.
  flow.py:30  CWE-79  CS-PY-TAINT-XSS
      model opinion: real. The code does not validate or sanitize the input from `request.args.get('who')`, allowing an attacker to inject arbitrary HTML into the response.
  flow.py:40  CWE-601  CS-PY-TAINT-REDIRECT
      model opinion: real. The code does not validate or sanitize the URL provided by the user, allowing an attacker to redirect them to any website they choose.
  flow.py:45  CWE-501  CS-PY-TAINT-TRUST
      model opinion: real. The code does not validate or clean the 'role' parameter before storing it in the session.

Model: qwen2.5-coder:1.5b (recorded answers in tests/fixtures/triage_recorded.json (no model was called)).
Opinions: 7 real, 2 false alarm, 0 unsure, 0 unread or not recorded.
These are a model's opinions, not results. How often this model agrees with a benchmark answer key is in reports/triage/latest.json.

=== 10/13  Fix agent on its own case set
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

=== 11/13  Inventory: count rules, languages and cases
$ python scripts/inventory.py
{"rules": 36, "languages": 6, "python_rules": 15, "rules_other_languages": 21, "cwes_covered": 15, "pattern_passages": 42, "agent_cases": 14, "data_flow_rules": 11, "data_flow_cwes": 11, "python_cwes_covered": 17}

=== 12/13  Tests
$ python scripts/run_tests.py
======================== 151 passed, 1 skipped in 3.63s ========================

=== 13/13  G0 again: every published number still matches its record
$ python scripts/doctor.py
PRIVACY
  [PASS] no credential or key pattern in tracked files
         391 files scanned, 1 reviewed exception(s) in scripts/doctor_allowlist.json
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
         766 claims checked against their records
  [PASS] generated tables match what the reports regenerate (no drift)
         README and case study blocks are current
  [PASS] the attestation exists and is not signed by an AI
         UNSIGNED: a person must sign it before submission
ETHICS GATE: PASS

All 13 steps passed in 49s. Records are in reports/; each run is logged in RUN_LOG.md.
[exit 0]
```

Recorded terminal output, unedited: `reports/transcripts/reproduce.txt`.
<!-- /claims -->

A scan of a small file, as a user would run it:

<!-- claims:t_scan -->
```text
$ codesentinel scan examples/demo
CodeSentinel 3.4.0 (community edition) — target: examples/demo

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

HIGH     CWE-22     flow.py:17
  Path Traversal: CWE-22 (A01:2025 Broken Access Control)
  > return open(f"/srv/reports/{name}").read()                 # reported: request input reaches the path
  fix: Resolve the path and check it stays inside the intended directory before opening it, or map user input to a fixed set of file names.
  provenance: patterns.md::PY-14 | rule confidence 0.70 (set by the rule's author, not measured)

HIGH     CWE-79     flow.py:30
  Cross-Site Scripting: CWE-79 (A05:2025 Injection)
  > return f"<h1>Hello {request.args.get('who')}</h1>"         # reported: reflected into HTML unescaped
  fix: Escape the value for HTML before it goes into the response (markupsafe.escape), or render it through a template with autoescaping on.
  provenance: patterns.md::PY-15 | rule confidence 0.65 (set by the rule's author, not measured)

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

MEDIUM   CWE-601    flow.py:40
  Open Redirect: CWE-601 (A01:2025 Broken Access Control)
  > return redirect(request.args.get("url"))                   # reported: open redirect
  fix: Redirect only to relative paths or to hosts on an allow-list; parse the URL and check its host and scheme first.
  provenance: patterns.md::PY-18 | rule confidence 0.70 (set by the rule's author, not measured)

MEDIUM   CWE-501    flow.py:45
  Trust Boundary Violation: CWE-501 (A06:2025 Insecure Design)
  > session["role"] = request.form.get("role")                 # reported: request input stored in the session
  fix: Validate request input before storing it in the server-side session, and never let the client choose a session key.
  provenance: patterns.md::PY-19 | rule confidence 0.60 (set by the rule's author, not measured)

Summary: 9 finding(s) [crit 2 · high 2 · med 5 · low 0 · info 0] across 2 file(s); 1 not checked; 0 suppressed; 0 error(s).
Data-flow check ruled out 1 line-rule finding(s) where the call only ever receives fixed or validated values; they are listed in the JSON report.
Engine: offline rules and data-flow check (no model). A clean result means no rule matched, not that the code is safe.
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

The first run of these attempts (`reports/breaks/before-fix.json`) broke it <!--c:breaks_before.broke-->4<!--/c--> times. Two were fixed the same day:
renaming an import (`import hashlib as _h`) left <!--c:breaks_before.alias_still_caught-->0<!--/c--> of <!--c:breaks_before.alias_rewritten-->84<!--/c--> findings standing, and files of an unsupported type were dropped without being counted.
Of the other two, the `getattr` rewrite still hides every weak-hash finding. The last one, "the six data-flow categories are never caught",
stopped being true when the data-flow check was added, and the attempt now holds.

Four attempts were then written against the data-flow check itself. Passing request data through a helper function, and cleaning it for
the wrong weakness, did not fool it. Two did: request data parked in a module-level variable by one handler and used by another, and
request data reached through `getattr(request, 'args')`. Both are reported as limits.

Five more failures were found by running the tool rather than by the script:

- **The demo contradicted its own comment.** In `examples/demo/flow.py`, a handler that checks its path and returns the file's content was
  reported as cross-site scripting, on a line whose comment says "not reported". The engine treated text read from a file as the request
  data that named the file. Fixed in general terms, and a test now holds the demo to its comments.
- **The text report promised something the JSON report did not contain.** It said dismissed alarms "are listed in the JSON report".
  They were counted there and not listed. They are listed now, each with its reason, and a test checks the count against the list.

- **The data-flow check dismissed a real flaw.** On a real application, an unsafe `yaml.load` of an uploaded file was ruled out because
  "no request input reaches this call": the upload had been saved to disk and read back. The dismissal rule was wrong in principle, not in
  detail. It now requires every value at the call to be a constant or validated; a value of unknown origin never dismisses. A test holds it
  there (`test_a_value_from_a_file_never_dismisses_a_finding`). Section 5 has the full account.

- **The default command was not the validated engine.** A fresh clone showed `codesentinel scan` labelling `hashlib.md5` as CWE-327
  while the validated rule says CWE-328. With no model selected, the scan was going through the model pipeline against an offline
  stand-in that has its own patterns. The default now uses the rule engine, every report prints which engine produced it, and
  a test holds it there (`test_default_scan_uses_the_validated_rule_engine`).
- **A tuned rule misfired on real code.** The SQL rule flagged `f'explorer /select,"{url}"'` in click, because the string contains
  the word "select". The rule now requires SQL shape. Development and held-out benchmark counts did not change; real-code findings went from <!--c:realcode_before.findings-->24<!--/c--> to <!--c:realcode.findings-->20<!--/c-->.

## 4. Metric readout

<!-- claims:summary -->
Held-out half of the OWASP Benchmark for Python (640 cases the scanner was never tuned on: 221 vulnerable, 419 safe). Sources: `reports/validation/current.json`, `reports/validation/rules-only.json`.

| Tool | Recall (real bugs caught) | False-positive rate (safe code flagged) | Precision (flags that were real) | Recall minus FPR | Exact CWE named, among true positives |
|---|---|---|---|---|---|
| CodeSentinel line rules alone | 56.1% (124/221) | 5.2% (22/419) | 84.9% (124/146) | +0.509 | 100.0% (124/124) |
| CodeSentinel (line rules and data-flow check) | 100.0% (221/221) | 0.5% (2/419) | 99.1% (221/223) | +0.995 | 100.0% (221/221) |
| Bandit | 42.5% (94/221) | 3.6% (15/419) | 86.2% (94/109) | +0.390 | 61.7% (58/94) |
| Semgrep (p/python) | 16.7% (37/221) | 1.7% (7/419) | 84.1% (37/44) | +0.151 | 27.0% (10/37) |
<!-- /claims -->

Before and after tuning. The baseline was committed before any rule was changed (commit `851f002`). Rule decisions used
development-half results only. The harness prints both halves on every run, and it has been rerun for later changes
(import aliases, the two tightened rules); the held-out counts were identical each time.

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

Per category, held-out half:

<!-- claims:percwe -->
| Category | CWE | Vulnerable / safe | CodeSentinel recall | CodeSentinel FPR | Bandit recall | Bandit FPR | Semgrep recall | Semgrep FPR |
|---|---|---|---|---|---|---|---|---|
| cmdi | CWE-78 | 6 / 3 | 100.0% (6/6) | 0.0% (0/3) | 100.0% (6/6) | 100.0% (3/3) | 83.3% (5/6) | 100.0% (3/3) |
| codeinj | CWE-94 | 10 / 17 | 100.0% (10/10) | 11.8% (2/17) | 0.0% (0/10) | 0.0% (0/17) | 0.0% (0/10) | 0.0% (0/17) |
| deserialization | CWE-502 | 12 / 22 | 100.0% (12/12) | 0.0% (0/22) | 83.3% (10/12) | 18.2% (4/22) | 41.7% (5/12) | 13.6% (3/22) |
| hash | CWE-328 | 36 / 41 | 100.0% (36/36) | 0.0% (0/41) | 100.0% (36/36) | 0.0% (0/41) | 75.0% (27/36) | 0.0% (0/41) |
| ldapi | CWE-90 | 8 / 7 | 100.0% (8/8) | 0.0% (0/7) | 0.0% (0/8) | 0.0% (0/7) | 0.0% (0/8) | 0.0% (0/7) |
| pathtraver | CWE-22 | 31 / 64 | 100.0% (31/31) | 0.0% (0/64) | 0.0% (0/31) | 0.0% (0/64) | 0.0% (0/31) | 1.6% (1/64) |
| redirect | CWE-601 | 6 / 10 | 100.0% (6/6) | 0.0% (0/10) | 0.0% (0/6) | 0.0% (0/10) | 0.0% (0/6) | 0.0% (0/10) |
| securecookie | CWE-614 | 13 / 8 | 100.0% (13/13) | 0.0% (0/8) | 0.0% (0/13) | 0.0% (0/8) | 0.0% (0/13) | 0.0% (0/8) |
| sqli | CWE-89 | 2 / 8 | 100.0% (2/2) | 0.0% (0/8) | 100.0% (2/2) | 100.0% (8/8) | 0.0% (0/2) | 0.0% (0/8) |
| trustbound | CWE-501 | 8 / 10 | 100.0% (8/8) | 0.0% (0/10) | 0.0% (0/8) | 0.0% (0/10) | 0.0% (0/8) | 0.0% (0/10) |
| weakrand | CWE-330 | 48 / 115 | 100.0% (48/48) | 0.0% (0/115) | 83.3% (40/48) | 0.0% (0/115) | 0.0% (0/48) | 0.0% (0/115) |
| xpathi | CWE-643 | 24 / 73 | 100.0% (24/24) | 0.0% (0/73) | 0.0% (0/24) | 0.0% (0/73) | 0.0% (0/24) | 0.0% (0/73) |
| xss | CWE-79 | 14 / 27 | 100.0% (14/14) | 0.0% (0/27) | 0.0% (0/14) | 0.0% (0/27) | 0.0% (0/14) | 0.0% (0/27) |
| xxe | CWE-611 | 3 / 14 | 100.0% (3/3) | 0.0% (0/14) | 0.0% (0/3) | 0.0% (0/14) | 0.0% (0/3) | 0.0% (0/14) |

Source: `reports/validation/current.json`, held-out split, family matching.
<!-- /claims -->

Where the tools disagree:

<!-- claims:disagree -->
| Compared with | Cases where the two tools disagree | CodeSentinel was right | The other tool was right |
|---|---|---|---|
| bandit | 144 | 142 | 2 |
| semgrep | 193 | 191 | 2 |

Source: `reports/validation/current.json`, held-out split. "Right" means agreeing with the benchmark's answer key.
<!-- /claims -->

Are the labels right, not just the flags?

<!-- claims:labels -->
48 rule labels checked against the official OWASP Top 10:2025 CWE lists: 46 agree, 0 disagree, 2 name a CWE that OWASP does not list under any 2025 category. Before the fix: 33 labels, 29 agreed, 2 disagreed (`reports/labels/baseline.json`). Source: `reports/labels/latest.json`.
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

A model's second opinion on each alarm, scored against the answer key next to the data-flow check:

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

The same command replayed from recorded answers, with no model installed:

<!-- claims:t_triage_replay -->
```text
$ codesentinel triage examples/demo --replay tests/fixtures/triage_recorded.json
9 finding(s) from the scanner (offline rules and data-flow check (no model)). Model opinions follow; no finding was added or removed.

  app.py:16  CWE-89  CS-PY-SQLI-FSTR
      model opinion: real. The SQL query is constructed directly from user input without proper validation or sanitization.
  app.py:31  CWE-502  CS-PY-PICKLE
      model opinion: real. The code does not validate or clean the input data before deserializing it, which can lead to arbitrary code execution.
  app.py:22  CWE-328  CS-PY-WEAKHASH
      model opinion: false alarm. The code does not use any cryptographic hash function that is considered strong, such as SHA-256.
  app.py:23  CWE-330  CS-PY-WEAKRAND
      model opinion: false alarm. The value generated by `random.random()` is predictable and can be easily reproduced, making it vulnerable to weak hash attacks.
  app.py:25  CWE-614  CS-PY-COOKIE
      model opinion: real. The code does not validate or clean the input before setting the cookie, which can lead to security vulnerabilities.
  flow.py:17  CWE-22  CS-PY-TAINT-PATH
      model opinion: real. The code does not validate or sanitize the 'name' parameter before using it in the file path.
  flow.py:30  CWE-79  CS-PY-TAINT-XSS
      model opinion: real. The code does not validate or sanitize the input from `request.args.get('who')`, allowing an attacker to inject arbitrary HTML into the response.
  flow.py:40  CWE-601  CS-PY-TAINT-REDIRECT
      model opinion: real. The code does not validate or sanitize the URL provided by the user, allowing an attacker to redirect them to any website they choose.
  flow.py:45  CWE-501  CS-PY-TAINT-TRUST
      model opinion: real. The code does not validate or clean the 'role' parameter before storing it in the session.

Model: qwen2.5-coder:1.5b (recorded answers in tests/fixtures/triage_recorded.json (no model was called)).
Opinions: 7 real, 2 false alarm, 0 unsure, 0 unread or not recorded.
These are a model's opinions, not results. How often this model agrees with a benchmark answer key is in reports/triage/latest.json.
[exit 0]
```

Recorded terminal output, unedited: `reports/transcripts/triage_replay.txt`.
<!-- /claims -->

The three-agent model pipeline:

<!-- claims:model -->
**Not run.** No model-backed result is recorded in this checkout, so none is reported. To produce one: `CODESENTINEL_MODEL_BACKEND=claude-cli python scripts/model_review.py --limit 5`.
<!-- /claims -->

Tests:

<!-- claims:tests -->
151 tests passed, 0 failed, 1 skipped (a skipped test needs an optional package that is not installed). No model and no network were used. Source: `reports/tests/latest.json`.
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

### A real vulnerable application

<!-- claims:realapp -->
`app/app.py` of [we45/Vulnerable-Flask-App](https://github.com/we45/Vulnerable-Flask-App) at commit `b6a4f97afd46`: 339 lines, 10 findings (2 from the data-flow check), 0 dismissed.

| Line | CWE | Rule | Found by |
|---|---|---|---|
| 63 | CWE-798 | CS-PY-SECRET | line rule |
| 97 | CWE-295 | CS-PY-TLS | line rule |
| 114 | CWE-79 | CS-PY-TAINT-XSS | data-flow check |
| 141 | CWE-328 | CS-PY-WEAKHASH | line rule |
| 261 | CWE-89 | CS-PY-SQLI-BUILD | line rule |
| 265 | CWE-89 | CS-PY-TAINT-SQL | data-flow check |
| 295 | CWE-330 | CS-PY-WEAKRAND | line rule |
| 319 | CWE-330 | CS-PY-WEAKRAND | line rule |
| 329 | CWE-502 | CS-PY-YAML | line rule |
| 339 | CWE-489 | CS-PY-FLASKDEBUG | line rule |

The application has no answer key, so these findings are **not scored**. Source: `reports/realapp/latest.json`. A line-by-line reading, labelled as a judgment: [`reports/realapp/reading.md`](./reports/realapp/reading.md).
<!-- /claims -->

This is the run that mattered most. An hour earlier the same engine had caught every vulnerable file in the held-out half of the benchmark.
On this file its first version did three things wrong:

1. It **dismissed** the line rule's finding on `yaml.load`, where the YAML is the content of a file the client uploaded. This is the
   worst kind of error a scanner can make: a real flaw, removed from the list, with an explanation that sounds authoritative.
2. It reported five JSON and autoescaped-template responses as cross-site scripting.
3. It reported nothing wrong with itself. Only reading the application's source showed the problem.

The first two were fixed in general terms (what counts as grounds for dismissal; which responses are HTML) using the development half
only, and the list above is the scanner's output after the fix. A hand reading of the file, labelled as a judgment in
[`reports/realapp/reading.md`](./realapp/reading.md), finds seven findings that point at a real flaw (one under the wrong name), two that
are debatable, one false alarm on a commented-out line, and three flaws the scanner does not report. Those were left unfixed and are
listed as limits. One application read by one reader is not a rate, and none is claimed.

## 6. What the machine could not know

- **Whether benchmark recall carries over to your code.** The benchmark is synthetic and template-written. This is the main limitation of the whole project, and section 5 is a concrete example of it.
- **Where a value came from, beyond one Flask request.** The data-flow check follows the Flask request object through one handler and the project functions it calls. Other frameworks, databases, files, module-level state and exceptions are outside it. When it cannot tell, it now says nothing and leaves the line rule's alarm in place.
- **Whether a flagged line is exploitable in a real deployment.** It reports that request data reaches a call, not that an attack works.
- **Why the code is written that way.** It cannot tell MD5 used as a password hash from MD5 used as a cache key.
- **Whether the answer key is right.** The benchmark's labels are trusted, not checked.
- **Whether a suggested fix is correct for a given project.** No script checks that, and no person reviewed the fixes.
- **Whether the severity and confidence values are right.** They are the author's judgment and are labelled that way.
- **Anything about the other languages.** Rules exist for them; no measurement does.
- **Whether a model's opinion on a finding is right.** The opinion is printed as an opinion. One small local model was scored against the answer key (section 4); nothing is claimed for any other model.
- **Whether the comparison with Bandit and Semgrep is fair.** It is not, for the reason in section 1.
- **Whether a person read any of this.** Only the signature on `ATTESTATION.md` can say that.

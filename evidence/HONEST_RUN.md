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
Running in a git clone at commit 9485fff170f9a4f34fccd98697f6ca7b0c875e81, with uncommitted changes.
Versions: python 3.13.18; system Linux x86_64; codesentinel 3.6.0; bandit 1.9.4; semgrep 1.190.0
Read before anything is rerun: 1405 published numbers and 62 labelled-case answers, as this folder holds them.

=== 1/17  G0 ethics gate: privacy and honesty checks
$ python scripts/doctor.py
PRIVACY
  [PASS] no credential or key pattern in tracked files
         527 files scanned, 1 reviewed exception(s) in scripts/doctor_allowlist.json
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
         1405 claims checked against their records
  [PASS] generated tables match what the reports regenerate (no drift)
         README and case study blocks are current
  [PASS] the attestation exists and is not signed by an AI
         signed by a person
ETHICS GATE: PASS

=== 2/17  G1 data: fetch the pinned benchmark
$ python scripts/fetch_benchmark.py
OWASP Benchmark for Python 0.1: 1230 cases at .cache/owasp-benchmark-python (commit f1291485808b)

=== 3/17  Labels: every rule's OWASP category against the official OWASP list
$ python scripts/check_labels.py
69 rule labels: 67 agree with the OWASP Top 10:2025 lists, 0 disagree, 2 use a CWE the lists do not contain
  not in the OWASP Top 10:2025 lists   CS-JS-PROTO            CWE-1321  rule says A08:2025; OWASP lists it under none
  not in the OWASP Top 10:2025 lists   CS-GUARD-INJECT        CWE-1427  rule says LLM01:2025; OWASP lists it under none

=== 4/17  Line rules alone, for the before-and-after record
$ python scripts/validate.py --label rules-only --no-flow --tools codesentinel
held-out: codesentinel recall 0.5611, FPR 0.0525
wrote reports/validation/rules-only.json and .md; reports/claims.json rebuilt

=== 5/17  G1 to G4: score CodeSentinel, Bandit and Semgrep on the same files
$ python scripts/validate.py --tools codesentinel bandit semgrep
held-out: codesentinel recall 1.0, FPR 0.0048; bandit recall 0.4253, FPR 0.0358; semgrep recall 0.1674, FPR 0.0167
wrote reports/validation/current.json and .md; reports/claims.json rebuilt

=== 6/17  One scanner or three? Every combination, counted on the same held-out files
$ python scripts/combine.py
Held-out half: 221 vulnerable files, 419 safe files. caught / safe files flagged

Full scanner, Bandit, Semgrep
  codesentinel alone                           221/221     2/419
  bandit alone                                  94/221    15/419
  semgrep alone                                 37/221     7/419
  any of codesentinel, bandit                  221/221    17/419
  any of codesentinel, semgrep                 221/221     9/419
  any of bandit, semgrep                        96/221    18/419
  any of codesentinel, bandit, semgrep         221/221    20/419
  at least 2 of 3                               96/221     4/419
  at least 3 of 3                               35/221     0/419

Line rules alone, Bandit, Semgrep
  line_rules alone                             124/221    22/419
  bandit alone                                  94/221    15/419
  semgrep alone                                 37/221     7/419
  any of line_rules, bandit                    125/221    30/419
  any of line_rules, semgrep                   124/221    23/419
  any of bandit, semgrep                        96/221    18/419
  any of line_rules, bandit, semgrep           125/221    31/419
  at least 2 of 3                               95/221     9/419
  at least 3 of 3                               35/221     4/419

wrote reports/combine/latest.json

=== 7/17  Labelled case suite: hand-written files, all three tools
$ python scripts/cases.py --tools codesentinel bandit semgrep
62 labelled cases in cases: 33 vulnerable, 29 safe look-alikes

                                            caught   missed   false alarms   safe, not flagged
CodeSentinel alone                           32/33        1           5/29                  24
Bandit alone                                 17/33       16           6/29                  23
Semgrep alone                                16/33       17           3/29                  26
Any of: CodeSentinel, Bandit                 32/33        1           6/29                  23
Any of: CodeSentinel, Semgrep                33/33        0           7/29                  22
Any of: Bandit, Semgrep                      24/33        9           8/29                  21
Any of: CodeSentinel, Bandit, Semgrep        33/33        0           8/29                  21
At least 2 of 3 agree                        23/33       10           5/29                  24
At least 3 of 3 agree                         9/33       24           1/29                  28

A false alarm here is a safe case flagged for the weakness it is labelled for.
Safe cases that drew a warning for any weakness at all: CodeSentinel 9/29, Bandit 6/29, Semgrep 4/29.
The extra warnings are for other weaknesses. Nobody has judged whether they are right.

CodeSentinel's wrong answers (6):
  FALSE ALARM flow/cmd_allowlisted_host.py             CWE-78   (right: Semgrep)
  FALSE ALARM flow/cmd_shell_constant.py               CWE-78   (right: Semgrep)
  FALSE ALARM flow/sql_allowlisted_table.py            CWE-89   (right: Semgrep)
  FALSE ALARM flow/sql_time_concat.py                  CWE-89   (right: Semgrep)
  FALSE ALARM hard/cmd_shlex_quote.py                  CWE-78   (no tool got it right)
  MISSED      hard/ssrf_request_url.py                 CWE-918  (right: Semgrep)

wrote reports/cases/latest.json

=== 8/17  An outside suite: Semgrep's own rule tests, scored for CodeSentinel and Bandit
$ python scripts/outside_suite.py
Semgrep community rules, Python security rule tests at commit bcee624f7732: 258 test files

All Python security rules: 1039 must-match statements, 655 must-not-match
  CodeSentinel   flags  403/1039 must-match,  103/655 must-not-match
  Bandit         flags  437/1039 must-match,  171/655 must-not-match
  either tool    flags  552/1039 must-match,  191/655 must-not-match

Only rules whose CWE CodeSentinel has a rule for: 845 must-match statements, 507 must-not-match
  CodeSentinel   flags  367/845 must-match,   89/507 must-not-match
  Bandit         flags  376/845 must-match,  143/507 must-not-match
  either tool    flags  482/845 must-match,  163/507 must-not-match

Development half, all rules: 534 must-match statements, 345 must-not-match
  CodeSentinel   flags  210/534 must-match,   59/345 must-not-match
  Bandit         flags  197/534 must-match,   88/345 must-not-match
  either tool    flags  273/534 must-match,  106/345 must-not-match

Held-out half, all rules: 505 must-match statements, 310 must-not-match
  CodeSentinel   flags  193/505 must-match,   44/310 must-not-match
  Bandit         flags  240/505 must-match,   83/310 must-not-match
  either tool    flags  279/505 must-match,   85/310 must-not-match

wrote reports/outside/latest.json

=== 9/17  Real code: how many lines does it flag in six widely used libraries
$ python scripts/real_code.py
6 libraries, 143 files, 60891 lines
CodeSentinel: 38 findings (0.62 per 1,000 lines) in 19 files; by rule: {'CS-PY-WEAKHASH': 11, 'CS-PY-WEAKRAND': 7, 'CS-PY-OSSYSTEM': 6, 'CS-PY-AUTOESCAPE': 4, 'CS-PY-COOKIEFLAGS': 3, 'CS-PY-EVAL': 2, 'CS-PY-CMDI': 2, 'CS-PY-EXEC': 1, 'CS-PY-PICKLE': 1, 'CS-PY-UNPICKLE': 1}
Bandit: 152 findings (2.5 per 1,000 lines)

=== 10/17  A real, intentionally vulnerable Flask application
$ python scripts/real_app.py
app/app.py (339 lines): line rules alone 9 findings; with the data-flow check 11 (2 from data flow), 0 dismissed
  line   27  CWE-798  CS-PY-SECRET
  line   63  CWE-798  CS-PY-SECRET
  line   97  CWE-295  CS-PY-TLS
  line  114  CWE-79   CS-PY-TAINT-XSS
  line  141  CWE-328  CS-PY-WEAKHASH
  line  184  CWE-798  CS-PY-JWT-SECRET
  line  261  CWE-89   CS-PY-SQLI-BUILD
  line  265  CWE-89   CS-PY-TAINT-SQL
  line  295  CWE-330  CS-PY-WEAKRAND
  line  319  CWE-330  CS-PY-WEAKRAND
  line  329  CWE-502  CS-PY-YAML

=== 11/17  Break attempts: try to make it give a wrong answer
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

=== 12/17  A model's second opinion, replayed from recorded answers (no model is called)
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

=== 13/17  Fix agent on its own case set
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

=== 14/17  Inventory: count rules, languages and cases
$ python scripts/inventory.py
{"rules": 57, "languages": 6, "python_rules": 36, "rules_other_languages": 21, "cwes_covered": 22, "pattern_passages": 52, "agent_cases": 14, "data_flow_rules": 11, "data_flow_cwes": 11, "python_cwes_covered": 25}

=== 15/17  Tests
$ python scripts/run_tests.py
============================= 259 passed in 14.76s =============================

=== 16/17  G0 again: every published number still matches its record
$ python scripts/doctor.py
PRIVACY
  [PASS] no credential or key pattern in tracked files
         527 files scanned, 1 reviewed exception(s) in scripts/doctor_allowlist.json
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
         1405 claims checked against their records
  [PASS] generated tables match what the reports regenerate (no drift)
         README and case study blocks are current
  [PASS] the attestation exists and is not signed by an AI
         signed by a person
ETHICS GATE: PASS

=== 17/17  Reproduction: compare this run's numbers with the ones this folder started with
Published numbers: 1405 of 1405 came out the same.
  Measured again by this run: 540 of them, from 12 record file(s); 540 came out the same.
  Carried over, not measured again: 865, from 15 record file(s) this script does not rerun (model runs, earlier stages kept for comparison, runs on other machines). For these, "the same" only means nobody changed the record.
Compared with the labelled-case answers this folder started with: 186 of 186 answers are the same

All 17 steps passed in 142s. REPRODUCED: all 540 numbers this run measured again and every labelled-case answer came out the same. 865 more published numbers were carried over from records it does not rerun. Records are in reports/; each run is logged in RUN_LOG.md.
[exit 0]
```

Recorded terminal output, unedited: `reports/transcripts/reproduce.txt`.
<!-- /claims -->

A scan of a small file, as a user would run it:

<!-- claims:t_scan -->
```text
$ codesentinel scan examples/demo
CodeSentinel 3.6.0 (community edition) — target: examples/demo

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
  the word "select". The rule now requires SQL shape. Development and held-out benchmark counts did not change; real-code findings went from <!--c:realcode_before.findings-->24<!--/c--> to <!--c:realcode.findings-->38<!--/c-->.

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
| 2. Four line rules added or tuned | 36 | 0 | development | 51.1% (118/231) | 5.6% (20/359) | 85.5% (118/138) | +0.455 |
| 2. Four line rules added or tuned | 36 | 0 | held-out | 56.1% (124/221) | 5.2% (22/419) | 84.9% (124/146) | +0.509 |
| 3. Data-flow check added | 36 | 11 | development | 100.0% (231/231) | 0.3% (1/359) | 99.6% (231/232) | +0.997 |
| 3. Data-flow check added | 36 | 11 | held-out | 100.0% (221/221) | 0.5% (2/419) | 99.1% (221/223) | +0.995 |

Sources: `reports/validation/baseline.json`, `reports/validation/rules-only.json`, `reports/validation/current.json`.
<!-- /claims -->

Per category, held-out half:

<!-- claims:percwe -->
| Category | CWE | Vulnerable / safe | CodeSentinel recall | CodeSentinel FPR | CodeSentinel precision | Bandit recall | Bandit FPR | Bandit precision | Semgrep recall | Semgrep FPR | Semgrep precision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cmdi | CWE-78 | 6 / 3 | 100.0% (6/6) | 0.0% (0/3) | 100.0% (6/6) | 100.0% (6/6) | 100.0% (3/3) | 66.7% (6/9) | 83.3% (5/6) | 100.0% (3/3) | 62.5% (5/8) |
| codeinj | CWE-94 | 10 / 17 | 100.0% (10/10) | 11.8% (2/17) | 83.3% (10/12) | 0.0% (0/10) | 0.0% (0/17) | n/a | 0.0% (0/10) | 0.0% (0/17) | n/a |
| deserialization | CWE-502 | 12 / 22 | 100.0% (12/12) | 0.0% (0/22) | 100.0% (12/12) | 83.3% (10/12) | 18.2% (4/22) | 71.4% (10/14) | 41.7% (5/12) | 13.6% (3/22) | 62.5% (5/8) |
| hash | CWE-328 | 36 / 41 | 100.0% (36/36) | 0.0% (0/41) | 100.0% (36/36) | 100.0% (36/36) | 0.0% (0/41) | 100.0% (36/36) | 75.0% (27/36) | 0.0% (0/41) | 100.0% (27/27) |
| ldapi | CWE-90 | 8 / 7 | 100.0% (8/8) | 0.0% (0/7) | 100.0% (8/8) | 0.0% (0/8) | 0.0% (0/7) | n/a | 0.0% (0/8) | 0.0% (0/7) | n/a |
| pathtraver | CWE-22 | 31 / 64 | 100.0% (31/31) | 0.0% (0/64) | 100.0% (31/31) | 0.0% (0/31) | 0.0% (0/64) | n/a | 0.0% (0/31) | 1.6% (1/64) | 0.0% (0/1) |
| redirect | CWE-601 | 6 / 10 | 100.0% (6/6) | 0.0% (0/10) | 100.0% (6/6) | 0.0% (0/6) | 0.0% (0/10) | n/a | 0.0% (0/6) | 0.0% (0/10) | n/a |
| securecookie | CWE-614 | 13 / 8 | 100.0% (13/13) | 0.0% (0/8) | 100.0% (13/13) | 0.0% (0/13) | 0.0% (0/8) | n/a | 0.0% (0/13) | 0.0% (0/8) | n/a |
| sqli | CWE-89 | 2 / 8 | 100.0% (2/2) | 0.0% (0/8) | 100.0% (2/2) | 100.0% (2/2) | 100.0% (8/8) | 20.0% (2/10) | 0.0% (0/2) | 0.0% (0/8) | n/a |
| trustbound | CWE-501 | 8 / 10 | 100.0% (8/8) | 0.0% (0/10) | 100.0% (8/8) | 0.0% (0/8) | 0.0% (0/10) | n/a | 0.0% (0/8) | 0.0% (0/10) | n/a |
| weakrand | CWE-330 | 48 / 115 | 100.0% (48/48) | 0.0% (0/115) | 100.0% (48/48) | 83.3% (40/48) | 0.0% (0/115) | 100.0% (40/40) | 0.0% (0/48) | 0.0% (0/115) | n/a |
| xpathi | CWE-643 | 24 / 73 | 100.0% (24/24) | 0.0% (0/73) | 100.0% (24/24) | 0.0% (0/24) | 0.0% (0/73) | n/a | 0.0% (0/24) | 0.0% (0/73) | n/a |
| xss | CWE-79 | 14 / 27 | 100.0% (14/14) | 0.0% (0/27) | 100.0% (14/14) | 0.0% (0/14) | 0.0% (0/27) | n/a | 0.0% (0/14) | 0.0% (0/27) | n/a |
| xxe | CWE-611 | 3 / 14 | 100.0% (3/3) | 0.0% (0/14) | 100.0% (3/3) | 0.0% (0/3) | 0.0% (0/14) | n/a | 0.0% (0/3) | 0.0% (0/14) | n/a |

Recall is the share of vulnerable files caught, FPR the share of safe files flagged, and precision the share of a tool's flags that were on vulnerable files. Where a tool flagged nothing in a category its precision has no value. Source: `reports/validation/current.json`, held-out split, family matching.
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
69 rule labels checked against the official OWASP Top 10:2025 CWE lists: 67 agree, 0 disagree, 2 name a CWE that OWASP does not list under any 2025 category. Before the fix: 33 labels, 29 agreed, 2 disagreed (`reports/labels/baseline.json`). Source: `reports/labels/latest.json`.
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
Every completed run that `RUN_LOG.md` records, in order. These are **model-inference** results on a handful of held-out benchmark files: a model's answers, not script-verified facts, and far too few files to rank anything. The two scanner columns are script output on the same files.

| Run (UTC) | Seed | Files | One prompt | Three agents | Line rules alone | Full scanner | Record |
|---|---|---|---|---|---|---|---|
| 2026-12-19 10:31 | 20261214 | 5 | 3 of 3 caught, 0 of 2 flagged | 3 of 3 caught, 0 of 2 flagged | 2 of 3 caught, 1 of 2 flagged | 3 of 3 caught, 0 of 2 flagged | overwritten by a later run; the log line is what remains |
| 2026-12-19 11:35 | 20261214 | 5 | 3 of 3 caught, 0 of 2 flagged | 3 of 3 caught, 0 of 2 flagged | 2 of 3 caught, 1 of 2 flagged | 3 of 3 caught, 0 of 2 flagged | overwritten by a later run; the log line is what remains |
| 2026-12-19 11:46 | 7 | 5 | 3 of 3 caught, 0 of 2 flagged | 2 of 3 caught, 1 of 2 flagged | 1 of 3 caught, 0 of 2 flagged | 3 of 3 caught, 0 of 2 flagged | `reports/model/seed7.json` |
| 2026-12-19 11:57 | 7 | 5 | 3 of 3 caught, 0 of 2 flagged | 2 of 3 caught, 0 of 2 flagged | 1 of 3 caught, 0 of 2 flagged | 3 of 3 caught, 0 of 2 flagged | `reports/model/seed7-rag.json` |

22 more attempts in the log stopped at the first gate, before any file was scored, because no model was available. Source: `reports/model/runs.json`, built from `RUN_LOG.md` by `scripts/model_runs.py`.
<!-- /claims -->

Tests:

<!-- claims:tests -->
259 tests passed, 0 failed, 0 skipped (a skipped test needs an optional package that is not installed). No model and no network were used. Source: `reports/tests/latest.json`.
<!-- /claims -->

## 5. Real code

<!-- claims:realcode -->
| Library release | Files | Lines | CodeSentinel findings |
|---|---|---|---|
| requests-2.32.3 | 18 | 5642 | 6 |
| flask-3.0.3 | 24 | 9024 | 3 |
| jinja2-3.1.4 | 25 | 14310 | 15 |
| click-8.1.7 | 16 | 10124 | 9 |
| werkzeug-3.0.3 | 52 | 20592 | 4 |
| itsdangerous-2.2.0 | 8 | 1199 | 1 |
| **Total** | **143** | **60891** | **38** (0.62 per 1,000 lines) |

By rule: CS-PY-WEAKHASH 11, CS-PY-WEAKRAND 7, CS-PY-OSSYSTEM 6, CS-PY-AUTOESCAPE 4, CS-PY-COOKIEFLAGS 3, CS-PY-EVAL 2, CS-PY-CMDI 2, CS-PY-EXEC 1, CS-PY-PICKLE 1, CS-PY-UNPICKLE 1. Bandit with defaults on the same files: 152 findings (2.5 per 1,000 lines). Before two rules were tightened: 24 findings (`reports/realcode/before-tightening.json`). These files are unlabelled: a finding here is a line a reviewer would have to read, not automatically a false positive. Every finding is listed with its file and line in `reports/realcode/latest.json`.
<!-- /claims -->

Reading the flagged lines is a judgment, not a script result, and is labelled as one: several are plainly not vulnerabilities
(a docstring that mentions `eval`, `random.choice` in a template filter, a random suffix for a temporary file name), several are
weak hashes used where the protocol requires them (HTTP digest authentication in requests), and the `os.system` calls in click
are real shell use that a reviewer would want to see. Nobody has labelled these files, so no error rate is claimed.

### A real vulnerable application

<!-- claims:realapp -->
`app/app.py` of [we45/Vulnerable-Flask-App](https://github.com/we45/Vulnerable-Flask-App) at commit `b6a4f97afd46`: 339 lines, 11 findings (2 from the data-flow check), 0 dismissed.

| Line | CWE | Rule | Found by |
|---|---|---|---|
| 27 | CWE-798 | CS-PY-SECRET | line rule |
| 63 | CWE-798 | CS-PY-SECRET | line rule |
| 97 | CWE-295 | CS-PY-TLS | line rule |
| 114 | CWE-79 | CS-PY-TAINT-XSS | data-flow check |
| 141 | CWE-328 | CS-PY-WEAKHASH | line rule |
| 184 | CWE-798 | CS-PY-JWT-SECRET | line rule |
| 261 | CWE-89 | CS-PY-SQLI-BUILD | line rule |
| 265 | CWE-89 | CS-PY-TAINT-SQL | data-flow check |
| 295 | CWE-330 | CS-PY-WEAKRAND | line rule |
| 319 | CWE-330 | CS-PY-WEAKRAND | line rule |
| 329 | CWE-502 | CS-PY-YAML | line rule |

The application has no answer key, so these findings are **not scored**. Source: `reports/realapp/latest.json`. A line-by-line reading, labelled as a judgment: [`reports/realapp/reading.md`](./reports/realapp/reading.md). The owner's own check of that reading is at the end of the same file, and his assessment of the lines flagged in the six libraries is in `reports/realcode/owner-assessment-2026-12-19.md`.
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
are debatable, and four flaws the scanner does not report. Those are listed as limits. Until 18 December the list above also held a false alarm
on a commented-out line and lacked the key on line 27; both were fixed after the labelled case suite exposed them again (next section). One application read by one reader is not a rate, and none is claimed.

## 5b. One scanner or three, hand-written cases, and an outside suite

Added on 18 December after the instructor's questions in class. Three predictions were committed before these runs (`PREDICTIONS.md`, entries 11 to 13).

### Every combination of the three tools on the held-out files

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

### A hand-written case suite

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

The command a reader runs to check that their copy gives the published answers:

<!-- claims:t_cases -->
```text
$ codesentinel cases cases --expect reports/cases/latest.json
62 labelled cases in cases: 33 vulnerable, 29 safe look-alikes

                                            caught   missed   false alarms   safe, not flagged
CodeSentinel alone                           32/33        1           5/29                  24
Bandit alone                                 17/33       16           6/29                  23
Semgrep alone                                16/33       17           3/29                  26
Any of: CodeSentinel, Bandit                 32/33        1           6/29                  23
Any of: CodeSentinel, Semgrep                33/33        0           7/29                  22
Any of: Bandit, Semgrep                      24/33        9           8/29                  21
Any of: CodeSentinel, Bandit, Semgrep        33/33        0           8/29                  21
At least 2 of 3 agree                        23/33       10           5/29                  24
At least 3 of 3 agree                         9/33       24           1/29                  28

A false alarm here is a safe case flagged for the weakness it is labelled for.
Safe cases that drew a warning for any weakness at all: CodeSentinel 9/29, Bandit 6/29, Semgrep 4/29.
The extra warnings are for other weaknesses. Nobody has judged whether they are right.

CodeSentinel's wrong answers (6):
  FALSE ALARM flow/cmd_allowlisted_host.py             CWE-78   (right: Semgrep)
  FALSE ALARM flow/cmd_shell_constant.py               CWE-78   (right: Semgrep)
  FALSE ALARM flow/sql_allowlisted_table.py            CWE-89   (right: Semgrep)
  FALSE ALARM flow/sql_time_concat.py                  CWE-89   (right: Semgrep)
  FALSE ALARM hard/cmd_shlex_quote.py                  CWE-78   (no tool got it right)
  MISSED      hard/ssrf_request_url.py                 CWE-918  (right: Semgrep)

Compared with reports/cases/latest.json: 186 of 186 answers are the same.
[exit 0]
```

Recorded terminal output, unedited: `reports/transcripts/cases.txt`.
<!-- /claims -->

### An outside suite: Semgrep's own rule tests

<!-- claims:outside -->
[Semgrep community rules, Python security rule tests](https://github.com/semgrep/semgrep-rules) at commit `bcee624f7732`: 258 test files. The labels (`ruleid`: must match; `ok`: must not) were written by the rule authors. A tool is counted as flagging a statement if it reports anything on a line inside it. A must-not-match statement is safe for the rule it tests; another rule may still be right to flag it. Source: `reports/outside/latest.json`.

The test files are split in two by a hash of each file's path. New rules were written from the development half's misses only; the held-out half was scored only after the rules were committed, and no rule's pattern has changed since (later runs repeat the same count). Before: `reports/outside/before-new-rules.json`.

| Half of the suite, all Python security rules | CodeSentinel before the new rules | CodeSentinel now | Bandit | Either tool |
|---|---|---|---|---|
| Development half, must-match statements flagged | 73/534 (13.7%) | 210/534 (39.3%) | 197/534 (36.9%) | 273/534 (51.1%) |
| Development half, must-not-match statements flagged | 31/345 (9.0%) | 59/345 (17.1%) | 88/345 (25.5%) | 106/345 (30.7%) |
| Held-out half, must-match statements flagged | 104/505 (20.6%) | 193/505 (38.2%) | 240/505 (47.5%) | 279/505 (55.2%) |
| Held-out half, must-not-match statements flagged | 20/310 (6.5%) | 44/310 (14.2%) | 83/310 (26.8%) | 85/310 (27.4%) |

| Whole suite | Must-match statements flagged, all rules | Must-not-match flagged, all rules |
|---|---|---|
| CodeSentinel, first run (`reports/outside/first-run.json`) | 177/1039 (17.0%) | 51/655 (7.8%) |
| CodeSentinel now | 403/1039 (38.8%) | 103/655 (15.7%) |
| Bandit | 437/1039 (42.1%) | 171/655 (26.1%) |
| Either of the two | 552/1039 (53.1%) | 191/655 (29.2%) |

Must-match statements only CodeSentinel flags: 115. Only Bandit: 149. Semgrep is not scored here: these are its own tests, written to pass.
<!-- /claims -->

What went wrong here, in order: the scanner crashed on its first contact with this suite; the first run of the case suite showed <!--c:cases_first.codesentinel_wrong-->14<!--/c--> wrong
answers; and on its first run, for weaknesses the scanner had rules for, it flagged <!--c:outside_first.covered_codesentinel_must_flagged-->153<!--/c--> of <!--c:outside_first.covered_must-->796<!--/c--> statements other people marked as vulnerable.
The held-out benchmark counts did not change through any of the fixes, which is one more sign that the benchmark does not measure what these two suites measure.

That first result is kept in `reports/outside/first-run.json`. It was not good enough, so on 19 December the suite's files were split in two by a hash of each path, the scanner was scored on both halves, and new line rules were written from the development half's misses only. On the held-out half, which was not read while the rules were written, CodeSentinel went from <!--c:outside_before.held_all_codesentinel_must_flagged-->104<!--/c--> to <!--c:outside.held_all_codesentinel_must_flagged-->193<!--/c--> of <!--c:outside.held_all_must-->505<!--/c--> must-match statements flagged, and from <!--c:outside_before.held_all_codesentinel_mustnot_flagged-->20<!--/c--> to <!--c:outside.held_all_codesentinel_mustnot_flagged-->44<!--/c--> of <!--c:outside.held_all_mustnot-->310<!--/c--> must-not-match statements flagged. Bandit flags <!--c:outside.held_all_bandit_must_flagged-->240<!--/c--> and <!--c:outside.held_all_bandit_mustnot_flagged-->83<!--/c--> on the same half. So the scanner still catches fewer of these than Bandit, with about half as many flags on statements marked safe. The gain on the development half was larger (<!--c:outside_before.dev_all_codesentinel_must_flagged-->73<!--/c--> to <!--c:outside.dev_all_codesentinel_must_flagged-->210<!--/c--> of <!--c:outside.dev_all_must-->534<!--/c-->), which is what rules written from those files should be expected to show; the held-out row is the one to quote.

## 5c. The three AI agents, alone and together

Added on 18 December. Prediction 14 was committed before the script existed.

<!-- claims:agents -->
4 of the 62 labelled cases (a seeded sample: 2 vulnerable, 2 safe), each given to the model with its answer comments removed. Model: `qwen2.5-coder:1.5b` through ollama, on this project's build machine. The model's answers are model output; the counts are script output. Source: `reports/agents/latest.json`.

| Configuration | Cases scored | Vulnerable cases caught | Safe cases flagged | Wrong answers | Answers that could not be read | Model calls |
|---|---|---|---|---|---|---|
| Line rules and data-flow check, no model | 4 | 1 of 2 | 1 of 2 | 2 | n/a | 0 |
| One generic prompt, no agents | 4 | 0 of 2 | 1 of 2 | 3 | 0 | 4 |
| Security Sentinel alone | 4 | 2 of 2 | 2 of 2 | 2 | 0 | 4 |
| All three agents: Sentinel, Quality Auditor, Evaluator Guardian | 4 | 0 of 2 | 0 of 2 | 2 | 0 | 36 |
| Scanner or all three agents (either reports) | 4 | 1 of 2 | 1 of 2 | 2 | n/a | 0 |

**4 cases cannot rank these configurations.** The table shows that the comparison runs end to end and what each configuration did on these files. The same command accepts `claude -p` as its backend and any number of cases.
<!-- /claims -->

What went wrong on the way to this small table: the first attempt did not finish one case in ten minutes because the model kept writing after its answer; the model server
then failed on some requests; and the script crashed on a failed call. All three are fixed and the script now stops, scores nothing from a partial run and resumes.
Every model answer is in the record. Read them before trusting the table: the generic prompt's CWE numbers include ones that do not exist.

## 5d. The owner's run on his own machine

On 19 December the owner ran these commands on his own Mac, from a copy of `main` downloaded from GitHub as a ZIP (Python <!--c:owner.python-->3.12<!--/c-->, Semgrep <!--c:owner.semgrep_version-->1.160.0<!--/c-->). All <!--c:owner.steps_passed-->16<!--/c--> steps passed in <!--c:owner.seconds-->78<!--/c--> seconds, and <!--c:owner.cases_same-->186<!--/c--> of <!--c:owner.cases_answers-->186<!--/c--> case answers matched the published record. CodeSentinel's and Bandit's counts were the same as the published ones. Semgrep's were not: there it caught <!--c:owner.semgrep_tp-->36<!--/c--> of <!--c:owner.vulnerable-->221<!--/c--> vulnerable files and flagged <!--c:owner.semgrep_fp-->6<!--/c--> of <!--c:owner.safe-->419<!--/c--> safe ones, where the published record, made with Semgrep <!--c:owner.published_semgrep_version-->1.190.0<!--/c-->, has <!--c:current.held_out.semgrep.tp-->37<!--/c--> and <!--c:current.held_out.semgrep.fp-->7<!--/c-->. So Semgrep's row depends on which Semgrep is installed, and the published row names its version. The same run showed the privacy gate reporting <!--c:owner.privacy_files_scanned-->0<!--/c--> files scanned, because a downloaded folder has no git history: a gate that checked nothing and still passed. It now reads every file in such a folder, and its history check says NOT CHECKED there (`tests/test_validation.py`). Transcript, as he pasted it: [`reports/transcripts/owner-run-2026-12-19.txt`](./transcripts/owner-run-2026-12-19.txt). The numbers in this paragraph are read out of it by `scripts/owner_run.py` into `reports/owner/latest.json`.

**From a real clone, with the comparison.** Later the same day the run was repeated on that Mac from a git clone of `main` at commit `169a306`, with nothing changed in the folder when it started (Python <!--c:ownerclone.python-->3.12<!--/c-->, Bandit <!--c:ownerclone.bandit_version-->1.9.4<!--/c-->, Semgrep <!--c:ownerclone.semgrep_version-->1.190.0<!--/c-->, the pinned versions). All <!--c:ownerclone.steps_passed-->16<!--/c--> measuring steps passed in <!--c:ownerclone.seconds-->87<!--/c--> seconds. The comparison step then found <!--c:ownerclone.numbers_same-->1,380<!--/c--> of <!--c:ownerclone.numbers_compared-->1,380<!--/c--> published numbers and <!--c:ownerclone.case_answers_same-->186<!--/c--> of <!--c:ownerclone.case_answers_compared-->186<!--/c--> labelled-case answers the same as the committed values, with <!--c:ownerclone.numbers_differing-->0<!--/c--> differing. That count includes numbers the script does not measure again (model runs, earlier stages and earlier runs), which it only carries over from their records; the script did not yet print the two kinds separately when this run was made. By its design the same script rewrites the same records on any machine. With the versions pinned, Semgrep's counts matched too. The commands were typed into a Claude Code session on that Mac, which ran them at the owner's direction. The script's own output is `reports/transcripts/reproduce-owner-clone.txt`, its record is `reports/reproduce/owner-clone.json`, and both are copied here unedited. The session's own transcript is `reports/transcripts/owner-clone-session-2026-12-19.txt`.

## 5e. Model runs on the owner's machine

The table of runs is in README section 3.7, from `reports/model/runs.json`. These runs were made on the owner's Mac on 19 December through `claude -p`, by a Claude Code session he directed there. Its transcript is [`reports/transcripts/owner-model-runs-2026-12-19.txt`](./transcripts/owner-model-runs-2026-12-19.txt). Four cautions before reading anything into the table. First, the second row is not a new measurement: it replayed the first run's saved answers, which is why it is identical. Second, the record file of the first two rows was overwritten by the third run, because all three used the default label; the run log kept the counts. The script now keeps the old record aside instead of overwriting it. Third, the last two rows are the same files run twice. Between them the passage indexes were rebuilt, and the three agents made different mistakes each time, so the two rows differ by more than one thing. Fourth, each sample is five files, and which model answered `claude -p` was not recorded.

What the table can bear: on these files one prompt made no mistake, the three agents were never better than one prompt and were worse on the second sample, and the offline scanner with its data-flow check also made no mistake, at no model cost. Line rules alone caught <!--c:modelruns.c1.line_rules.tp-->2<!--/c--> of <!--c:modelruns.c1.vulnerable-->3<!--/c--> and <!--c:modelruns.c3.line_rules.tp-->1<!--/c--> of <!--c:modelruns.c3.vulnerable-->3<!--/c-->. None of this ranks one approach above another.

The runs also exposed a fault in the repository. The passage index shipped here was built with a newer ChromaDB than the versions this project allows, so a fresh install could not read it, and the retriever fell back to another index without the record saying so. After installing, rebuild the indexes with `python -m codesentinel.rag.ingest`. New records name the index that answered (`retrieval_backend`); the four above do not.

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

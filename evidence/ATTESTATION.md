# Verified-data attestation

This document says, for everything CodeSentinel and its validation print, where the value comes from and whether anything checked it.
It is written so that a reader can open the named record and find the same value.

**Scope.** The Python line rules, the Python data-flow check, the model second opinion (`codesentinel triage`), the validation harness in `scripts/`, the fix agent's offline evaluation, and the documents in this repository.
**Out of scope.** Rules for other languages (present, never measured) and the three-agent model pipeline (present, no accuracy claimed).

## 1. The seven kinds

| Kind | Meaning here |
|---|---|
| **record** | Read from a file in this repository that a person can open: a rule in `codesentinel/rules.py`, a passage in `codesentinel/rag/data/` |
| **script-output** | Counted or computed by a stored script; rerunning the script reproduces it |
| **local-evidence** | Copied from the user's own input at run time: a path, a line number, the text of a line |
| **external-source** | Published by someone else and pinned by commit or hash: the benchmark's answer key, OWASP's CWE lists, Bandit and Semgrep |
| **model-inference** | Produced by a language model. Plausible, not checked, unless a script-output row says otherwise |
| **your-input** | A value the author chose: a judgment, a threshold, a design decision |
| **missing** | Not measured, not run, or not knowable from here |

## 2. Verified versus inferred: every field a scan emits

| Field in a finding | Kind | What checks it | What does not |
|---|---|---|---|
| File path, line number, code snippet | local-evidence | Copied from the scanned file; receipts hash the file | Nothing confirms the line is reachable or exploitable |
| Rule id (for example `CS-PY-WEAKHASH`) | record | `codesentinel/rules.py`; a test asserts every rule is complete | |
| A data-flow finding (rule id `CS-PY-TAINT-...`): "request data reaches this call" | script-output | Computed by `codesentinel/taint.py` from the file; on the benchmark, scored against the external answer key (section 3) | On your code: nothing confirms the path can run or that an attack succeeds. Sources are the Flask request object only |
| A dismissed line-rule finding and its reason | script-output | Dismissed only when every value at the call is a constant or was validated for that weakness; tests hold that rule; the finding stays in the JSON report | That the call is safe. A cleaner the engine recognises may not be enough in your context. The first version of this rule dismissed a real flaw (`reports/HONEST_RUN.md`, section 5) |
| A model's opinion on a finding (`codesentinel triage`) | model-inference | Nothing checks an individual opinion. For one model on one benchmark, agreement with the answer key is counted by a script (section 3) | Whether the opinion is right on your code. It is printed as an opinion and cannot add or remove a finding |
| CWE number | record | On the benchmark: script-output against the external answer key (section 3) | On your code: nothing. The CWE is the rule's, not a judgment about your line |
| OWASP Top 10:2025 category | record, checked against external-source | `scripts/check_labels.py` compares it with OWASP's own CWE list | Two rules name CWEs that OWASP does not list; their category is **your-input** |
| Severity (CRITICAL to INFO) | your-input | Nothing | Set per rule by the author. Not measured, not calibrated |
| Rule confidence (for example 0.96) | your-input | Nothing | Set per rule by the author. It is **not** a probability and is labelled "author-set, not measured" wherever it prints |
| Fix text | your-input | A test asserts one exists | Nobody has verified that a fix is correct for any particular code |
| Citation (document and passage id) | record | A test asserts the passage exists in the knowledge base | The passages are the author's summaries of OWASP and CWE material, not quotations |
| Fingerprint, file hashes, receipt chain | script-output | `codesentinel verify` recomputes them; a break attempt edits a receipt and is rejected | |
| Counts in the summary, "files not checked" | script-output | Tests; a break attempt | |
| Engine label ("offline rules and data-flow check (no model)") | script-output | A test asserts the default scan uses the validated engine | |
| Findings from the three-agent model pipeline | model-inference | A script rejects a finding whose citation was never retrieved | Whether the finding is true. No accuracy is claimed for the pipeline |

## 3. Verified versus inferred: every number in the documents

| Number | Kind | Depends on |
|---|---|---|
| Recall, false-positive rate, precision, per-category tables | script-output | external-source: the benchmark's answer key, pinned by SHA-256. The key itself is trusted, not checked |
| Wilson 95% intervals | script-output | A formula in `codesentinel/rig/stats.py` |
| The owner's run on his own machine, 19 December (<!--c:owner.steps_passed-->16<!--/c--> steps passed; Semgrep <!--c:owner.semgrep_tp-->36<!--/c--> and <!--c:owner.semgrep_fp-->6<!--/c--> there against <!--c:current.held_out.semgrep.tp-->37<!--/c--> and <!--c:current.held_out.semgrep.fp-->7<!--/c--> published) | your-input, then script-output | The terminal output is the owner's, pasted by him and saved unedited in `reports/transcripts/owner-run-2026-12-19.txt`. `scripts/owner_run.py` reads the numbers out of it; it does not rerun anything. That he read the output is his statement to make, in the signature below |
| The owner's second run, 19 December, from a git clone at commit `169a306` (<!--c:ownerclone.numbers_same-->1,380<!--/c--> of <!--c:ownerclone.numbers_compared-->1,380<!--/c--> published numbers and <!--c:ownerclone.case_answers_same-->186<!--/c--> of <!--c:ownerclone.case_answers_compared-->186<!--/c--> case answers came out the same; that count includes numbers the script carries over from records it does not rerun) | script-output | Written on his Mac by `scripts/reproduce.py --label owner-clone`: `reports/reproduce/owner-clone.json` and `reports/transcripts/reproduce-owner-clone.txt`, copied here unedited through the session's link to that computer. The commands were run by a Claude Code session there at his direction. That he read the output is his statement to make, in the signature below |
| The same tables with the data-flow check switched on | script-output | The same answer key. The check was developed on the development half of this benchmark, whose templates the held-out half shares. The held-out half was scored by three versions of the check, each change tuned on the development half only; all three records are kept and their counts are identical. On 18 December four line-rule bugs were fixed (development half only) and the held-out half was scored a fourth time, with identical counts. On 19 December new line rules written from the outside suite's development half were added and the held-out half was scored a fifth time, with identical counts |
| Bandit and Semgrep results | script-output | external-source: each tool at the version named in the report, default rules. Neither was tuned on this benchmark; four CodeSentinel rules and the data-flow check were |
| Label agreement | script-output | external-source: OWASP Top 10:2025 pages at a pinned commit |
| Findings on six real libraries | script-output | external-source: PyPI releases pinned by SHA-256. Unlabelled: the count is noise to review, not an error rate |
| Findings on one real vulnerable application | script-output | external-source: the application at a pinned commit. It has no answer key, so nothing is scored |
| "Seven real, two debatable, one false alarm, three missed" on that application | model-inference | `reports/realapp/reading.md`: Claude's reading of the source. Not checked by a script. The owner checked it on 19 December and recorded his own verdicts in the same file; they differ from the reading on how some lines should be counted, and both are judgments |
| How often a local model's opinion agrees with the answer key | script-output, about model-inference | The verdicts are the model's. The counts are a script's, against the same answer key. One model (`qwen2.5-coder:1.5b`), one prompt, line-rule alarms on the held-out half |
| Break-attempt results, test counts, fix-agent results | script-output | The fix agent's approver is a script, not a person |
| The split seed; the CWE families accepted as a match | your-input | Committed with the baseline (`851f002`), before any rule was tuned |
| The 0.2 bar for shipping a rule | your-input | A rule of thumb, stated in a comment beside the rules |
| Accuracy of the three-agent model pipeline | **missing** | No accuracy is claimed. `reports/model/runs.json` lists <!--c:modelruns.completed-->4<!--/c--> completed runs of five held-out files each, made on the owner's machine through `claude -p` on 19 December; one of them is a replay of saved answers. That is a model's answers on a handful of files (model-inference), too few to state a rate |
| Counts for every combination of the three tools on the held-out files (`reports/combine/`) | script-output | The same answer key; the per-file results recorded by `scripts/validate.py` |
| Counts on the labelled case suite (`reports/cases/`) | script-output | model-inference: the `expect` line in each case file was written by an AI assistant before any tool was run. It is a judgment until the owner has read it, and the suite's author knew how the scanner works |
| Counts on the outside suite (`reports/outside/`) | script-output | external-source: the `ruleid` and `ok` labels written by Semgrep's rule authors, pinned by commit; trusted, not checked. The scoring rule (any finding on a line inside the statement) is this project's choice and is generous to every tool |
| Counts for the three agents alone and together (`reports/agents/`) | script-output, over model-inference | Every answer in that record is model output from one small local model on a handful of cases; the labels are the case author's judgment. The counts compare the two. Too few cases to support any ranking |
| How any other model would do as a second opinion | **missing** | Only one small model was scored |
| Accuracy on real projects; accuracy in other languages | **missing** | No labelled data was used |
| Statements about other companies' and laboratories' tools in the "Related work" sections | external-source | The linked pages, read on 14 December 2026. Vendor claims are the vendors' own and were not tested here. No figure from them is repeated |
| Market and pricing figures in `docs/MARKET_ANALYSIS.md` and `docs/PRICING.md` | external-source and your-input | Cited analyst reports and the author's assumptions. Not results of this project |

## 4. Every headline number traces to a record

<!-- claims:trace -->
| Published number | Value | Record | Key in the record | Kind |
|---|---|---|---|---|
| Held-out vulnerable files caught (true positives) | 221 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.tp` | script-output |
| Held-out vulnerable files missed (false negatives) | 0 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.fn` | script-output |
| Held-out safe files flagged (false positives) | 2 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.fp` | script-output |
| Held-out safe files left alone (true negatives) | 417 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.tn` | script-output |
| Held-out recall | 1.0 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.recall.value` | script-output |
| Held-out false-positive rate | 0.0048 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.false_positive_rate.value` | script-output |
| Held-out precision | 0.991 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.precision.value` | script-output |
| Share of true positives naming the exact CWE | 1.0 | `reports/validation/current.json` | `splits.held_out.tools.codesentinel.family.overall.exact_cwe_among_true_positives.value` | script-output |
| Held-out vulnerable files caught by the line rules alone | 124 | `reports/validation/rules-only.json` | `splits.held_out.tools.codesentinel.family.overall.tp` | script-output |
| Held-out safe files flagged by the line rules alone | 22 | `reports/validation/rules-only.json` | `splits.held_out.tools.codesentinel.family.overall.fp` | script-output |
| Held-out vulnerable files caught, first run of the data-flow check | 221 | `reports/validation/flow-first-run.json` | `splits.held_out.tools.codesentinel.family.overall.tp` | script-output |
| Held-out safe files flagged, first run of the data-flow check | 2 | `reports/validation/flow-first-run.json` | `splits.held_out.tools.codesentinel.family.overall.fp` | script-output |
| Held-out vulnerable files caught, second run | 221 | `reports/validation/flow-second-run.json` | `splits.held_out.tools.codesentinel.family.overall.tp` | script-output |
| Held-out safe files flagged, second run | 2 | `reports/validation/flow-second-run.json` | `splits.held_out.tools.codesentinel.family.overall.fp` | script-output |
| Held-out recall before tuning | 0.1855 | `reports/validation/baseline.json` | `splits.held_out.tools.codesentinel.family.overall.recall.value` | script-output |
| Held-out false-positive rate before tuning | 0.0382 | `reports/validation/baseline.json` | `splits.held_out.tools.codesentinel.family.overall.false_positive_rate.value` | script-output |
| Bandit held-out recall | 0.4253 | `reports/validation/current.json` | `splits.held_out.tools.bandit.family.overall.recall.value` | script-output |
| Bandit held-out false-positive rate | 0.0358 | `reports/validation/current.json` | `splits.held_out.tools.bandit.family.overall.false_positive_rate.value` | script-output |
| Semgrep held-out recall | 0.1674 | `reports/validation/current.json` | `splits.held_out.tools.semgrep.family.overall.recall.value` | script-output |
| Semgrep held-out false-positive rate | 0.0167 | `reports/validation/current.json` | `splits.held_out.tools.semgrep.family.overall.false_positive_rate.value` | script-output |
| Benchmark cases | 1230 | `reports/validation/current.json` | `benchmark.cases` | script-output |
| Python rules | 36 | `reports/validation/current.json` | `tools_meta.codesentinel.python_rules` | script-output |
| Rule labels checked | 69 | `reports/labels/latest.json` | `claims.rules_checked` | script-output |
| Rule labels that agree with OWASP | 67 | `reports/labels/latest.json` | `claims.agree` | script-output |
| Break attempts | 15 | `reports/breaks/latest.json` | `claims.attempts` | script-output |
| Break attempts that held | 12 | `reports/breaks/latest.json` | `claims.held` | script-output |
| Break attempts that broke it | 3 | `reports/breaks/latest.json` | `claims.broke` | script-output |
| Tests passed | 259 | `reports/tests/latest.json` | `claims.passed` | script-output |
| Fix agent, held-out cases fixed | 5 | `reports/agent/latest.json` | `claims.held_out.checked.fixed` | script-output |
| Fix agent, held-out cases left for a person | 2 | `reports/agent/latest.json` | `claims.held_out.checked.left_for_a_person` | script-output |
| Lines of real library source scanned | 60891 | `reports/realcode/latest.json` | `claims.lines` | script-output |
| Findings on real library source | 38 | `reports/realcode/latest.json` | `claims.findings` | script-output |
| Findings on the real vulnerable application | 11 | `reports/realapp/latest.json` | `claims.findings` | script-output |
| Findings dismissed on that application | 0 | `reports/realapp/latest.json` | `claims.dismissed` | script-output |
| Line-rule alarms shown to the local model | 146 | `reports/triage/latest.json` | `claims.alarms` | script-output |
| False alarms among them, by the answer key | 22 | `reports/triage/latest.json` | `claims.false_alarms` | script-output |
| False alarms the local model spotted | 0 | `reports/triage/latest.json` | `claims.model_false_alarms_spotted` | script-output |
| Real findings the local model wrongly dismissed | 3 | `reports/triage/latest.json` | `claims.model_real_wrongly_dismissed` | script-output |
| False alarms the data-flow check spotted | 20 | `reports/triage/latest.json` | `claims.flow_false_alarms_spotted` | script-output |
| Cases given to the three-agent comparison | 4 | `reports/agents/latest.json` | `claims.sample` | script-output |
| Model calls made by all three agents on them | 36 | `reports/agents/latest.json` | `claims.full_model_calls` | script-output |
| Vulnerable cases caught by the Security Sentinel alone | 2 | `reports/agents/latest.json` | `claims.no_evaluator_tp` | script-output |
| Vulnerable cases caught by all three agents | 0 | `reports/agents/latest.json` | `claims.full_tp` | script-output |
| Hand-labelled cases | 62 | `reports/cases/latest.json` | `claims.cases` | script-output |
| Wrong answers on them, first run | 14 | `reports/cases/first-run.json` | `claims.codesentinel_wrong` | script-output |
| Wrong answers on them now | 6 | `reports/cases/latest.json` | `claims.codesentinel_wrong` | script-output |
| Vulnerable cases caught, any of three tools | 33 | `reports/cases/latest.json` | `claims.codesentinel_or_bandit_or_semgrep_tp` | script-output |
| Safe cases flagged, any of three tools | 8 | `reports/cases/latest.json` | `claims.codesentinel_or_bandit_or_semgrep_fp` | script-output |
| Held-out vulnerable files caught by Bandit or Semgrep | 96 | `reports/combine/latest.json` | `claims.full_any_bandit_semgrep_tp` | script-output |
| Held-out safe files flagged by any of three tools | 20 | `reports/combine/latest.json` | `claims.full_any_codesentinel_bandit_semgrep_fp` | script-output |
| Outside suite, must-match statements for covered rules | 845 | `reports/outside/latest.json` | `claims.covered_must` | script-output |
| Outside suite, of those flagged by CodeSentinel | 367 | `reports/outside/latest.json` | `claims.covered_codesentinel_must_flagged` | script-output |
| Outside suite, of those flagged by Bandit | 376 | `reports/outside/latest.json` | `claims.covered_bandit_must_flagged` | script-output |
| Outside suite, must-not-match statements flagged by CodeSentinel | 89 | `reports/outside/latest.json` | `claims.covered_codesentinel_mustnot_flagged` | script-output |
| Real findings the data-flow check wrongly dismissed | 0 | `reports/triage/latest.json` | `claims.flow_real_wrongly_dismissed` | script-output |

All 1405 published numbers are listed in `reports/claims.json` with the same four fields.
<!-- /claims -->

`python scripts/claims.py --check` recomputes every one of them from the records and fails if a document disagrees.

## 5. The ethics gate, shown passing

The gate is `scripts/doctor.py`. Validation does not run unless it exits 0.

- **Privacy check:** a secret scan over every tracked file and, with `--history`, every commit; a check that private paths are git-ignored and nothing private is staged (git status against `.gitignore`); a check that no source file reads a model API key; a check for personal email addresses.
- **Honesty check:** every published number equals the value in the record it cites; no generated table is out of date; this attestation exists and is not signed by an AI.

<!-- claims:t_doctor -->
```text
$ python scripts/doctor.py --history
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
  [PASS] no credential pattern in any past commit
         history scanned for 7 patterns
HONESTY
  [PASS] every published number equals the value in the record it cites
         1405 claims checked against their records
  [PASS] generated tables match what the reports regenerate (no drift)
         README and case study blocks are current
  [PASS] the attestation exists and is not signed by an AI
         signed by a person
NOTE (not a failure): 32 author or committer entries on older commits use 3 personal address(es) of the repository owner, in git metadata only, not in any file. The owner decides whether to rewrite history.
ETHICS GATE: PASS
[exit 0]
```

Recorded terminal output, unedited: `reports/transcripts/doctor.txt`.
<!-- /claims -->

## 6. What this attestation does not claim

- It does not claim the scanner is accurate on real code. See the limitation in `README.md` and `reports/HONEST_RUN.md`.
- It does not claim the near-perfect benchmark score means the data-flow check is near-perfect. On one real application it missed flaws a reader could see.
- It does not claim a person reviewed each finding. Nobody did.
- It does not certify itself. The checks above are run by scripts the author wrote with AI assistance; the signature below is a person taking responsibility for having run them and read the output.

## 7. Signature

A person signs this. An AI assistant must not, and `scripts/doctor.py` fails if one does.

By signing I state that: I ran `python scripts/reproduce.py` on my own machine from a fresh clone at the commit below; I read its output;
the numbers in this repository are the ones my run produced; no API key, credential or private data is in this repository or its history;
and the parts of this work produced with AI assistance are named in `CONTRIBUTIONS.md`.

- Commit I ran:169a306309f6ec3b65f6896da97e2190e239ccbf
- Date:2026-12-19
- Signed by:Aravind Balaji

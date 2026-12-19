# Reading of the real-application findings

Kind: `model-inference`. This file is a judgment written by Claude after reading the source of
`we45/Vulnerable-Flask-App` at the pinned commit. The application ships no answer key, so nothing here is scored by a
script and none of it counts as a measured result. The owner checked it on 19 December; his verdicts are at the end of this file.
The list of findings itself is a script output: `reports/realapp/latest.json`, from `python scripts/real_app.py`.

## The findings, line by line (`app/app.py`)

| Line | Rule | What the line does | Reading |
|---|---|---|---|
| 27 | CS-PY-SECRET | writes a signing key into the code through `app.config[...]` | real. Missed until 18 December; the secret rule now also reads `config["NAME"] = "value"` |
| 63 | CS-PY-SECRET | sets a default account password in code | real |
| 97 | CS-PY-TLS | decodes a login token with verification switched off | real flaw, wrong name: this is a signature check (CWE-347), not a certificate check (CWE-295) |
| 114 | CS-PY-TAINT-XSS | puts the request address into a template string that is then rendered | real |
| 141 | CS-PY-WEAKHASH | hashes a password with MD5 | real |
| 184 | CS-PY-JWT-SECRET | signs a login token with `jwt.encode`; the key is `app.config['SECRET_KEY_HMAC']`, which line 26 sets to a literal | right in effect, wrong reason. Added to this list on 19 December with the new rules. The rule is meant to match a key written as a literal in the call. Here it matched the text `, 'exp'` inside the token's payload, not the key. A pattern fault, left visible and not yet fixed |
| 261 | CS-PY-SQLI-BUILD | builds a SQL query with string formatting | real |
| 265 | CS-PY-TAINT-SQL | runs that query; the search term comes from the request body | real, the same flaw as line 261 reported a second time |
| 295 | CS-PY-WEAKRAND | uses `random` to prefix an uploaded file name | debatable: predictable, but not a secret |
| 319 | CS-PY-WEAKRAND | the same, in a second handler | debatable |
| 329 | CS-PY-YAML | loads YAML from a file the client uploaded | real. The first version of the data-flow check dismissed this one |

## Flaws seen while reading that the scanner did not report

| Line | What is there | Why it was missed |
|---|---|---|
| 26 | a second signing key written into the code, six characters long | the secret rule ignores values shorter than eight characters, to avoid flagging placeholders |
| 28 | `app.secret_key` set to a literal containing punctuation | the secret rule only matches values made of letters, digits, `_` and `-` |
| 281 | an error message is formatted into a template string and rendered | the tainted text arrives through an exception, which the data-flow check does not follow |
| 303 | an uploaded document is parsed by a library that expands XML entities | the weakness is inside a library call the scanner has no rule for |

## What this says

On the benchmark the scanner misses nothing. On one small real application it misses four flaws, names one flaw wrongly, and reports one for the wrong reason.
Until 18 December it also flagged a commented-out line (339) and missed the key on line 27; the labelled case suite exposed both again
and they were fixed then (`reports/cases/first-run.json`). This table is one program read by one reader, so it is not a rate. It is the reason the
benchmark score in the README is described as a score on that benchmark and nothing more.

## The owner's check, 19 December 2026

Aravind Balaji's verdict on each line above, as he submitted it ("I wrote it with help of AI"; full text in [`reports/realcode/owner-assessment-2026-12-19.md`](../realcode/owner-assessment-2026-12-19.md)). His words, unedited; a judgment, not a measurement.

| Line | My verdict | Reason |
|---|---|---|
| 27 | Agree, with qualification | A secret is hardcoded in the source. However, this particular secondary key appears unused in the application, reducing its demonstrated impact. |
| 63 | Agree | A predictable administrator password is hardcoded and stored directly in the database. |
| 97 | Agree | JWT signature verification is disabled. The scanner identified a genuine security problem but assigned the wrong vulnerability category if it called this certificate verification. |
| 114 | Agree | The application inserts the request URL into the template source before rendering it. This supports the server-side template injection finding. |
| 141 | Agree | MD5 is unsuitable for password storage. The implementation also lacks a salt and an appropriate password-hashing work factor. |
| 184 | Partially agree | JWT encoding itself is legitimate. The actual problem is the weak, hardcoded signing key defined on line 26. I would give partial detection credit. |
| 261 | Agree | User-supplied input is directly interpolated into a SQL statement. |
| 265 | Agree, duplicate | This executes the unsafe query constructed on line 261. Both findings describe the same underlying SQL injection vulnerability. |
| 295, 319 | Partially agree | These numbers are filename prefixes rather than authentication secrets. However, a range of only 100 values creates unnecessary filename collision and overwrite risks. I would downgrade both findings. |
| 329 | Agree | The application processes uploaded YAML using an unsafe loader in its pinned PyYAML version. This is a genuine unsafe deserialization concern. |

On the four flaws the scanner did not report:

| Line | My verdict | Reason |
|---|---|---|
| 26 | Agree | The application contains a weak, hardcoded JWT signing secret. This is the root cause associated with line 184. |
| 28 | Agree | Flask's application secret key is embedded directly in the source code. |
| 281 | Agree, with qualification | Exception text is incorporated into template source before rendering. This is an unsafe pattern, although its exploitability depends on how much control the user has over the exception text. |
| 303 | Agree | The application processes uploaded documents using python-docx 0.8.5, a version affected by the documented XML external entity vulnerability CVE-2016-5851. The issue was addressed in version 0.8.6. [GitHub](https://github.com/advisories/GHSA-34wj-p5jm-2p96?utm_source=chatgpt.com) |

I agree with most of the original reading. My main disagreements concern how the findings should be counted and credited.
- Line 97 deserves detection credit but incorrect-classification feedback.
- Line 184 deserves partial credit because the actual defect originates on line 26.
- Lines 261 and 265 should count as one distinct vulnerability.
- Lines 295 and 319 should receive lower severity and contextual review.
- Line 27 represents poor secret-management practice, although its practical impact is limited if the key remains unused.
The most important lesson from both experiments is that finding a suspicious line, correctly explaining a vulnerability and identifying its root cause are three different capabilities.

Where this differs from the reading above: he counts lines 261 and 265 as one flaw, gives lines 97 and 184 detection credit with a correction, would lower the severity of lines 295 and 319, and notes that the key on line 27 is not used. The reading above is left as written so that both can be compared.

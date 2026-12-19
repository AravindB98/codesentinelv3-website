# Reading of the real-application findings

Kind: `model-inference`. This file is a judgment written by Claude after reading the source of
`we45/Vulnerable-Flask-App` at the pinned commit. The application ships no answer key, so nothing here is scored by a
script and none of it counts as a measured result. The author should open the file and check each line before relying on it.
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

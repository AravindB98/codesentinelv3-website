# Labelled test cases

Each `.py` file under this folder is one test. Its first comment lines are the answer key:

```python
# case: sql-fstring-request
# expect: vulnerable CWE-89
# why: a request value is written into the SQL text
```

`vulnerable CWE-89` means a scanner is right if it reports CWE-89, or a close relative of it, on the file.
`safe CWE-89` means the file looks like that weakness and is not one, so a scanner that reports it has raised a false alarm.

## Run them

```bash
codesentinel cases cases                                         # CodeSentinel, plus Bandit and Semgrep if they are installed
codesentinel cases cases --expect reports/cases/latest.json      # also list every answer that differs from the published record
codesentinel cases cases --tools codesentinel                    # one tool only; no network needed
```

The output is one confusion matrix per tool, one for every combination of tools (any of two, any of three, at least two
of three, all three), and the list of CodeSentinel's wrong answers with which other tool got each one right.

## Add your own

1. Copy [`TEMPLATE.py`](./TEMPLATE.py) to a new file anywhere under `cases/` (a new folder is fine).
2. Edit the three comment lines and the code.
3. Run `codesentinel cases cases/your-folder`.

To make a variant of an existing case, copy it, change the code, and keep or change the `expect` line to match what the new code really does.
A file without a valid `expect` line is listed as skipped, never guessed.

## What the folders are

- `flow/`: request data that does or does not reach a dangerous call (SQL, shell, file path, HTML, redirect, eval, deserialisation, XML, LDAP, XPath).
- `line/`: weaknesses visible on one line (weak hash, weak random, cookie flags, certificate checking, hard-coded secret, debug mode).
- `hard/`: variants meant to be difficult: renamed imports, two hops through an object, other frameworks, weaknesses the scanner has no rule for, and the weak spots this project already admitted.

## What these cases are and are not

The labels are the judgment of whoever wrote the case. The cases here were written by an AI assistant at the author's direction, before any tool
was run on them, and the first run is kept unchanged in `reports/cases/first-run.json`. The author of the cases also knew how CodeSentinel works,
so this suite shows where the three tools differ. It is not an estimate of accuracy on real code. Do not change an `expect` line to make a tool right;
if a label is wrong, fix it and say so in `FRICTIONAL.md`.

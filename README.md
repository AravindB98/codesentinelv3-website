# CodeSentinel website

<p><img src="./brand/codesentinel-mark.svg" alt="CodeSentinel logo: a shield with a sword and code chevrons" width="96"></p>

**One open tool for what usually takes several: scan, trace, AI second opinion, approved fix, and proof of how often it is right.**

The public website for CodeSentinel: a code security scanner that follows web-request data to the call where it does harm, labels every
finding with its OWASP Top 10:2025 category and CWE number, and is measured on a public benchmark, with every published number traced to a record.

**Live site:** https://aravindb98.github.io/codesentinelv3-website/

**CodeSentinel, by Aravind Balaji.**

Built for INFO 7375 Computational Scepticism, Northeastern University, Fall 2026. Author: Aravind Balaji.

## What is CodeSentinel?

More software is written every week than people can review, and one unsafe line can let an attacker in. CodeSentinel is a security scanner. It reads source code and points to the exact lines an attacker could use. Give it a file, a folder, or the web address of a repository.

Every finding comes with four things: the line, an OWASP Top 10:2025 category, a CWE number (the standard catalogue entry for that kind of weakness), and a suggested fix. Then it answers the question the course asks, how do we know the tool is right, by shipping its own measured error rates. The explainer video says the same in six minutes: [explainer.mp4](./explainer.mp4), also in the [Video section](https://aravindb98.github.io/codesentinelv3-website/#video) of the site.

## Features

- **Scan anything you can point at:** a file, a folder, or a repository's `https://` address.
- **Several languages:** offline rules for Python, JavaScript and TypeScript, Java, Go, Ruby and PHP. Only the Python rules have been measured.
- **Standard labels:** a CWE number, an OWASP Top 10:2025 category, a severity, a fix and a citation on every finding.
- **Data-flow check (Python):** follows web-request data to the call where it does harm, and rules out alarms where the call only receives fixed or validated values.
- **Optional AI:** a local model's second opinion on each finding, and three agents (Security Sentinel, Quality Auditor, Evaluator Guardian). A model's opinion never adds or removes a finding.
- **Fix agent with a human gate:** proposes a patch, tests it in a copy, and writes only what a person approved.
- **Reports and receipts:** text, JSON, SARIF, Markdown and HTML, plus a hash-chained record of each scan that can be verified later.
- **Proof you can rerun:** a public benchmark, two standard scanners beside it, labelled test cases you can extend, and an outside suite.

On the site: [Features](https://aravindb98.github.io/codesentinelv3-website/#features) and [Results](https://aravindb98.github.io/codesentinelv3-website/#results).

## Architecture

```mermaid
flowchart LR
  IN["Your code:<br/>file, folder or<br/>repository address"] --> OFF["Offline scanner<br/>line rules + data-flow check"]
  OFF --> F["Findings<br/>line, CWE, OWASP category, fix"]
  F --> AI["Optional AI<br/>second opinion, three agents"]
  F --> OUT["Reports, receipts,<br/>fix agent with human approval"]
  OFF -.measured by.-> V["Validation harness<br/>benchmark, labelled cases,<br/>outside suite, Bandit, Semgrep"]
```

The offline scanner runs with no model and no network, and it is the part that has been measured. On the site: [Architecture](https://aravindb98.github.io/codesentinelv3-website/#architecture).

## How it works

1. **Line rules** read each file line by line and report every match with its CWE number, OWASP category and fix.
2. **The data-flow check** (Python) follows data from the web request through assignments, branches and helper functions to each dangerous call. If request data arrives uncleaned, it reports a finding. If only fixed or validated values arrive, it dismisses the alarm and keeps the reason in the report.
3. **Optional AI** gives an opinion beside each finding. It is shown next to the scanner's result and changes none of it.
4. **The validation harness** scores the scanner on tests with known answers, beside Bandit and Semgrep, and writes every result to a record that the site's numbers are read from.

On the site: [How it works](https://aravindb98.github.io/codesentinelv3-website/#how).

## How to try it

| Where | What to do | Needs |
|---|---|---|
| **Online** | Open the [live demo](https://aravindb98.github.io/codesentinelv3-website/#demo). Paste code, upload files, or paste the address of a public GitHub repository | A browser. The scan runs on your device and nothing is uploaded |
| **Command line** | In a clone of the product repository: `pip install -e ".[dev]"`, then `codesentinel scan examples/demo --exit-zero` or `codesentinel scan https://github.com/owner/repo` | Python and `git` |
| **Offline** | The same `codesentinel scan` on a file or folder, and the tests with `python scripts/run_tests.py` | No internet, no model, no API key |
| **With a local model** | `codesentinel triage examples/demo` | [Ollama](https://ollama.com) on your computer. No account or key |
| **Reproduce the results** | `python scripts/reproduce.py` | A few minutes; internet the first time, to download the public test data |

On the site: [Install](https://aravindb98.github.io/codesentinelv3-website/#install) and [Check it yourself](https://aravindb98.github.io/codesentinelv3-website/#check).

## Related work

None of these techniques is new, and each is done elsewhere at a scale this project does not approach. Bandit, Semgrep and CodeQL scan with rules. SonarQube and Snyk Code follow data flow, and IRIS does it with a language model in research. Semgrep and Datadog use a model to triage findings. Anthropic, OpenAI and Google review whole codebases with models. Copilot Autofix and CodeMender propose fixes. The OWASP Benchmark and NIST SAMATE supply labelled tests. What is less common here is a scanner that ships with its own measured error rates and a public account of where its best score misleads.

Sources and the full table, on the site: [Related work](https://aravindb98.github.io/codesentinelv3-website/#related) and [Comparison with existing tools](https://aravindb98.github.io/codesentinelv3-website/#compare).

## Product repository

The scanner, its tests, records and documents are in **[AravindB98/CodeSentinel-v3](https://github.com/AravindB98/CodeSentinel-v3)**. That repository is private while the course is graded, so the link opens only for people who have been given access. This repository holds the public website built from it.

## What is here

| Path | Contents |
|---|---|
| `index.html` | The whole site in one file: overview, features, results, how it works, architecture, fix agent, live demo, receipts, how to check it yourself, install, comparison with existing tools, related work, future scope, evidence, case study, honest run, attestation, manuals, pitch deck |
| `explainer.mp4` | The explainer video. Its terminal segment is one uncut screen recording: a scan, a repository scanned by its address, the labelled test cases, and a break attempt |
| `BEAT_SHEET.md`, `beat_sheet.json` | The video's beat sheet: every beat with its start time, what is on screen and the words spoken. Copied from `docs/video/` in the product repository |
| `evidence/test-cases/` | The labelled test files, with `TEMPLATE.py` to copy for a new one. In the product repository they live in `cases/` and are run with `codesentinel cases cases` |
| `evidence/` | The records every number on the site is read from, copied from the product repository: benchmark results at each stage (baseline, line rules alone, with the data-flow check, and the earlier held-out runs), the label check, the break attempts, the real-code and real-application checks, the local model's second opinion scored against the answer key, the fix-agent evaluation, the labelled case suite for three tools (`cases/`), every combination of the three tools on the benchmark (`combine/`), the outside suite, with its first run, the run before the new rules and the present run on both halves (`outside/`), the three AI agents alone and together (`agents/`), test results, terminal transcripts, the instructor's audit report, the attestation, the honest run, the case study, and the arithmetic with its sources (`MATH.md`) |
| `CodeSentinel_Case_Study.pdf` | The case study as a PDF |
| `CodeSentinel_v3_Pitch_Deck.pdf`, `pitch-deck.html` | The pitch deck. Its market figures are external estimates, sourced on the last slide |

The live demo runs entirely in the browser with the same line rules the command-line tool uses. Nothing is uploaded. The data-flow check
and the model second opinion run in the command-line tool; the site shows their recorded output.

## Source

The site is generated by `site/build.py` in the product repository from that repository's records, rule set and documents.
Edit there and rebuild; do not edit `index.html` by hand. The product repository is [AravindB98/CodeSentinel-v3](https://github.com/AravindB98/CodeSentinel-v3), private while the course is graded; its pull requests are merged into `main`.

## Status

Measured on a synthetic, template-written benchmark, Python only. No accuracy claim is made for production code: on the one real
application it was tried on, the scanner missed flaws and its first version dismissed a real one. The site's Results and Evidence
sections state what has and has not been measured, and the main limitation.

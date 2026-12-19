# Frictional review

Missing or inaccessible evidence does not imply an absence of learning. This report does not assign grades or scores.

Created: 2026\-12\-19T14\:12\:21\+00\:00
Skill version: 0\.2\.0

Target kind: folder
Recorded Git revision: `e5c8fb1708783fae79b3366de3a7cfc292bda7ff`
Files seen in bounded scan: 543
Snapshot scope: Working directory; may differ from Git HEAD\.
Report for: the student

## Next steps

No next steps follow from what this audit could check. That is not a verdict on the work.

## Container run

Not run. Add --run to install and run the project in a fresh Linux container.

## Frictional components (GLP)

Evidence for a component is not a measure of it. No GLP score is computed.

| Component | Status | Sources checked | Note |
|---|---|---|---|
| Y1 Temporal engagement pattern | Needs course data (not in a code repository) | temporal\-engagement: No evidence in the supplied material | Needs time on task by item difficulty from the course, for example Canvas\. Commit times are not time on task\. |
| Y2 Error trajectory coherence | Evidence recorded | test\-history: No evidence in the supplied material; error\-trajectory: No evidence in the supplied material; verification\-notes: Reported; log\-rubric\-rows: Reported | From tests run at each commit \(\-\-run\-history\), failed checks in VERIFICATION\.md and the friction\-and\-response rows of FRICTIONAL\.md\. Whether errors follow the concept's structure needs a reader\. |
| Y3 Cross\-context transfer | Needs course data (not in a code repository) | transfer: No evidence in the supplied material | Needs near and far transfer items given by the course\. |
| Y4 Uncertainty calibration | Evidence recorded | prediction\-log: Reported; calibration: No evidence in the supplied material | From the student's own numeric predictions in PREDICTIONS\.md, or supplied quiz confidence data\. |
| Y5 Social knowledge texture | Evidence recorded | log\-rubric\-rows: Reported; process\-log: Reported; log\-commit\-consistency: Reported | FRICTIONAL\.md shows where texture can appear\. Coding personal encounter, below\-surface engagement, productive uncertainty and change over time is a reader's interpretation, recorded separately\. |
| Y6 Retrieval strength decay | Needs course data (not in a code repository) | retrieval: No evidence in the supplied material | Needs spaced retrieval quizzes from the course\. |
| Y7 Scaffolding response curve | Needs course data (not in a code repository) | scaffolding: No evidence in the supplied material | Needs hint\-level experiments from the course\. |

## Dimension status

- purpose\-scope (artifact): Reported
- outside\-in\-workflow (artifact): Not assessed
- scientific\-validity (artifact): Reported
- data\-evaluation (artifact): Not assessed
- reproducibility (artifact): Reported
- correctness (artifact): Not assessed
- architecture (artifact): Not assessed
- verification (artifact): Reported
- safety\-security (artifact): Not assessed
- documentation\-licensing (artifact): Reported
- commit\-history (process): Reported
- push\-timeline (process): No evidence in the supplied material
- install\-test (process): No evidence in the supplied material
- run\-check (process): No evidence in the supplied material
- test\-history (process): No evidence in the supplied material
- serve\-check (process): No evidence in the supplied material
- readme\-completeness (process): Reported
- naming\-conventions (process): Reported
- repo\-hygiene (process): Reported
- template\-delta (process): No evidence in the supplied material
- contribution\-distribution (process): Reported
- process\-log (process): Reported
- log\-rubric\-rows (process): Reported
- log\-commit\-consistency (process): Reported
- prediction\-log (process): Reported
- verification\-notes (process): Reported
- contributions\-log (process): Reported
- verification\-record (process): No evidence in the supplied material
- error\-trajectory (process): No evidence in the supplied material
- temporal\-engagement (process): No evidence in the supplied material
- transfer (process): No evidence in the supplied material
- calibration (process): No evidence in the supplied material
- retrieval (process): No evidence in the supplied material
- scaffolding (process): No evidence in the supplied material

## Observed facts

### purpose\-scope

- 543 regular files inventoried; caps, skips and inaccessible entries are recorded in target metadata\. (locator: STEM static intake)
  - Alternative explanation: The project may document its intended outcome outside conventional README or documentation paths\.
- Looked for a root README and setup/test cues in common documentation; did not validate the instructions\. (locator: STEM static intake)
  - Alternative explanation: The project may document its intended outcome outside conventional README or documentation paths\.
- Documentation candidate\. (locator: CONTRIBUTING\.md)
  - Alternative explanation: The project may document its intended outcome outside conventional README or documentation paths\.
- Documentation candidate\. (locator: README\.md)
  - Alternative explanation: The project may document its intended outcome outside conventional README or documentation paths\.
- Documentation candidate\. (locator: docs/brand/README\.md)
  - Alternative explanation: The project may document its intended outcome outside conventional README or documentation paths\.
- Documentation candidate\. (locator: docs/video/README\.md)
  - Alternative explanation: The project may document its intended outcome outside conventional README or documentation paths\.

### scientific\-validity

- Found 48 conventionally named artifacts\. No methodological or empirical claim verified\. (locator: STEM static intake)
  - Alternative explanation: A result file may be illustrative or stale, and relevant methods may live outside the project\.
- Potential scientific or reproducibility artifact\. (locator: codesentinel/rag/data/cwe\_subset\.csv)
  - Alternative explanation: A result file may be illustrative or stale, and relevant methods may live outside the project\.
- Potential scientific or reproducibility artifact\. (locator: codesentinel/rag/data/owasp\_top10\_2025\.txt)
  - Alternative explanation: A result file may be illustrative or stale, and relevant methods may live outside the project\.
- Potential scientific or reproducibility artifact\. (locator: codesentinel/rag/data/patterns\.md)
  - Alternative explanation: A result file may be illustrative or stale, and relevant methods may live outside the project\.
- Potential scientific or reproducibility artifact\. (locator: codesentinel/validation/benchmark\.py)
  - Alternative explanation: A result file may be illustrative or stale, and relevant methods may live outside the project\.
- Potential scientific or reproducibility artifact\. (locator: eval/results/20260420\_135336/baseline\_per\_sample\.json)
  - Alternative explanation: A result file may be illustrative or stale, and relevant methods may live outside the project\.
- Potential scientific or reproducibility artifact\. (locator: eval/results/20260420\_135336/comparison\.csv)
  - Alternative explanation: A result file may be illustrative or stale, and relevant methods may live outside the project\.
- Potential scientific or reproducibility artifact\. (locator: eval/results/20260420\_135336/multi\_per\_sample\.json)
  - Alternative explanation: A result file may be illustrative or stale, and relevant methods may live outside the project\.
- Potential scientific or reproducibility artifact\. (locator: eval/results/20260420\_135336/summary\.md)
  - Alternative explanation: A result file may be illustrative or stale, and relevant methods may live outside the project\.

### reproducibility

- Found 4 conventional manifests and 0 conventional lockfiles\. Did not assess dependency health or installability\. (locator: STEM static intake)
  - Alternative explanation: A lockfile records declared dependencies, not a compatible runtime, accessible dataset or verified reproduction\.
- Manifest candidate\. (locator: Dockerfile)
  - Alternative explanation: A lockfile records declared dependencies, not a compatible runtime, accessible dataset or verified reproduction\.
- Manifest candidate\. (locator: Makefile)
  - Alternative explanation: A lockfile records declared dependencies, not a compatible runtime, accessible dataset or verified reproduction\.
- Manifest candidate\. (locator: pyproject\.toml)
  - Alternative explanation: A lockfile records declared dependencies, not a compatible runtime, accessible dataset or verified reproduction\.
- Manifest candidate\. (locator: requirements\.txt)
  - Alternative explanation: A lockfile records declared dependencies, not a compatible runtime, accessible dataset or verified reproduction\.
- Possible setup instructions; inspect before use\. (locator: CONTRIBUTING\.md\:13)
  - Alternative explanation: A lockfile records declared dependencies, not a compatible runtime, accessible dataset or verified reproduction\.
- Possible setup instructions; inspect before use\. (locator: CONTRIBUTING\.md\:19)
  - Alternative explanation: A lockfile records declared dependencies, not a compatible runtime, accessible dataset or verified reproduction\.
- Possible setup instructions; inspect before use\. (locator: CONTRIBUTING\.md\:20)
  - Alternative explanation: A lockfile records declared dependencies, not a compatible runtime, accessible dataset or verified reproduction\.
- Possible setup instructions; inspect before use\. (locator: CONTRIBUTING\.md\:21)
  - Alternative explanation: A lockfile records declared dependencies, not a compatible runtime, accessible dataset or verified reproduction\.
- Possible setup instructions; inspect before use\. (locator: README\.md\:18)
  - Alternative explanation: A lockfile records declared dependencies, not a compatible runtime, accessible dataset or verified reproduction\.

### verification

- Found 31 test\-path candidates and 5 CI configuration candidates\. Naming and presence do not prove coverage or execution\. (locator: STEM static intake)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Test\-path candidate\. (locator: reports/tests/latest\.json)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Test\-path candidate\. (locator: reports/tests/latest\.txt)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Test\-path candidate\. (locator: tests/\_\_init\_\_\.py)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Test\-path candidate\. (locator: tests/fixtures/triage\_recorded\.json)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Test\-path candidate\. (locator: tests/test\_adversarial\_failures\.py)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Test\-path candidate\. (locator: tests/test\_agent\_contract\.py)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Test\-path candidate\. (locator: tests/test\_agent\_model\.py)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Test\-path candidate\. (locator: tests/test\_agents\.py)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- CI configuration candidate, not a run receipt\. (locator: \.github/workflows/ci\.yml)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- CI configuration candidate, not a run receipt\. (locator: \.github/workflows/codeql\.yml)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- CI configuration candidate, not a run receipt\. (locator: \.github/workflows/pages\.yml)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- CI configuration candidate, not a run receipt\. (locator: \.github/workflows/release\.yml)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- CI configuration candidate, not a run receipt\. (locator: \.github/workflows/self\-scan\.yml)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Possible test command; inspect before use\. (locator: CONTRIBUTING\.md\:22)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Possible test command; inspect before use\. (locator: README\.md\:18)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Possible test command; inspect before use\. (locator: README\.md\:214)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.
- Possible test command; inspect before use\. (locator: README\.md\:240)
  - Alternative explanation: A named test may not exercise the main claim, and CI files do not show that a run completed\.

### documentation\-licensing

- Looked for conventional root license/citation files; did not establish rights, compliance or attribution\. (locator: STEM static intake)
  - Alternative explanation: A conventional filename does not establish that all materials share the same reuse terms\.
- License or citation candidate\. (locator: LICENSE)
  - Alternative explanation: A conventional filename does not establish that all materials share the same reuse terms\.

### commit\-history

- 69 verified HEAD first\-parent commit object\(s\); coverage\: partial; 17 with multiple parents\. Side branches were not traversed\. (locator: git\:HEAD\:first\-parent)
  - Alternative explanation: Squash merges, rebases, alternate branches or work outside Git can change the visible record\.
- Author\-date span 5826\.27 h; committer\-date span 5826\.27 h; 2 author/committer timestamp difference\(s\); 12 distinct UTC author calendar day\(s\); 15 author\-date cluster\(s\) separated by gaps greater than 90 minutes\. (locator: git\:HEAD\:first\-parent)
  - Alternative explanation: Timestamps are editable; author and committer dates are not observed work, elapsed effort or push times\.
  - Alternative explanation: Offline work, rebases and clock differences can alter these patterns\.

### readme\-completeness

- Recognized Markdown heading cues\: purpose, install, usage, example, test, license, AI\-use\. Not recognized by this heuristic\: none\. Cue headings with a command under them\: purpose, install, usage, example, test\. (locator: worktree\:README)
  - Alternative explanation: Other heading styles or information outside recognized headings can be missed\.
  - Alternative explanation: A heading cue does not establish usable instructions or completeness\.

### naming\-conventions

- 14/245 inspected Python file basenames did not match a lowercase/underscore convention\. (locator: worktree\:python\-filenames)
  - Alternative explanation: Conventions may vary; generated files and externally imposed names can be exceptions\.

### repo\-hygiene

- Inspected a bounded worktree inventory \(659 entries; within entry cap; 0 other omissions\)\. Symlinks skipped\: 0; credential\-like names skipped\: 7; common generated/cache directory names skipped\: 23; regular files at least 5,000,000 bytes\: 1; root \.gitignore observed\: yes\. (locator: worktree\:metadata)
  - Alternative explanation: Worktree observations do not establish a tracked file, a live secret, or a build artifact\.
  - Alternative explanation: Credential\-like filenames may be ordinary files; contents were not read\.

### contribution\-distribution

- 4 distinct exact author metadata value\(s\); largest bucket 53/69 first\-parent commit object\(s\); coverage\: partial\. Files, lines and co\-author trailers are not counted\. (locator: git\:HEAD\:first\-parent)
  - Alternative explanation: Author metadata can differ for the same person or be shared; pair work, co\-authorship and offline work are not resolved\.
  - Alternative explanation: This count is not an individual contribution, effort or authorship estimate\.

### process\-log

- Bounded log present; 3 distinct valid date\-heading cue\(s\); 2/11 distinct commit\-reference cue\(s\) uniquely matched in the inspected first\-parent history \(partial\)\. No log text retained\. (locator: worktree\:FRICTIONAL\.md)
  - Alternative explanation: Unmatched references may point to other branches, rebased history, abbreviation collisions or unavailable objects\.
  - Alternative explanation: Log cues are not proof of timing, completeness, authorship or learning\.

### log\-rubric\-rows

- 30 entries \(30 dated, 3 marked retrospective, 0 without template labels\)\. Template rows filled\: Attempts 30/30; Friction and response 30/30; Human and AI contributions 30/30; Learning and uncertainty 30/30; Traceable process 30/30\. Entries naming what was done next\: 30/30\. Commit references\: 14, 2 found in this folder's history\. No log text retained\. (locator: FRICTIONAL\.md)
  - Alternative explanation: A filled field is not necessarily a specific one; the course rubric's specific \(2\), vague \(1\), absent \(0\) judgment needs a reader\.
  - Alternative explanation: Entries without template labels can still meet the rubric; a reader has to judge them\.

### log\-commit\-consistency

- Log dates within one day of a commit to this folder\: 5/6\. Commit days within one day of a log entry\: 6/12\. Span of log dates 2026\-11\-16 to 2026\-12\-19; span of commit days 2026\-04\-20 to 2026\-12\-19\. (locator: FRICTIONAL\.md)
  - Alternative explanation: Work happens without commits, and commits happen without log\-worthy events\.
  - Alternative explanation: Commit dates are editable and use UTC here, which can shift a date by a day\.

### prediction\-log

- 15 prediction\(s\)\. Confidence stated in 15 \(8 as a number\)\. After\-run notes filled in 15\. Outcome marked \(held\: yes, partly, no\) in 15\. (locator: PREDICTIONS\.md)
  - Alternative explanation: A few predictions are too few to measure calibration; these numbers are descriptive\.
  - Alternative explanation: Students choose which predictions to write down, and outcome marks are their own\.

### verification\-notes

- 11 of 11 template fields filled; checks that failed and the revision that followed\: filled; environment and exact commands\: filled; acceptance criteria fixed before checking\: filled; who or what did the checking\: filled\. No text retained\. (locator: VERIFICATION\.md)
  - Alternative explanation: A filled field is not necessarily accurate or specific; a reader judges that\.
  - Alternative explanation: The file describes the work; it does not show that checks or contributions happened as described\.

### contributions\-log

- 7 of 7 template fields filled; model named\: yes; accepted, changed or rejected decisions\: filled\. No text retained\. (locator: CONTRIBUTIONS\.md)
  - Alternative explanation: A filled field is not necessarily accurate or specific; a reader judges that\.
  - Alternative explanation: The file describes the work; it does not show that checks or contributions happened as described\.

## Model-assisted interpretations (optional; not facts)

None recorded.

## Limitations

- This is a bounded static intake, not a full source review or validation of scientific claims\.
- No target code, tests, or install instructions were executed\. An external receipt is supplied evidence, not a reproduced result\.
- Repository history describes the visible revision and recorded metadata, not the duration of work, authorship, or what a person learned\.
- Script observations and any opt\-in model interpretations are separate\. Never use this report to assign a grade or determine misconduct\.
- Grade and transfer data are not sought automatically\. Only pass separately authorized, minimized evidence; an institution's agent may have its own data processing terms\.

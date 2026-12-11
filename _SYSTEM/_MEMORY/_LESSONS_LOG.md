# MasterBrain — Lessons Log

Append-only. One entry per lesson a development session learns: what happened, what we
learned, what changed. Architectural decisions stay in `DECISIONS.md`; this log is for
operating lessons. Candidates worth sharing beyond this Product are staged in
`_SYSTEM/_KB/candidates/` and the Factory pulls them.


## L-MB-001 — Positional SQL/Python comparisons must pin byte-order collation (2026-10-23)

- **What happened:** PR #245's later-FileOS reads compared Python-sorted rows by position with
  rows read via `ORDER BY locator`. ~20 local "zero failed" receipts disagreed with the first
  hosted run: local test clusters used `C`, hosted CI uses `en_US.utf8`, where `~$`, `_` and
  mixed case sort differently. Every stored attempt became permanently "requires review".
- **What we learned:** a test database's collation is part of the test environment. A suite
  that only ever runs on `C` cannot see this class of bug.
- **What changed:** ADR-265 uses `COLLATE "C"` wherever SQL order is compared with Python order
  (prior art: migration 0059); the regression test uses a mixed-case hashed locator. Run local
  PostgreSQL suites on an `en_US.UTF-8` database (macOS ICU still differs from glibc in places).

## L-MB-002 — A committed hook command must never carry an absolute checkout path (2026-10-23)

- **What happened:** the Factory bind (PR #260) committed a PreToolUse hook pointing at the
  absolute path of the temporary checkout it ran in. Once that folder was gone, every tool call
  in every checkout of `main` failed, including reads, until PR #261.
- **What we learned:** a guard that errors blocks everything; an installer that writes absolute
  paths into committed config breaks every other clone.
- **What changed:** the hook runs `python3 "$CLAUDE_PROJECT_DIR"/.claude/hooks/cw_scope_guard.py`.
  Check any installer-written config for absolute paths before merging it.

## L-MB-003 — Parallel reviewers and CI reruns need isolation too (2026-10-23)

- **What happened:** four parallel review agents shared one scratch folder; one removed another's
  PostgreSQL `postmaster.pid` and may have stopped its server. Separately, rerunning *every*
  failed run on a branch restarted stale-commit runs whose shared concurrency group cancelled the
  head-commit runs.
- **What we learned:** give each agent its own data directory and port; rerun CI only for the
  head SHA.
- **What changed:** practice only — scope reviewer scratch space per agent; filter reruns by
  `headSha`.

## L-MB-004 — openpyxl read-only mode trusts the sheet's declared dimension (2026-10-23)

- **What happened:** an understated `<dimension>` let XLSX extraction skip cells and formulas yet
  report `extracted`. The FOS-Master donor has the same behavior.
- **What we learned:** a writer-supplied size hint is untrusted input; "complete" must be measured.
- **What changed:** ADR-265 resets the dimension, measures the real extent, rechecks bounds and
  iterates from A1. Recorded as an intentional difference from the donor.

## L-MB-005 — A history scrub is undone by the next commit unless the identity changes too (2026-10-22)

- **What happened:** after the history rewrite removed the owner's personal email from every
  commit, the fresh public clone still inherited a global git identity carrying that email.
- **What we learned:** scrubbing history fixes the past only; the committer identity is the leak
  that keeps happening.
- **What changed:** the working checkout has a repo-local noreply `user.email`. The global
  identity still needs changing on every machine and clone that commits here.

## L-MB-006 — Reusing a GitHub repo name kills the rename redirect (2026-10-22)

- **What happened:** to publish the scrubbed history under the old name, the original repo was
  renamed to `MasterBrain-private` and a new public repo took `MasterBrain`.
- **What we learned:** once a new repo owns the old name, GitHub's redirect stops, so any clone
  still pointing at the old URL would push unscrubbed history into the public repo.
- **What changed:** every local remote was repointed right after the rename and before the new
  repo existed, then checked with `git remote -v`.

## L-MB-007 — A fresh clone without dev extras runs a global pytest (2026-10-22)

- **What happened:** after `uv sync` in a fresh clone, `uv run pytest` reported 178 collection
  errors. pytest is a `dev` extra, so the venv had none and the shell used a global pytest that
  could not import the project.
- **What we learned:** in a fresh checkout, a sudden wall of collection errors usually means the
  environment is wrong, not the code.
- **What changed:** use `uv sync --all-extras` for a working checkout, and check
  `uv run which pytest` points into `.venv` before believing a red suite.

## L-MB-008 — An ADR's title is not its scope (2026-11-06)

- **What happened:** an architecture recommendation described ADRs 251–262 as MasterBrain
  rebuilding FOS-Master's file management and said to stop them. The review that followed read
  ADR-251, which authorizes no file effect or cutover: the twelve are read-only change tracking.
- **What we learned:** twelve titles containing "FileOS v2" read like a rebuild; the status line
  of one of them said otherwise. A recommendation built on a list of titles is built on nothing.
- **What changed:** the recommendation was withdrawn the same day. Before characterizing a run
  of ADRs, read the status line of at least the first and the last.

## L-MB-009 — An index row is not the content it indexes (2026-12-10)

- **What happened:** four research documents were mined into a one-row-per-idea register and
  reported as fully captured ("90 of 90 requirements mapped"). A fresh reviewer found that the
  longest source's tables (about 70 document classes, a 14-row task-to-model matrix, 22 triggers)
  had each become one sentence, and that the file-system contract, the matching rules and the
  roadmap existed only in a git-ignored presentation file. Nothing was committed.
- **What we learned:** "every item has a row" measures the index, not the content. A mapping
  count can be 100% while the substance is gone. A generated presentation file is not a record.
- **What changed:** the source's sections were reproduced in full in a tracked file and the
  register now says it is an index. Before claiming research is preserved, grep the register for
  distinctive terms from the source's tables, and check `git status` for where each fact lives.

## L-MB-010 — A design document is not evidence that the code does it (2026-12-10)

- **What happened:** the prior-art study marked another project's sync reliability "built" from
  its design document; the code path was never traced. The reviewer caught it against the
  study's own notes.
- **What we learned:** the same rule this repository applies to itself (documented is not
  implemented) applies to other people's repositories.
- **What changed:** verdict downgraded. A prior-art "built" needs a code path, not a design file.

## L-MB-011 — `ubuntu-latest` plus exact patch pins breaks without any commit (2026-12-10)

- **What happened:** a docs-only pull request failed five checks. The runner label had moved to
  a newer image that publishes no builds of the exact Python patch versions the strict-runtime
  workflow tests. `main` had last run in October and looked green.
- **What we learned:** a floating runner label and exact interpreter pins cannot both hold.
- **What changed:** `strict-runtime.yml` pins `ubuntu-24.04`. The other workflows still float.

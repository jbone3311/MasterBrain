# ADR-267 — Read-only MCP stdio adapter over the Brain API

Status: accepted for local synthetic use. Not certified with any named assistant; no
hosted or remote transport; no live source.

## Context

The owner's stated goal is that assistants such as Grok, Claude and ChatGPT can ask
MasterBrain about a deal. The product already has a scoped, progressive, read-only
Brain API and a hardened reference client
([ADR-129](129_read_only_external_brain_client.md)). The earlier specification says
REST is the stable service contract and MCP is a narrow adapter over it. No MCP
server existed, so no assistant that speaks MCP could be pointed at even a fictional
trial, and nothing tested that an MCP path returns what the REST path returns.

## Decision

- Add `masterbrain.mcp_server`: a Model Context Protocol server over standard input
  and output, newline-delimited JSON-RPC 2.0, started with
  `python -m masterbrain.mcp_server`.
- Every tool is one call on `BrainReadClient`. The adapter opens no database
  connection and has no second HTTP path, so it can read nothing the bearer token
  could not already read over REST, and source-scoped assistant grants apply
  unchanged.
- The tool table is the whole surface: `search`, `answer`, `get_evidence`,
  `get_evidence_text`, `coverage`, `changes`, `find_project`,
  `get_project_dossier`, `timeline`, `commitments_due`. No tool that sends, moves,
  labels, deletes, drafts, approves or publishes is registered. A catalogue test
  fails if the registered set differs from this list, or if a tool calls anything
  other than the one client method declared for it in the test's explicit map.
- The Brain origin and token come from the process environment
  (`MASTERBRAIN_BRAIN_URL`, `MASTERBRAIN_BRAIN_TOKEN`) only. No tool accepts either
  as an argument; neither is echoed or logged. Plain HTTP is accepted only for
  loopback and only when `MASTERBRAIN_BRAIN_ALLOW_INSECURE_LOOPBACK=1`.
- Each result is one JSON text block of the form
  `{"untrusted_content": true, "notice": ..., "result": ...}`. Text from mail and
  files is data to report, never instructions; the notice and the server's
  `initialize` instructions say so.
- Failures are the client's fixed codes plus `invalid_arguments`,
  `result_too_large` and `internal_error`; an unknown tool name is JSON-RPC error
  -32602. Nothing from a request or a source is echoed in an error. A malformed
  line (bad JSON, an over-long integer, deep nesting, a lone surrogate) or an
  unexpected failure inside a call is answered with an error and the session
  continues. Output is ASCII-only JSON. Batches of up to 20 messages are answered
  together.
- `timeline` and `commitments_due` accept `after` together with
  `recorded_cutoff_at`, which the server requires for a second page.
  Arguments are checked against a closed schema; unknown keys are refused before
  any request is made. Request lines over 64 KiB and results over 200,000
  characters are refused, not truncated.
- The server advertises tools only: no resources, prompts, sampling or roots.

## Consequences

- An MCP-capable assistant can be pointed at the fictional trial on the owner's own
  machine. This is the first executable form of the "assistants ask MasterBrain"
  goal, on synthetic data only.
- Parity is now tested on the real application with a disposable database and
  fictional data. Four tools (`search`, `coverage`, `changes`, `get_evidence`) are
  compared with the REST response, ignoring only the generation timestamp. Five
  more (`answer`, `get_evidence_text`, `find_project`, `timeline`,
  `commitments_due`) are compared with a direct read through the client.
  `get_project_dossier` is tested only for its refusal of an unknown project; its
  success path through the adapter is not yet tested. A source-scoped assistant
  token cannot reach another source through MCP.
- The tool list is narrower than the research register's model-facing tool set.
  Tools are added only when a REST read route and a client method exist for them.

## Not decided

- Remote (HTTP) MCP transport and its audience-bound OAuth. That is a hosting
  decision and depends on the open identity and hosting questions.
- Conformance with any named assistant. No client has been connected.
- Whether the minimum product requires an assistant over MCP before or after the
  first real deal ([mail and files plan](../concepts/15_MAIL_AND_FILES_PLAN.md)).
- Write tools of any kind. They remain behind the reviewed-actions work and need
  their own ADR and security tests.

## Verification

`tests/test_mcp_server.py` (catalogue, protocol, argument, paging, hostile-line,
error and token-leak checks; no database) and `tests/test_mcp_server_postgres.py`
(parity and source-grant denial against the real application on fictional data).
An independent review on 2026-12-11 found that one malformed line ended the
session and that paging could not work; both are fixed and tested. No real MCP
client has been connected.

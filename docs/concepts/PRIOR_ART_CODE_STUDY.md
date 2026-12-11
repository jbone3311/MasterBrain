# Prior-art code study

**Status:** research record, not a specification. Captured 2026-12-10.

**What this is:** the full reports of five read-only passes over open-source repositories on GitHub, each testing the ideas in [FEATURE_IDEAS.md](FEATURE_IDEAS.md) for prior art and recording *how* each repository implements them: file paths, data model and mechanism. The condensed verdicts live in the register's "Prior art in open source" section; this file is the evidence behind them.

**Method and limits:** source was read through the GitHub API. Nothing was cloned, installed or executed, so every statement describes code as written, not behaviour observed. A dagger (†) or the words "schema only" / "skimmed" mark claims that rest on file names or schemas. GitHub search hit its rate limit in three passes and web search was not used. **"NOT FOUND" means not found in the repositories read, never proven original.** Closed commercial products could not be read.

**Licence rule:** repositories under AGPL or GPL are design references only; no code from them may be copied into this project.

The reports below are reproduced as returned, unedited. Any real-sounding deal or person names in them are the fictional examples used by the research documents.

---

## 1. Inbox Zero (elie222/inbox-zero)

All paths are under `apps/web/` in `elie222/inbox-zero`. "Schema" means `prisma/schema.prisma`. A dagger (†) marks a verdict based on the schema or file names only, not the implementing code.

#### 1. Verdicts

| ID | Verdict | Where | How |
|---|---|---|---|
| F-003 | PARTIAL | schema `SystemType`; `utils/ai/choose-rule/match-rules.ts` | Flat preset types (TO_REPLY, FYI, NEWSLETTER, RECEIPT, CALENDAR, OTP…) are ordinary rules; no hierarchy. |
| F-004 | PARTIAL | `utils/drive/filing-engine.ts`, `utils/ai/document-filing/analyze-document.ts` | Download, extract text, AI picks or creates a Drive folder, upload, write a `DocumentFiling` row; no facts, versions or entity links. |
| F-050 | NOT FOUND | — | `ThreadTracker` holds one status per thread, not N obligations. |
| F-051 | PARTIAL | `utils/ai/reply/determine-thread-status.ts`, `utils/follow-up/process.ts` | The LLM marks "someone else promised" as AWAITING_REPLY; a job nudges after N days; no dated expected event. |
| F-052 | PARTIAL | same; `utils/reply-tracker/handle-conversation-status.ts` | One of four exclusive statuses plus a one-line rationale, recomputed per message. |
| F-053, F-055, F-056, F-059 | NOT FOUND | — | `SnoozedThread` has only `scheduledFor`, no event conditions. |
| F-054 | PARTIAL | schema `SystemType` | States are provider labels applied by system rules. |
| F-057 | PARTIAL | `utils/reply-tracker/handle-outbound.ts` | A sent reply clears the follow-up label and deletes stale AI drafts. |
| F-058 | FOUND† | schema `SnoozedThread`; `utils/snooze/` | Time-based snooze with archive/restore bookkeeping. |
| F-160 | PARTIAL | `utils/follow-up/process.ts` | Per-account day thresholds for awaiting and needs-reply; no recurring or explicit-date reminders. |
| F-174, F-175 | PARTIAL | schema `ActionType`; `utils/mcp/tool-specs.ts` | FORWARD action; an INTEGRATION action calls an MCP write tool with AI-filled arguments. |
| F-060, F-065, F-066, F-068 | NOT FOUND | — | No multi-axis scoring; only a `ResponseTime` table. |
| F-061 | PARTIAL† | schema `NOTIFY_MESSAGING_CHANNEL`, `MobilePushDelivery` | Notification is a per-rule action. |
| F-062 | PARTIAL† | schema `MailSplit`, `MailSplitFilter` | Split inboxes as saved filters. |
| F-063, F-112 | PARTIAL | schema `Digest`, `DigestItem`; `utils/ai/digest/summarize-email-for-digest.ts` | A DIGEST action queues per-email summaries into a scheduled digest email. |
| F-064 | PARTIAL | `utils/cold-email/is-cold-email.ts` | Deterministic guards (whitelist, same org, learned pattern, prior contact), then AI; decided before rule selection. |
| F-067 | PARTIAL | `utils/split-inbox/inbox-bundles.server.ts` | Bundles notification, newsletter and receipt labels; no exception extraction. |
| F-156 | PARTIAL | `determine-thread-status.ts` | FYI status and "focus only on what the user must do"; no To-versus-CC weighting seen. |
| F-157 | FOUND | `determine-thread-status.ts` | Whole-thread LLM classification with ten explicit reading rules. |
| F-159 | NOT FOUND† | — | No such directory in the tree. |
| F-070 | PARTIAL | `utils/rule/classification-feedback.ts`, `utils/reply-tracker/draft-tracking.ts` | Captures label add/remove and draft-versus-sent similarity; not moves, archives or deletes. |
| F-071 | PARTIAL | `utils/rule/record-label-removal-learning.ts`, `utils/ai/choose-rule/ai-detect-recurring-pattern.ts` | First removal becomes a prompt hint, a repeat becomes a deterministic exclusion; AI adds a sender pattern at 90%+; no owner approval step. |
| F-072, F-074, F-078 | NOT FOUND | schema `Rule.automate` | Deprecated: "All rules are now automated." |
| F-073 | PARTIAL | `match-rules.ts` | Hard-coded order: cold email, learned patterns, static, AI. |
| F-075 | PARTIAL | schema `Rule.promptText`, `instructions` | Plain-English text stored beside structured fields. |
| F-076, F-171 | PARTIAL | schema `ExecutedRule.reason`, `matchMetadata`; `utils/ai/choose-rule/types.ts` | Stores the reason, match type and exact learned pattern; no candidate or conflict list. |
| F-077 | PARTIAL | `utils/ai/assistant/tools/rules/test-rules-on-email-tool.ts` | Dry-runs `runRules({isTest:true})` on one message; no 90-day aggregate. |
| F-079 | PARTIAL | `filing-engine.ts`, `utils/ai/reply/draft-confidence.ts`, `utils/rule/static-from-risk.ts` | Filing asks below 0.7; three draft tiers; outbound actions blocked on spoofable From patterns. |
| F-080 | PARTIAL | schema `ExecutedAction`, `RuleHistory` | Audit and rule versioning; no general undo. |
| F-158 | PARTIAL | `utils/ai/rule/create-rule-schema.ts` | Static from/to/subject (plus body in schema), AI instructions, AND/OR. |
| F-169 | FOUND | `utils/ai/rule/prompt-to-rules.ts` | The LLM emits a zod-validated rule array; told to prefer static conditions for sender-only rules. |
| F-170 | PARTIAL | schema `GroupItemSource`; `record-label-removal-learning.ts` | Patterns tagged AI/USER/LABEL_REMOVED/LABEL_ADDED; bulk sweeps (10+ in 15 minutes) are not learned from. |
| F-090, F-164, F-165, F-163 | NOT FOUND | — | — |
| F-091, F-166 | PARTIAL | schema `Group`, `GroupItem`, `ClassificationFeedback` | Manual label add/remove trains per-rule include/exclude patterns. |
| F-092 | FOUND† | schema `ActionType` | LABEL, MOVE_FOLDER and ARCHIVE actions. |
| F-093 | PARTIAL | `utils/senders/unsubscribe.ts` | One-click, form or browser unsubscribe plus a provider auto-archive filter; no quarantine. |
| F-094, F-167 | PARTIAL | schema `Action` | A rule carries several actions, optionally delayed; not separately authorized. |
| F-168 | PARTIAL | `utils/webhook/process-history-item.ts`, `utils/filebot/` | Replies to a filebot address are parsed as filing corrections. |
| F-161, F-162 | PARTIAL† | `app/(app)/[emailAccountId]/bulk-unsubscribe/`; schema `CleanupJob` | Per-sender bulk actions and an AI clean job. |
| F-100 | FOUND | schema `ExecutedAction.draftId`, `draftStatus`; `handle-outbound.ts` | DRAFT_EMAIL writes a provider draft; unused drafts are cleaned up. |
| F-101 | FOUND | `draft-tracking.ts`, `utils/ai/reply/extract-reply-memories.ts` | Sent text is diffed against the draft; up to three memories per edit are extracted. |
| F-102 | PARTIAL | `utils/ai/knowledge/writing-style.ts`; schema `ReplyMemory` | One style guide plus memories scoped GLOBAL/SENDER/DOMAIN/TOPIC. |
| F-103 | NOT FOUND | — | — |
| F-110, F-111, F-113 | NOT FOUND | — | History list only. |
| F-114 | PARTIAL | as F-071, F-101 | Two automatic loops, no review step. |
| F-115 | PARTIAL† | `utils/ai/report/generate-actionable-recommendations.ts` | — |

#### 2. Structure worth copying

- **Three-tier matcher** (`utils/ai/choose-rule/match-rules.ts`): a learned-pattern hit short-circuits, static conditions run next, and only the remaining rules go to the LLM as `potentialAiMatches`.
- **Learned patterns as data** (schema `Group`/`GroupItem`): type FROM/SUBJECT/BODY, an `exclude` flag, `source`, `reason` and the originating message, unique per rule.
- **Two-strike learning** (`utils/rule/record-label-removal-learning.ts`): each correction is stored as feedback and shown to the model; only a repeat outside the bulk window becomes a hard exclusion.
- **Rule/Action versus ExecutedRule/ExecutedAction** (schema): execution rows copy the resolved fields, so history survives rule edits; `RuleHistory` versions each rule with a `triggerType`.
- **Opaque rule IDs to the LLM** (`utils/ai/choose-rule/ai-choose-rule.ts`): rules are offered as `rule-1..n`, and a claimed match that resolves to nothing throws.
- **Per-call prompt hardening** (`utils/ai/security.ts`): each call declares its input trusted or untrusted and a level (none/compact/full).

#### 3. Not in our register

- Bulk unsubscribe (one-click, HTML form, browser).
- An optional "decision model" returning probabilities, with LLM fallback (`utils/decision-model/`).
- Pre-draft agent that searches six months of mail for similar answered threads (`utils/ai/reply/reply-context-collector.ts`).
- DLP policy ALLOW/REDACT/BLOCK for credentials and card numbers (`utils/dlp/sensitive-content.ts`).
- From file names only: meeting briefs and recorder, booking links, Slack/Teams/Telegram routing, snippets, response-time analytics, sent-open tracking.

#### 4. License

AGPL-3.0 plus added terms in `LICENSE`: "You may not use this Program or any derivative work… for commercial purposes that involve monetizing the software itself", and organizations with "five (5) or more" business users "must obtain an enterprise license". `apps/web/ee/` is under a separate commercial licence. Copying code would bring AGPL obligations; reading it for ideas would not.

#### 5. Not checked

- **Branch read:** `main` at `e06fb1cdb50fb160af07e4ac99c75159bed901b9`, 2026-12-10.
- **Not read:** `utils/email/watch-manager.ts`, `utils/outlook/subscription-manager.ts`, and Gmail history sync beyond the first 60 lines.
- **Not read:** MCP server internals, `ProcessRules.tsx`, snooze, digest sending, clean, reports, split-inbox queries, team comments and action execution (`execute.ts`).
- **Not searched:** F-172, F-173 and F-176; calendar and drive tables exist.

---

## 2. Other open-source email intelligence

##### 1. Prior-art table

Only repos whose code I read can earn FOUND. NOT FOUND means "not in the repos examined", never "proven original".

| Feature ID(s) | Verdict | Repo (stars, last push) | File path | How it works |
|---|---|---|---|---|
| PR-01, PR-02 | FOUND | Jondalar/imapfilter-icloud-hey-screener (2, 2026-06) | `imap-screener/imapfilter/config.lua` | An imapfilter Lua loop sorts over plain IMAP into Screened/Receipts/Newsletters, so any client sees the result. |
| PR-01 | FOUND | mailcow/mailcow-dockerized (13.9k, 2026-12); docker-mailserver (19.8k, 2026-12) | `data/Dockerfiles/dovecot/report-spam.sieve`, `report-ham.sieve`; `rootfs/etc/dovecot/features/rspamd-learn.conf` | Dovecot imapsieve fires a Sieve script on APPEND/COPY into or out of Junk, whatever the client. |
| F-070, F-166, F-091 | FOUND (spam/ham and sender lists only) | same three repos | same files; `config.lua` sections 2–3 | A move into Junk pipes the message to rspamd learn-spam; a move out learns ham, except to Trash. The screener adds the sender to a list file when the owner moves mail into Junk, Receipts or Newsletters. |
| F-090 | NOT FOUND | — | — | No folder carried a classifier plus threshold, retention and routing; closest is the fixed folder-to-list mapping above. |
| F-064 | FOUND | Jondalar screener | `config.lua` | Unknown senders are held in `Screened`; the owner moving a message to INBOX whitelists the sender, tracked by Message-ID in `screened_ids.txt`. |
| F-093 | PARTIAL | Jondalar screener | `config.lua` (Maintenance) | Blocklisted mail goes to Junk, and Junk older than 7 days moves to Deleted Messages; there is no separate quarantine or unsubscribe. |
| F-066 | PARTIAL | mailcow; docker-mailserver | `report-ham.sieve`; `rspamd-learn.conf` (`imapsieve_from Junk`) | A human rescue retrains the filter; nothing checks a spam verdict against context. |
| F-054 | PARTIAL | Mail-0/Zero (10.9k, 2026-11); codefuturist/email-mcp (179, 2026-11) | `apps/server/src/lib/imap/categorize.ts`; `src/services/hooks.service.ts` | Zero sorts into personal/promotions/updates from headers alone. email-mcp tries static rules first, then LLM triage via MCP sampling for priority and labels. |
| F-110 | FOUND | langchain-ai/executive-ai-assistant (2.2k, archived); agents-from-scratch (2.5k, 2026-08) | `eaia/main/triage.py`, `eaia/main/human_inbox.py`; `src/email_assistant/email_assistant_hitl_memory.py` | Triage returns no/email/notify, defaulting to notify when unsure; a LangGraph `interrupt()` carries per-action allow_ignore/respond/edit/accept flags. |
| F-070 (corrections) | FOUND | same two | `eaia/main/fewshot.py`, `human_inbox.py::save_email`; `update_memory()` | Each human ruling is stored as a triage example and the top 5 similar are retrieved as few-shot; agents-from-scratch has an LLM rewrite a preference profile instead. |
| F-100 | FOUND | Mail-0/Zero | `apps/server/src/thread-workflow-utils/index.ts` (`shouldGenerateDraft`), `workflow-functions.ts` (`createDraft`) | An eligibility gate skips own-last-message, automated and newsletter mail, then writes a reply draft. I did not read the provider call it ends in. |
| F-100 | NOT FOUND in EAIA | executive-ai-assistant | `eaia/gmail.py` | The draft lives in the agent inbox and is sent on accept; there is no `drafts()` call. |
| F-140 | FOUND | Mail-0/Zero; nylas/sync-engine (3.5k, archived, AGPL) | `apps/server/src/lib/driver/types.ts` (`MailManager`), `google.ts`, `microsoft.ts`, `imap.ts`; `inbox/mailsync/backends/`, `inbox/actions/backends/` | One interface per provider for threads, drafts, labels and aliases; Nylas splits read-sync backends from write-action backends. |
| F-142 | FOUND | Mail-0/Zero; nylas/sync-engine | `apps/server/MAILBOX_SYNC.md` (design doc only), `apps/server/src/lib/imap/sync.ts`; `inbox/mailsync/backends/imap/generic.py`, `inbox/models/action_log.py` | Zero's doc describes JWT-verified push, acknowledging only after a durable record, and cursor advance in one transaction with the changes. Its IMAP sync uses QRESYNC/CONDSTORE and UIDVALIDITY rebuild; Nylas has a per-folder state machine and an action log. |
| F-170 | PARTIAL | Mail-0/Zero | `apps/server/MAILBOX_SYNC.md` | Pending intents are overlaid on provider state until history confirms them; this reconciles own writes but does not attribute actors. |
| F-058 | FOUND | Mail-0/Zero; Foundry376/Mailspring (18k, 2026-12) | `apps/server/src/trpc/routes/mail.ts`, `main.ts::scheduled`; `app/internal_packages/thread-snooze/lib/snooze-utils.ts` | Zero swaps INBOX for a SNOOZED label, keeps wakeAt in a KV store, and unsnoozes by cron sweep or on access. Mailspring moves the thread to a Snoozed folder or label. |
| F-059 | PARTIAL | Mailspring | `app/internal_packages/send-reminders/lib/send-reminders-store.ts` | Only "no reply by date": a new message on the thread clears the reminder, otherwise it resurfaces. |
| F-052 | PARTIAL | Mail-0/Zero | `thread-workflow-utils/workflow-engine.ts` (`thread-summary`) | A thread summary is generated and stored; I did not verify it refreshes on each reply. |
| F-041, F-042 | FOUND (mailbox-level tools, not knowledge tools) | ni-c/imap-mcp (10, 2026-12); codefuturist/email-mcp; Mail-0/Zero | `src/tools/catalogue.ts`, `annotations.ts`, `write.ts`; `src/tools/register.ts`; `apps/server/src/routes/agent/tools.ts` | See "Send/delete scoping" below. |
| F-053, F-067, F-168 | NOT FOUND | — | — | No cross-thread collections, bundles with exception extraction, or BCC-address commands in any repo examined. |

**Send/delete scoping in the three MCP surfaces**
- **ni-c/imap-mcp:** read-only by default, and write tools are not registered at all in that mode. It has no send tool, only `save_draft`. `delete_messages` expunges and needs an approval prompt; `\Deleted` cannot be set through `set_message_flags`.
- **codefuturist/email-mcp:** `read_only` defaults to false. Send, bulk, drafts and folder tools register only behind `if (!readOnly)`.
- **Mail-0/Zero agent:** exposes `sendEmail` and `bulkDelete` (to Trash); I saw no gate in the tool list.

##### 2. Structure worth copying

- **Declared tool catalogue:** `ni-c/imap-mcp` `src/tools/catalogue.ts` hard-codes READ/WRITE/ESSENTIAL sets, with a test asserting the registered set matches.
- **Explicit tool annotations:** `src/tools/annotations.ts` spells out every hint, because the MCP defaults for `destructiveHint` and `openWorldHint` are true.
- **Versioned intent outbox:** `Mail-0/Zero` `apps/server/MAILBOX_SYNC.md` keeps one intent per (message, label), overlaid on observed state until confirmed.
- **Bounded incremental IMAP sync:** `apps/server/src/lib/imap/sync.ts` uses a STATUS skip, a per-run message budget, and a flag-rescan window for servers without CONDSTORE.
- **Per-action approval flags:** `eaia/main/human_inbox.py` (`HumanInterruptConfig`) makes the approval surface data, not UI.
- **Move-as-training via copy:** `rspamd-learn.conf` and `report-ham.sieve` pipe a copy on `cause = append copy`, with the Trash exclusion.

##### 3. Ideas in these repos not in our register

Checked only against the register rows I pulled for the focus IDs, so some may already exist elsewhere in it.
- Retrieval of similar past rulings as few-shot examples, as distinct from learned rules (EAIA).
- Background "reflection" that rewrites the assistant's prompts from the owner's edits (EAIA `reflection_graphs.py`, seen only as a call site).
- Lazy unsnooze on folder access as a backstop to the cron sweep (Zero).
- Provider-aware label strategy: Proton folders, Gmail X-GM-LABELS, IMAP keywords (`email-mcp` `src/services/label-strategy.ts`).
- MCP sampling, so the client's model does triage and the server holds no LLM key (`email-mcp`).
- Retention sweeps per folder, e.g. Receipts to Archive after 30 days (screener).

##### 4. Denominator

**Read in code (9):**
- mailcow/mailcow-dockerized — GPL-3.0
- docker-mailserver/docker-mailserver — MIT
- Jondalar/imapfilter-icloud-hey-screener — MIT
- langchain-ai/executive-ai-assistant — MIT
- langchain-ai/agents-from-scratch — MIT
- Mail-0/Zero — MIT
- nylas/sync-engine — AGPL-3.0
- ni-c/imap-mcp — MIT
- codefuturist/email-mcp — LGPL-3.0

**Partly read (2):** Foundry376/Mailspring (GPL-3.0; snooze and reminders only), afewmail/afew (ISC; `MailMover.py` header only).

**Skimmed, metadata or tree only (13):**
- langchain-ai/agent-inbox — MIT
- rspamd/rspamd — licence not reported by the API
- lefcha/imapfilter — MIT
- postalsys/emailengine — source-available
- nikolausm/imap-mcp-server — MIT
- randomparity/rusty-imap-mcp — Apache-2.0
- non-dirty/imap-mcp — none
- stalwartlabs/jmap-client — Apache-2.0
- smkent/jmapc — GPL-3.0
- bulwarkmail/legacy-proxy — AGPL-3.0
- taylorwilsdon/google_workspace_mcp — MIT
- GongRzhe/Gmail-MCP-Server — MIT
- isbg/isbg — GPL-3.0

##### 5. Not checked

- **LLM-based IMAP sorters:** every search hit had 0–3 stars, so none was read; "LLM sorter that retrains on folder moves" is UNKNOWN, not absent.
- **JMAP libraries:** no code read, so there is no JMAP evidence behind the F-140 and F-142 rows.
- **Web search:** not used; GitHub repo search returned nothing for several queries ("sanebox alternative", "imapsieve learn spam", "email snooze imap", BCC reminders).
- **Zero's sync claims:** they come from its own design doc; I did not trace them into the Durable Object code.
- **Nothing was executed:** every finding is from reading source, and none of the behaviour was run.
- **Not opened:** the docker-mailserver learn-spam/learn-ham sieve bodies (generated by a setup script), `email-mcp` watcher and scheduler internals, and rspamd's own learning code.

---

## 3. Knowledge and memory systems

##### 1. Prior art by idea

| Idea | Verdict | Repo (stars, last push) | File path | How it works |
|---|---|---|---|---|
| a. Time-aware facts, F-014 | FOUND | getzep/graphiti (33.5k, 2026-12-10) | `graphiti_core/edges.py`, `utils/maintenance/edge_operations.py`, `search/search_filters.py` | Each fact edge carries `valid_at`/`invalid_at` (world time) and `created_at`/`expired_at` (system time); a contradicted edge is closed, not deleted, and "as of" is a date filter on those four fields. |
| a. (same) | PARTIAL | mem0ai/mem0 (70.3k, 2026-12-09) | `mem0/memory/storage.py` | A SQLite `history` table logs `old_memory`, `new_memory`, `event`; it is an audit log, with no valid-time or as-of query. |
| b. Provenance, F-015 | FOUND | graphiti; topoteretes/cognee (33.9k, 2026-12-10) | `graphiti_core/edges.py`; `cognee/modules/provenance/edge_evidence/models.py` | Graphiti keeps `episodes: list[str]` on each edge; Cognee has an append-only `provenance_edge_evidence` table linking edge to document, chunk and pipeline run. |
| b. Fact vs inference, F-016 | PARTIAL | cognee; microsoft/graphrag (37.0k, 2026-12-10) | same model; `prompts/index/extract_claims.py` | Cognee stores `evidence_kind` (default "extracted") and `confidence`; GraphRAG claims carry status TRUE/FALSE/SUSPECTED. No three-way fact/inference/recommendation label. |
| c. Entity resolution, F-012 | FOUND (auto tiers) | graphiti | `utils/maintenance/dedup_helpers.py`, `node_operations.py` | Tiers run identity properties, exact name, MinHash/LSH fuzzy (Jaccard ≥ 0.9, with an entropy gate on short names), then LLM; there is no human review queue. |
| c. Review, undo, negative matches | FOUND | monicahq/monica (26.0k, 2026-12-11) | `app/Actions/UndoContactMerge.php`, `DismissDuplicateCandidate.php`, `PreviewContactMerge.php` | A merge writes a ledger of typed moves and undo replays it backwards in one transaction; a dismissed pair is never proposed again. |
| c. Dry-run merge | PARTIAL | cognee | `cognee/memify_pipelines/consolidate_entities.py` | Embedding-similarity merge (0.85) with `dry_run` and `protect_node_types`; pipeline header read only. |
| d. Source authority, F-147 | NOT FOUND | — | — | Nearest is Cognee `fact_conflicts.py`, where a user's ruling outranks every automated review; nothing ranks executed over draft. |
| e. Cross-source agree/updated/conflict, F-020/021 | PARTIAL | cognee | `cognee/tasks/memify/review_conflicts/*`, `llm/prompts/review_conflicts.txt` | Competing values cited by ≥2 distinct documents are sent to an LLM, which sorts each fact into `current`/`superseded`/`conflicting` and tags the attribute `time_varying` or `fixed`. Not channel-aware (mail vs file). |
| f. Dossier rebuilt in part, F-019/148 | PARTIAL | graphrag; cognee; graphiti | `graphrag/index/update/communities.py`; `cognee/tasks/memify/global_context_index/update.py`; `graphiti_core/nodes.py` | GraphRAG merges updated community reports on incremental index; Cognee places new summaries into buckets and rewrites the root; Graphiti keeps a `summary` per entity. None is a sectioned per-deal page (signatures read, not bodies). |
| g. Retrieval ladder, F-030 | PARTIAL | graphiti | `search/search_config.py` | Four scopes (edges, nodes, episodes, communities) are searchable separately, but there is no cheapest-first escalation policy. |
| g. Hybrid ranking, F-036 | FOUND | graphiti; SciPhi-AI/R2R (8.1k, 2025-11-07) | `search/search_config_recipes.py`; `py/core/providers/database/chunks.py` | Graphiti combines full-text, cosine and graph BFS with RRF/MMR/cross-encoder rerankers; R2R does weighted RRF in Postgres. |
| h. "Was this expected?", F-022 | NOT FOUND | — | — | — |
| i. Relationship strength, F-065 | FOUND | nbramia/LifeOS (48, 2026-12-09) | `api/services/relationship_metrics.py` | Strength is 100 × a weighted sum of half-life recency, decayed recent frequency, log-scaled lifetime frequency and source diversity. |
| i. CRM from email | FOUND | twentyhq/twenty (62.1k, 2026-12-11) | `modules/match-participant/match-participant.service.ts`, `contact-creation-manager/services/create-company-and-contact.service.ts` | Message participants are matched to people by primary or additional email; people and companies are auto-created from work domains. No strength score seen. |
| j. Emergent topics and weekly review, F-111–113 | NOT FOUND | — | — | Graphiti and GraphRAG cluster communities, but none has a new/watching/accepted lifecycle or a capped review. |
| F-186 Disambiguation | FOUND | LifeOS | `api/services/entity_resolver.py`, `link_override.py` | Candidates within a score threshold return `fuzzy_ambiguous`; stored overrides pin a name plus context to one person and reject another. |
| F-181 Envelope | PARTIAL | cognee | `cognee/modules/graph/utils/fact_conflicts.py` | Facts are rendered with `[superseded; as of DATE]` labels; no coverage or freshness fields. |

##### 2. Structure worth copying

- **Graphiti edge fields** (`graphiti_core/edges.py`): `fact`, `episodes`, `valid_at`, `invalid_at`, `expired_at`, `reference_time`, `attributes`. The field description says to use `invalid_at`, not `expired_at`, for when a fact stopped being true.
- **Graphiti contradiction decision** (`prompts/dedupe_edges.py`, `edge_operations.py`): the LLM returns `duplicate_facts` and `contradicted_facts` index lists. Code then sets the older edge's `invalid_at` to the newer edge's `valid_at` and `expired_at` to now, only when the older one started earlier. The prompt forbids inferring contradiction from recency alone.
- **Cognee conflict schema** (`review_conflicts/schema.py`): `about`, `attribute`, `kind`, `text`, plus `current`/`superseded`/`conflicting` lists. A conflict is stored as its own node; "omitting a conflict is the safe outcome"; planned or proposed values are excluded.
- **Cognee crash safety** (`review_conflicts/write_conflicts.py`): every touched conflict is marked `write_pending` first and cleared last, so a dead run is repaired on the next read.
- **Monica merge ledger** (`UndoContactMerge.php`): typed entries (`value_moved`, `row_moved`, `pointer_moved`…) reversed in order, with `undone_at` and `undone_by_user_id`.
- **LifeOS strength formula** (`relationship_metrics.py`): explainable components, plus a recency discount for people with few interactions.

##### 3. Ideas in these repos not in our register

- Cognee's `time_varying` vs `fixed` attribute kind, which decides whether a newer value supersedes or both sides conflict.
- Graphiti's entropy gate that sends short or low-information names to the LLM instead of fuzzy matching.
- Graphiti "sagas" (ordered episode chains with their own summary) and an `episode_mentions` reranker.
- Cognee feedback weights and a "truth subspace" ranking boost (`memify_pipelines/apply_feedback_weights.py`, `retrieval/hybrid/truth.py`).
- Cognee provenance-driven deletion: removing a source removes what only it supported.
- LifeOS context-scoped link overrides (name plus folder or source pins a person).
- GraphRAG DRIFT search (community primer, then local follow-ups).

##### 4. Repos examined

- **Read in code:** graphiti (Apache-2.0), cognee (Apache-2.0), mem0 (Apache-2.0), graphrag (MIT), twenty (AGPL-3.0 with commercial-licensed files), monica (AGPL-3.0), LifeOS (GPL-3.0).
- **Skimmed:** R2R (MIT, hybrid search only), dbmcco/relationship-substrate (MIT, LLM-proposed strength, function names only).
- **Not read:** letta (Apache-2.0).

##### 5. Not checked

- **Letta memory blocks:** the tree and contents API returned 404, so nothing was read.
- **Search coverage:** GitHub repo search hit its rate limit after about 30 queries, and web search was not used. Email-to-knowledge-graph and bitemporal Postgres searches returned only repos with 0–2 stars, none read. The NOT FOUND rows for d, h and j therefore rest on the eight repos above.
- **Twenty:** the timeline module and any relationship scoring were not read (tree truncated).
- **Bodies not read:** GraphRAG and Cognee incremental-update function bodies, Cognee's merge task, and Graphiti's community-building body.
- **Unread search hits:** `junjamrk/kipo` (`crates/kp-model/src/fact.rs`) and several small repos matched `valid_from` + `recorded_at` + `superseded_by` or `source_authority`; they are candidates for a and d.

---

## 4. Document intelligence

Research complete: 7 repos read in code via `gh api` (nothing cloned or executed). Of the 11 feature IDs, 1 FOUND, 9 PARTIAL, 1 NOT FOUND; the separate expiry-tracking ask is FOUND.

Repo keys (stars; last push):
- **PNGX** = `paperless-ngx/paperless-ngx` (49.1k; 2026-12-11)
- **PAI** = `clusterzx/paperless-ai` (6.2k; 12-10)
- **PGPT** = `icereed/paperless-gpt` (2.9k; 12-07)
- **IDP** = `aws-solutions-library-samples/accelerated-intelligent-document-processing-on-aws` (330; 12-11)
- **DOC** = `docling-project/docling` (71.8k; 12-10)
- **UNS** = `Unstructured-IO/unstructured` (15.8k; 12-11)
- **I2D** = `invoice-x/invoice2data` (2.3k; 12-10)

#### 1. Verdicts

| Feature | Verdict | Repo | File path | How it works |
|---|---|---|---|---|
| F-004 attachment pipeline | PARTIAL | PNGX | `src/paperless_mail/mail.py`, `src/documents/consumer.py` | Sniffs each attachment's MIME from bytes, sanitises the filename, queues a consume task with rule overrides, then dedups, parses, matches and runs workflows. No entity linking or fact extraction. |
| F-008 hash cache | PARTIAL | PNGX; DOC | `src/documents/classifier.py`; `docling/utils/pipeline_cache.py` | PNGX caches vectorised text under sha256(content) + format version + language + vectorizer hash (5 min TTL). DOC hashes pipeline options. No LLM-result cache keyed on prompt and model seen. |
| F-017 typed documents | FOUND | IDP; PNGX | `idp_common/config/schema_constants.py`; `src/documents/models.py`, `src/documents/workflows/ai.py` | IDP: each class is a JSON Schema with `x-aws-idp-*` keys. PNGX: `DocumentType` plus 10 custom-field data types, and `create_missing` adds unknown types from AI suggestions. |
| F-018 versions | PARTIAL | PNGX | `src/documents/versioning.py`, `consumer.py` | `root_document` + `version_index` + `version_label`, with effective content taken from the newest version. No fact-to-version provenance. |
| F-152 cascade | PARTIAL | IDP; PNGX | `idp_common/classification/service.py`, `class_confidence.py`; `src/documents/matching.py`, `classifier.py`, `src/paperless_ai/ai_classifier.py` | IDP: filename regex, then page-content regex, then LLM limited by `maxPagesForClassification`, returning ranked candidates with probabilities. PNGX: rules, then MLP that returns None below a probability threshold, then LLM on the first 4,000 chars. No hash- or sender-first step. |
| F-153 taxonomy | PARTIAL | IDP | `idp_common/discovery/classes_discovery.py`, `multi_document_discovery.py`, `config/revisions.py` | Embed, cluster, generate class schemas, merge into config; immutable numbered config revisions; `x-aws-idp-examples` and per-class confidence threshold keys. No negative examples or aliases seen. |
| F-154 recipes + validation | PARTIAL | IDP; I2D; PGPT | `idp_common/extraction/validation.py`; `src/invoice2data/extract/invoice_template.py`, `validators.py`; `normalize_monetary.go` | IDP validates output against the class schema. I2D: per-issuer YAML templates, `required_fields`, IBAN mod-97. PGPT disambiguates US/EU number formats. No line-sum arithmetic check seen. |
| F-155 safe handling | PARTIAL | DOC; UNS; PNGX | `docling/backend/utils/archive_limits.py`, `datamodel/document.py`; `unstructured/file_utils/filetype.py`; `paperless_mail/mail.py` | Decompression caps, max file size and page limits; a four-strategy type-detection chain; magic-byte MIME check. No quarantine, no-network workers or macro stripping seen. |
| F-094 folder recipes | PARTIAL | PNGX; PAI | `src/paperless_mail/models.py` (`MailRule`), `src/documents/models.py` (`Workflow*`); `src/server/processing/promptRules.ts` | Mail folder + filters assign type, correspondent and tags, then act on the mail. PAI: first matching rule picks the prompt, model and settings. No payment-task step. |
| F-115 self-proposed improvements | PARTIAL | IDP | `idp_common/discovery/` | Proposes new classes and schemas from clusters of unlabelled documents. Nothing proposes normalising existing records. |
| F-145 versioned replay | NOT FOUND | — | — | Nearest pieces: PNGX `FORMAT_VERSION` forces a retrain; PGPT `ocr_runs.go` stores run options for re-runs. No shadow-compare-promote. |
| Expiry tracking | FOUND | PAI | `src/server/calendar/scanner.ts`, `calendar/ics.ts` | A dates-only LLM pass over the archive for due, deadline, expiry and renewal dates, stored per document; iCal export exists by filename only. |

#### 2. Structure worth copying

- **Automatic type decision** (PNGX `matching.py`, `classifier.py`): each type carries its own algorithm (any, all, literal, regex, fuzzy at 90, auto). Auto uses a bigram CountVectorizer plus MLP, with -1 as the "no type" label and a probability cutoff. Retraining is skipped when a sha256 over the labels is unchanged.
- **Mail rule to document** (PNGX `mail.py`): rules run in order, with one task group per message so the mail action and the `ProcessedMail` row (folder, uid, uid_validity) land together.
- **Bounded packet** (PNGX `paperless_ai/ai_classifier.py`, `taxonomy.py`): first 4,000 chars plus filename, plus at most 5 candidates per field (10 tags) taken from 15 nearest-neighbour documents.
- **Top-k instead of self-reported confidence** (IDP `class_confidence.py`): ranked candidate classes with probabilities, checked against the closed class list.
- **Checksum dedup** (PNGX `consumer.py` `pre_check_duplicate`): sha256 checked against both original and archive checksums, including trash.
- **Review queue** (PGPT `pending_reviews.go`): suggestions are held as JSON and the trigger tag is swapped so the document is processed once.

#### 3. Ideas in these repos not in our register

Each was checked by keyword grep of the register, not a full read.
- **Zone OCR templates**: fields read from drawn regions of a known layout (PNGX `zone_ocr.py`, `OcrTemplate`).
- **Per-page OCR routing**: skip pages with a good text layer, using measured garbled-share and image-coverage signals (PGPT `page_routing.go`).
- **Validation errors as repair instructions** fed back to the model (IDP `ValidationReport.agent_feedback`).
- **Candidate taxonomy from similar documents**, with a full-text fallback when there are no embeddings.
- **Checksum-validated identifiers** (IBAN mod-97) to disambiguate regex captures (I2D).
- **Decompression-bomb limits** for ZIP-based office files (DOC).
- **Prompt hash history**: tells customised prompts from stale defaults (PGPT `default_prompt_history.go`).
- **Token-budget truncation** with one retry on cut-off output (PAI `prompt.ts`, `analyzer.ts`).

#### 4. Repos and licenses

- **Read in code:** PNGX (**GPL-3.0 — copyleft, do not copy code**), PAI (MIT), PGPT (MIT), IDP (MIT-0), I2D (MIT).
- **Outlined only (grep of key files):** DOC (MIT), UNS (Apache-2.0).
- **Metadata only:** `katanaml/sparrow` (**GPL-3.0**), `google/langextract`, `shcherbak-ai/contextgem`, `analytiq-hub/doc-router` (all Apache-2.0), `Azure-Samples/ARGUS` (MIT).

#### 5. Not checked

- **Repo search:** `gh search repos` hit its rate limit after 4 queries. Long queries returned 0 results, and the short ones returned only repos with 0–2 stars. The extra projects were chosen from prior knowledge, so the search denominator is effectively UNKNOWN.
- **Web search:** not used.
- **IDP:** the Z3 `rule_validation` engine, `evaluation/`, `review_queues/`, the escalation-model code path and `embeddings_labeler.py` were not read. The arithmetic and F-145 verdicts could change.
- **PNGX:** workflow action execution, storage-path templating (`templating/filepath.py`) and `document_fuzzy_match.py` are listed in the tree but not read.
- **PAI:** `workflows/actions.ts` and `similarAi.ts` were not read.
- **DOC / UNS:** only outlined, and `gh search code` was not run.
- **Register:** only the 11 focus rows were read in full.

---

## 5. Rules, workflow and model routing

#### 1. Prior-art table

Only repos whose code I read get FOUND or ANALOGUE. NOT FOUND means "not in the repos examined", not "proven original".

| Idea | Verdict | Repo (stars, last push) | File path | How it works |
|---|---|---|---|---|
| a. Reply-expected tracking (F-051, sent-mail half) | FOUND | Foundry376/Mailspring (18.1k, 2026-12-10) | `app/internal_packages/send-reminders/lib/send-reminders-store.ts` | Thread stores `{expiration, lastReplyTimestamp}`; a new message clears it, expiry with no reply resurfaces the thread. |
| a. LLM commitment extraction, 0–N obligations, "promised X by Tuesday" (F-050, F-051) | NOT FOUND | — | — | Six repo searches and two code searches returned only 0–1-star projects, none read. |
| b. Event-based snooze (F-059) | ANALOGUE | chatwoot/chatwoot (41.3k, 2026-12-11) | `app/models/message.rb` (`reopen_conversation`), `app/jobs/conversations/reopen_snoozed_conversations_job.rb` | Any incoming message reopens a snoozed conversation; a sweep job reopens those whose `snoozed_until` has passed. |
| b. Event-or-fallback-date wait, durable (F-059) | ANALOGUE | temporalio/samples-python (382, 2026-12-10) | `sleep_for_days/workflows.py` | Races `workflow.sleep(30 days)` against `wait_condition` set by a signal, first to complete wins. |
| c. Attention policy separate from classification (F-061) | PARTIAL (email) | langchain-ai/executive-ai-assistant (2.2k, archived, 2026-07-27) | `eaia/main/triage.py`, `eaia/schemas.py` | One LLM call returns `no / email / notify / question` plus a `logic` string; "if unsure, notify". No numeric axes. |
| c. Separate importance/urgency/actionability scores (F-060) | NOT FOUND | — | — | — |
| c. DND with VIP bypass (F-159) | ANALOGUE | aosp-mirror/platform_frameworks_base (10.8k, archived, 2025-11-12) | `services/core/java/com/android/server/notification/ZenModeFiltering.java` | `shouldIntercept` lets critical records through first, then checks per-category allow flags, sender audience and repeat callers, logging each reason. |
| d. Precedence (F-073) | PARTIAL | rspamd/rspamd (2.6k, 2026-12-10) | `src/libmime/scan_result.h`, `conf/actions.conf` | Passthrough results carry LOW/NORMAL/HIGH/CRITICAL priority that overrides score; config layers merge by numeric priority. No full ladder. |
| d. Temporary rules, by date (F-074) | ANALOGUE | prometheus/alertmanager (8.7k, 2026-12-10) | `silence/silence.go` | A silence has `StartsAt/EndsAt/CreatedBy/Comment`; `Expire` sets `EndsAt=now` and it is kept for a retention window. |
| d. Temporary rules, by event (F-074) | NOT FOUND | — | — | Sieve `currentdate` (`dovecot/pigeonhole`, `src/lib-sieve/plugins/date/ext-date.c`) covers date only. |
| d. WHEN/THEN/EXCEPT rules (F-075) | NOT FOUND | — | — | Chatwoot and Zammad store condition/action hashes; no plain-English rendering layer was read. |
| d. "Why?" from actual signals (F-076) | FOUND (mail filter) | rspamd/rspamd | `src/libmime/scan_result.h` | Each verdict is the sum of named `rspamd_symbol_result` scores, so the explanation is the decision's own inputs. |
| d. Rule trace (F-171) | ANALOGUE | home-assistant/core (92.8k, 2026-12-11) | `homeassistant/components/trace/models.py`, `automation/trace.py` | Per-run trace stores config, trigger description, per-step elements, error and context in size-limited buckets, including a `not_triggered` bucket. |
| d. Decision log (F-171) | ANALOGUE | open-policy-agent/opa (12.6k, 2026-12-10) | `v1/plugins/logs/plugin.go` (`EventV1`), `mask.go` | Every decision logs `decision_id`, bundle revisions, input, result, `erased`/`masked` fields and metrics. |
| d. Simulate before activation (F-077) | FOUND (email, single message) | dovecot/pigeonhole (103, 2026-11-14) | `src/sieve-tools/sieve-test.c` | Runs a script against a message and prints the actions without executing unless `-e`; `-t` writes a runtime trace. Not a 90-day replay. |
| d. Dry run (F-077/F-078) | ANALOGUE | huginn/huginn (50.8k, 2026-12-11) | `app/concerns/dry_runnable.rb` | A prepended wrapper sets the agent `readonly!`, turns `save` into validate-only, and captures log, events and memory. |
| d. Shadow mode (F-078), modes (F-187) | ANALOGUE | open-policy-agent/gatekeeper (4.3k, 2026-12-09) | `pkg/util/enforcement_action.go` | Each constraint carries `deny / dryrun / warn / scoped`, with scoped actions set per enforcement point. |
| d. Confidence × consequence gate (F-079) | PARTIAL | rspamd/rspamd | `conf/actions.conf` | Score thresholds map to greylist 4 / add_header 6 / reject 15: one axis only, no consequence dimension. |
| d. Quarantine, delayed delete (F-080) | FOUND (email) | mailcow/mailcow-dockerized (13.9k, 2026-12-10) | `data/web/inc/functions.quarantine.inc.php` | Quarantined mail can be released or learned as ham; settings hold `max_age`, `max_score` and a retention size. |
| d. Actor attribution (F-170) | ANALOGUE | chatwoot/chatwoot | `app/listeners/automation_rule_listener.rb` | `performed_by_automation?` drops events whose `performed_by` is an `AutomationRule`, plus auto-reply messages. |
| e. Rule proposed from repeated behaviour (F-071) | ANALOGUE | actualbudget/actual (30.8k, 2026-12-10) | `packages/loot-core/src/server/transactions/transaction-rules.ts` (`updateCategoryRules`) | If 3 of a payee's last 5 transactions share a category, it inserts or updates a payee→category rule. It skips the "proposed" rung. |
| e. Keep watching / once-learn-always-until (F-071, F-072) | NOT FOUND | — | — | The archived executive assistant rewrites prompts from feedback (`eaia/reflection_graphs.py`), not rules. |
| f. Budgets, breakers, cache key (F-047, F-179, F-008) | ANALOGUE | BerriAI/litellm (64.9k, 2026-12-11) | `litellm/router_strategy/budget_limiter.py`, `router_utils/cooldown_handlers.py`, `caching/caching.py` | Over-budget deployments are filtered out before routing; failures trigger cooldown; cache key is SHA-256 of request fragments plus namespace. |
| f. Cheapest-sufficient tiering (F-044) | ANALOGUE | BerriAI/litellm | `litellm/router_strategy/complexity_router/config.py` | Deterministic keyword rules override an LLM classifier that picks among five complexity tiers. |
| f. Benchmark-set thresholds (F-046) | ANALOGUE | lm-sys/RouteLLM (5.8k, 2024-08-10) | `routellm/controller.py`, `calibrate_threshold.py` | Router scores the prompt and picks strong or weak model at a threshold calibrated as a quantile of a labelled dataset. |
| f. Task registry (F-177) | NOT FOUND | — | — | Portkey's `src/services/conditionalRouter.ts` routes on metadata; nothing declares a task once. |
| g. Per-client cursor change feed (F-048) | FOUND (email) | stalwartlabs/stalwart (16.9k, 2026-12-07) | `crates/jmap/src/changes/get.rs` | `since_state` in, `new_state` + `has_more_changes` out, capped by `max_changes`, with `cannotCalculateChanges` as the reset signal. |
| g. Signed webhooks, thin payload (F-048) | ANALOGUE | standard-webhooks/standard-webhooks (1.8k, 2026-12-04) | `libraries/python/standardwebhooks/webhooks.py`, `spec/standard-webhooks.md` | HMAC-SHA256 over `id.timestamp.payload`, 5-minute tolerance, multiple signatures for rotation. |
| g. MCP resource subscriptions | ANALOGUE | modelcontextprotocol/typescript-sdk (13.9k, 2026-12-08) | `examples/resources/server.ts` | Server declares `resources: {subscribe: true}`; the application tracks subscribed URIs per connection. |
| h. Global safe mode (F-188) | NOT FOUND | — | — | Not searched beyond the repos above. |

#### 2. Structure worth copying

- **Durable wait table:** Chatwoot's `app/models/automation_rule_pending_execution.rb` has `due_at`, a unique `episode_key`, and a `processing` vs `executing` split, so a crash mid-action is never replayed. It fits F-051/F-059 before Temporal.
- **Re-check at fire time:** the same Chatwoot delayed rules record a pending execution, then re-evaluate conditions when due (`automation_rule_listener.rb`).
- **Per-point enforcement:** Gatekeeper's `scopedEnforcementAction` (`pkg/util/enforcement_action.go`) sets a different mode per enforcement point, which maps to F-187 "per source and capability".
- **Trace of non-events:** Home Assistant's `not_triggered` bucket (`homeassistant/components/trace/models.py`) answers "why didn't the rule fire".
- **Masked decision log:** OPA records which fields were erased or masked in each entry (`v1/plugins/logs/mask.go`), matching the "restricted view" in F-171.
- **Versioned cache prefixes:** Helicone's `worker/src/lib/util/cache/cacheKeys.ts` bumps a prefix to abandon stale entries, which is simpler than invalidation for F-008.

#### 3. Ideas in these repos not in our register

- A due window: Chatwoot never fires rows more than 3 days late, which bounds replay after downtime.
- Learning guards: rspamd's `lualib/lua_bayes_learn.lua` has pluggable `can_learn` / `autolearn` guards and spam/ham balance keys, so learning cannot skew to one class.
- Selective vs always execution: Zammad triggers (`app/models/trigger.rb`) can fire only when the matching condition changed, and time-based ones take a daily lock per ticket.
- Repeat-caller bypass: Android DND lets a second attempt from the same sender through.
- Zero-downtime secret rotation via a space-separated signature list (Standard Webhooks).
- A prompt-injection line in the router rubric: LiteLLM treats tier requests inside the prompt as content, not commands.

#### 4. Repos examined

- **Code read:**
  - MIT: huginn, actual, promptfoo, Portkey gateway, temporalio/samples-python, executive-ai-assistant.
  - Apache-2.0: opa, gatekeeper, home-assistant/core, alertmanager, RouteLLM, Helicone, standard-webhooks.
  - AGPL-3.0: zammad.
  - GPL-3.0: Mailspring, mailcow.
  - GitHub reports no standard licence (check before copying): chatwoot, rspamd, litellm, pigeonhole, MCP typescript-sdk, AOSP mirror, stalwart.
- **Skimmed (metadata or file list only):** freescout (AGPL-3.0), Unleash (AGPL-3.0), paperless-ngx (GPL-3.0), temporalio/samples-typescript, modelcontextprotocol spec repo, Mail-0/Zero (MIT), langchain-ai/agent-inbox (MIT).

#### 5. What I could not check

- Web search was not used; discovery relied on `gh search`, which returned almost nothing for idea (a), so the commitment-extraction NOT FOUND is weak.
- Chatwoot's file tree was truncated, so its condition and action services were listed but not read.
- Zammad's loop protection was not located, and its trigger precedence was seen only as alphabetical ordering.
- Portkey's circuit breaker was seen only as an `isOpen` filter and a `cb_config` field; the breaker logic was not read.
- LiteLLM's cooldown thresholds and cache-key fragment list were seen by name only.
- No per-task eval code was read in promptfoo (cache only), so F-046 rests on RouteLLM alone.
- rspamd per-user learning and the Sieve `-t` trace output format were not read.

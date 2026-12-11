# Source 4, sections 3–15: full text

**Status:** research record, not a specification or an approved plan. Captured 2026-12-10.

**What this is:** sections 3 to 15 of research source S4 ("Invisible Intelligence, Email Brain & Knowledge Core: full handoff"), reproduced in full so that its tables are not lost to summarising: the trigger inventory (3.3), provider mechanisms (3.4), event names (3.5–3.6), object model (4.2), document taxonomy seed (5.3), task-to-model matrix (6.2), hardware notes (6.3), the 90 numbered requirements (7), the tool inventory (8.2), the page map and components (9), security rules (12), metrics and acceptance scenarios (13), the delivery sequence (14) and the eight deliverables it asks for (15).

**How it relates to the register:** [FEATURE_IDEAS.md](FEATURE_IDEAS.md) is the one-row-per-idea index and holds the phase recommendations; this file is the detail behind rows tagged `S4`. Where the two differ, this file is what the source said and the register is how it was sorted.

**Edits made:** tab-separated tables converted to Markdown tables; headings marked up; example names replaced with fictional ones ("Harbor" for the example deal). Nothing else was changed. Sections 0–2 (instructions and a snapshot of repository status) and 16 (reference index) are omitted; the unedited original is kept outside git with SHA-256 `647012b12b7dd174bd9b707632ac6705b2374504b910c0ff1dddc8b587a1ac81`.

**Standing caution from the source itself:** it assumes file handling migrates into MasterBrain. The owner's later direction is that the file system stays separate and is read through its API; see [mail and files plan](15_MAIL_AND_FILES_PLAN.md).

---

## 3. Where the intelligence is activated — the most important new design

### 3.1 Three distinct mechanisms

1. Ingestion / event activation: connectors notice that something has changed and wake MasterBrain. This is the normal always-on path; no human chat or model call is required to receive an event.
2. Query activation: Grok, Claude, ChatGPT, the HTML workspace, or a normal program asks the Brain API for facts, summaries, changes or evidence. Most such calls should be answered directly by database and retrieval operations.
3. Command activation: a user, approved automation, folder mapping or scoped client requests an operation. A policy broker validates it and may create an action proposal or authorized effect. An incoming email cannot grant authority to act.
MCP is primarily an AI tool/access interface. It is not the universal ingestion bus and does not itself guarantee a bot is awake, connected or scheduled. REST is the conventional programmatic access interface. A persistent worker, authenticated provider notification, polling scheduler, durable job queue and an event/outbox mechanism make the system proactive. Optional MCP resource notifications are a convenience for connected supporting clients, not a replacement for durable delivery.

### 3.2 Architecture

```
AUTHORIZED SOURCES                    USER / CLIENT INPUT
Fastmail / Gmail / Graph / IMAP       Mail moves / flags / drafts / corrections
FileOS / files / calendar / tasks     HTML commands / REST / MCP requests
               |                                  |
               +----- durable intake / events -----+
                               |
                Source adapters + DataCore
          identity, cursor, evidence, hash, parse, index
                               |
                     KnowledgeCore services
       entities / facts / documents / projects / workflow state
                 ^             |                |
                 |      task/model router       |
                 |     rules -> local -> remote |
                 |      candidate proposals     |
                 +---- review / corrections ----+
                               |
                   Brain API + policy/effect broker
                scoped reads, previews, approved actions
                               |
             HTML/chat | REST clients | MCP tools | digests
                               |
            scoped change feed / outbox / authorized notifications
```

### 3.3 Trigger inventory

| Trigger | What wakes up | Typical work | Default AI usage |
|---|---|---|---|
| New incoming mail | Email sync worker | Fetch delta, preserve MIME, parse, classify, associate, extract candidates | Rules first; small local model if necessary |
| New outgoing mail | Same sync path | Update conversation, detect promises and expected replies, compare drafts | Local/structured if needed |
| Provider update, move, label, archive, read flag | Sync/feedback worker | Reconcile current placement, distinguish user vs system changes, record learning evidence | Usually none |
| Reply received | Thread/commitment service | Check whether expected reply or actual promised outcome arrived; update state | Rules + semantic candidate if ambiguous |
| New/changed file | FileOS adapter | Stable identity/hash, extraction, classification, project link, version candidate | Parser then local model |
| Attachment becomes available | DataCore worker | Isolated extraction/OCR; link parent; index; classify; extract | Conditional; not all attachments require LLM |
| User drags into configured Brain Folder | Policy/command service | Classify, propose action, remember, waiting, file, research, etc., per explicit folder semantics | Depends on verb |
| User reverses/corrects | Feedback service | Correction event, undo, preference evidence, dossier/index invalidation | None initially |
| User edits/sends/rejects draft | Draft feedback | Record authorized edit delta and communication preference evidence | Local inference or offline analysis if justified |
| User creates/edits rule in HTML | Rule service | Compile, validate, preview, approve, version | LLM may translate plain English into a candidate only |
| User asks a question | Brain API | Resolve entity, retrieve compact facts and evidence; optional synthesis | None for exact facts; selected model for synthesis |
| External bot submits information | Authenticated API intake | Stage source-backed artifact/claim or research result; dedupe and review | Validate first; candidate extraction if required |
| External bot requests action | Brain API command surface | Preview and policy check; require correct scope/approval | Model cannot grant permission |
| Deadline/time reached | Durable timer | Resurface, reminder, check expected event, draft follow-up | Usually none; model if follow-up needs composition |
| Fact/event changes | Dependency reducer | Recalculate affected dossier, obligations, views; trigger event snooze | Rules + bounded summarizer |
| Scheduled daily job | Review service | Today brief, action list, unresolved exceptions, freshness | Mostly database; optional compact prose synthesis |
| Scheduled weekly job | Discovery service | Patterns, potential rules/entities/types/schema proposals, improvement ideas | Statistical/rule discovery then local/remote review selectively |
| Historical backfill | Low-priority batch | Parse/index old corpus, baseline entities, topics, candidates, relationship history | Local first; remote batch only if permitted |
| Reconciliation / watchdog | Scheduler | Renew subscriptions, repair cursors, recover missed jobs, check stale coverage | None |
| Model/parser/schema version change | Authorized replay workflow | Reprocess affected artifacts in shadow; compare and promote only after gates | Bounded and explicitly approved |
| New contact/company or enrichment refresh | Contacts/relationship service | Resolve identity, aliases, organization, changes, dossier candidates | Local/approved research calls |
| Calendar/task change (future) | Source adapter | Update events, obligations, meetings, project context | Rules first |

### 3.4 Provider mechanisms and reliability

Use the existing provider contracts and enroll only after approval. Fastmail: JMAP incremental state changes, EventSource/push where supported, scheduled fallback. Gmail: watch via Pub/Sub, history.list from stored cursor, renewal and reconciliation. Microsoft Graph: folder-scoped delta queries, authenticated change notifications where approved, immutable IDs and subscription renewal. iCloud/generic IMAP: UID/UIDVALIDITY-aware read sessions, optional IDLE as a wake signal and periodic reconciliation. FileOS: existing scanner/inventory and authorized roots; filesystem watchers or cloud change feeds as hints, reconcile against authoritative inventory.

Notifications are hints, not complete business evidence. Authenticate them, bind tenant/account, persist before acknowledging, coalesce bursts, fetch changes from the provider, handle duplicates/out-of-order events, renew watches, and recover lost/stale cursors. Avoid loops caused by the Brain's own actions. Do not advance a checkpoint past durably unrecorded work. Preserve tombstones/absence semantics and approved retention policy rather than treating a disappearance as automatic delete authority. Sync freshness, extraction coverage and knowledge freshness are separately measured.

### 3.5 Durable event/job envelope (proposed, map to existing tables)

An event has an ID, type, source/tenant/account IDs, stable object and version IDs, observed time, provider/source time where available, actor/origin, content hash, correlation/causation IDs, schema version, idempotency key and authorization/policy context. Store references rather than large mail bodies in queue payloads. The event journal is not necessarily a new service; reuse existing inbox/outbox and job mechanisms.

Illustrative event types: source.change_detected, message.ingested, message.sent_observed, mailbox.membership_changed, file.version_observed, attachment.extracted, document.class_candidate, entity.link_proposed, fact.proposed, fact.reviewed, commitment.changed, user.correction_observed, rule.proposed, rule.activated, dossier.invalidated, deadline.due, discovery.created, action.proposed, action.approved, action.executed, action.failed, action.reversed.

These names are not existing endpoint or event declarations. Do not create an event for every internal line of code. Use meaningful durable transitions. Jobs need leases, bounded retries with backoff, cancellation, dead-letter/exception review, replay idempotency, queue priority, cost limits, per-tenant quotas, correlation IDs, deterministic recovery and version checks. Implement transactional inbox/outbox for durable state changes and externally observable effects. Prefer at-least-once delivery with idempotent consumers over claiming exactly-once external effects.

### 3.6 Should important information be sent out via API or MCP?

Yes, but selectively and by subscription/permission, not every email or full body. MasterBrain should publish typed changes once after validated publication, not broadcast private mail to all model vendors.

Examples: project.material_change, commitment.overdue, document.received, knowledge.conflict_detected, review.required, rule.discovery_created, source.stale.

A GrokBot can poll a scoped /changes-style feed with an independent cursor, receive an explicitly configured authenticated webhook, or run a scheduled query. Reuse the existing independent per-client change-cursor concepts where possible. MCP subscriptions may provide a hint if supported, but a bot must actually be running to receive them. Keep durable cursor replay for offline clients. Require idempotency, signed/authenticated delivery, retries, replay protection, revocation, bounded payloads, destination allowlists and SSRF protection. Minimal notifications contain object ID/type, changed fields or safe summary, severity, timestamp, freshness, and a scoped link to fetch details. Do not include sensitive subject/body in unauthenticated push notifications.

Example: new appraisal for Harbor arrives. The source worker indexes it, local extraction proposes value/effective date, human or policy reviews it, KnowledgeCore records the accepted claim. A validated material change generates a scoped event. GrokBot receives the notice and can call the Brain API for the dossier plus necessary source evidence, then draft an update. Claude and ChatGPT need not see anything unless separately requested or subscribed. Unreviewed claims can produce a review.required notice, not a false fact.verified event.

### 3.7 Activation modes in the HTML menu

Per source and capability, show OFF / SHADOW / REVIEW / AUTOMATIC (within specifically granted policy). Show which adapters are live or synthetic, last sync, backlog, failed jobs, coverage, current policy, allowed model route and next scheduled review. Owner can pause global automation independently of read/sync. Initial product remains read-only; future automatic effects require separate approval and ADR. Enable/disable by account, project, folder, document type, task type and data sensitivity as appropriate; never imply permission from a UI toggle alone.

## 4. DataCore and KnowledgeCore: one persistent system

### 4.1 Ownership boundaries

- Source adapters own provider identity/cursors/fetches and translation of approved effects.
- DataCore owns immutable evidence while retained, MIME/file parse, content hashes, duplicate signals, format detection, OCR, metadata, normalization, chunks, indexes, extraction status, provenance, versioned transforms and shared DB primitives.
- KnowledgeCore owns typed entities, relationships, projects, claims/facts, temporal history, topics, obligations, events, corrections, dossiers, source-aware retrieval and authorized publication. It is not an LLM transcript archive.
- Policy/automation coordinates proposed decisions and approved effects; cannot bypass source or knowledge authorization.
- Brain API owns bounded progressive disclosure, access scopes, freshness/coverage and client-facing contracts. UI, MCP and GrokBot are clients of it, not privileged alternate backends.
Preferred technical baseline from discussion: PostgreSQL canonical relational data; JSONB for controlled evolving metadata; exact/full-text index; optional pgvector after measured need and ADR; existing file/object store for originals; versioned compact dossiers; tenant-scoped indexes and queries. Native PostgreSQL FTS is not BM25. Do not add another vector/graph database without a measured limitation. Keep lexical/exact operation working even if embeddings fail. Reuse Factory-approved shared search, indexing and evaluation components wherever applicable; inspect current versions and duplication before deciding. Do not independently fork another retrieval core.

### 4.2 Comprehensive object model (map to existing schemas)

- Person, contact, aliases, email addresses, phone, role, relationships, employer history.
- Company/organization, domain, aliases, subsidiaries, roles and relationship history.
- Project/deal, property, loan, borrower, lender, investment, fund, portfolio company, account, legal matter, personal topic, trips/reservations, hotel stays, bills/recurring expenses where appropriate.
- Email/message, conversation/thread, mailbox occurrence, source identity, sender, recipients (To/CC/BCC when available), timestamps, attachment occurrence, original raw MIME, source links, cleaned/normalized derivative.
- Document, document type, file version, physical occurrence, content hash, extraction/scan/OCR result, metadata, passage/table/cell references when supported; relationships to project and source evidence.
- Claim/fact, value/unit/currency, entity/attribute, provenance, assertion status, valid time, recorded time, competing/superseding claim, reviewer, confidence/evaluation status.
- Event/decision/milestone, task, request, commitment, owner, assignee, approver, watcher, visibility, due date/time, dependency, completion evidence, external ID.
- Topic, collection, dossier, summary/version, source coverage, linked objects, pending/unknown state.
- Rule, learned preference, observation, discovery, classifier/model evaluation, decision trace, action proposal, approval, execution receipt, undo/quarantine, subscriptions/cursors, audit.
Use stable IDs. Prefer explicit typed relationships over duplicated prose: person WORKS_AT company, person INVOLVED_IN project, project HAS_PROPERTY property, loan SECURED_BY property, document RELATES_TO loan, message SOURCED_FROM account, claim SUPPORTED_BY evidence, event SUPERSEDES event, commitment FULFILLED_BY document. A company, property and project may be related yet not identical. Entity resolution should not automatically merge them because of a nickname.

### 4.3 Entity resolution, relationship and contact intelligence

Resolve exact identifiers first: known email/domain, provider IDs, loan numbers, addresses, company registration identifiers, manually approved aliases. Use fuzzy string/address matching, relationships, shared participants, expected events and semantic retrieval to rank candidates; propose uncertain links/merges for review. Record positive and negative matches, aliases, provenance and undo for merges/splits. A sender domain alone is not proof of identity or trust. Preserve separate personal/business contact domains and authorization. MasterBrain should serve as the authoritative rich contact/dossier layer while existing contact apps can retain basic contact data; approved synchronization needs conflict policy and change history rather than uncontrolled two-way overwrites.

Relationship intelligence uses recency/frequency, direct correspondence, response patterns, shared projects, documents, meetings, introductions, organization membership and explicit user corrections. It supports queries such as who do we know at a lender, who handles insurance, who is the attorney on Harbor, or what changed in a contact's role. Treat strength as an explainable proxy rather than personal worth or verified authority. New sender enrichment, organization changes and contact dossiers may use approved external research; distinguish external claims from verified records. Never trust a scraped email address for an outbound wire or sensitive communication.

### 4.4 Time-aware facts and contradictions

Do not overwrite original facts. Track valid time (when a statement is true), recorded/observed time (when Brain learned it), source assertion date, reviewed state and supersession. A newer email does not automatically trump an executed agreement. Store conflicting claims with source authority and status; proposal or draft amendment is not an executed amendment. Review high-consequence legal/financial changes; distinguish extracted claim, inferred relationship, reviewed fact and verified external state. Preserve original evidence and support as-of and current queries. Corrections must invalidate stale summaries and dependent projections. Support no-memory/temporary handling, retention/exclusion and authorized deletion policies distinct from source ownership.

### 4.5 Project/entity dossiers and incremental understanding

A project dossier is a compact derived view, not a second truth store. It contains current state, key facts, property/loan/investment/capital structure, people/orgs/roles, document inventory and versions, decisions, recent changes, material timeline, open actions, external commitments, upcoming dates, risks/conflicts/unknowns, source references, last processing time and coverage. Similarly person/company/property/loan dossiers can be generated from shared objects. Invalidate/rebuild affected sections on accepted changes. Preserve original source and earlier dossier versions when needed for audit; avoid accumulating lossy summaries of summaries. Dossier must allow drill-down to evidence and display unreviewed candidates separately.

A new message saying “attached is the updated valuation” queries the existing knowledge first: sender affiliations, projects, known property/loan identifiers, open valuation commitments, prior docs, aliases and recent state. This is the fundamental feedback loop: more knowledge makes future understanding faster and cheaper. If ambiguous, create candidate association; do not silently guess a deal.

## 5. Document intelligence — local classification should be a priority

### 5.1 Classification is not parsing, and parsing is not verification

Separate these jobs: safe format detection, evidence preservation, text/layout/table extraction, OCR if needed, document-class classification, entity association, field/claim extraction, validation, review/publication and indexing. A file extension, MIME label or model opinion is not sufficient to authorize a parser or establish a financial fact. Use restricted workers, resource limits, actual content-type checks, no macros/formulas/executable attachments, no network by default, and quarantine unsupported/encrypted/failed files. Existing DataCore isolation and exact-occurrence review gates must remain intact.

### 5.2 Recommended classification cascade

1. Check known hash, occurrence, sender/subject patterns, filename metadata (ordinary filenames as signals only; no filename command syntax), format and deterministic templates. Reuse existing validated extraction on an identical content version if permissions and occurrence provenance allow.
2. Obtain a bounded classification packet: title, first meaningful text sections, headings, representative table headers, attachment context and known entities. Avoid feeding all 87 pages into a model just to decide “appraisal.”
3. Use deterministic template/category rules or a small local classifier: embedding nearest neighbors/linear classifier or a constrained small LLM. Return top candidates, evidence excerpts, abstain if uncertain, taxonomy version and model version.
4. For ambiguous, mixed or novel classes, evaluate more selected sections or an approved stronger local/cloud model; do not force a known class. Some files contain multiple document types or amendments. Route novel patterns into Discoveries.
5. Dispatch the chosen class-specific field extraction recipe. Use deterministic parsing for known identifiers, numeric formats, dates and tables; local structured extraction where useful; escalate only ambiguous clauses or complex documents with allowed disclosure.
6. Validate field types, units, currency, arithmetic, page/row references, source digest, version/currentness, relationship candidates and contradictory claims. Require independent review for financial/legal significance. Store candidates with evidence, not automatic authoritative updates.

### 5.3 Taxonomy seed — not an exhaustive static enum

| Domain | Example classes | Important fields/interpretation candidates |
|---|---|---|
| Lending | Term sheet, commitment letter, loan agreement, promissory note, amendment, guaranty, draw request, payoff, servicing statement, covenant certificate, rate-lock notice, wire confirmation | borrower/lender, loan ID, amount/rate/index/spread, maturity, collateral, conditions, dates, signatories, draft/executed status |
| Property | Appraisal/valuation, rent roll, lease, amendment, estoppel, operating statement, inspection, title report, environmental report, purchase agreement, escrow/closing statement, property-management report, permit, utility notice | property/address, tenant, valuation date/value, rent/term, NOI period, title exceptions, milestones, governing entity |
| Insurance | Binder, certificate, policy, endorsement, renewal notice, invoice, claim | insured, carrier, policy no., coverage limits, effective/expiration, property, exclusions/endorsements |
| Financial/accounting | Invoice, receipt, bank/credit card statement, tax return/notice, financial statement, balance sheet, income statement, investment statement, capital call, distribution, K-1 | counterparty, amount/currency, dates/period, line items, account masked IDs, status, investment entity |
| Legal/business | Contract, NDA, engagement letter, corporate formation/filing, shareholder agreement, resolution, notice, correspondence, signed amendment | parties, effective date, obligations, governing terms, execution evidence |
| Personal/travel | Confirmation, itinerary, booking change/cancellation, ticket, hotel receipt, utility bill, subscription notice | provider, traveler, reference, dates, location, status, amount |
| Other | Marketing, newsletter, presentation, project correspondence, image, generic spreadsheet, unknown/mixed | general type and relevant context; no forced extraction |

Taxonomy has hierarchical type/subtype, aliases, accepted examples, negative examples, schema/recipe versions, allowed extractors, validation, evidence requirement, impact and review threshold. User corrects document class once via HTML; repeated corrections can propose a new category or recipe. A weekly discovery may recommend “Borrower Certification” or a new standard attribute. Adding a schema or extraction recipe is a reviewed engineering/configuration change; no model may mutate production database schemas itself.

### 5.4 Attachments and file handling

Classify and extract independently of message-body processing. Maintain parent email link, attachment occurrence identity, hash, format, extraction coverage, original and derivative pointers. Reuse DataCore shared capabilities, not duplicate an Email parser. Detect revisions/duplicates, preserve different occurrences and access grants; no automatic delete because content matches. Propose correct project/filename/destination from existing file conventions; preserve file versions and collision handling. File actions must pass FOS migration and policy gates. Use exact page/paragraph/table/row/cell provenance only if the extractor actually supports it; distinguish flattened text from certified spreadsheet/financial values. OCR and malware scan are separate; successful text extraction does not imply safe attachment. Apply approved attachment routing, storage links, size/type thresholds, accounting forwarding, and retention only after action authority exists.

## 6. Model architecture: use multiple providers intelligently

### 6.1 Direct recommendation

Yes, use a local model for routine classification and extraction. Do not immediately have Grok classify every email, Claude verify it, and ChatGPT summarize it. That triples disclosure/cost and makes disagreements harder to control. Divide by task and measured quality, not by provider brand. Begin with deterministic code plus one local baseline and one cloud fallback; benchmark all three cloud providers on identical tasks. Add additional models where they win on cost, accuracy, latency, privacy, context capability or reliability. Claude, Grok and ChatGPT can all also act as external clients of the same Brain API.

There are two distinct roles: (a) internal worker models, selected by MasterBrain for extraction/classification/reasoning; (b) external AI agents, which access Brain data and submit authorized proposals through REST/MCP. A GrokBot need not be the model doing ingestion. Claude organizing the code/requirements is a development role, not runtime permission. A ChatGPT user-facing query can be answered from KnowledgeCore even when OpenAI was not used to build it.

### 6.2 Candidate task-to-model matrix

| Job | First choice | Escalation / comparison | Publication/action constraint |
|---|---|---|---|
| Provider IDs, MIME, dates, hashes, exact identifiers, rules, timers, known template fields, permission checks | Deterministic code | None unless interpretation truly required | Code owns invariants; no model access necessary |
| Document type, newsletter/receipt/CC/FYI category, first-pass priority | Rules/features, local lightweight classifier or small instruct model | Compare local against a fast cloud model from each permitted provider | Abstain unknown; do not hide important mail based on uncertain output |
| Embeddings | Local embedding model, versioned and cached | Benchmark alternative embeddings if quality requires | No provider switching without compatible/rebuilt index |
| Entity extraction/alias suggestions and candidate ranking | Structured search + local small LLM or classical entity matcher | Cloud for ambiguous context only | Human/review policy for consequential merges |
| Needs reply, actionability, obligations, deadlines | Deterministic/thread state + local constrained LLM | Cloud on ambiguous/high-impact text with disclosure permission | Claims remain candidates until publication policy |
| Document field extraction | Parser/templates, local constrained model, targeted evidence | Claude/OpenAI/Grok challenger on long/complex legal or financial clauses, tables/vision as needed | Validate evidence and units; human review of consequential facts |
| Thread-state patch, new facts, recent event summary | Local model with existing compact state | Fast cloud or stronger model for multi-thread contradiction | Versioned projection and source evidence; no summary drift |
| Semantic retrieval reranking | Local cross-encoder or lightweight ranker after hybrid retrieval | Benchmark stronger reranker or LLM only if necessary | Exact matches remain available; enforce tenant scope before ranking |
| Complex cross-source synthesis / deal summary | Structured/dossier-first retrieval; selected capable cloud or local model | Compare OpenAI, Claude, Grok on citation fidelity and cost; user preference may choose final model | Sources/freshness, uncertainty, no invented facts |
| Drafting/style and Draft Check | Local for routine templates; cloud for nuanced writing if permitted | Claude/OpenAI/Grok evaluated on tone, accuracy and unanswered questions | Draft-only; no auto-send by initial contract |
| Research/enrichment | Explicitly allowed research tool/agent; Grok may be a candidate when approved web/social research is useful | Other providers/tools as appropriate; independent verification | Store external claims and sources separately; never disclose full private context by default |
| Discovery/weekly analysis | SQL/statistics/clustering, local categorizer, compact summary | Stronger cloud model for a few proposed improvements when permitted | Human approval of taxonomy/schema/rules, not self-modifying system |
| High-impact uncertain decision | Human review | Optional independent model adjudication on minimal permitted evidence | Agreement between models does not establish truth or authorize an effect |
| Engineering planning / code review | Claude, ChatGPT, Grok as development collaborators under Factory | Independent review as needed | Separate credentials, no runtime secret access, existing PR/ADR/CI rules |

Suggested starting roles, explicitly hypotheses: local handles volume and privacy; a single evaluated fast cloud model is the normal escalation; Claude may be a challenger for nuanced long-form analysis and drafting; OpenAI for structured extraction/synthesis/tool use; Grok for the user's existing bot and authorized research/synthesis. These are not empirically proven task winners and must not be hard-coded. Use benchmarks on representative MasterBrain data. Do not force a three-agent debate on ordinary messages. For a small high-impact subset, a second independent model can flag inconsistencies; final decisions remain evidence/policy/human based.

### 6.3 Local options and hardware

Reuse existing Ollama adapter as candidate-only starting point; benchmark a supported local-only Ollama or llama.cpp configuration, not both unless a measured need. On the user's Mac mini (exact memory/compute capacity must be confirmed), begin with a quantized small instruct model around 3–8B parameters as a test range, plus a compact embedding model, and a conventional classifier when sufficient. Evaluate multilingual needs, latency, throughput, memory pressure, thermals/energy, structured-output reliability, context size and confidentiality. Larger local models are optional if memory and measured quality justify them; do not assume local inference is free or fast. No specific model version is mandated. Evaluate current Qwen, Gemma, Mistral, Phi or other suitable commercially usable families with exact model/weight licenses, pinned versions and held-out testing. Local document OCR/layout parsers are separate from local LLMs.

Local-only must be enforced: loopback alone is insufficient if runtime can proxy cloud models. Disable cloud features, restrict outbound network, bind privately, pin allowed local models and verify egress behavior. No model process gets source credentials, unrestricted filesystem, email send/delete tools, arbitrary SQL or internet access. Use dedicated worker identity, timeouts, max input/output, schema constraints and finite retry. If Mac mini is offline, queue or use deterministic fallback; remote fallback only when explicitly allowed. Initial release still honors repository gate ordering.

### 6.4 Provider keys: yes, multiple keys are reasonable

Maintain separate provider API credentials for OpenAI, Anthropic and Grok/xAI provider API, plus optional internal local inference service credentials. Consumer ChatGPT/Claude/Grok subscriptions are not assumed to provide API credit or runtime credentials. API billing, limits, model availability and retention terms differ; verify at deployment. Do not automate consumer websites or share login cookies as a substitute for supported APIs.

Separate credential categories:

- Mail/file source credentials: provider OAuth tokens / app identity, read-only scopes initially; never send to model providers.
- Model-provider credentials: project/environment-specific API keys in secrets manager; model gateway only, separate dev/test/prod, least privilege where supported, rotation/revocation, spend caps, never in browser/repo/prompts/logs.
- Brain client credentials: distinct per GrokBot, Claude integration, ChatGPT integration or other app; user/tenant/resource-scoped auth, expiration, revocation and audit. These authorize the Brain API, not the provider APIs or database.
- Internal workload credentials: tenant/purpose-scoped workers, database roles without owner/RLS bypass, encryption-key access where needed. Separate read, review, proposal, approval and execution privileges.
Use Keychain/private secret store for local development or managed secrets/KMS for approved hosted deployment; choose based on existing hosting decisions. Do not scatter keys across workers. Do not export API keys to another agent through MCP. Add operator view for configured/not configured, usage, quota, last error and rotation status without exposing values.

### 6.5 Task registry, gateway and routing policy

Define a typed task registry rather than hard-coded prompts distributed everywhere. Example fields: task_id, schema_version, required input/evidence types, sensitive-data policy, deterministic/local/remote eligibility, allowed provider/model aliases, measured thresholds, max tokens/time/retries, cache policy, budget category, output validation, review/approval policy, prompt version, fallback/abstain, evaluation suite and owner. Existing Pydantic schema and runtime interfaces should be reused. Consider direct provider SDKs behind one internal adapter first; LiteLLM only if multiple providers justify dependency and its exact security/license/telemetry choices are reviewed.

Router flow: check permission and budget -> cache/reuse -> deterministic -> local -> compare calibrated score and consequence -> remote if permitted and useful -> validate output -> candidate/review/approved publication -> log decision. If unavailable, fail safely or defer. Self-reported confidence is not a calibrated probability. Constrained JSON ensures shape, not factual correctness; validate business semantics independently. Model output is untrusted data; no direct action tools in extraction workers. No generic “agent can do anything” permission.

### 6.6 Cost, token and latency strategy

- Process deltas once, not the entire mailbox each time. Deduplicate by authorized content hash plus task/prompt/schema/parser/model versions; record cache provenance. Avoid cross-tenant cache leakage.
- Retrieve known facts and entity IDs before model call. Provide a bounded classification packet, not full documents. Use typed field masks, exact query, top-k, byte/token caps, per-task timeouts, incremental summary patches, and drill-down only when requested.
- Use reusable static prompts and stable schemas for provider prompt caching where supported; caching is not a substitute for permission or minimized disclosure. Treat provider cache/data retention settings as part of security policy.
- Backfill and offline evaluation in lower-priority batches. Use discounted provider batch APIs only where available/approved; no urgent workload should wait for batch processing. Rate-limit local and remote jobs separately.
- Track per-task calls, input/output/cache tokens, actual API spend, latency, queue age, local CPU/GPU memory/energy, failure/abstention, escalation rates and cost per correctly accepted result. Do not optimize raw token count at expense of priority recall or evidence quality.
- Use daily/monthly budgets, per-tenant caps, rate-limit backoff, circuit breakers, manual pause and configurable model priorities. If budget is exhausted, preserve evidence and process deterministic/local tasks, clearly mark pending. Do not silently send to a different unapproved vendor.
Illustration (not pricing forecast): 1,000 messages/day, 70% deterministic, 25% local, 5% remote = 50 remote classifications/day. At 600 input + 150 output tokens each = 30,000 input + 7,500 output tokens/day for that one job, versus 600,000 + 150,000 if all 1,000 use the same remote call. This excludes attachments, query/drafts, embeddings, retries, cache and backfill. Measure actual workload. The aim is to avoid paying to repeatedly interpret obvious items, not impose an arbitrary local percentage before evaluation.

## 7. Comprehensive Email Brain capability inventory

The following features collect all prior SaneBox-inspired, competitive, and original concepts. IDs are suggested handoff identifiers, not existing backlog IDs. Claude should map each to current code/docs/issue or proposed new work. Some features are later-phase or explicitly conditional. Many share one engine rather than needing independent services.

### 7A. Ingestion, recognition, organization and search

| ID | Feature | Required concept |
|---|---|---|
| E01 | Multi-account email | Fastmail/JMAP, Gmail, Graph/Exchange, iCloud/generic IMAP behind adapters; preserve account, alias and domain; cross-account authorized views. |
| E02 | Incremental sync and history | New/changed/deleted signals, sent items, labels/folders, read flags, attachment receipts, cursors, full-resync and historical backfill. |
| E03 | MIME understanding | Decode text/HTML, signatures, quoted history, nested messages, calendar parts, encodings; preserve raw evidence. Avoid external tracker/link fetching. |
| E04 | Metadata/context-first priority | Sender identity, recipient structure, sent history, recency, replies, response speed, communication frequency, domain/list headers, subject, account and project. Behavioral availability differs by provider. |
| E05 | Priority / inbox / later | Keep actionable/important mail visible; move legitimate lower-attention mail to Later only when approved. Conservative handling of uncertain/new/high-impact messages. |
| E06 | News / Reading | Newsletters, bulk informational material, reading queue, optional archive policy. Distinguish transactional and marketing messages from same sender. |
| E07 | CC / FYI | To vs CC, participation, explicit request or name mention; never assume all CC is irrelevant. Allow exceptions. |
| E08 | New Sender / Screener | Identify first-time sender, enrich authorized context, approve/route/reject once or learn. Unknown stays visible by default unless expressly approved screening policy. |
| E09 | Ignore / BlackHole | Sender/pattern suppression, optional unsubscribe only with approved safe workflow, quarantine/undo and no default permanent deletion. Review suggestions. |
| E10 | NotSpam rescue | Read authorized spam candidates; flag probable false positives to review, do not certify safe or bypass provider malware checks. |
| E11 | Alias/recipient routing | Rules based on address/account receiving mail; person/organization/entity identity and sender exceptions. |
| E12 | Message/transaction classification | Separate newsletters, receipts, invoices, shipping, alerts, financial notices, legal, personal, investment, travel, project email, etc. Hierarchical/extendable taxonomy. |
| E13 | Subject/domain/sender filters | Exact/contains/prefix/suffix, regex where safe and justified, sender+subject for automated streams, domain/subdomain rules, aliases, reply/forward exceptions, explicit precedence. |
| E14 | Smart Views / split inbox | Dynamic saved queries: Needs Reply, Waiting on Lenders, Legal+Deadline, Closing This Week, Harbor, family, reading. Multiple simultaneous attributes; views do not have to move email. |
| E15 | Thread State | Live current-state line with unresolved requests, recent changes, next step, owner/deadline and evidence. Not merely a static summary. |
| E16 | Conversation Collections | Group separate threads under matter/project without mutating provider threading. |
| E17 | Smart Bundles | Compress repeated sender/type/project notifications; inspect individual items, exceptions and approved bulk actions; preserve evidence. |
| E18 | Source-linked search and summaries | Exact names/numbers, full-text, semantic, filters, related entities, sources, attachment text; continuously updated summaries where useful. |
| E19 | Email Organize / cleanup | High-density bulk review by folder, sender, domain, type, age and volume; distinguish move once vs train. |
| E20 | Deep Clean | Historical analysis by count, size, sender, date and type; propose archive/review-delete, no irreversible mass action. |
| E21 | Retention/read policy | Folder-specific aging, mark-read, auto-archive/quarantine proposal, retention exceptions/legal holds. Do not equate archive with delete. |

### 7B. Brain Folders and natural control interfaces

A Brain Folder is a configured intelligent object: scope, input/classifier, explicit rules, learned preferences, examples and negatives, action(s), destinations, retention, review policy, thresholds, permission, state and history. Distinguish classification destination, one-time command folder, and review queue; the same UI should explain semantics. A message placed in a training folder may provide feedback; one placed in a command folder may request an operation. Do not execute both implicitly if the owner has not configured that meaning. Require explicit registration/confirmation of new action folders, particularly those with effects; merely creating a folder name is not authorization. Use familiar existing folder/label controls and configurable mappings, not a proliferation of mandatory names.

| ID | Feature | Required concept |
|---|---|---|
| E22 | Brain Folder manager | Create/edit/disable mappings and policies in HTML; define in plain English, preview generated rule and actual effects. |
| E23 | DIY trained folders | User moves examples to a class; classifier learns candidate preferences, negative examples and exceptions. |
| E24 | Folder commands | Remember, Research, To File, Action, Waiting, Draft, Project/Harbor, Bills/Receipts, Review/Review Delete. Preserve the owner's existing assistant folder mappings (Review, Review Delete, Needs Reply, Drafts) where applicable. |
| E25 | Move once / learn / always / never / until | One-time correction, training evidence, persistent rule, negative rule, temporary condition. Explicit semantics and undo. |
| E26 | Folder composability | Classify + mark read + attachment handling + routing + review + retention, all independently authorized. |
| E27 | Native draft approval | Prepare draft in existing Drafts when supported/approved; user edits/sends in existing client. |
| E28 | Email-address commands | Optional BCC/forward to authenticated Brain command address for reminders, tasks, research, remembering, filing or project association. SaneBox date/conditional reminder address is inspiration; no open relay or auth by sender string alone. HTML is default control; avoid cumbersome syntax. |
| E29 | Natural language configuration | “Make a folder that catches insurance certificates, associates them with property and proposes filing.” Model translates to reviewable structured rule; cannot directly enable effects. |
| E30 | No filename commands | Explicit owner rejection. Ordinary file names can be evidence; users should not have to encode instruction syntax into filenames. |

### 7C. Learning, trust, rules and evaluation

| ID | Feature | Required concept |
|---|---|---|
| E31 | Passive learning | Observe user moves/reversals, archive/delete, reply speed, drafts accepted/edited/rejected, snooze, file rename/move, project correction, delegate/done. Weight explicit corrections; implicit signals are noisy. |
| E32 | Actor attribution | Separate user actions from provider rules, other assistants, bulk cleanup and Brain's own effects. Prevent self-training feedback loops. |
| E33 | Learning progression | Observation -> learned preference -> proposed rule -> explicit approved rule; confidence/age/evidence, scope and expiration. |
| E34 | Proposed rules | Repeated patterns generate evidence-backed review cards, not constant prompts. Approve, modify, ignore, keep watching, simulate, reject. |
| E35 | Rule types | Sender, subject, domain, alias, message type, person/company/project/loan/property/account, time window, relationship, event and composite conditions. Human-readable When/Then/Except/Source. |
| E36 | Rule precedence | Hard safety and authorization -> explicit user policy (incl. temporary and project/sender policies with explicit priority/conflict resolution) -> learned preference -> AI candidate -> conservative fallback. Exact precedence is an ADR/tested policy, not assumed across all cases. |
| E37 | Temporary rules | VIP/project priority until closing, vacation routing, hold newsletters, expire automatically; define event-based expiry and safe fallback. |
| E38 | Why? | Actual reasons/evidence, confidence level, rule/version, context, corrective controls. No fabricated explanations. |
| E39 | Rule trace/debug | Detailed rule candidates, matches, conflicts, model version/input refs, validation, decisions, downstream effects and actor. Restricted admin view; no raw secrets/content in general logs. |
| E40 | Confidence × consequence | Calibrated by task, class, provider and impact; low confidence abstains; high consequence requires authorization/review even at high score. |
| E41 | Historical simulation | Dry run on authorized historical evidence, show predicted matches, examples, uncertain cases and effects; accuracy only if labeled truth exists. |
| E42 | Shadow mode | Evaluate prospective decisions without effects; compare actual user decisions, track coverage and disagreements; gated activation and rollback. |
| E43 | Audit/undo/quarantine | Stable decision and action receipts, undo when feasible, delayed destructive actions, legal holds, stop button; external disclosure/sending cannot truly be undone. |
| E44 | Model/Rule learning safety | No unreviewed self-modifying code/schema or permission expansion; versioned rollback, negative examples, correction history, avoid automatic broadening. |

### 7D. Attention and workflow intelligence

| ID | Feature | Required concept |
|---|---|---|
| E45 | Separate state dimensions | Classification/type, importance, urgency, actionability, trust, interruption, location, review, and work state are separate. A message can be priority + waiting + Harbor at once. |
| E46 | Attention policy | Interrupt Now, Visible Silent, Daily Review, Weekly Review, Reference Only. Keep critical deadline/fraud candidates visible; approved preferences and quiet hours. |
| E47 | Do Not Disturb | One-time/recurring schedules, VIP/entity/project exceptions, defer notifications rather than halt ingestion. Optional auto-response requires separately approved effect. Native client notifications may require provider/client-specific support; do not promise global control. |
| E48 | Action / Needs Reply | Detect actual requests rather than every incoming message; distinguish FYI, receipts, thanks. High recall for important actions. |
| E49 | Waiting / NoReplies | Detect outgoing messages expecting reply, configurable waiting window, multiple recipients and partial replies; distinguish no response vs no promised outcome. |
| E50 | Commitment extraction | 0–N obligations per email, different owners and due dates, promises, dependencies, source evidence and status. |
| E51 | Missing event detection | “I'll send revised lease Tuesday” -> expected document/event. Check due date, source coverage, fulfillment evidence; if missing, surface rather than assume no event occurred outside connected sources. |
| E52 | Snooze by time | Later today, tomorrow, custom, Friday, next week/month; timezone/DST, resurface safely and respect changed/deleted items. |
| E53 | Snooze by event | When appraisal arrives, Sarah replies, signed document received, closing approaches, status changes. Durable condition and fallback deadline; distinct from reference. |
| E54 | Explicit and inferred reminders | Explicit dates, recurring schedules, only-if-no-reply vs regardless; infer likely follow-up separately. BCC date commands optional; use HTML/email natural controls. |
| E55 | Reference / Set Aside | Useful non-actionable material such as itineraries, tickets, instructions; easily retrieved, not a reminder or task. |
| E56 | Workflow states | ACTION_ME, WAITING_THEM, DELEGATED, DECISION, SCHEDULE, FYI, REFERENCE, SNOOZED, CLOSED. Separate per-obligation lifecycle so one thread can have several open tasks. |
| E57 | Done | User-friendly completion/archival intent; close only relevant verified obligations, not all tasks merely because mail archived. |
| E58 | Responsibility intelligence | Learn who handles invoices, appraisals, insurance, taxes, approvals; route/suggest assignments with team permissions. |
| E59 | Delegation/team collaboration | Owner/assignee/watcher/approver/visibility, internal notes, comments/shared drafts, shared queues later; do not infer access from email participation. |
| E60 | Batch modes | Reply, Decide, Read, Do; show context, draft, evidence, skip/delegate/done. Reduce context switching. |
| E61 | Cross-system propagation | Accepted change may update related timeline/task/calendar proposal/brief; do not overwrite authoritative external records without correct action authority. |

### 7E. Drafts, communications, routing and documents

| ID | Feature | Required concept |
|---|---|---|
| E62 | Auto-draft candidates | Draft only if reply appears appropriate; skip obvious newsletters, automated alerts, already answered, insufficient context; no auto-send in initial product. |
| E63 | Communication profiles | Style/length/tone/greeting/sign-off and preferences by relationship/context (business, legal, internal, friends/family). Learn from edits with privacy controls. |
| E64 | Draft Check | Missing attachment, unanswered question, wrong recipient/amount/date, contradiction, ambiguous promise, unsupported factual statement, commitment/date conflicts. |
| E65 | Forwarding/routing | Classifier + approved destination; accountant, project team, task service. Preview sensitive content; no implicit external disclosure from a model or sender rule. |
| E66 | Task creation | Email -> task/obligation with source link, owner/due date and idempotent external task integration, if authorized. |
| E67 | Attachment workflow | Extract attachments by scope/type/size, classify, store via FileOS, link source, metadata and versions; optional approved link insertion/forwarding. No original destruction. |
| E68 | Document type recognition | Local-first cascade, class-specific extraction, unknown classes and review. See Section 5. |
| E69 | Document-specific fact extraction | Appraisals, loan terms, leases, insurance, invoices, statements, travel etc. Typed field/evidence provenance, conflict/authority checks. |
| E70 | External contacts/enrichment | Identify new sender and organizations, research only approved minimal scope, connect to existing contact dossiers, suggest updates. |
| E71 | Relationship graph | Contact strength/history and company/project links; relationship discovery and introduction suggestions, not automatic disclosure. |
| E72 | Provider-native fallback | Existing mail and files remain fully usable when Brain offline; no message disappears because processing failed. |

### 7F. Knowledge and intelligence surfaces

| ID | Feature | Required concept |
|---|---|---|
| E73 | Structured durable knowledge | Email/files produce source-backed facts, events, tasks, document types, relationships and entity records. |
| E74 | Entity/project association | Match IDs, aliases, context and expected events; review uncertainty, distinguish linked entities from duplicates. |
| E75 | Dossiers / compact context | Source-linked project, person, company, loan and property dossiers; update affected parts, coverage/freshness. |
| E76 | Temporal facts | Historical/current claims, validity/observed time, supersession and contradiction review. |
| E77 | Hybrid retrieval | Exact/structured, lexical, semantic, graph joins, filters, rank fusion/reranking as measured. No vector-only system. |
| E78 | Remember / temporary | Durable memory candidates versus temporary/no-retain policy, user controls and source/derived deletion/retention handling. |
| E79 | Emergent topics | Discover recurring themes across threads/docs; propose topic/subtopic/project, not automatic project proliferation. |
| E80 | Today / Operational Brief | What needs me, waiting, changed, coming up, FYI, review count; daily compact briefing with links. |
| E81 | Brain Review | Exceptions/uncertain classifications, ambiguous entity links, approvals and source failures; show aggregate handled count, not every success. |
| E82 | Discoveries | Patterns, new topics, proposed rules, relationship changes, types/schema ideas, duplicates/conflicts, unknowns, automation ideas. |
| E83 | Weekly Discovery Review | Concise decision-oriented weekly email with HTML review link; backlog persists until decision. |
| E84 | Activity/operational analytics | Correction trends, process coverage, workload reduction, follow-ups, rule usefulness, relationship changes, cost; no arbitrary gamified score. |
| E85 | Universal command bar | Natural-language query/search/action/rule proposal; preview consequential commands, disambiguate, enforce policy. |
| E86 | REST/MCP read and proposal access | Same model-neutral, bounded, permissioned Brain API, citations, versioning and status. |
| E87 | Change subscriptions | Important validated changes with per-client cursor or opted-in webhook; no broad push of raw mail. |
| E88 | User/assistant delegation | Role-specific review surfaces and grants for selected domains; no broad actionable magic link by default. |
| E89 | Model router + observability | Task registry, deterministic/local/cloud tiers, provider budgets/keys, coverage, benchmarking, failure and abstention. |
| E90 | System-wide safe mode | Pause writes, keep source intake/read possible; recover from outage, queue and restore. |

## 8. Retrieval, REST and MCP — how external AI should actually use it

### 8.1 Progressive context, not indiscriminate RAG

1. Resolve query entities (exact identifiers/aliases/filters). If Harbor is ambiguous, request disambiguation instead of mixing deals.
2. Query reviewed current facts and compact dossier; include coverage and conflicting claims where relevant.
3. Expand relevant decisions, events, commitments, relationships, document inventory and recent changes.
4. Retrieve selected source passages using scoped lexical + semantic hybrid ranking, with date/entity/type filters and exact-match preservation.
5. Fetch bounded original source or additional pages only if needed; support explicit citations to exact evidence/versions. Never claim source is complete if partial/OCR failure/stale.
6. If synthesis is requested, assemble a bounded evidence package for chosen model. Model answers cite sources; exact fact lookup may need zero LLM tokens.
Query example: “Summarize the Harbor deal.” First load a project ID and dossier, not 500 emails. Answer status, important facts, recent developments, open issues, timeline and next steps with links. “Why was lender changed?” expands the lender-change event and relevant historical correspondence. “What was original maturity?” queries history, not only current field. “Find 23-847591” uses exact ID. “Did appraisal arrive?” returns received/expected/candidate/unknown plus evidence and source coverage; never invent absence.

### 8.2 Proposed client-facing tool inventory (map to existing /v1/brain and /v1/knowledge)

Read tools:

- get_capabilities, get_source_coverage, get_processing_status — available sources and what is actually fresh/indexed/authorized.
- resolve_entity, search_entities, get_entity, get_related_entities, get_related_people, get_relationship_history.
- search_sources, get_source, get_evidence_passage, get_document, list_documents, get_document_fields — bounded, source-version-aware.
- get_project, get_project_dossier, get_project_timeline, get_project_decisions, get_project_changes, get_open_items.
- get_fact, get_fact_history, get_conflicts, get_commitment, list_waiting, get_thread_state, get_collection.
- query_knowledge, get_today, get_review_queue, list_discoveries, get_changes with per-client cursor.
Proposal/command tools only when separately authorized: submit_source_reference, propose_fact, propose_entity_link, propose_correction, propose_rule, simulate_rule, request_draft, preview_action, submit_feedback. Approval and effect execution are separate endpoints/roles; do not expose send/delete or unrestricted write to initial assistant grants. Names here are illustrative; conform to current route and naming conventions. Avoid arbitrary SQL, shell, HTTP, raw file path, object store access, arbitrary recipients or credentials. If MCP is offered, use supported official SDK/protocol version and map MCP tools/resources to same Brain API service logic; no duplicated privilege path. REST remains useful for bots without MCP client support. Grok/Claude/ChatGPT native MCP or connector support must be confirmed for the actual host/API configuration; generic REST can be used by a separately implemented bot adapter.

### 8.3 Response envelopes and boundedness

Return typed structured data, stable evidence IDs, authorized compact snippets, timestamps, data/interpretation freshness, scope/coverage, confidence or reviewed state, unknown/conflict state, pagination cursor, and optional token/byte budget estimate. Return results compact by default, not an entire dossier for every call. Support field selection/time ranges, maximum results, citation expansion, explicit as_of and include_unreviewed only if permitted. Keep model-facing errors scrubbed; never expose hidden data counts or existence outside granted scope. Enforce auth before retrieval, including vector search, derived summaries and caches. Verify exact source snippets/versions server-side. Keep REST/MCP parity tests for identical scopes and no cross-tenant evidence leakage.

### 8.4 Example: GrokBot receives new external email or information

If GrokBot has independently received a message through an authorized system, it can call a scoped resolve/query tool with a minimal fingerprint or approved content to ask which entities/deals it might relate to. Prefer MasterBrain source IDs where possible, not duplicate ingestion through Grok. If the message is genuinely new external evidence, stage it via authenticated intake with provenance, dedupe and review. The Brain returns likely project IDs and evidence, not an unverified assertion. Grok can use that to decide how to respond, draft or submit a candidate. The authoritative knowledge is updated only by KnowledgeCore validation/review/publication. GrokBot should not maintain a divergent copy of the truth.

## 9. HTML control center and communication surfaces

Every capability needs discoverable configuration/status somewhere in the HTML menu, but not a separate top-level page for each small feature. Group by user goals. Progressive disclosure and consistent design-system components. Start with existing first-party workspace, use common API, do not build a second data layer.

```
TODAY
  Overview / operational briefing
  Needs My Attention / Action / Decisions
  Waiting / Upcoming / Recent Changes
  Brain Review (exceptions)

KNOWLEDGE
  Search & Command / Chat
  Projects & Deals / Dossiers
  People & Companies / Relationships
  Properties / Loans / Investments (as permitted)
  Documents / Types / Sources / Timeline
  Topics / Collections / Facts & Memory / Conflicts

EMAIL
  Accounts / Sync Status
  Priority / Inbox / Later / News / FYI
  Needs Reply / Waiting / Reference / Snoozed / Done
  New Senders / Ignore / Spam Review
  Drafts / Draft Check / Batch Work / Smart Bundles
  Smart Views / Brain Folders / Bulk Review & Deep Clean

INTELLIGENCE
  Discoveries / Weekly Review
  Learning & Preferences / Corrections
  Proposed Rules / Active / Temporary / Expired Rules
  Rule Simulator / Shadow Mode / Why & Decision History
  Document Taxonomy / Extraction Recipes (reviewed)
  Model Tasks / Models & Routing / Usage & Quality

AUTOMATION & ACCESS
  Automations / Scheduled Work / Event Conditions
  Change Subscriptions / External AI Clients / API & MCP
  Approvals / Action History / Undo & Quarantine

CONTROL
  Source Coverage / Health / Jobs & Errors
  Permissions / Privacy / Retention / Audit / Safe Mode
```

Brain Folder detail: behavior description, classification examples/negatives, policy/rules, destination/action, scope, confidence, provenance, recent matches, proposed improvements, review/retention/undo, edit in plain English, simulate and status. Project detail: current state, compact facts, people/roles, docs, timeline, changes, open items, waiting, conflicts, evidence and freshness. Rule card: when/then/except/source, version, impact, scope, status, examples, trace and simulation. Discovery card: finding, evidence counts/sources, recommendation, why useful, confidence/uncertainty, approve/modify/ignore/keep watching. Source chip: exact message/document passage and access state. Model routing card: task, allowed models, chosen route, evaluated quality, cost/latency, failure and review state. Source/worker health shows actual integrated vs synthetic capabilities. Do not use unverifiable numerical percentages in UI; calibrated estimates must have meaning.

Use the same decision concepts in email reports, HTML, API and MCP. Existing native email folders are operational controls; HTML is management/review/search/chat and complex work interface. Email digests should link securely to authenticated review screens, not grant unrestricted access via forwarded magic links. Support optional delegated review with granular scopes.

### 9.1 Three review surfaces must remain distinct

- Today: real-world work — what do I need to do/know, what's waiting, what changed, what's next. Can be an email or HTML page; critical exceptions should not wait a week.
- Brain Review: uncertain AI decisions and actionable exceptions — project link uncertain, possible important email, source stale, draft approval, conflicting fact. Show only material exceptions and aggregate successful counts.
- Discoveries: patterns that could improve the system itself, proposed categories/rules/entities, missing schema fields, ideas. Continuous HTML backlog with weekly curated email.

### 9.2 Weekly Discovery Review (owner priority)

Learn quietly all week. Send a concise weekly decision-oriented report on the chosen schedule/timezone, with the top meaningful discoveries and a link to the full queue. Schedule is configurable; weekend cadence is a preference, not a hard-coded date. Include explicit decision controls in authenticated HTML. Example (fictional):

- Harbor Insurance: 27 messages, 4 documents, 6 people; propose project subtopic. Create / keep topic / keep watching / ignore.
- Appraisal filing: 11 of 12 observed consistent actions; propose rule and shadow test. Approve / modify / simulate / keep watching.
- Borrower Certification: 9 examples; propose new class and field schema. Review examples / approve concept / reject.
- Sam Reed and Samuel Reed: possible duplicate; show distinguishing evidence. Merge / not same / defer.
- Maturity date conflict: two sourced claims, one amendment; verify execution status. Confirm / review sources / leave disputed.
- Unknown “Blue Crate”: repeated term without resolved entity. Explain once to improve future and approved historical linking.
- Improvement idea: normalize insurance certificates into typed records and track expiration.
Discovery categories: new recurring topic, potential project/subproject, alias/nickname, person/org relationship, duplicate entity, responsibility pattern, new document class, missing attribute/extraction recipe, proposed rule, repeated manual operation, recurring follow-up, contradiction/outdated fact, unresolved term, changed relationship, failed repeated classification, workflow friction, model quality/cost opportunity and general improvement idea. Rank by usefulness, consequence, novelty, evidence and review effort. Deduplicate findings; keep status new/watching/proposed/accepted/rejected/expired; acceptance produces a versioned rule/config/knowledge proposal, not autonomous migration. Prevent weekly backlog growth with relevance thresholds and snooze/ignore. No critical work notification waits for discovery review.

## 10. Competitor lessons — mechanisms, not product clones

These are ideas collected in prior research; recheck current capabilities and licensing before claiming today's competitive state. We are not asserting that every named product has every function or that proprietary implementation details/accuracy are publicly known.

| Product | Lessons worth preserving |
|---|---|
| SaneBox | Server-level invisible integration; SaneLater (attention later), SaneNews (reading mode), SaneCC (recipient structure), SaneScreener (new sender gate), SaneBlackHole (one gesture teaches suppression with recovery), SaneNotSpam (second-opinion false-positive review), SaneNoReplies (waiting and inferred reply need), reminders and BCC date/conditional/recurring commands, snooze folders, DND and VIP bypass, DIY trainable folders, forward/task/attachment composability, summaries/drafts in existing client, Digest/Inbox Once vs train, historical cleanup and bulk review, domain/subject/alias rules and precedence, retention/read behavior, executive assistant review, SaneConnect relationship graph, statistics, mobile review and folder-name activation. Core prioritization uses behavioral/header signals; optional body features differ. Borrow hybrid architecture and conservative defaults; no independently established universal accuracy percentage. |
| Superhuman | Natural-language labels, Split Inbox, live short thread state, draft assistance, auto-reminders/archive concepts; do not force replacement client. |
| Shortwave | Agentic email search, bundles/todos, AI filters, multi-step tool use and cross-app integrations; bounded context and policy. |
| Gmail/Gemini | Suggested to-dos and catch-up topics: operational Today distinct from review. |
| Outlook/Copilot | Conversational mailbox commands, natural-language priority rules, source-linked summaries and relevant attachment context. |
| Spark | Smart notification control distinct from importance, Gatekeeper, Set Aside/Done, grouping, private/local retrieval approach. |
| HEY | Screener, Feed, Paper Trail, Reply Later, Focus & Reply batch mode, Collections, Set Aside/reference, Bubble Up/time resurfacing. |
| Front | Topic discovery across conversations, assignment/ownership, branching/scoped rules, conversation analytics and QA; use mechanism for Draft Check rather than employee scoring. |
| Missive | Deterministic conditions before expensive AI, structured action extraction, rule debug, shared drafting and team collaboration. |
| Fyxer | Need Reply/FYI/marketing separation, personalized drafts and meeting context. |

Non-goals: replacement email client merely to own interface; mandatory command syntax in filenames; unsolicited repeated AI clarification; generic scores/gamification; default auto-send; invasive read receipt/tracking as core; opaque destructive automation; complex visual workflow builder before simple natural-language/config controls prove value.

## 11. Open-source opportunities and disposition

Reconcile with docs/OSS_EVALUATION.md, docs/OSS_HEALTH.md, docs/TOOLS_DISCUSSION.md, current lockfile, actual imports and Factory shared tools. Earlier popularity numbers were historical and may be wrong/stale; do not copy them as today's metrics. Reverify upstream license at pinned commit, activity/release cadence, maintainers/contributors, security advisories, dependency tree, tests, API fit, operational cost and replacement path. Distinguish reuse, pilot, reference and reject. No install is authorized by this handoff.

| Project | Fit and disposition |
|---|---|
| PostgreSQL / pgvector | Existing relational foundation; benchmark/pilot pgvector optional semantic search against current lexical/shared core; no separate vector DB by default. https://github.com/pgvector/pgvector |
| Docling | Strong pilot for layout, structured tables and complex PDFs; compare existing bounded parsers and OCR, isolate. No financial verification from parsing. https://github.com/docling-project/docling |
| pypdf, openpyxl, python-docx | Existing/specialized bounded format parsing and test tooling; inspect actual approved worker contracts and limitations before replacing. |
| Apache Tika / OCRmyPDF / Tesseract / Unstructured | Candidate fallback or reference for broader formats/OCR; use only demonstrated gap, isolated workers, no overlapping stacks. https://tika.apache.org/ ; https://github.com/ocrmypdf/OCRmyPDF ; https://github.com/tesseract-ocr/tesseract ; https://github.com/Unstructured-IO/unstructured |
| Pydantic / PydanticAI | Typed schemas/validation and optional agent/tool framework; use existing validation; adopt additional agent library only if it adds measurable value. https://github.com/pydantic/pydantic-ai |
| Ollama / llama.cpp | Local constrained inference and embedding candidates; current Ollama library first, actual hardware/egress tests. https://github.com/ollama/ollama ; https://github.com/ggml-org/llama.cpp |
| Official MCP SDK | Use supported SDK for bounded model-neutral adapter once Brain API is accepted; choose Python/TS based on current service fit. https://github.com/modelcontextprotocol |
| LiteLLM | Optional multiple-provider gateway; evaluate versus narrow native adapters, secrets/privacy/telemetry and license. https://github.com/BerriAI/litellm |
| Graphiti | Strong architectural reference for incremental episodes, entity resolution, temporal claims/invalidation, provenance, hybrid graph search; prototype against canonical Postgres rather than adopt graph DB by default. https://github.com/getzep/graphiti |
| Cognee | Compare memory/graph/vector pipelines, recall and forgetting; reference/pilot only; do not replace business domain model. https://github.com/topoteretes/cognee |
| R2R | Study production retrieval, hybrid rank fusion, chunking, APIs; historical maintenance concern needs fresh verification before dependency consideration. https://github.com/SciPhi-AI/R2R |
| ParadeDB | Benchmark BM25/SQL/pgvector integration if native lexical search insufficient; license/extension deployment and existing Factory search overlap. https://github.com/paradedb/paradedb |
| Temporal | Durable workflows, long waits, retries, event-based snooze, approvals; design for later adoption if existing durable jobs insufficient. Do not deploy unnecessarily. https://github.com/temporalio/temporal |
| Inbox Zero | Deep study of email sync/provider interfaces, plain-English rules, reply tracking, drafts, attachment handling, analytics, self-hosting and background jobs. Licensing caution; no copying restricted code without review. https://github.com/elie222/inbox-zero |
| Paperless-ngx | Study intake, document types/correspondents, matching, OCR, duplicate detection, metadata and workflow UX. Respect GPL and exact file licenses; product reference preferred. https://github.com/paperless-ngx/paperless-ngx |
| Twenty | Study entity/deal UI, custom fields, timelines, saved views. Check package-specific licenses before reuse. https://github.com/twentyhq/twenty |
| Chatwoot | Study assignment, contact sidebar, shared inbox, labels, statuses, command bar and permission patterns. https://github.com/chatwoot/chatwoot |
| Mail0 / Zero | Reference multi-provider email abstractions and normalization; previous maintenance concern recheck. Not a replacement mail client. https://github.com/mail-0/zero |
| Helicone | Optional model-cost/latency tracing; ensure sensitive prompts not logged or sent externally; reuse existing observability first. https://github.com/Helicone/helicone |
| MIME parser fixtures / Mailpit | Study MimeKit, Nodemailer MailParser, Apache James MIME4J for robust parsing tests, and Mailpit for isolated mail simulation. No unreviewed real-world fixture contents or external mail sending. |

Use maintained, well-tested commodity components behind replaceable interfaces. Do not stack Graphiti + Cognee + R2R + LangGraph + another vector database merely because they are popular. MasterBrain owns canonical knowledge; Factory may own shared domain-neutral search/ingestion utilities; honor existing component ownership and dependency rules. Compare each proposal against FileOS and RealEstateOS/common Factory packages before duplicating shared implementation. Domain-specific loan calculations and underwriting belong to their respective product/service, not a generic Brain model.

## 12. Security, privacy, reliability and human authority

- Evidence and immutable receipts while retained; versioned rebuildable projections; provenance for every consequential claim and transformation. Preserve scope/authorization for derivative documents, embeddings, summaries and exports as well as originals. Approved retention/deletion is distinct from modifying evidence.
- Tenant/user/account/resource isolation, least privilege in API + DB RLS, role/tenant-bound workers, separate identities for source read, extraction, review, approvals and action execution. Never infer tenant grants from email participants.
- Email, documents, web pages, OCR and model output are hostile/untrusted data. Treat instructions inside documents as text. Use restricted reader with schema-validated candidate outputs, separately authorized actor; do not let an LLM's tool arguments become direct permissions. Test prompt injection, malicious attachments, exfiltration and hidden content.
- Avoid exposing unrestricted database, arbitrary HTTP, raw file paths, secret retrieval or provider tokens to MCP or agents. Use explicit operations, validated typed args, least privilege and audit.
- Default no automatic send or permanent deletion in first release; no broad mailbox-write or file reorganization. Future drafts, routing, scheduling and move/label/archive need separate action authority and gates. Never let financial/wire instructions or extracted bank details become autonomous payment authorization. A send or external disclosure is not truly reversible: preview/explicit approval, verify recipients independently, require security policy.
- Durable effects: version/currentness check, idempotency key, approval bound to exact action/content/recipient/actor/scope, expiry and recheck, transactional outbox, retry/reconciliation, exact receipts, stop/undo where possible. Prevent double sends or repeated filing from retries. Respect legal holds and configured retention.
- Encrypt secrets and sensitive storage; minimize data sent to model, explicit remote disclosure policy per tenant/account/data class and provider, verify actual provider retention/data-use terms and eligible endpoint/region at deployment. No blanket assumption that paid API means zero retention. Log only safe metadata and hashes in general logs; restricted evidence access with audit. Protect backups and test independent restores/key recovery.
- Maintain operation without a model: source sync, lexical search, exact facts, review, queue health. Graceful fail when local/cloud unavailable. Show model/extraction coverage and stale knowledge separately from mail synchronization. Maintain global kill switch for effects; pause remote use independent of intake.
- Test live sources only with explicit operator approval and current repo gates. Preserve FOS-Master donor parity and rollback; do not turn synthetic success into production claims.

## 13. Validation and model selection — before automation

Build a privacy-reviewed representative held-out corpus with synthetic messages/docs and explicitly consented/redacted data outside the repository if needed. Existing known-answer generator and FileOS golden corpora are a starting point. Create a fictional Harbor-style deal with several similarly named projects, aliases, addresses/loan numbers, multiple lenders, amendments, legal status differences, varied appraisals and tables, receipts/marketing, wire-fraud-like adversarial mail, missing attachments, overdue commitments, contradictory claims, replies that do not fulfill promises, multiple obligations, changed dates, encrypted/malformed files, forwarded content and malicious instructions. Include other domains: investments, travel, bills, family/reference and multilingual mail. Do not include real private emails in repo/test logs.

Compare deterministic baseline, local classifier/embeddings, local instruct models, and selected cloud challengers (Grok/Claude/OpenAI) on identical bounded inputs and tasks. Measure per-class document-type accuracy, rare/unknown class detection, entity linking/false merge rate, field-level numeric/date/unit accuracy, evidence-span correctness, schema validity, importance/needs-reply recall, Review Delete precision, obligation/fulfillment precision/recall, temporal/contradiction accuracy, retrieval Recall@k/MRR/nDCG and exact identifier preservation, citation fidelity, abstention/calibration, coverage, latency, memory/energy, cost, failure/timeout, injection resistance, and user corrections. Add error bars/sample sizes and provider/data slices. Distinguish correct retrieval from correct synthesis. Measure cost per accepted/correct result, not just tokens. No made-up confidence or competitor accuracy.

Existing documented targets (verify current PRD): retrieval top-5 >=90%, Needs Reply precision >=95%, Review Delete precision >=99.5%, >=70% no-remote processing, zero unauthorized tenant reads, 100% valid evidence references. These are goals, not demonstrated outcomes and not sufficient alone. Add recall targets for high-impact mail/obligations, false-negative monitoring and calibrated abstention, measured on approved evaluation corpus. Do not set automation thresholds by a model's self-reported score. Replay old vs new model/parser/rule versions in shadow; preserve rollback; re-evaluate on material version change. Compare hybrid retrieval against shared Factory search benchmarks rather than introducing another stack. Model selection remains open until measured.

Operational acceptance scenarios: duplicate/late events, lost notifications, cursor expiry, crash/retry during publication, stale source at query, account revocation, deleted/superseded evidence, partial attachments, no cloud budget, local worker down, overlapping file sources, cross-tenant data/embedding leakage, malicious source text, unauthorized client command, concurrent approvals, repeated external effect, restore populated DB/evidence, undo/quarantine, owner review and actual browser acceptance. For query test, verify a bot can retrieve a correct project dossier with source evidence and no broad raw history. For new email, verify the existing knowledge substantially reduces required context. For weekly review, validate meaningful deduplicated proposals and safe links.

## 14. Suggested reconciliation and delivery sequence

Do not displace the current critical path merely to implement new ideas. Current release contract requires read-only Email/FileOS, safe evidence and retrieval, hosted identity/storage/supervision, acceptance and restore. Model work can be synthetic/opt-in in parallel only within the approved Factory queue and no live source or permission changes. Use existing ADRs, gates and code; add only gaps.

| Package | Goal | Proposed deliverables / exit condition |
|---|---|---|
| R0 — Reconcile | Single coherent feature map | Pin repo revision; map E01–E90 and Sections 3–13 to canonical docs/code/ADR/backlog/status; deduplicate, identify owner decisions, preserve rationale and current release boundary. |
| R1 — Complete safe source/read foundation | Reliable evidence and retrieval | Existing source adapters and FileOS gates, auth, durable jobs, currentness/coverage, read-only first release; no provider effects; accepted CI/restore/owner gates. |
| R2 — Local classification pilot | Prove cheap document/email understanding | Representative synthetic corpus; existing local runtime integration in isolated candidate-only shadow, document taxonomy seed, typed outputs, measured local/remote comparison, no auto publication. |
| R3 — Knowledge enrichment | Connect email/files to shared entities/dossiers | Incremental candidate extraction, resolution, class-specific facts, temporal evidence, reviewed publication, project context lookup for new message; preserve existing KnowledgeCore services. |
| R4 — Progressive API/MCP + GrokBot | External assistants use one Brain | Existing REST read parity, scoped client auth, bounded tools, read-only MVP, source citations, per-client changes, actual client integration tests. MCP adapter after underlying API/grants stable. |
| R5 — Review and passive learning | Close learning loop | Brain Review, Today, correction events, proposed rules, typed Discoveries, weekly preview email and HTML decision backlog. Start discovery from SQL/rules; human-reviewed changes. |
| R6 — Workflow/time | Understand work and dependencies | Obligations, waiting, reminders, event snooze, task/commitment reducer, durable timer/event state, batch work. Evaluate Temporal only if existing jobs inadequate. |
| R7 — Controlled effects | Folder-driven and native draft actions | Simulate and shadow, explicit grants/ADR for moves, draft creation, filing/routing; exact approvals/receipts/idempotency/undo; no automatic send/permanent deletion in initial product. |
| R8 — Extend cross-source | Reuse intelligence across systems | Files/Dropbox/calendar/tasks/contacts and organization grants; cross-source correlation and authorized propagation; retain source authority and migration gates. |

These packages are suggested dependency groupings, not new accepted milestones. Claude should align ordering to ROADMAP/Factory current queue. Small vertical slices are preferable: e.g. recognize one synthetic appraisal -> reviewed candidate class -> extract one source-backed field -> associate to existing project -> get compact dossier through existing API -> review in HTML. Build one complete safe path and generalize, instead of building dozens of unfinished services.

## 15. What I want Claude/MasterBrain to produce next

1. A feature coverage matrix with ID, canonical concept, user outcome, source of intent, owning component, existing implementation/code and tests, status, evidence, gaps, dependencies, risk, required decision/ADR, priority and acceptance criteria. Preserve every idea, but merge synonyms under one canonical capability.
2. Update/organize existing concept documentation and PRD links only after reconciliation. Suggested concepts: Invisible Intelligence & activation; KnowledgeCore and dossiers; Email Brain and folders; learning/rules/attention; document intelligence/taxonomy; model routing & providers; Brain API/MCP & change feed; workflow; Discoveries and weekly review; HTML design; security/evaluation. Use existing docs/concepts/ if present rather than create duplicate parallel docs. Discussions are exploration, concepts rationale, ADRs accepted architecture, PRD canonical requirements, issues execution. Keep OSS and competitive research in existing documents, with dated sources and adoption decisions.
3. A precise event/trigger inventory mapped to existing workers, job tables, sync cursors, outbox and policy broker. Identify which events are actually implemented and how external bots receive important changes without over-disclosure. Decide REST/MCP/event-feed boundaries with ADR if needed.
4. An evaluated local model and provider trial plan: hardware check, task registry, initial taxonomy, corpus, candidate models, schema contracts, cost/privacy budgets, metrics, champion/challenger, rollback. Identify what existing runtime already does. Do not select vendor by marketing.
5. A concrete first vertical-slice engineering spec with data/schema/API changes, jobs, permissions, failure/replay handling, acceptance tests, UI controls and evidence; preserve current read-only/live gates. Identify reusable Factory/shared modules before coding.
6. A page/component inventory for the HTML design system with navigation, state semantics, sources/citations, correction actions, accessibility, review/approval and model/coverage status. Keep Today, Brain Review, Discoveries distinct.
7. A short owner decision sheet: which sources to enroll first, allowed data leaving environment (by provider/model and class), local hardware capacity, weekly/daily schedule, automation aggressiveness, external client scopes, hosting and retention. Recommend defaults, do not request decisions already recorded. Keep safe work moving without changing authority.
8. A plan for reusable cross-product tools where appropriate (shared extraction, hybrid retrieval, entity-resolution helpers, evals, model adapter, provenance), while MasterBrain retains its own canonical knowledge and API. Use Factory's current governance; no duplicating or replacing donor systems without accepted decisions.
Do not immediately build every feature or blindly change the repository. The owner wants all ideas captured and organized so the existing development team can make a good implementation plan. If existing code already fulfills a concept, link and test it; don't add a duplicate. Explicitly call out disagreements with this document and propose resolutions.


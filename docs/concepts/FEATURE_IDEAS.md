# Feature ideas register

**Status:** idea register, not a specification, roadmap commitment or claim that a
feature exists. Authority is defined by the
[documentation standard](../DOCUMENTATION_STANDARD.md). An idea becomes real only
through an ADR, a scoped implementation and tests.

**Purpose:** the single place every product idea for MasterBrain is kept, one row per
feature, with a proposed phase. Research documents overlap; each one is mined into
this register and duplicates are merged into the existing row rather than added twice.

**Updated:** 2026-12-10 · **Sources mined:** 4 research documents, the owner's spoken brief, and one open-source prior-art check (see [Intake log](#intake-log))

**Companions:** [mail and files plan](15_MAIL_AND_FILES_PLAN.md) (architecture, the FOS contract, matching rules, order of work) · [source 4 full text](SOURCE_04_FULL_TEXT.md) (the tables this register only indexes) · [prior-art code study](PRIOR_ART_CODE_STUDY.md) (how other repositories implement these ideas).

**This register is an index, not the full content.** A row is one or two sentences. Where a source gave a table or a long list, the row points to it; do not treat a row as everything the source said.

## How to read it

- **Phase** is a recommendation awaiting the owner's ruling:
  - **MVP** — needed before one real deal can be asked about end to end.
  - **P2** — email intelligence that only *reads* the mailbox: no mailbox-write privilege. Some P2 rows still need a *different* new permission before they can run, and are not free: remote model use and provider keys (F-044, F-046, F-047), outbound research (F-151), outbound webhooks (F-048), assistants proposing or requesting drafts (F-183), and MasterBrain sending its own weekly or daily email to the owner (F-112, F-063). Each of those needs the matching owner decision in [OPEN_QUESTIONS.md](../OPEN_QUESTIONS.md).
  - **P3** — features that *write* to the mailbox (move, label, draft). Each needs an
    ADR and security tests first, per the standing project rule.
  - **Later** — worth keeping, no forcing reason yet; the wake condition is named.
- **Today** is the state recorded in
  [MASTERBRAIN_FEATURE_INVENTORY.md](../MASTERBRAIN_FEATURE_INVENTORY.md): `built` means
  implemented on reviewed or synthetic data (not accepted on live mail), `partly`,
  `none`, or `FOS` (FileOS owns it; MasterBrain consumes it).
- **Src** is the source document and section, e.g. `S1§47`; `S4 E22` is numbered requirement E22 of source 4. Every one of S4's 90 requirements is mapped in the [crosswalk](#s4-requirement-crosswalk).
- **IDs are labels, not order.** Rows numbered F-140 and above were added from S4 and sit in the section they belong to.
- Examples use a fictional "Harbor" deal. This repository is public on GitHub (verified 2026-12-10); real deal,
  lender and contact names never go in this file.

## Product principles

These bound every feature below.

| ID | Principle | Src |
|---|---|---|
| PR-01 | Do not replace the owner's tools (Apple Mail, Outlook, Gmail, Finder, calendars). Sit underneath them. | S1§1 |
| PR-02 | Existing behavior is the interface: a folder is an instruction, a move is feedback, a draft is an approval surface, a reply is an importance signal. | S1§2 |
| PR-03 | The owner experiences results, not machinery. "I did what I normally do, and the system understood." | S1§3, §69 |
| PR-04 | The Knowledge Core is the center. Email is one source, one operating surface and one training signal. | S1§4 |
| PR-05 | Structured data first. A vector index is a retrieval aid, never the knowledge system. | S1§5 |
| PR-06 | Every consequential fact carries its source; source fact, AI inference and recommendation are always distinguished. | S1§11 |
| PR-07 | Facts are never overwritten. Old values are kept, dated and marked superseded. | S1§10 |
| PR-08 | Importance, urgency, actionability, trust and interruption-worthiness are separate judgments. | S1§17; S4 E45 |
| PR-09 | Classification and notification are separate decisions. | S1§18 |
| PR-10 | Explicit policy beats AI prediction. | S1§25 |
| PR-11 | Automation threshold = confidence × cost of being wrong. | S1§30 |
| PR-12 | Learn silently, ask rarely. Surface exceptions, not activity. | S1§23, §37 |
| PR-13 | One observed action never becomes a hard rule. | S1§22 |
| PR-14 | Cheap deterministic processing before any model call. | S1§58 |
| PR-15 | Send a model the minimum context that answers the question. | S1§59 |
| PR-16 | Model-independent. The knowledge belongs to MasterBrain; the model is replaceable. | S1§60 |
| PR-17 | Draft only. No automatic sending unless separately and explicitly authorized. | S1§51 |
| PR-18 | High-consequence actions are reversible, quarantined or approved, never immediate. | S1§31 |
| PR-19 | Email is hostile input. Message text never invokes a tool directly; a policy layer sits between inference and action. | S1§67 |
| PR-20 | MasterBrain is never a single point of failure. If it is down, mail, files and calendars keep working and messages wait. | S1§66 |
| PR-21 | MasterBrain owns the domain model; open-source solves commodity problems. No pile of overlapping AI frameworks. | S1§63 |
| PR-23 | MasterBrain is intelligence infrastructure, not another assistant. Assistants are interchangeable workers over one knowledge base. | S3 |
| PR-24 | One authoritative Knowledge Core. No separate Grok, Claude or ChatGPT memory of the same business information. | S3 |
| PR-25 | Knowledge before reasoning: query what is already structured before paying a model to interpret from scratch. | S3 |
| PR-26 | Three ways in: events (something changed), queries (someone asked), commands (someone requested an action). MCP is an access interface for assistants, not the intake path; a persistent worker, scheduler and job queue are what make the system proactive. An incoming email can never grant authority to act. | S4§3.1 |
| PR-27 | An explanation is a record of the actual signals, rules and evidence used, never a model's after-the-fact rationalization. | S4§1 |
| PR-28 | Show uncertainty, missing data, stale sources and incomplete processing. A missing result is never proof that something did not happen. | S4§1 |
| PR-29 | No command syntax in filenames. Owner ruling. Ordinary filenames are evidence only. | S4 E30 |
| PR-30 | Nothing self-modifies. No model changes schema, code, rules or permissions without review. | S4 E44 |
| PR-31 | Two model roles, kept apart: internal worker models chosen by MasterBrain, and external assistants that are clients of the Brain API. No three-model debate on ordinary mail. | S4§6.1 |
| PR-32 | Build one complete thin path, then generalize: one appraisal recognized → one field extracted with its source → linked to a deal → visible in the dossier through the API → reviewed on the page. | S4§14 |
| PR-33 | Wire or bank instructions found in mail or documents never become payment authority. | S4§12 |
| PR-22 | Success metric: how much work was safely eliminated while improving understanding of what matters. | S1§70 |

## Features

### A. Intake and evidence

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-001 | Mail ingest with raw source kept | Pulls each message, stores the untouched original, headers, bodies and attachments. Sent mail, labels/folders and read flags are synced too. | MVP | built (synthetic); no live mailbox | S1§3; S4 E02 |
| F-002 | Participant identification | Records sender and every recipient per message. | MVP | built | S1§3 |
| F-003 | Message type classification | Labels a message (request, notice, receipt, newsletter, document delivery…). Hierarchical, extendable: newsletters, receipts, invoices, shipping, alerts, financial notices, legal, personal, investment, travel, deal mail. | P2 | none | S1§3; S4 E12 |
| F-004 | Attachment pipeline | For each relevant attachment: identify type, identify deal/entity, extract metadata, detect duplicate or new version, save correctly, link to the source message, extract facts, update the Knowledge Core, trigger a workflow if needed. | MVP (type, link, text, facts); filing is FOS | partly (PDF/XLSX on synthetic) | S1§3, §12; S2§45; S4 E67, §5.4 |
| F-005 | Cheap-first processing ladder | metadata → explicit rules → known sender → known project → classic classifier → structured extraction → model only if needed. | MVP | partly (code-first is current practice) | S1§58 |
| F-006 | Graceful degradation | A MasterBrain outage delays processing and nothing else. No message ever disappears because processing failed. | MVP | none (not tested) | S1§66; S4 E72 |
| F-140 | Multi-account mail | Fastmail, Gmail, Microsoft 365/Exchange, iCloud and generic IMAP behind one adapter layer; account, alias and domain preserved; views across accounts. | MVP (one account); P2 (several, cross-account views) | partly (Fastmail worker on synthetic data; others offline libraries) | S4 E01 |
| F-141 | Full MIME understanding | Signatures, quoted history, nested messages, calendar parts, encodings. Never fetches trackers or external links. | MVP | built (MIME, headers, calendar parts); quoted-history handling not verified | S4 E03 |
| F-142 | Sync reliability | A provider notification is a hint: authenticate it, persist before acknowledging, fetch the change from the provider, tolerate duplicates and out-of-order events, renew watches, recover stale cursors, never advance a checkpoint past unrecorded work, ignore the Brain's own actions. A watchdog pass repairs what was missed. Per-provider mechanisms (JMAP state and EventSource, Gmail watch and history, Graph delta, IMAP UIDVALIDITY and IDLE): [full text](SOURCE_04_FULL_TEXT.md) §3.4. | MVP | partly (checkpoints, leases, reconciliation on synthetic data) | S4§3.4 |
| F-143 | Historical backfill | Low-priority batch over old mail to seed entities, topics and relationship history. | MVP (the first deal's history); P2 (whole mailbox) | none | S4 E02, §3.3 |
| F-144 | Durable event and job envelope | Every event carries an ID, type, source, object version, times, actor, content hash and idempotency key. Jobs have leases, retries with backoff, dead-letter review, quotas and cost limits. At-least-once delivery with idempotent consumers. Reuses existing tables; not a new service. Proposed event names: [full text](SOURCE_04_FULL_TEXT.md) §3.5–3.6. | MVP | partly (leases, idempotency, selected jobs; shared outbox incomplete) | S4§3.5 |
| F-145 | Versioned replay | When a model, parser or schema version changes, affected items are reprocessed in shadow, compared, and promoted only after the gates pass. | P2 | none | S4§3.3, §13 |
| F-146 | Deletion and absence semantics | A disappearance at the source is recorded, never treated as authority to delete. | MVP | partly | S4§3.4 |

| F-007 | Event-driven activation | Work starts from events, not from the owner asking: new mail, file change (from FOS's change feed), folder move, correction, a deadline arriving, a scheduled pass. S4 lists 22 triggers with the worker, the work and the model use for each: [full text](SOURCE_04_FULL_TEXT.md) §3.3. | MVP (new mail, file change, schedule); P2 (moves, corrections, deadlines) | partly (sync worker, change feeds) | S3; S4§3.3 |
| F-008 | Incremental processing and caching | Only what changed is reprocessed; model results are cached against the content hash so nothing is paid for twice. Cache key is content hash plus task, prompt, schema, parser and model versions; never shared across tenants. | MVP | partly (hash identity, idempotency) | S3; S4§6.6 |

### B. Knowledge Core

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-010 | Entity types | Person, organization, project/deal, property, loan, investment, account, document, message, thread, task, commitment, event, fact, rule, learned preference, topic. S4 adds: borrower, lender, fund, portfolio company, legal matter, personal topic, trip/reservation, bill/recurring expense, milestone, decision. Full object list, occurrence objects and relationship verbs: [full text](SOURCE_04_FULL_TEXT.md) §4.2. | MVP (first nine); rest with their features | partly (people, orgs, places, accounts, artifacts, projects; trips, reservations and bills as structured memory) | S1§6; S4§4.2 |
| F-011 | First-class relationships | Typed, directional links such as deal → has loan → lender, person → works at → company. | MVP | built (reviewed) | S1§7 |
| F-012 | Entity resolution with review | Before creating an entity, tries to match aliases ("Harbor", "Harbor LLC", the street address). Uncertain matches go to review. Order: exact identifiers first (address, loan number, approved alias), then fuzzy and contextual ranking. Negative matches are recorded; merges and splits can be undone; a nickname never auto-merges a company, a property and a deal; a sender domain is not identity. Borrowed design: a merge writes a ledger of typed moves so undo replays it backwards; a dismissed pair is never proposed again; short, low-information names skip fuzzy matching and go to review. | MVP | partly (aliases; no matcher) | S1§8; S4§4.3, E74; PA (Monica, Graphiti) |
| F-013 | Fact extraction from mail | Turns a sentence into entity, attribute, value, source, sender, date, confidence, previous value, status. | MVP | partly (reviewed append; proposals synthetic) | S1§9; S4 E73 |
| F-014 | Time-aware facts | Keeps old and new values with effective dates and the superseding link, so "what was it originally, when and why did it change" is answerable. Tracks valid time (when true) separately from recorded time (when learned); supports "as of" questions. Borrowed design: four dates per fact (true-from, true-until, recorded, retired); a contradicted fact is closed, never deleted; recency alone never proves contradiction. | MVP | built (append-only corrections) | S1§10; S4§4.4, E76; PA (Graphiti) |
| F-015 | Provenance on every fact | Each fact names its supporting messages, documents and excerpts. | MVP | built | S1§11 |
| F-016 | Fact / inference / recommendation labels | Every statement returned is marked as one of the three. | MVP | partly (reviewed vs unreviewed) | S1§11 |
| F-017 | Typed documents | An attachment becomes a typed object (appraisal, note, lease, rent roll, title report, insurance certificate, wire confirmation…) with its key fields. The type list grows through Discoveries (F-111), not by hand. | MVP via FOS | FOS | S1§12; S2§46; S4 E68 |
| F-018 | Document versions | Knows which version is latest and which a fact came from. | MVP via FOS | FOS | S1§12 |
| F-019 | Deal dossier | One compact, continuously updated page per deal: current state, key facts, property, capital structure, people, companies, recent developments, decisions, open actions, waiting on, dates, key documents, timeline, risks/conflicts, sources. | MVP | partly (ADR-162 bounded dossier) | S1§13; S4§4.5, E75 |
| F-020 | Mail-versus-file matching | Compares what mail says with what files say; classifies agree / updated / draft vs final / conflict / one side only / could not check. | MVP | none | owner brief 2026-12-09 |
| F-021 | Conflict surfacing | Contradicting facts are kept side by side and raised for a ruling, never silently resolved. | MVP | partly (contradictions retained) | S1§10, §39 |
| F-147 | Source authority ranking | A newer email does not beat an executed agreement; a draft amendment is not an executed one. Each claim carries its authority and status: extracted claim, inferred relationship, reviewed fact, verified external state. This is the rule set behind F-020. | MVP | partly (reviewed vs unreviewed) | S4§4.4 |
| F-148 | Dossiers for every entity kind, rebuilt in part | Person, company, property and loan dossiers from the same objects. An accepted change rebuilds only the affected sections. No summaries of summaries; unreviewed candidates are shown separately; the dossier is a view, not a second store. | MVP (deal); P2 (other kinds) | partly | S4§4.5, E75 |
| F-149 | Remember versus temporary | Durable memory candidates versus no-retain handling, with owner control over retention and deletion of derived data. Removing a source removes what only that source supported. | P2 | none | S4 E78; PA (Cognee) |
| F-150 | Rich contact layer | MasterBrain holds the rich contact dossier; contact apps keep the basics. Any sync has a conflict policy and change history, never a blind two-way overwrite. | P2 (dossier); Later (sync back) — wake: owner wants contacts written to a contact app | none | S4§4.3 |
| F-151 | External enrichment | Approved, minimal-scope research on a new sender or company. External claims are stored apart from verified records. A scraped address is never trusted for a wire or sensitive message. | P2 | none | S4 E70, §4.3 |
| F-194 | Time-varying versus fixed attributes | Each attribute is marked as one that legitimately changes (a maturity date, a balance) or one that should not (a legal name, a parcel number). A newer value supersedes the first kind and raises a conflict on the second. | MVP | none | PA (Cognee) |

| F-022 | Deal association with confidence | Every message is asked "what does this belong to?" (deal, property, loan, investment, company, person, legal matter, account, personal topic). Signals are combined: sender's known deals, whether such a document was *expected*, address match, attachment type. Result carries a score, e.g. 97% Harbor; low scores go to review. If still ambiguous it stays a candidate; a deal is never silently guessed. | MVP | none | S1§3; S2§5; S4§4.5, E74 |

### C. Search and retrieval

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-030 | Five-level retrieval ladder | Structured facts → dossier → events/decisions → source excerpts → full original only when required. | MVP | partly (search, expand, evidence exist; no ladder policy) | S1§14 |
| F-031 | Structured lookup | "Current maturity date for Harbor." | MVP | partly | S1§15 |
| F-032 | Exact / full-text search | "Loan number 23-…". | MVP | built | S1§15 |
| F-033 | Filtered retrieval | "Mail from this person last week about Harbor." | MVP | partly | S1§15 |
| F-034 | Relationship traversal | "Who at this lender worked on Harbor?" | P2 | none (graph planned) | S1§15 |
| F-035 | Semantic search | "That insurance problem we talked about." pgvector. | P2 | none (planned, optional) | S1§15 |
| F-036 | Hybrid ranking | Combines the above rather than relying on embeddings. | P2 | none | S1§15; S4 E77 |
| F-037 | Token budget controls | Caps results, bytes and tokens per answer; field selection. | MVP | partly | S1§14, §59 |

### D. Assistant access

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-040 | REST API | Model-neutral typed routes. | MVP | built (prototype) | S1§60; S4 E86 |
| F-041 | MCP server | The same questions offered to Claude, ChatGPT and Grok as tools. Built as a thin adapter over the same Brain API logic, so there is no second privilege path. | MVP — but see the inconsistency noted in the mail and files plan §7 | partly (local read-only stdio adapter, ADR-267, on fictional data; no remote transport, no assistant connected) | S1§60; S4§8.2, E86 |
| F-042 | Model-facing tool set | search_entities, get_entity, get_project, get_project_summary, get_project_timeline, get_related_people, get_open_items, get_documents, search_sources, get_source, get_fact, query_knowledge. S4 adds: resolve_entity, get_relationship_history, get_evidence_passage, get_document_fields, get_project_decisions, get_project_changes, get_fact_history, get_conflicts, list_waiting, get_thread_state, get_collection, get_today, get_review_queue, list_discoveries, get_changes. Also: get_related_entities, get_document, list_documents, get_project_dossier, get_commitment. Complete list: [full text](SOURCE_04_FULL_TEXT.md) §8.2. | MVP (first eight); rest P2 | partly (REST equivalents for some) | S1§61; S4§8.2 |
| F-043 | No direct database access | Assistants never get SQL or provider credentials. Borrowed design: in read-only mode write tools are not registered at all, and a test asserts the registered tool set equals the declared catalogue. | MVP | built (the MCP adapter registers no write tool; a catalogue test enforces it) | S1§61, §67; PA (imap-mcp) |
| F-044 | Model Router | One central router picks the cheapest model that is accurate enough for each task, regardless of vendor. Routine work stays deterministic or local; cloud models get only selected, authorized escalations. No capability is permanently assigned to a vendor. Flow: permission and budget → cache → deterministic → local → remote if permitted → validate → candidate. A model's self-reported confidence is not a probability. | P2 | partly (deterministic → local → remote strategy documented; experimental Ollama adapter) | S1§62; S3; S4§6.5, E89 |
| F-046 | Per-task model benchmarks | Each task (classify, extract, resolve, answer) is benchmarked separately on local and cloud models; the results, not preference, set the router's table. Local, plus Claude, OpenAI and Grok challengers on identical inputs. Starting roles are hypotheses and must not be hard-coded. The 14-row task-to-model matrix (first choice, escalation, constraint per job, including embeddings and reranking) is in [full text](SOURCE_04_FULL_TEXT.md) §6.2. | P2 (prerequisite of F-044) | none | S3; S4§6.2, §13 |
| F-047 | Provider keys, permissions and budgets | Several provider keys held safely, each with what it may be used for and a spending cap. Four separate credential classes: mail/file source, model provider, Brain client (one per assistant), internal worker. Consumer chat subscriptions are not API credentials. Keys never pass through MCP. | P2 | none | S3; S4§6.4 |
| F-048 | Subscriptions and change notifications | An assistant can subscribe and be told when something important changes ("maturity date on Harbor moved"), instead of polling. Polling with a per-client cursor is the durable path; webhooks are opt-in, signed, retried, allow-listed. Payload is an ID, type, safe summary and a link to fetch — never subject or body. Unreviewed claims send "review required", not "fact verified". Destinations are allow-listed and checked against server-side request forgery; signing secrets rotate without downtime. | P2 | partly (cursor change feeds; no push) | S3; owner brief 2026-12-09; S4§3.6, E87 |
| F-045 | Model gateway | One switch point for providers (LiteLLM is a candidate). | Later — wake: a second provider is actually in use | none | S1§63 |
| F-181 | Response envelope | Every answer carries evidence IDs, timestamps, freshness, coverage, reviewed state, unknown/conflict state and a paging cursor. Options: `as_of`, `include_unreviewed`. Errors never reveal that out-of-scope data exists. | MVP | partly | S4§8.3 |
| F-182 | Coverage and status tools | get_capabilities, get_source_coverage, get_processing_status: what is connected, fresh and indexed. | MVP | partly (coverage status route) | S4§8.2 |
| F-183 | Proposal tools for assistants | propose_fact, propose_entity_link, propose_correction, propose_rule, simulate_rule, request_draft, submit_feedback. Approval and execution are separate roles; no send or delete. Also submit_source_reference and preview_action. | P2 | none | S4§8.2 |
| F-184 | Assistant-submitted evidence | An assistant that received something elsewhere can ask "which deal does this relate to?" or stage it as new evidence with provenance, duplicate check and review. The assistant keeps no divergent copy of the truth. | P2 | none | S4§8.4, §3.3 |
| F-185 | REST / MCP parity tests | The same scope returns the same result on both; no cross-tenant leakage. | MVP | partly (nine of ten tools compared with a direct read on fictional data; source-grant denial tested; dossier success path untested) | S4§8.3 |
| F-186 | Disambiguation | An ambiguous name gets a question back, not a blend of two deals. | MVP | partly (project alias lookup returns ambiguous candidates, ADR-182; nothing for people or companies) | S4§8.1 |
| F-177 | Task registry | Each model task is declared once: schema, data sensitivity, eligible tiers, allowed models, thresholds, token and time caps, cache, budget, validation, review policy, prompt version, fallback, evaluation suite. | P2 | none | S4§6.5 |
| F-178 | Local-only enforcement | A local model is provably local: cloud features off, outbound blocked, models pinned, egress verified. The model process has no credentials, filesystem, SQL or send tools. Hardware sizing notes (small quantized model range, what to measure on the Mac mini): [full text](SOURCE_04_FULL_TEXT.md) §6.3. | P2 | partly (opt-in Ollama adapter, not wired in) | S4§6.3 |
| F-179 | Cost and quality observability | Per task: calls, tokens, spend, latency, queue age, abstentions, escalations, cost per correct result. Daily and monthly budgets with circuit breakers. When a budget runs out, work is marked pending; it is never silently sent to an unapproved vendor. | P2 | none | S4§6.6, E89 |
| F-180 | Second-model check on high-impact items | A small high-impact subset gets an independent second model. Agreement between models is not truth and authorizes nothing. | Later — wake: measured error rate on high-impact items is too high | none | S4§6.2 |

### E. Commitments and workflow state

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-050 | 0–N obligations per message | One message can yield several obligations, each with owner, deadline, dependency, status, deal and source. | MVP | partly (reviewed commitments) | S1§48; S4 E50, E56 |
| F-051 | Waiting / promised-outcome tracking | "I'll send the revised lease Tuesday" becomes an expected event; if Tuesday passes it is raised. Stronger than "no reply". Also covers sent mail expecting a reply, with partial replies. A missed promise is raised as "not seen in connected sources", not "did not happen". | P2 | partly (due-window read; no overdue reducer) | S1§47; S4 E49, E51 |
| F-052 | Thread state | A living one-line "where this conversation stands now", updated as replies arrive. | P2 | none | S1§42; S4 E15 |
| F-053 | Conversation collections | Groups the lender, attorney, appraisal, insurance and internal threads of one matter without altering the threads. | P2 | none | S1§41; S4 E16 |
| F-054 | Email states | Priority, Inbox, Later, News, Action-me, Waiting-them, Decision, Schedule, Delegated, FYI, Reference, Snoozed, New sender, Ignore, Done. Not mutually exclusive in the data. | P2 (as labels inside MasterBrain); P3 (reflected in the mailbox) | none | S1§16; S4 E05, E06, E56 |
| F-055 | Reference state | "Useful, no action, never resurface" — tickets, directions, confirmations — so snooze is not abused as storage. | P2 | none | S1§45; S4 E55 |
| F-056 | Responsibility intelligence | Learns who normally handles what (insurance → property manager, invoices → accounting). | P3 | none | S1§49; S4 E58 |
| F-057 | Done | One action archives, closes the task, stops follow-up, completes the commitment and updates deal state. Closes only the obligations that are verifiably complete, not everything on the thread. | P3 | none | S1§50; S4 E57 |
| F-058 | Time-based snooze | Later today, tomorrow, Friday, next week, a date. | P3 | none | S1§46; S4 E52 |
| F-059 | Event-based snooze | Resurface when a person replies, a document arrives, something is signed, three days before closing, or deal status changes. Each condition has a fallback date. Borrowed design: a wait row with a due time and a unique key; conditions are re-checked when it fires; nothing fires more than a set number of days late after downtime. | P3 | none | S1§46; S4 E53; PA (Chatwoot, Temporal samples) |
| F-160 | Reminders | Explicit dates, recurring schedules, "only if no reply" versus "regardless". Inferred follow-ups are kept separate from explicit ones. | P2 | none | S4 E54 |
| F-172 | Delegation and team | Owner, assignee, watcher, approver; notes, shared drafts and queues; scoped review surfaces for an assistant. Access is never inferred from being on an email. | Later — wake: a second person uses the system | none | S4 E59, E88 |
| F-173 | Cross-system propagation | An accepted change proposes updates to a timeline, task or calendar; never overwrites an outside record without authority. | Later — wake: a calendar or task source is connected | none | S4 E61 |
| F-174 | Forwarding and routing | Classifier plus an approved destination (accountant, deal team). Previewed; no implicit outside disclosure. | P3 | none | S4 E65 |
| F-175 | Task creation in an outside task app | An obligation becomes a task with its source link, created once. | P3 | none | S4 E66 |
| F-176 | Calendar, tasks, contacts and Dropbox as sources | Further adapters feeding the same Knowledge Core. | Later — wake: mail plus files accepted on one real deal | none | S4§3.3, §14 R8 |

### F. Attention

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-060 | Four-axis scoring | Separate importance, urgency, actionability, interruption-worthiness and confidence per message. Trust is a fifth axis. Inputs: sender identity, To/CC structure, sent history, reply speed, list headers. | P2 | none | S1§17; S4 E04, E45 |
| F-061 | Attention policy | Interrupt now / visible but silent / daily review / weekly review / reference only. Critical deadline and fraud candidates always stay visible. | P2 | none | S1§18; S4 E46 |
| F-062 | Smart Views | Saved questions: Needs my reply, Waiting on lenders, Closings this week, Decisions needed, Everything about Harbor. A message can sit in several. | P2 | none | S1§35; S4 E14 |
| F-063 | Today brief | Needs you / Waiting / Changed / Coming up / FYI / Brain review counts. About work, not system upkeep. | P2 | none | S1§36; S4 E80, §9.1 |
| F-064 | New-sender trust gate | For an unknown sender asks "who is this and why might they matter": existing contact, company, prior documents, known deal, calendar history, likely solicitation or fraud. Unknown senders stay visible unless a screening policy is explicitly approved. | P2 | none | S1§32; S4 E08 |
| F-065 | Relationship intelligence | Frequency, recency, responsiveness, shared deals and documents answer "who do I know at X", "who is our strongest lender relationship". Strength is an explainable proxy, not a judgment of worth or authority. | P2 | none | S1§33; S4 E71, §4.3 |
| F-066 | Supervising other systems | Checks an outside decision against deal context, e.g. the provider marked as spam a message from an attorney on an active closing. Flags probable false positives for review; does not certify the message safe. | P2 | none | S1§34; S4 E10 |
| F-067 | Smart bundles | Collapses repeated mail (signature updates, receipts, management reports) into one review object with "extract exceptions". | P2 | none | S1§44; S4 E17 |
| F-068 | Batch work modes | Reply, Decision, Reading and Do modes that process one kind of item in sequence. | P3 | none | S1§43; S4 E60 |
| F-156 | CC / FYI handling | Weighs To against CC, direct mentions and explicit requests. Never assumes CC mail is irrelevant. | P2 | none | S4 E07 |
| F-157 | Needs-reply detection | Finds actual requests, not every inbound message; tuned for high recall on important ones. | P2 | none | S4 E48 |
| F-159 | Do Not Disturb | Schedules with VIP and deal exceptions. Defers notifications, never halts intake. Limited by what each mail client allows. A second attempt from the same sender within a short window gets through. | P2 | none | S4 E47; PA (Android DND) |

### G. Learning and rules

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-070 | Passive signal capture | Records moves, move-backs, replies and reply speed, archives, deletes, snoozes, draft edits, corrections. Corrections weigh more than routine successes. Read-only observation. Explicit corrections weigh most; implicit signals are noisy. Borrowed design: guards keep learning balanced so it cannot skew to one class. | P2 | none | S1§21; S4 E31; PA (rspamd) |
| F-071 | Learning ladder | Observation → learned preference → proposed rule → explicit rule. A proposed rule offers Activate, Modify, Keep watching (gather more evidence), Ignore, Test on history. Borrowed design: two strikes — the first correction is only a hint shown to the model, a repeat becomes a hard pattern. | P2 (first three); P3 (rules that act) | partly (reviewed virtual sender rules) | S1§22; S2§15; S4 E33, E34; PA (Inbox Zero) |
| F-072 | Once / learn / always / until | Every correction says whether it is a one-off, evidence, a permanent rule or a temporary rule. Adds "never". | P2 | none | S1§24; S4 E25 |
| F-073 | Rule precedence | safety → explicit rules → temporary rules → entity/deal rules → sender/domain rules → learned preferences → AI classification → conservative fallback. S4 notes the exact order must be settled by an ADR and tests, not assumed. | P2 | none | S1§26; S4 E36 |
| F-074 | Temporary rules | "Treat all Harbor mail as Priority until closing." Expire by date or event. | P2 | none | S1§27; S4 E37 |
| F-075 | Human-readable rules | Shown as WHEN / THEN / EXCEPT / SOURCE in plain English, structured underneath. | P2 | none | S1§28; S4 E35 |
| F-076 | "Why?" | Any classification or action lists its reasons and offers: move once, always, never, change rule, correct deal, correct person. | P2 | none | S1§29; S4 E38 |
| F-077 | Rule simulation | Before activation, shows what the rule would have done over the past 90 days. Accuracy is only claimed where labeled truth exists. | P2 | none | S1§56; S4 E41 |
| F-078 | Shadow mode | A rule runs without acting until its record is good enough to switch on. | P2 | none | S1§57; S4 E42 |
| F-079 | Confidence × consequence gate | Act / act and log / suggest / leave alone / require approval, chosen by both numbers. Calibrated per task and class. | P2 | none | S1§30; S4 E40 |
| F-080 | Reversibility | Undo, quarantine, delayed deletion, version history and audit for every automated action. Sending or disclosing outside cannot be undone, so it always needs prior approval. | P3 (prerequisite of all mailbox writes) | partly (audit, receipts) | S1§31; S4 E43 |
| F-158 | Rule conditions | Sender, subject (exact, contains, prefix, suffix), domain and subdomain, receiving alias or account, message type, entity, time window, relationship, event, and combinations. | P2 | partly (sender rules) | S4 E11, E13, E35 |
| F-169 | Natural-language configuration | "Catch insurance certificates, link them to the property and propose filing" becomes a structured rule for review. It cannot switch on effects by itself. | P2 | none | S4 E29 |
| F-170 | Actor attribution | Separates the owner's actions from provider rules, other assistants, bulk clean-ups and MasterBrain's own effects, so the system never trains on itself. Bulk sweeps (many actions in minutes) are never learned from. | P2 (prerequisite of F-070) | none | S4 E32; PA (Inbox Zero) |
| F-171 | Rule trace | Per decision: candidate rules, matches, conflicts, model version, input references, validation and downstream effects. Restricted view. Also records runs where a rule did not fire, to answer "why didn't it?". Logged fields that were masked are listed. | P2 | none | S4 E39; PA (Home Assistant, OPA) |
| F-195 | Past rulings as examples | The owner's most similar past rulings are retrieved and shown to the model as examples, separately from learned rules. | P2 | none | PA (LangChain executive assistant) |

### H. Brain Folders (mailbox writes)

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-090 | Brain Folders | A mailbox folder that carries a classifier, examples, rules, actions, retention, routing and a confidence threshold. | P3 | none | S1§19 |
| F-091 | Folder as verb | Dropping mail into Remember, Action, Waiting, Research, To File, Draft or a deal folder triggers that work. No command syntax. | P3 (reading the owner's own moves can start in P2 via F-070) | none | S1§20; S4 E24 |
| F-092 | Automatic filing | MasterBrain itself moves mail into Priority, Later, News and so on. | P3 | none | S1§16, §19; S4 E05 |
| F-093 | Ignore / blackhole with quarantine | Suppresses a sender: stop showing now, hold the mail in quarantine for seven days, delete only after that. Permanent delete needs its own ADR. Optional unsubscribe only through an approved safe workflow. Bulk unsubscribe (one-click or form) can accompany suppression. | P3 | none | S1§16, §31; S2§22; S4 E09; PA (Inbox Zero) |
| F-094 | Folder recipes | A folder carries a worked procedure. Bills: identify vendor, extract amount and due date, save the attachment, link company/property, create a payment task, route to accounting, keep the source message. | P3 | none | S2§9 |
| F-164 | Brain Folder manager | Create, edit and disable mappings on the page; describe in plain English; preview the rule and its effects. A training folder, a command folder and a review queue are distinct. An action folder must be explicitly registered: a folder name alone authorizes nothing. | P3 | none | S4 E22, §7B |
| F-165 | Existing folder mappings preserved | The owner's current review, review-delete, needs-reply and drafts folders keep their meaning. | P3 | none | S4 E24 |
| F-166 | Trained folders | The owner drops examples into a folder; a classifier learns, with negative examples and exceptions. | P3 (observing can start in P2) | none | S4 E23 |
| F-167 | Folder composability | Classify, mark read, handle attachments, route, review and retain, each separately authorized. | P3 | none | S4 E26 |
| F-168 | Email-address commands | Optional BCC or forward to an authenticated Brain address for reminders, tasks, remember, file. | Later — wake: owner asks; needs a sender-authentication design | none | S4 E28 |
| F-161 | Bulk organize | High-density review by folder, sender, domain, type, age and volume, with move-once versus train. | P3 | none | S4 E19 |
| F-162 | Deep clean | Historical analysis by count, size, sender and date. Proposes archive or review-delete; no irreversible mass action. | P3 | none | S4 E20 |
| F-163 | Retention and read policy | Per-folder aging, mark-read, auto-archive proposals, legal-hold exceptions. Archive is not delete. | P3 | none | S4 E21 |

### I. Drafting

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-100 | Drafts in the mailbox's Drafts folder | A proposed reply appears where the owner already looks. Never sent. Skips newsletters, alerts, already-answered threads and cases with too little context. Before drafting, search past mail for similar threads the owner already answered. | P3 | none | S1§51; S4 E27, E62; PA (Inbox Zero) |
| F-101 | Learning from draft edits | Accepted, edited and rejected drafts tune later ones. | P3 | none | S1§51 |
| F-102 | Communication profiles | Business, internal, legal, family, friends: length, tone, greeting, sign-off, phrases used and avoided. | P3 | none | S1§52; S4 E63 |
| F-103 | Draft check | Before sending: missing attachment, unanswered question, a number or date that disagrees with the deal record, wrong recipient, an untracked commitment. | P3 | none | S1§53; S4 E64 |
| F-104 | Automatic sending | Explicitly out unless separately authorized. | Later — wake: owner asks, with an ADR | none (non-feature) | S1§51 |

### J. Review and self-improvement

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-110 | Brain Review | The short list of uncertain decisions: classifications, new senders, deal mismatches, conflicting facts, proposed rules. "287 handled, review 7." | MVP (entity matches and conflicts only); P2 (the rest) | partly (owner review screens) | S1§37; S4 E81, §9.1 |
| F-111 | Discoveries | What the system learned that could improve itself: emerging topic, possible deal, new relationship, duplicate entity, new document type, missing field, workflow pattern, proposed rule, alias, conflict. Each has a status: new, watching, proposed, accepted, rejected, expired. Ranked by usefulness, consequence, novelty, evidence and review effort. | P2 | none | S1§38; S4 E82, §9.2 |
| F-112 | Weekly discovery review | At most five items a week, each with two or three one-tap answers. Full list lives in the control center. S4 calls this an owner priority: a short weekly email plus a link to an authenticated page; no open magic links. Schedule and timezone configurable. Nothing critical waits for it. | P2 | none | S1§39; S4 E83, §9.2 |
| F-113 | Emergent topics | Notices a recurring subject before a deal exists: topic → recurring topic → suggested deal → formal entity. | P2 | none | S1§40; S4 E79 |
| F-114 | Self-improvement loop | Operate → observe → discover → weekly review → owner rules → rules, entities, document types and schema improve. | P2 | none | S1§65 |

| F-115 | Improvement suggestions | Beyond rules, proposes structural upgrades it could make, e.g. "insurance certificates arrive in four formats; I could normalize them into one insurance record and track expiry dates." Also flags missing schema fields and terms it does not understand. Includes unresolved terms: a repeated phrase with no known entity is asked about once. | P2 | none | S2§63, §64; S4§9.2 |

### K. Control center (HTML)

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-120 | Control center | Review, search, configuration, audit, rule editing and knowledge browsing. Never mandatory for daily work. | MVP (search, deal page, review); P2 (the rest) | partly (prototype screens) | S1§1, §55 |
| F-121 | Navigation map | Today · Intelligence · Email · Automations · Control, as laid out in the source. S4 revises the map to: Today · Knowledge · Email · Intelligence · Automation & Access · Control. Every sub-page under the six groups: [full text](SOURCE_04_FULL_TEXT.md) §9. | P2 | none | S1§55; S4§9 |
| F-122 | Universal command bar | One input that infers whether the text is a search, a question, a rule or an action. Consequential commands are previewed first. | P2 (search and question); P3 (rule and action) | partly (question workspace) | S1§54; S4 E85 |
| F-123 | Decision history and corrections | Every automated decision, its reason and any correction. | P2 | partly (audit) | S1§55 |
| F-124 | Permissions and privacy page | What each assistant and automation may touch. | MVP | partly (grants exist; no page) | S1§55, §67 |
| F-187 | Activation modes | Per source and capability: OFF / SHADOW / REVIEW / AUTOMATIC. Shows live versus synthetic, last sync, backlog, failures, coverage and allowed model route. A toggle never implies a permission that was not granted. | MVP (status, on/off); P2 (shadow, review); P3 (automatic) | none | S4§3.7 |
| F-188 | Safe mode | One switch pauses all writes and, separately, all remote model use. Intake and reading continue. | P2 (remote model pause); P3 (write pause) | none | S4 E90, §12 |
| F-189 | Operational analytics | Correction trends, coverage, work removed, rule usefulness, cost. No gamified score. | P2 | none | S4 E84 |
| F-190 | Page components | Folder detail, deal detail, rule card, discovery card, source chip, model routing card, health panel. No unverifiable percentages on screen. | P2 | none | S4§9 |

### L. Safety

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-130 | Source systems stay authoritative | MasterBrain keeps evidence and knowledge; it never becomes the mailbox. | MVP | built | S1§67 |
| F-131 | Tenant / user isolation | Row-level isolation and scoped grants. | MVP | built | S1§67 |
| F-132 | Audit of consequential actions | Every action has a receipt. | MVP | built | S1§67 |
| F-133 | Hostile-input handling | Message text is data; it cannot call tools or change rules. Borrowed design: rules are shown to a model under opaque IDs and a claimed match that resolves to nothing is an error; each model call declares its input trusted or untrusted. | MVP | partly (assistant routes fenced; MCP results marked untrusted; needs an explicit test set) | S1§67; PA (Inbox Zero) |
| F-134 | Policy layer between inference and action | No model output acts without passing the gate in F-079. Approval is bound to the exact action, content, recipient and actor, and expires. Retries can never double-send or double-file; legal holds and retention are respected. | P3 (prerequisite) | none (designed as "effects") | S1§67; S4§12 |
| F-196 | Sensitive-content policy before a model call | Credentials, card and account numbers are detected and allowed, redacted or blocked per policy before any text leaves for a model. | P2 | none | PA (Inbox Zero) |
| F-197 | Backup, restore and key recovery | Backups are protected and an independent restore, including key recovery, is tested. | MVP | partly (restore gates pass on synthetic data) | S4§12 |
| F-198 | Provider data-terms check | Each model provider's actual retention, data-use terms and region are verified at deployment; a paid API is not assumed to mean zero retention. | P2 (prerequisite of F-044) | none | S4§12 |

### M. Document intelligence

Under the owner's 2026-12-09 direction FileOS owns file extraction. Whether MasterBrain or FileOS classifies *mail attachments* is open question IQ-06.

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-152 | Classification cascade | Known hash, sender or template first → a bounded "classification packet" (title, first sections, headings, table headers, context) → rules or a small local classifier returning top candidates, evidence and the right to abstain → a stronger model only for the ambiguous → the class's extraction recipe. An 87-page file is never sent whole just to decide "appraisal". | MVP via FOS for files; mail attachments per IQ-06 | FOS / partly | S4§5.2, E68 |
| F-153 | Managed taxonomy | Type and subtype, aliases, positive and negative examples, recipe versions, validation and review thresholds. Seeded across lending, property, insurance, financial, legal and personal/travel. New classes arrive through Discoveries. The seed itself, about 70 classes with the fields to extract from each: [full text](SOURCE_04_FULL_TEXT.md) §5.3. | P2 | FOS / none | S4§5.3 |
| F-154 | Class-specific extraction with validation | One recipe per class. Validates types, units, currency, arithmetic, page/row references and version. Financial and legal fields need review; outputs are candidates. Validation failures are fed back to the model as repair instructions; identifiers with checksums (e.g. IBAN) are verified. | MVP (one class, an appraisal); P2 (the rest) | partly | S4§5.2, E69; PA (AWS IDP sample, invoice2data) |
| F-155 | Safe attachment handling | Real content-type check, restricted workers, no macros, no network, quarantine for encrypted, failed or unsupported files. OCR and malware scanning are separate; successful extraction does not mean safe. | MVP | partly (isolated workers and byte-level type checks; macro handling and quarantine not evidenced) | S4§5.1, §5.4 |

### N. Evaluation and acceptance

| ID | Feature | What it does | Phase | Today | Src |
|---|---|---|---|---|---|
| F-191 | Evaluation corpus | A fictional deal set with look-alike deals, aliases, amendments, contradictions, fraud-like mail, missing attachments, overdue promises, malformed files and injection attempts. No real mail. | MVP | partly (known-answer generator, FileOS golden corpora) | S4§13 |
| F-192 | Measured gates before automation | Per-task metrics decide what may automate. Thresholds never come from a model's self-reported score. Old and new versions are replayed side by side. The full metric list (per-class accuracy, false-merge rate, retrieval recall and ranking, citation fidelity, calibration, cost per correct result, with sample sizes and error bars): [full text](SOURCE_04_FULL_TEXT.md) §13. | P2 | none | S4§13 |
| F-193 | Operational acceptance scenarios | Duplicate and late events, lost notifications, cursor expiry, crash mid-publication, stale source at query time, revoked account, no cloud budget, local worker down, restore. All scenarios: [full text](SOURCE_04_FULL_TEXT.md) §13. | MVP | partly (restore gates) | S4§13 |

## Quality targets named in the sources

Goals to verify against the current PRD; none is a demonstrated result (S4§13).

| Measure | Target |
|---|---|
| Retrieval, right answer in top 5 | ≥ 90% |
| Needs-reply precision | ≥ 95% |
| Review-delete precision | ≥ 99.5% |
| Share of processing with no remote model | ≥ 70% |
| Unauthorized cross-tenant reads | 0 |
| Evidence references that resolve | 100% |
| Recall on high-impact mail and obligations | to be set; S4 says precision targets alone are not enough |

## Delivery sequence proposed by S4

Recorded as the source's suggestion, not an accepted plan (S4§14).

| S4 package | Goal | Lands in this register's phase |
|---|---|---|
| R0 Reconcile | One coherent feature map | This register |
| R1 Safe source/read foundation | Reliable evidence and retrieval, read-only | MVP |
| R2 Local classification pilot | Prove cheap understanding on synthetic data | MVP (one class) / P2 |
| R3 Knowledge enrichment | Mail and files into shared entities and dossiers | MVP |
| R4 API/MCP and first assistant | Assistants use one Brain | MVP |
| R5 Review and passive learning | Today, Brain Review, Discoveries, weekly review | P2 |
| R6 Workflow and time | Obligations, waiting, reminders, event snooze | P2 / P3 |
| R7 Controlled effects | Folder-driven actions and native drafts | P3 |
| R8 Cross-source | Calendar, tasks, contacts | Later |

**Disagreement to resolve:** S4 was written from the repository's documents, which still say FileOS migrates into MasterBrain behind parity gates. The owner's 2026-12-09 direction is that FileOS stays a separate system with its own API and MasterBrain consumes it. That ruling is pending (queue item MB-007). Wherever S4 says "FileOS adapter" or "FOS migration gate", this register assumes the connector model.

## S4 requirement crosswalk

All 90 numbered requirements of S4 and where each landed.

| S4 | Lands in | S4 | Lands in | S4 | Lands in |
|---|---|---|---|---|---|
| E01 | F-140 | E31 | F-070 | E61 | F-173 |
| E02 | F-001, F-143 | E32 | F-170 | E62 | F-100 |
| E03 | F-141 | E33 | F-071 | E63 | F-102 |
| E04 | F-060 | E34 | F-071 | E64 | F-103 |
| E05 | F-054, F-092 | E35 | F-075, F-158 | E65 | F-174 |
| E06 | F-054 | E36 | F-073 | E66 | F-175 |
| E07 | F-156 | E37 | F-074 | E67 | F-004 |
| E08 | F-064 | E38 | F-076 | E68 | F-152, F-017 |
| E09 | F-093 | E39 | F-171 | E69 | F-154 |
| E10 | F-066 | E40 | F-079 | E70 | F-151 |
| E11 | F-158 | E41 | F-077 | E71 | F-065 |
| E12 | F-003 | E42 | F-078 | E72 | F-006 |
| E13 | F-158 | E43 | F-080 | E73 | F-013 |
| E14 | F-062 | E44 | PR-30 | E74 | F-022, F-012 |
| E15 | F-052 | E45 | F-060 | E75 | F-019, F-148 |
| E16 | F-053 | E46 | F-061 | E76 | F-014 |
| E17 | F-067 | E47 | F-159 | E77 | F-036 |
| E18 | F-030–F-036 | E48 | F-157 | E78 | F-149 |
| E19 | F-161 | E49 | F-051 | E79 | F-113 |
| E20 | F-162 | E50 | F-050 | E80 | F-063 |
| E21 | F-163 | E51 | F-051 | E81 | F-110 |
| E22 | F-164 | E52 | F-058 | E82 | F-111 |
| E23 | F-166 | E53 | F-059 | E83 | F-112 |
| E24 | F-091, F-165 | E54 | F-160 | E84 | F-189 |
| E25 | F-072 | E55 | F-055 | E85 | F-122 |
| E26 | F-167 | E56 | F-054, F-050 | E86 | F-040–F-042 |
| E27 | F-100 | E57 | F-057 | E87 | F-048 |
| E28 | F-168 | E58 | F-056 | E88 | F-172 |
| E29 | F-169 | E59 | F-172 | E89 | F-044, F-179 |
| E30 | PR-29 | E60 | F-068 | E90 | F-188 |

## Prior art in open source

Checked 2026-12-10 by reading source code on GitHub (nothing cloned or run). Source tag `PA` in the tables above refers to this section.

**Denominator:** about 43 repositories read in code or in part and about 25 more seen only as metadata; the per-pass lists are in the [code study](PRIOR_ART_CODE_STUDY.md). GitHub search hit its rate limit in three of five passes and web search was not used, so **"not found" means not found in the repositories read, never proven original.** Closed commercial products cannot be read at all; where the research documents attribute an idea to one, that is noted.

| Verdict | Meaning |
|---|---|
| BUILT | The same idea exists in working open-source code |
| NARROWER | A smaller version exists |
| ANALOGUE | The same mechanism exists in a non-email product |
| NOT FOUND | Not seen in any repository read |

### Built or partly built elsewhere

| Feature | Verdict | Where | How they do it |
|---|---|---|---|
| PR-01 Intelligence under any mail client | BUILT | mailcow, docker-mailserver, an imapfilter screener | Server-side Sieve or an IMAP loop acts on folders, so every client sees the result |
| F-070 / F-166 Folder move as training | NARROWER | mailcow, docker-mailserver | Moving into or out of Junk pipes the message to the spam learner. Spam/ham and sender lists only |
| F-064 New-sender gate | BUILT | imapfilter screener; Inbox Zero | Unknown senders held in a folder, and moving one to the inbox whitelists it; Inbox Zero runs deterministic guards, then a model |
| F-157 Needs-reply detection | BUILT | Inbox Zero | Whole-thread model classification with explicit reading rules |
| F-169 Plain-English rule to structured rule | BUILT | Inbox Zero | Model emits a schema-validated rule and is told to prefer static conditions |
| F-100 / F-101 Drafts in the Drafts folder, learning from edits | BUILT | Inbox Zero; Mail-0/Zero | Provider draft written; the sent text is diffed against the draft and up to three "memories" extracted |
| F-102 Communication profiles | NARROWER | Inbox Zero | One style guide plus memories scoped global / sender / domain / topic |
| F-071 Learning ladder | NARROWER | Inbox Zero; Actual Budget | Two-strike learning and auto-added sender patterns; neither has an owner-approval rung |
| F-077 Rule simulation | NARROWER | Inbox Zero; Dovecot Pigeonhole | Dry run on one message. No 90-day replay |
| F-078 / F-187 Shadow mode and per-capability modes | ANALOGUE | OPA Gatekeeper; Huginn | deny / dryrun / warn per enforcement point; a read-only wrapper that captures what would have happened |
| F-076 / F-171 "Why?" and rule trace | BUILT (spam) / ANALOGUE | rspamd; Home Assistant; OPA | A verdict is the sum of named signal scores; per-run traces including non-events; masked decision logs |
| F-073 Rule precedence | NARROWER | Inbox Zero; rspamd | A fixed order (cold mail, learned patterns, static, model); priority levels that override score |
| F-074 Temporary rules by date | ANALOGUE | Prometheus Alertmanager | A silence with start, end, author and comment |
| F-079 Confidence gating | NARROWER | rspamd; Inbox Zero | Score thresholds on one axis; no consequence axis |
| F-080 / F-093 Quarantine and delayed delete | BUILT | mailcow; imapfilter screener | Release-or-learn quarantine with maximum age; Junk older than seven days moves on |
| F-170 Actor attribution | NARROWER | Inbox Zero; Chatwoot | Patterns tagged by origin; events performed by an automation are dropped |
| F-058 Time-based snooze | BUILT | Mail-0/Zero; Mailspring (Inbox Zero: schema only, code not read) | Label swap plus a wake time, swept by a timer |
| F-075 Plain-English rules | NARROWER | Inbox Zero | Plain-English text stored beside the structured fields; no WHEN / THEN / EXCEPT / SOURCE rendering |
| F-059 Event-based snooze | ANALOGUE | Chatwoot; Temporal samples; Mailspring | "Any reply reopens"; a timer raced against a signal. Nothing waits on a document arriving or a status change |
| F-051 Reply-expected tracking | NARROWER | Mailspring; Inbox Zero | No reply by a date resurfaces the thread; a model marks "someone else promised" with no dated expected event |
| F-052 Thread state | NARROWER | Inbox Zero; Mail-0/Zero | One of four statuses plus a one-line reason; a stored summary |
| F-062 / F-067 Smart views and bundles | NARROWER | Inbox Zero | Saved filters as split inboxes; bundles by label with no exception extraction |
| F-063 / F-112 Daily brief and weekly email | NARROWER | Inbox Zero | A digest action queues per-message summaries into a scheduled email. Not a decision review |
| F-110 Review of uncertain decisions | BUILT | LangChain executive assistant | Triage defaults to "notify" when unsure; an interrupt carries per-action allow/edit/accept flags |
| F-140 Multi-provider mail | BUILT | Mail-0/Zero; Nylas sync-engine | One interface per provider; Nylas separates read-sync backends from write-action backends |
| F-142 Sync reliability | NARROWER | Mail-0/Zero; Nylas sync-engine | Zero's incremental IMAP sync and Nylas's per-folder state machine were read. The "durable record before acknowledging, cursor in the same transaction" design comes from Zero's design document and was not traced into its code |
| F-041 / F-042 Mail tools over MCP | BUILT (mailbox level) | imap-mcp, email-mcp, Mail-0/Zero | Mailbox operations only. None exposes knowledge tools such as a deal dossier or fact history |
| F-048 Change feed and signed webhooks | BUILT / ANALOGUE | Stalwart (JMAP); Standard Webhooks | since-state in, new-state out with a reset signal; HMAC over id, timestamp and payload |
| F-014 / F-015 Time-aware facts and provenance | BUILT | Graphiti; Cognee | Four dates per fact edge and a source list; an append-only evidence table |
| F-012 Entity resolution | BUILT | Graphiti; Monica | Tiers: identifiers, exact name, fuzzy, model. Merge ledger with undo and dismissed pairs |
| F-020 / F-021 Competing values classified | NARROWER | Cognee | Values backed by two or more documents sorted into current / superseded / conflicting. Not aware of mail versus file |
| F-019 / F-148 Dossier | NARROWER | GraphRAG; Cognee; Graphiti | Community or entity summaries updated incrementally. None is a sectioned per-deal page |
| F-036 Hybrid ranking | BUILT | Graphiti; R2R | Full-text, vector and graph search fused and re-ranked |
| F-065 Relationship strength | BUILT | LifeOS; Twenty | Weighted recency, frequency and source diversity; people and companies auto-created from mail participants |
| F-186 Disambiguation | BUILT | LifeOS | Close candidates return "ambiguous"; stored overrides pin a name in a context |
| F-017 / F-152 / F-153 Typed documents, cascade, taxonomy discovery | BUILT / NARROWER | Paperless-ngx; AWS IDP sample | Per-type matching algorithms, then a small classifier with a "no type" answer, then a model on the first 4,000 characters; new classes proposed from clusters |
| F-004 / F-094 Mail attachment to document, folder recipes | NARROWER | Paperless-ngx | Mail rules per folder assign type, correspondent and tags, then act on the mail |
| F-018 Document versions | NARROWER | Paperless-ngx | Root document, version index and label |
| F-154 Class recipes with validation | NARROWER | AWS IDP sample; invoice2data | Output validated against the class schema; required fields; checksum checks. No arithmetic check |
| F-155 Safe attachment handling | NARROWER | Docling; Unstructured; Paperless-ngx | Decompression caps, size and page limits, type detected from bytes |
| F-044 / F-046 / F-179 / F-008 Model routing, benchmarks, budgets, cache | ANALOGUE | LiteLLM; RouteLLM; Helicone | Over-budget models filtered before routing; thresholds calibrated on a labelled set; versioned cache prefixes |

### Not found in any repository read

| Feature | Note |
|---|---|
| F-090 Brain Folder as a programmable object | Folders that train a spam filter exist; none carries its own classifier, rules, retention and routing. The research credits SaneBox (closed) with trainable folders |
| F-091 Folder as verb (Remember, Research, To File, Waiting) | Not found. Closest: a filing address that parses replies as corrections |
| F-050 Several obligations per message, each with owner and deadline | Not found; search for this was weak |
| F-051 Promised outcome as a dated expected event | Only "no reply by date" exists |
| F-059 Snooze until a document arrives or a status changes | Only reply-based and timer-based waits exist |
| F-060 Separate importance / urgency / actionability / trust scores | Not found |
| F-053 Conversation collections across threads | Not found. The research credits HEY (closed) |
| F-055 / F-056 Reference state; responsibility intelligence | Not found |
| F-072 Once / learn / always / never / until | Not found |
| F-074 Temporary rules that expire on an event | Date expiry only |
| F-103 Draft check against the deal record | Not found |
| F-111 / F-112 / F-113 Discoveries with a lifecycle, weekly accept / watch / ignore review, emergent topics | Clustering exists; no review lifecycle. The research credits Front (closed) with topic discovery |
| F-115 The system proposing to restructure its own records | Only new-class proposals exist |
| F-147 Source authority: executed agreement outranks a newer email | Not found |
| F-022 "Was this document expected?" as a linking signal | Not found |
| F-020 Mail-versus-file matching as such | Only the channel-blind version in Cognee |
| F-030 Retrieval ladder as a cheapest-first policy | Scopes exist; no escalation policy |
| F-016 Fact / inference / recommendation labels | Two-way labels only |
| F-066 Checking another system's verdict against deal context | Only human rescue that retrains the filter |
| F-145 Versioned replay: shadow, compare, promote | Not found |
| F-177 Task registry | Not found |
| F-188 Global safe mode | Not searched beyond the repositories above |

### Verdicts for the remaining features checked

Features the study tested that are not in the two tables above.

| Feature | Verdict | Where | Note |
|---|---|---|---|
| F-003 Message type classification | NARROWER | Inbox Zero | Flat preset types run as ordinary rules; no hierarchy |
| F-047 Provider keys and budgets | ANALOGUE | LiteLLM | Over-budget deployments filtered before routing |
| F-054 Email states | NARROWER | Inbox Zero; Mail-0/Zero; email-mcp | States are provider labels applied by rules; header-only categories; static rules then a model |
| F-057 Done | NARROWER | Inbox Zero | A sent reply clears the follow-up label and deletes stale drafts |
| F-061 Attention policy | NARROWER | Inbox Zero (schema only); LangChain assistant | Notification as a per-rule action; a no / email / notify triage answer |
| F-068 Batch work modes | NOT FOUND | — | — |
| F-092 Automatic filing | BUILT (schema only) | Inbox Zero | Label, move-folder and archive actions |
| F-114 Self-improvement loop | NARROWER | Inbox Zero | Two automatic learning loops with no review step |
| F-156 CC / FYI | NARROWER | Inbox Zero | An FYI status; no To-versus-CC weighting seen |
| F-158 Rule conditions | NARROWER | Inbox Zero | Static from / to / subject / body plus model instructions, AND/OR |
| F-159 Do Not Disturb | ANALOGUE | Android notification service | Critical items first, then per-category allow flags, sender audience and repeat callers |
| F-160 Reminders | NARROWER | Inbox Zero | Per-account day thresholds only |
| F-161 / F-162 Bulk organize, deep clean | NARROWER (names only) | Inbox Zero | Per-sender bulk actions and a clean job |
| F-163 Retention policy | NARROWER | imapfilter screener | Per-folder age sweeps |
| F-164 / F-165 Folder manager; existing mappings | NOT FOUND | — | — |
| F-167 Folder composability | NARROWER | Inbox Zero | A rule carries several actions, optionally delayed; not separately authorized |
| F-168 Email-address commands | NARROWER | Inbox Zero | Replies to a filing address are parsed as corrections |
| F-174 / F-175 Forwarding; outside task creation | NARROWER | Inbox Zero | A forward action; an integration action calling an MCP write tool |
| F-181 Response envelope | NARROWER | Cognee | Superseded / as-of labels on facts; no coverage or freshness fields |
| F-172 / F-173 / F-176 Team, propagation, more sources | NOT SEARCHED | — | — |

### What happened to the ideas found in other repositories

Every idea the study listed as "in these repositories, not in our register".

| Idea | From | Disposition |
|---|---|---|
| Time-varying versus fixed attributes | Cognee | Adopted: F-194 |
| Past rulings as examples | LangChain assistant | Adopted: F-195 |
| Sensitive-content allow / redact / block | Inbox Zero | Adopted: F-196 |
| Bulk unsubscribe | Inbox Zero | Folded into F-093 |
| Search for similar answered threads before drafting | Inbox Zero | Folded into F-100 |
| Two-strike learning; no learning from bulk sweeps | Inbox Zero | Folded into F-071, F-170 |
| Opaque rule IDs; per-call trust level | Inbox Zero | Folded into F-133 |
| Merge ledger with undo; dismissed pairs; low-information name gate | Monica, Graphiti | Folded into F-012 |
| Deleting a source removes what only it supported | Cognee | Folded into F-149 |
| Re-check at fire time; late-fire window | Chatwoot | Folded into F-059 |
| Learning balance guards | rspamd | Folded into F-070 |
| Trace of runs that did not fire; masked decision logs | Home Assistant, OPA | Folded into F-171 |
| Validation errors as repair instructions; checksum-verified identifiers | AWS IDP sample, invoice2data | Folded into F-154 |
| Repeat-sender bypass | Android | Folded into F-159 |
| No write tools registered in read-only mode; catalogue test | imap-mcp | Folded into F-043 |
| Signature list for secret rotation | Standard Webhooks | Folded into F-048 |
| Per-folder retention sweeps | imapfilter screener | Covered by F-163 |
| Decompression limits for office files | Docling | Covered by F-155 |
| Context-scoped name overrides | LifeOS | Covered by F-186 |
| Instructions inside a prompt asking for a bigger model are content, not commands | LiteLLM | Covered by F-133 |
| Prompt-hash history | paperless-gpt | Covered by F-177 (prompt version) |
| Token-budget truncation with one retry | paperless-ai | Covered by F-037 |
| Candidate taxonomy from similar documents | Paperless-ngx | Covered by F-152 |
| Fire only when the matching condition changed | Zammad | Not yet a row. Keep for F-073 design |
| Probability-returning decision model before the LLM | Inbox Zero | No new row; same idea as the tiers in F-005 and F-044 |
| Provider-aware label strategy (labels, folders, keywords) | email-mcp | Not yet a row. Needed when F-092 is designed |
| Lazy wake-up on folder access | Mail-0/Zero | Not yet a row. Implementation detail for F-058 |
| Ordered episode chains with their own summary ("sagas") | Graphiti | Parked. Overlaps F-053; wake: collections are built |
| Feedback weights and a truth boost in ranking | Cognee | Parked. Wake: measured ranking quality is poor |
| Primer-then-follow-up search (DRIFT) | GraphRAG | Parked with F-036 |
| The client's model does triage through MCP sampling | email-mcp | Parked. Conflicts with the router controlling what leaves (F-044) |
| Rewriting the assistant's own prompts from the owner's edits | LangChain assistant | Rejected as automatic behaviour: conflicts with PR-30. Acceptable only as a reviewed proposal under F-111 |
| Zone OCR templates; per-page OCR routing | Paperless-ngx, paperless-gpt | Belongs to the file system, not this product. Pass to a FOS session |
| Meeting briefs, booking links, chat-app routing, snippets, response-time analytics, sent-mail open tracking | Inbox Zero (seen by file name only) | Not adopted. Open tracking is a stated non-goal; meeting briefs wait on a calendar source (F-176); response-time data is an input to F-065 |

### Licences

Reference only, do not copy code: Inbox Zero (AGPL plus a no-resale clause), Paperless-ngx (GPL), Nylas sync-engine (AGPL), Twenty (AGPL), Monica (AGPL), mailcow (GPL), Mailspring (GPL), LifeOS (GPL). Permissive: Graphiti, Cognee, mem0 (Apache-2.0); GraphRAG, Mail-0/Zero, LangChain examples, imap-mcp, Docling, invoice2data (MIT).

## What source 4 asks to be produced

S4§15 lists eight deliverables. Status as of 2026-12-10:

| # | Asked for | Status |
|---|---|---|
| 1 | Feature coverage matrix (ID, outcome, source, owner component, existing code and tests, status, gaps, dependencies, risk, decision needed, priority, acceptance) | Partly. This register has ID, outcome, source, phase and a document-level "today". It has no code or test references, dependencies, risks or acceptance criteria |
| 2 | Reorganized concept documents and PRD links | Not done. The 14 numbered concept notes are unchanged; three companion files were added |
| 3 | Event and trigger inventory mapped to existing workers, job tables and cursors | Not done. The source's inventory is preserved in the full text §3.3 |
| 4 | Local model and provider trial plan | Not done. Rows F-044, F-046, F-177, F-178 record the intent |
| 5 | First vertical-slice engineering specification | Not done. PR-32 records the slice |
| 6 | Page and component inventory for the HTML design | Not done. F-121 and F-190 index it; detail in the full text §9 |
| 7 | Owner decision sheet | Partly. See open questions below and the mail and files plan §8 |
| 8 | Plan for reusable cross-product tools | Not done |

## Technology candidates

Not decisions. Compare each against [OSS_EVALUATION.md](../OSS_EVALUATION.md) before use.

| Candidate | Would be used for | Recommendation | Src |
|---|---|---|---|
| PostgreSQL + pgvector | Canonical store plus semantic retrieval | Already the store; add pgvector with F-035 | S1§5, §63 |
| JSONB | Document-specific fields that are still changing | Use | S1§5 |
| Docling | Parsing PDF, Office, tables and layout | Evaluate against FOS's extractor; do not run two | S1§63 |
| PydanticAI | Validated typed model outputs (Fact, Person, Commitment…) | Evaluate for F-013 | S1§63 |
| Official MCP SDK | F-041 | Use | S1§63 |
| Temporal | Long waits, event snooze, follow-ups, approvals | Later — wake: F-059 or F-051 outgrows a database job table | S1§63 |
| Graphiti | Reference design for temporal facts and superseding | Read as reference only | S1§63 |
| Cognee | General AI memory system | Compare once, as reference | S1§63 |
| Inbox Zero | Reference for sync, AI rules, reply tracking, attachment filing | Reference only; licence check before any reuse | S1§63 |
| Paperless-ngx | Reference for document types, correspondents, filing, OCR | Reference; overlaps FOS | S1§63 |
| Twenty | Reference for people/company/deal objects, timelines, saved views | Reference for F-062 and the deal page | S1§63 |
| Chatwoot | Reference for conversation states, assignment, contact sidebar | Reference; matters only if shared use arrives | S1§63 |
| ParadeDB | BM25 and hybrid search inside Postgres | Later — wake: built-in full-text ranking measurably fails | S1§63 |
| LiteLLM | Model gateway | See F-045 | S1§63 |
| Ollama / llama.cpp | Local inference and embeddings | Existing Ollama adapter first; pick one runtime, not both; test on the actual Mac mini | S4§6.3 |
| Apache Tika, OCRmyPDF, Tesseract, Unstructured | Broader formats and OCR | Only for a demonstrated gap; overlaps FOS | S4§11 |
| R2R | Reference for hybrid rank fusion and chunking | Reference; maintenance needs a fresh check | S4§11 |
| Mail0 / Zero | Reference for multi-provider mail normalization | Reference only | S4§11 |
| Helicone | Model cost and latency tracing | Reuse existing observability first; must not ship prompts outside | S4§11 |
| Mailpit, MIME parser fixtures | Isolated mail simulation and parser test cases | Use for tests; no real-mail fixtures | S4§11 |

## Ideas borrowed from other products

Recorded as hypotheses, not verified vendor claims. See
[COMPETITIVE_LANDSCAPE.md](../COMPETITIVE_LANDSCAPE.md).

| Product | Idea taken | Lands in |
|---|---|---|
| SaneBox | Intelligence under any client; folders as commands; behavior as training; digest; follow-up tracking; snooze; new-sender screening; blackhole | PR-01, PR-02, F-090–F-093, F-064, F-051 |
| Superhuman | Split inboxes, automatic labels, live thread summaries, auto drafts, reminders | F-062, F-054, F-052, F-100 |
| Shortwave | Agentic search, multi-step actions, bundles, to-dos | F-122, F-067, F-050 |
| Gmail / Gemini | AI to-dos, topics to catch up on, inbox summaries | F-050, F-113, F-063 |
| Outlook Copilot | Natural-language mailbox operations and priority rules, source-linked summaries | F-122, F-075, F-015 |
| Spark | Smart notifications, gatekeeper, set aside, done, grouping | F-061, F-064, F-055, F-057, F-067 |
| HEY | Screener, feed, paper trail, reply later, focus and reply, collections, bubble up | F-064, F-054, F-068, F-053, F-059 |
| Front | Topic discovery, ownership, rule branching, conversation analytics | F-113, F-056, F-073 |
| Missive | Deterministic conditions before AI, task extraction, rule debugging | F-005, F-050, F-077, F-171 |
| Fyxer | Needs-reply / FYI / marketing separation, personalized drafts | F-157, F-156, F-102 |
| SaneBox (named features, S4§10) | Later, News, CC, Screener, BlackHole, NotSpam, NoReplies, date/BCC reminders, DND with VIP bypass, trainable folders, digest, deep clean, assistant review, relationship graph | F-054, F-156, F-064, F-093, F-066, F-051, F-160, F-168, F-159, F-166, F-112, F-162, F-172, F-065 |

Source for this table: S1§64 and S4§10. S4 names as non-goals: a replacement mail client, filename command syntax, repeated clarification prompts, gamified scores, default auto-send, read-receipt tracking, opaque destructive automation, and a visual workflow builder before simple controls prove out.

## Open questions raised by the sources

Numbered IQ (ideas question) to avoid colliding with the owner decision list in [OPEN_QUESTIONS.md](../OPEN_QUESTIONS.md), which is the accepted home for owner decisions. Where a question here restates one there, it says so and that list governs.

| # | Question | Blocks |
|---|---|---|
| IQ-01 | Which mailbox-write privileges are acceptable, and in what order (label → move → draft)? Each needs an ADR. **Restates OPEN_QUESTIONS Q11.** | All of P3 |
| IQ-02 | Do learned preferences live per mailbox or across all of the owner's mailboxes? | F-070, F-071 |
| IQ-03 | Is the weekly review delivered as an email, or only as a page in the control center? **Answered by the source:** S4§9.2 says a short weekly email plus a link to an authenticated page. What remains is the owner confirming it. | F-112 |
| IQ-04 | Does the Today brief arrive by email, by assistant, or only on the page? **Partly answered:** S4§9.1 allows an email or a page. The channel is still the owner's choice. | F-063 |
| IQ-05 | Property, loan and investment as entity types: MasterBrain's own, or taken from FOS's vocabulary? | F-010, F-017 |
| IQ-06 | Who classifies and extracts mail attachments: MasterBrain's own DataCore workers, or FileOS through its API? Running both is the duplication to avoid. | F-004, F-152–F-154 |
| IQ-07 | Which data may leave the machine, per provider and per data class? **Restates OPEN_QUESTIONS Q05.** | F-044, F-178 |
| IQ-08 | What is the Mac mini's memory and compute, which sets the local model size? **Restates OPEN_QUESTIONS Q06.** | F-046, F-178 |
| IQ-09 | Which assistant connects first, and with what scope? **Restates OPEN_QUESTIONS Q16.** | F-041, F-183 |
| IQ-10 | Daily brief and weekly review: which day, time and timezone? | F-063, F-112 |
| IQ-11 | How aggressive may automation be once P3 opens (review-only, or automatic for low-consequence classes)? | F-079, F-187 |
| IQ-12 | Retention: how long are evidence, derived data and quarantined mail kept? **Restates OPEN_QUESTIONS Q04.** | F-149, F-163 |

## Intake log

Raw source documents are kept unedited in the git-ignored `data/reference/research/`
folder, because they may contain real names. Identity is the SHA-256, not the filename.

| Src | Received | Title | SHA-256 | Mined |
|---|---|---|---|---|
| S1 | 2026-12-10 | Master Brain — Email / Knowledge Intelligence handoff (70 sections) | `364742b75edd28aadcf884dd6306370403ff71a21d9d80eb348841a2305d880a` | 70 of 70 sections; §68 (documentation layout) already implemented in this folder, nothing added |
| S2 | 2026-12-10 | Master Brain — Email Brain: concepts, features, workflows, tips and design ideas (67 sections) | `a7143624766084686e69ab70fd9c813a5469d24ca1369ac28ab28a896acf5482` | 67 of 67 sections read. About 60 restate S1. New material merged: F-004 (nine-step attachment pipeline), F-017 (type list grows by discovery), F-022 (deal association scoring), F-071 (Keep watching / Test on history), F-093 (seven-day quarantine), F-094 (folder recipes), F-115 (improvement suggestions) |
| S3 | 2026-12-10 | Master Brain — Invisible Intelligence & AI Architecture (cover note only) | `ddcf4b70cba52445493e67e2fef4664de753879be26470423355b5634541c787` | Cover note fully mined: PR-23–25, F-007, F-008, F-044, F-046–048. The handoff it describes arrived afterwards as S4. The note says about 12,700 words; S4 as received is 11,896 words with all 90 requirements, so the two are treated as the same document. |
| S4 | 2026-12-10 | MasterBrain — Invisible Intelligence, Email Brain & Knowledge Core: full handoff (16 sections, 90 numbered requirements, ~11,900 words) | `647012b12b7dd174bd9b707632ac6705b2374504b910c0ff1dddc8b587a1ac81` | All 16 sections read; 90 of 90 requirements mapped in the crosswalk. Added F-140–F-193 (54 rows), PR-26–PR-33, quality targets, S4's delivery sequence, IQ-06–IQ-12; 65 existing rows amended. The register only indexes S4; its tables and lists are reproduced in [SOURCE_04_FULL_TEXT.md](SOURCE_04_FULL_TEXT.md) (sections 3–15). Omitted from both: §0–2 (instructions and a snapshot of repository status) and §16 (reference index). |
| OB | 2026-12-09 | Owner's spoken brief on the mail and files architecture | none (spoken; no file) | Recorded in [15_MAIL_AND_FILES_PLAN.md](15_MAIL_AND_FILES_PLAN.md) §1. Cited by F-020 and F-048 as "owner brief 2026-12-09" |
| PA | 2026-12-10 | Open-source prior-art check: five read-only passes over GitHub source | none (generated in session) | Full reports in [PRIOR_ART_CODE_STUDY.md](PRIOR_ART_CODE_STUDY.md); condensed in "Prior art in open source" above. Added F-194–F-196 and amended 14 rows |

## Known limits of this register

- The "today" column is taken from repository documents, not from running code or tests. A fresh reviewer spot-checked 20 rows on 2026-12-10: 17 were supported and 3 were corrected (F-010, F-155, F-186). The rest are unverified.
- Sources S1 and S2 were mined section by section but their body text has not been independently re-checked against the rows.
- Rows do not yet carry code paths, tests, dependencies or acceptance criteria (see "What source 4 asks to be produced", item 1).
- Phases are a recommendation. None has been ruled by the owner.

# Mail and files: the working plan

**Status:** proposal recorded 2026-12-10. Not an ADR, not an approved roadmap. It
records the owner's stated direction and the design drafted from it so that none of
it lives only in a private presentation file. Authority is defined by the
[documentation standard](../DOCUMENTATION_STANDARD.md). Where this note disagrees
with [ARCHITECTURE.md](../ARCHITECTURE.md), [EXECUTION_PLAN.md](../EXECUTION_PLAN.md)
or [FOS_MIGRATION.md](../FOS_MIGRATION.md), **those documents remain the accepted
record until the owner rules** (queue items MB-007 and MB-008).

Companion documents: [feature ideas register](FEATURE_IDEAS.md),
[prior-art code study](PRIOR_ART_CODE_STUDY.md),
[source 4 full text](SOURCE_04_FULL_TEXT.md).

## 1. Owner direction (source "OB")

Stated by the owner in a working session on 2026-12-09. There is no written
original; this section is the record. Feature rows citing "owner brief 2026-12-09"
refer to it.

- The file system (FOS) is the home for files. It keeps the file database, performs
  every file action, extracts information from documents, and has its own API,
  interface and research tools. It keeps developing as a separate product.
- MasterBrain pulls in email and processes it into a fully searchable store, adds
  the email intelligence layer, **also takes in what FOS knows from files**, and
  combines both in one place so the owner can say "tell me about this deal".
- MasterBrain exposes that combined knowledge through an API or MCP so Grok and
  other assistants can use it and be notified of important changes.
- The owner asked specifically how a contact, person or contract detail seen in
  mail is matched against files, and when the two contradict each other.
- Ruling on 2026-11-13: no Obsidian.

### Owner direction added 2026-12-11 (unruled)

Stated by the owner in a working session; no written original.

- One front (MCP, API, web page) that also maintains the combined database.
- Two data sources behind it: mail and FOS.
- **One shared analysis step for both sources.** Whatever is universal (which project
  an item belongs to, what kind of information it carries, such as financial
  information for a project) is worked out one way regardless of where the item came
  from.
- **Filing back into FOS.** Attachments that arrive by mail, and a readable copy of
  the email's information, are placed in the matching project directory in FOS so
  those directories are complete. Example given: a quarterly update arrives by email,
  is read and becomes answerable, and the file plus the email's information land in
  the project's folder.

Assistant's response, recorded as recommendations, none accepted yet:

- Hand the file to FOS's own intake with a proposed project and type rather than
  writing into directories directly; this adds a sixth item to the request in
  section 3 (an intake endpoint).
- Start with propose-then-approve; file automatically only when sender and project
  are already known.
- File attachments always, but an email's text only when it carries substance, or as
  one running correspondence note per project.
- Risks: two readers of one document can extract different facts (treat FOS's reading
  as the authority once it arrives); email text travels wherever the folder is synced
  or shared; this would be MasterBrain's first write to anything and needs a recorded
  decision before it is built.
- Not verified: the owner believed mail is stored as Markdown files. The assistant
  believes it is held in the database and evidence store and did not re-check.

If accepted, this direction settles MB-007 (file actions stay in FOS) and MB-008
(option A). The owner has not confirmed either.

## 2. How this differs from the accepted documents

| Topic | Accepted documents say | Owner direction above | Status |
|---|---|---|---|
| Where file handling lives | FileOS is an internal capability; file effects migrate into MasterBrain last (ARCHITECTURE.md, EXECUTION_PLAN Checkpoint 7) | FOS stays a separate product for good; MasterBrain reads it through an API | Unruled — MB-007 |
| MasterBrain's own file scanning (ADR-251 to ADR-262, read-only observation and change tracking) | Being built toward a live shadow | Would be shelved and replaced by a FOS connector | Unruled — follows MB-007 |
| Where mail and file knowledge are combined | Inside one codebase | Three options, section 4 | Unruled — MB-008 |
| First release | Read-only Email + FileOS | Read-only Email + FOS knowledge via connector | Follows the two rulings |

Nothing has been changed in the accepted documents. If the owner rules for the
split, the follow-up is one ADR plus edits to ARCHITECTURE.md, EXECUTION_PLAN.md and
FOS_MIGRATION.md, and a request specification handed to a FOS session.

## 3. What MasterBrain needs from FOS

A request to FOS, to be built in a FOS session. For a combined answer to be
trustworthy FOS's API has to supply five things:

1. **A fingerprint for every file.** The same SHA-256 MasterBrain computes for mail
   attachments, so identical documents match exactly.
2. **A change feed.** What was added, changed, moved or removed since a marker.
   "Removed" must be distinguishable from "unreadable" and from "not scanned".
3. **The text.** Extracted text per file with page or sheet positions, so a citation
   can point to the exact place.
4. **The facts.** Each extracted fact with its file fingerprint, its location in the
   file and how it was obtained.
5. **A stable reference.** A link or path that opens the file in FOS, so "show me
   the source" works from MasterBrain.

Inside MasterBrain this means:

- **Kept:** fingerprinting and duplicate detection; the evidence store and search
  index; the isolated readers for mail attachments; the knowledge layer and deal
  records.
- **New:** a FOS connector that reads FOS's API on a schedule; a record of what was
  synced and when; a "file side not current" warning on answers when FOS has not
  synced.
- **Shelved if MB-007 is ruled for the split:** MasterBrain's own file scanning and
  change tracking (ADR-251 to ADR-262); the plan to move file actions into
  MasterBrain; any idea of retiring FOS.

What FOS was recorded as doing, from MasterBrain's own October 2026 inventory
([FOS_TOOL_INVENTORY.md](../FOS_TOOL_INVENTORY.md)); FOS's API and interface work
since then has not been read from this repository:

| Area | What FOS does | What MasterBrain needs from it |
|---|---|---|
| Fingerprints and duplicates | Hashes every file, finds exact duplicates | The fingerprint of every file |
| Safe file actions | Move, archive, rename, delete with quarantine and history | Nothing; only notice that a file moved or was removed |
| Scanning and indexing | Scans each area, skips junk, keeps one index | The list of current files and what changed |
| Intake | Checks, classifies, names and routes new documents | The category and deal each file was routed to |
| Reading documents | Text from PDF, Office, spreadsheets, archives, images, OCR | Extracted text with page or sheet positions |
| Search | Content, optional semantic, cross-database | Nothing; MasterBrain builds its own combined index |
| Facts | Extracts facts and checks them against sources | Each fact with its file, location and confidence |
| Statements | Holdings and transactions line by line | Line items kept together by row |
| History and freshness | Where each record came from, what is out of date | The date each record was last confirmed |

## 4. Where the combining happens (MB-008)

| Option | What it means | Consequence |
|---|---|---|
| A — recommended | MasterBrain keeps a synced copy of FOS's file knowledge and combines it with mail in its own database | Matching is done once and can be tested; costs storage and a sync to keep current |
| B | MasterBrain asks FOS live for each question and keeps no copy | Less stored; matching is redone on every question, by whichever assistant asks |
| C | FOS does the combining and MasterBrain only feeds it mail | Puts the combined view in the file product; reverses the owner direction in section 1 |

## 5. Matching mail against files

When MasterBrain sees a person, a company or a contract term in an email, it checks
what the files say about the same thing. Agreement strengthens the fact;
disagreement is shown with both sources side by side. Register rows: F-012, F-020,
F-021, F-022, F-147, F-194.

**How two mentions are known to be the same**

| Thing | Rule | Today |
|---|---|---|
| A document | By fingerprint. A PDF attached to an email and the same PDF in a folder are byte-identical and count once | built |
| A revised document | Same name or thread, different fingerprint; kept as separate versions in order | partly |
| A person | Email address first, then name and its variants, then the company they appear with; uncertain matches go to review | not built |
| A company | Email domain, legal name and short forms, names in signature blocks and contract headers | not built |
| A deal | Its approved names and nicknames, plus the people and documents already tied to it | built for owner-approved aliases |
| A contract term | Same deal, same kind of term (price, closing date, rate, party), compared value to value | partly: facts exist, the comparison does not |

**The six outcomes**

| Outcome | Meaning |
|---|---|
| Agrees | Mail and file say the same thing. The fact has two sources and is marked corroborated |
| Updated | A later source replaces an earlier one, such as an amendment after the original. The newer value becomes current; the old one stays in history |
| Draft against final | An email discusses one figure and a signed contract states another. The signed document outranks the discussion; the difference is still shown |
| Conflict | Two sources of equal weight disagree and neither is clearly later. Needs the owner's ruling |
| Only one side has it | A term appears in mail but in no file, or the reverse. Shown as unconfirmed, never as a conflict |
| Could not check | A source was unreadable or not yet synced. Reported as unknown, never as "no contradictions" |

**Rules behind the outcomes**

- Source authority: an executed agreement outranks a newer email; a draft amendment
  is not an executed one (F-147).
- Attribute kind: a value that legitimately changes over time (a maturity date) is
  superseded by a newer one; a value that should not change (a legal name) raises a
  conflict (F-194, borrowed from Cognee).
- Recency alone never proves a contradiction (borrowed from Graphiti).
- A competing value counts only when a distinct source backs it.

**Worked examples (fictional figures)**

| In an email | In a file | Result |
|---|---|---|
| "We agreed on 4.50 million." | Signed agreement: purchase price 4.35 million | Draft against final, both figures shown |
| "Closing moves to 15 March." | Contract: closing 1 March; no amendment on file | Unconfirmed change; flag that the amendment is missing |
| Signature block with a new phone number and title | Contact sheet with the old ones | Updated; newer value becomes current |
| Attachment "Lease_final.pdf" | "Lease_final.pdf" in the deal folder, different fingerprint | Two versions under one name; flag for review |
| "Wire sent for 250,000." | Bank statement line: 205,000 on that date | Conflict; alert with both sources |

What already exists to build on: facts with history, a reviewed-versus-unreviewed
state per statement, the deal record, and one approved alias list per deal. The
comparison step and the automatic spotting of people and terms are new work.

## 6. Mail systems

Each has its own connector in this repository; no third-party plugin is needed.
Access is read-only. None has contacted a real mailbox. Detail:
[EMAIL_PROVIDER_CONNECTORS.md](../EMAIL_PROVIDER_CONNECTORS.md).

| System | Will it work | How it connects | How it stays current | Today | What the owner provides |
|---|---|---|---|---|---|
| Fastmail | Yes | JMAP with a read-only token | "What changed since my last marker" | Reader plus the only database-backed sync worker | A read-only API token from Fastmail settings |
| Google (Gmail, Workspace) | Yes | Gmail API, Google sign-in, read-only scope | Change history, full re-read if history expired | Offline-tested reader, not wired to the worker | One Google sign-in; a Google Cloud app registered once |
| Microsoft 365 / Exchange Online | Yes | Microsoft Graph, Microsoft sign-in, read-only scope | Per-folder change tracking | Offline-tested reader, not wired to the worker | One Microsoft sign-in; an app registered once in Entra |
| iCloud Mail | Yes | IMAP with an app-specific password | No change feed; scheduled re-check | Contract-tested reader, not wired to the worker | An app-specific password; two-factor sign-in on |
| Exchange on the owner's own server | Not confirmed | Likely IMAP if enabled | Scheduled re-check | Not checked | Unknown |
| Other IMAP mailbox | Probably | IMAP | Scheduled re-check | Same reader as iCloud | Depends on the host |

## 7. Order of work proposed

Each step ends in something visible. This is a proposal; the accepted sequence is
[EXECUTION_PLAN.md](../EXECUTION_PLAN.md).

1. Settle the design: rule MB-007 and MB-008.
2. Connect one real mailbox. Fastmail is ready first; otherwise wire the chosen
   connector to the sync worker.
3. Agree the FOS contract: hand section 3 to a FOS session.
4. Build the FOS connector.
5. Read all attachment types from mail (Word, images, scans, archives) with the
   same isolated approach as PDFs and spreadsheets.
6. Find people, companies and terms automatically, as proposals the owner approves
   until accuracy is measured.
7. Match and compare: the six outcomes, shown in the deal record.
8. One real deal, end to end: ask about it and check every statement against its
   source. This is the test of the whole design.
9. MCP gateway: Claude, ChatGPT and Grok connect, each with its own limits.
10. Run unattended: always on, backed up, with alerts; then the remaining
    mailboxes and deals.

**Known inconsistency:** the register places the MCP server (F-041) in the minimum
product, on the reasoning that the owner's stated goal includes assistants. This
list puts it at step 9, after the first real deal at step 8. One of the two has to
move; the question is whether "minimum product" means the owner asking on
MasterBrain's own page, or an assistant asking. Unruled.

## 8. Decisions waiting on the owner

| # | Decision | Recommendation | Where tracked |
|---|---|---|---|
| 1 | Where the combining happens | Option A, synced copy | Queue MB-008 |
| 2 | File actions stay in FOS for good | Yes | Queue MB-007 |
| 3 | Which mailbox goes first | Fastmail, unless the owner's main mail is elsewhere | [OPEN_QUESTIONS.md](../OPEN_QUESTIONS.md) Q01, Q14 |
| 4 | Which deal is the first real test | One with a busy thread and a folder of documents; its name stays out of this repository | Not yet tracked |
| 5 | Does "minimum product" include an assistant over MCP | — | Section 7 |
| 6 | Whether the presentation sheets live in this public repository or stay private | Private, generated from the tracked register | Not yet tracked |

## 9. Presentation files

Two self-contained HTML documents are generated for reading and are kept out of git
in `data/plan/`: a plan overview and a feature plan. The feature plan is generated
from the register by `data/_build/build_features.py`. They carry no information that
is not in this note, the register, or the accepted documents; if they disagree with
the register on a feature's state, the register (which follows
[MASTERBRAIN_FEATURE_INVENTORY.md](../MASTERBRAIN_FEATURE_INVENTORY.md)) is right.

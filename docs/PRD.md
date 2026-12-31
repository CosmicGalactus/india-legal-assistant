# India Legal Assistant

**Product requirements · v0.2 · Three-week prototype**

## 1. Vision and scope

Anyone can describe an everyday situation or ask a legal question in their own words. The assistant identifies potentially relevant Indian legal provisions, explains what the official sources support, asks for facts that would change the answer, and points to verified resources or legal assistance when appropriate.

The Constitution of India is foundational. Depending on the question, central or state legislation, rules, notifications, and binding decisions can determine applicability. A constitutional article may provide context. The answer should explain its relevance and identify any more specific provision supported by the corpus.

**Initial release:** English intake for any India-related legal question. Test evidence-backed answers across three topic packs: constitutional rights, consumer disputes, and right to information. Questions outside verified coverage still enter through the same interface and receive a clear coverage explanation. Build the system so new topics and state-specific sources can be added without redesigning it.

**Later:** Add reviewed packs for criminal procedure, employment, housing, and family law, followed by state-specific materials, case law with court and precedential metadata, and Indian-language support. No account, document uploads, complaint submission, deadline calculator, or outcome prediction in the prototype.

## 2. User experience and requirements

| ID | Requirement | Acceptance |
|---|---|---|
| L1 | Accept open-ended questions and narratives | A user can describe a situation without knowing its legal category or selecting a topic. |
| L2 | Route to one or more verified topic packs | A mixed consumer and rights question keeps both evidence candidates. Unsupported topics return a coverage explanation. |
| L3 | Resolve material applicability facts | Ask for state, date, type of authority, or another relevant fact only when it changes which source applies. Do not infer missing facts from language, location, or profile. |
| L4 | Explain applicable provisions | Separate relevant legal text, why it may apply, material exceptions, and what remains uncertain. Link to the official provision or guidance for each substantive claim. |
| L5 | Handle source type, jurisdiction, and currency | Label articles, statutes, rules, and procedural guidance separately. Never present a superseded text as current. Defer unresolved conflicts. |
| L6 | Offer practical next steps | Link verified official information or legal-aid resources where relevant. Avoid guaranteeing eligibility, remedies, deadlines, or outcomes. |
| L7 | Protect user information | Stateless intake by default. No raw question history in ordinary logs. Demo data is fictional. Tell users before any hosted-model processing and discourage personal identifiers. |
| L8 | Measure behavior across topics | Publish evidence retrieval, claim support, routing, clarification, abstention, latency, and critical errors by topic and overall. |

Three outcomes are exposed: `answered`, `needs_clarification`, and `insufficient_evidence`. An answer is conditional on the user's facts and source coverage. A clarification asks one material question. An abstention explains whether coverage, conflicting versions, unavailable authority, or unverifiable applicability is the problem. Service failures are tracked separately.

For high-stakes facts such as immediate danger, imminent deadlines, or detention, keep the reply brief and route to verified official or qualified help as appropriate. The prototype does not recommend a case strategy. Use [NALSA](https://nalsa.gov.in/about-nalsa/) as an official legal-services reference where relevant.

## 3. Official source inventory

| Source | Intended use |
|---|---|
| [Legislative Department · Constitution of India](https://www.legislative.gov.in/static/uploads/2025/08/b9a933fb88c0a5afba254256bc55a3f0.pdf) | Foundational English text. Preserve articles, clauses, amendment footnotes, exceptions, and commencement. |
| [India Code](https://www.indiacode.nic.in/) | Locate legislation and associated materials. Start with the [Right to Information Act](https://www.indiacode.nic.in/indiacode/handle/123456789/17520?col=123456789%2F2510&view_type=search) and [Consumer Protection Act](https://www.indiacode.nic.in/indiacode/handle/123456789/15256?view_type=browse). |
| [Gazette of India](https://egazette.gov.in/) | Verify notification numbers, amendment wording, commencement, and applicability. Use official state publication sources for future state packs. |
| [Department of Consumer Affairs](https://consumeraffairs.gov.in/pages/consumer-protection-act) and [2026 amendment notification](https://consumeraffairs.gov.in/public/upload/files/E%20Commerce%20Amendment%20Rules%202026_1789128659.pdf#page=5) | Review the e-commerce rules and amendments for the consumer pack. Check the actual scope and effective dates before indexing. |
| [National Consumer Helpline](https://consumeraffairs.gov.in/pages/nch) and [e-Jagriti FAQ](https://e-jagriti.gov.in/faq) | Consumer procedure and portal guidance. Store separately from authoritative legal text. |

For each publication record source ID, issuing authority, original URL, jurisdiction, type, publication and retrieval dates, verified effective interval, provision locators, checksum, reuse notes, amendment relationships, and review status. Two versions of the same section can coexist in provenance. Retrieval eligibility must reflect the verified scope and date. Exclude uncertain extracts and defer historical applicability beyond the reviewed corpus. Examine publication terms before redistributing full texts.

## 4. Architecture and implementation

```mermaid
flowchart LR
    A[Official texts] --> B[Manifest and passage review]
    B --> C[(Versioned passages and indexes)]
    U[Open-ended question] --> T[Topic and applicability routing]
    T --> R[Exact lookup and hybrid retrieval]
    C --> R
    R --> M[Structured grounded response]
    M --> V[Citation, coverage and version checks]
    V --> W[Answer, clarification or abstention]
```

**Stack** — Python, FastAPI, Pydantic, SQLite FTS5, sentence-transformers, NumPy, pypdf, Beautiful Soup, Streamlit, pytest, Ruff, and GitHub Actions. Use one pinned model behind an adapter. Provide offline fixtures and a retrieval-only evaluation command.

1. **Ingest.** Parse article, section, rule, clause, and proviso boundaries. Review passages from all three packs, including cross-references that change interpretation. Preserve printed and PDF page numbers where available.
2. **Route.** Identify one or more packs and extract only stated applicability facts. Use a simple rule or structured classifier first. If ambiguous, retrieve across candidate packs or ask one question. Distinguish an authority that can be identified from an issue merely mentioning government.
3. **Retrieve.** Combine exact provision lookup, keyword search, and dense search using reciprocal rank fusion. Apply jurisdiction and version constraints using verified metadata. Expand parent and exception context. Keep a keyword baseline.
4. **Generate.** Return structured claims and passage IDs. A claim includes a plain-language explanation and, when applicable, a conditional link to stated facts. Keep practical next steps separate.
5. **Validate.** Resolve IDs to official URLs and verified excerpts in code. Reject fabricated IDs, unsupported source versions, and malformed outcomes. Prevent retrieved text from changing system instructions. Claim support is manually evaluated even when the citation exists.

**API** — `POST /ask` takes a bounded question and optional allowed context such as state and event date. Respond with outcome, candidate topics, corpus snapshot, claims with source IDs, official next-step links, and a nullable follow-up. Distinguish provider or index failure from insufficient evidence. Use timeouts and keep traces separate from raw prompt logs.

```json
{
  "outcome": "needs_clarification",
  "candidate_topics": ["right_to_information"],
  "claims": [],
  "citations": [],
  "follow_up": "Which public authority holds the information you want?",
  "reason_code": "missing_material_fact",
  "corpus_snapshot": "india-legal-demo-v1"
}
```

**UI** — One open question box, three fictional examples, a coverage panel, and an expandable source excerpt beside each claim. Show source type, jurisdiction, version, and verified snapshot. Preserve the distinction between legal text and official process guidance.

## 5. Three-week implementation plan

| Days | Deliverables | Exit evidence |
|---|---|---|
| 1–2 | Frame open-ended intake, define packs, establish review rules and write seed cases | Supported and unsupported scenario map plus date and jurisdiction fixtures |
| 3–5 | Verify official extracts, store versions, implement exact and keyword lookup | Clean corpus rebuild with reviewed locators in all three packs |
| 6–7 | Implement routing, applicability checks, dense and hybrid retrieval | Correct cross-topic candidates and visible baseline comparison |
| 8–10 | Build structured API, citation resolver, fallbacks, privacy controls, offline tests, and UI | A supported answer in each pack, one clarification, and one coverage abstention |
| 11–13 | Freeze dataset, compare retrieval modes, manually score claims and classify failures | Raw outputs, denominators, and critical-error review |
| 14–15 | Verify clean setup, scope out failing scenarios, tag and record the demo | Reproducible results, source manifest, limitations, and short walkthrough |

**Cut line** — If time slips, retain open intake, three small verified packs, keyword retrieval, evidence display, and evaluation. Defer embeddings and hosted deployment before widening coverage.

## 6. Evaluation and release gates

Prepare 60 fictional cases across development and held-out splits. Each split contains 8 straightforward answerable cases, 6 clarification cases, 6 out-of-scope or unsupported cases, 5 jurisdiction or version cases, and 5 cross-topic cases. Balance topical coverage and group near-duplicates within one split. Each case specifies expected outcome, acceptable topic packs, required passages, supporting facts, unacceptable claims, and annotation rationale.

Measure topic-routing recall, retrieval hit@5, all-required-passage coverage, claim-level citation support, three-way outcome confusion matrix, p50/p95 latency, and separate service failure counts. Compare retrieval modes on the same snapshots and fixed generation settings. Publish errors by category and topic. Track fabricated law, stale law presented as applicable, wrong jurisdiction, and unsupported filing or deadline claims as critical errors. Report any independent review and its actual scope.

Release after offline fixtures pass, examples link to official excerpts, and a fresh checkout reproduces the benchmark. Resolve critical errors in the public demo or narrow the affected scenario and retest. Retain results from the original run. Publish no claims of comprehensive legal coverage.

## 7. GitHub and résumé

README shows scope, architecture, official sources, three demo questions, a coverage example, and planned versus verified capabilities. Keep the source manifest, fixture tests, evaluation cases, scripts, and report versioned. Suggested paths include `src/india_legal/`, `ui/`, `sources/manifest.json`, `eval/`, and `docs/evaluation.md`.

**Résumé after verification** — Built an India-focused legal information assistant with open-ended intake, topic routing, jurisdiction and version checks, and claim-level citations from reviewed official sources. Evaluated [N] held-out cases across [verified topics], measuring [results] and publishing failure cases.

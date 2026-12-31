# India Consumer Law Assistant

**Product requirements · v0.1 · Three weeks · 8–10 hours per week**

## 1. Product and audience

A consumer or reviewer asks an English-language question about a fictional online purchase in India. The assistant explains what its official sources support, points to the relevant provision or government guidance, and identifies missing facts or evidence.

**Portfolio goal** — Show document provenance, section-aware retrieval, citation validation, and honest evaluation. The public demo uses fictional scenarios and is an educational prototype.

**MVP scenarios** — An order did not arrive, an item is defective, or a refund is delayed. Cover general concepts and official channels where the corpus supports them. Use a single corpus snapshot and mark its date. Defer case law, broad legal coverage, personalized filing deadlines, Hindi, complaint drafting or submission, and document uploads.

## 2. Requirements and acceptance criteria

| ID | Requirement | Acceptance check |
|---|---|---|
| L1 | Index a reviewed corpus of official materials | Every displayed passage maps to a reviewed source ID, document version, and section, rule, or page locator. |
| L2 | Return one of three outcomes | Answer a supported question, ask a concise clarification about a missing fact, and abstain when evidence is insufficient or the topic is outside scope. |
| L3 | Cite substantive claims | Every legal or procedural claim in a displayed answer links to retrieved evidence. Invalid IDs fail validation. Assess actual claim support by reviewing answers against the excerpts. |
| L4 | Handle source type and version | The interface distinguishes legislation and rules from portal guidance. A version conflict with uncertain applicability triggers a qualified response or abstention. |
| L5 | Explain provenance in the UI | A reviewer can open the official URL and see section or rule, snippet, and source date when known. |
| L6 | Support offline verification | The fixtures and tests run without model credentials. A local evaluator can re-run retrieval independently from generation. |
| L7 | Minimize personal information | No upload or case intake. No raw prompt history by default. Demo examples use fictional facts, and the interface asks users to avoid personal or payment information. |
| L8 | Publish evaluation and failure modes | Report held-out counts, results by outcome class, examples of errors, model ID, corpus snapshot, and whether the evaluation received independent review. |

## 3. Official source collection

| Source | Use |
|---|---|
| [India Code · Consumer Protection Act, 2019](https://www.indiacode.nic.in/indiacode/handle/123456789/15256?sam_handle=123456789%2F1362&view_type=browse) | Identify sections for the chosen scenarios. Retain provision numbers and check relevant footnotes and commencement notes. |
| [Department of Consumer Affairs · Consumer Protection Act and Rules](https://consumeraffairs.gov.in/pages/consumer-protection-act) | Locate the e-commerce rules and relevant amendments. Review the jurisdiction rules only to the extent they support the defined MVP. |
| [Department of Consumer Affairs · Notices](https://consumeraffairs.gov.in/pages/latest-news) and [2026 E-Commerce amendment notification](https://consumeraffairs.gov.in/public/upload/files/E%20Commerce%20Amendment%20Rules%202026_1789128659.pdf#page=5) | Check amendments through the project snapshot date. Check the commencement clauses and scope before presenting a provision as applicable. |
| [Gazette of India](https://egazette.gov.in/) | Verify the notification number, publication date, commencement language, and amendment text for relevant provisions. |
| [National Consumer Helpline guidance](https://consumeraffairs.gov.in/pages/nch) | Source for the pre-litigation grievance channel. Assign the source type `procedural_guidance`. |
| [e-Jagriti FAQ](https://e-jagriti.gov.in/faq) and [filing guide](https://e-jagriti.gov.in/help-docs/cc) | Source for consumer commission portal workflows. Assign the source type `procedural_guidance`. |

Start with about 6–10 reviewed documents or official pages. Create a manifest with canonical URL, issuing authority, document type, notification number if applicable, publication date, retrieved date, checksum, effective dates when verified, affected provisions, and review status. Track source changes manually through the MVP. Use version-linked passages with a supersedes relationship. Hold uncertain material out of applicable-law answers until reviewed. Review reuse terms before redistributing full documents. Publish the manifest and permitted or synthetic fixtures.

## 4. Architecture and stack

```mermaid
flowchart LR
    D[Official PDFs and HTML] --> P[Section parser and manual review]
    P --> S[(Versioned passages and manifest)]
    Q[FastAPI question endpoint] --> R[Exact lookup, keyword search, dense retrieval]
    S --> R
    R --> M[Model returns claims and passage IDs]
    M --> V[Validate outcome and citations]
    V --> U[Streamlit answer and evidence panel]
    E[Evaluation suite] --> R
    E --> V
```

**Stack** — Python, FastAPI, Pydantic, SQLite FTS5, sentence-transformers, NumPy, pypdf, Beautiful Soup, Streamlit, pytest, Ruff, and GitHub Actions. Use one pinned generation model behind a small adapter and recorded or synthetic fixtures for repeatable offline tests. Use NumPy cosine search for the curated corpus. Defer a dedicated vector database.

**Ingestion** — Parse by section, rule, and subclause. Keep exceptions and provisos near the provision they qualify. Preserve page pointers and original section IDs. Manually inspect scanned pages and tables used in the supported scenarios. Track stable passage IDs across index builds using document version and section coordinates.

**Retrieval** — Identify exact citations where provided, run keyword and dense search, and merge rankings using reciprocal rank fusion. Filter for eligible active passages and expand retrieved clauses to their parent context when needed. Use a fixed retrieval budget across experiments. For conflicting versions, resolve against reviewed metadata or abstain.

**Generation and validation** — Return structured claims with IDs from the retrieved set. Resolve all URLs and excerpts from the manifest in application code. Treat retrieved content as untrusted text. Fail with a safe outcome when a citation is invalid, no usable evidence exists, or model output fails validation. Citation ID checks establish provenance. Claim support is measured separately.

## 5. Interface and response behavior

`POST /ask` accepts a bounded question and returns an outcome, cited claims, an optional follow-up, and the corpus snapshot. Use a stateless request for the MVP.

| Outcome | Example demo behavior |
|---|---|
| answered | Explain the difference between the two official channels using the relevant guidance. Give the source for each claim and label guidance clearly. |
| needs_clarification | Ask one question when the request depends on a missing fact. If useful, give a brief source-cited general explanation. |
| insufficient_evidence | Explicitly state what is out of scope, unverified, or conflicting. Link a verified official resource if applicable. |

The UI offers three fictional examples and a source panel. Each citation expands into the exact retrieved excerpt with section or rule, version, and official link. Display the corpus date and explain that it provides general information. Keep questions, retrieved text, and model responses out of persistent telemetry by default. Keep usage metrics aggregated. Restrict the MVP to a local or curated demo until disclosure and data handling match the deployment setup.

## 6. Three-week delivery plan

| When | Build | Completion evidence |
|---|---|---|
| Week 1, days 1–2 | Define three scenarios, write 12 seed questions, inventory official materials and amendments | Each seed question maps to expected evidence or a reason to defer. |
| Week 1, days 3–5 | Parse, visually verify sections, build exact lookup and keyword search | Corpus rebuild produces stable passages with source locators. Record baseline misses. |
| Week 2, days 6–7 | Dense and hybrid retrieval, structured API, provider adapter | Retrieval can be run without generation. Fixture mode runs without credentials. |
| Week 2, days 8–10 | Citation resolver, fallback states, version and context tests, Streamlit UI | Demo shows one supported answer, one clarification, and one abstention. Freeze configuration. |
| Week 3, days 11–13 | Held-out comparisons, manual support review, failure breakdown | Report raw counts and separate source selection from generation errors. |
| Week 3, days 14–15 | Clean rebuild, example recording, results and release | A reviewer can follow a claim back to its official source and run the benchmark. |

**Cut line if time slips** — Reduce the corpus and ship keyword retrieval, all three response states, citations, and a small scored benchmark. Add dense retrieval only if it can be compared against the baseline. Keep case law and multilingual support out of the release.

## 7. Evaluation specification

Prepare 60 questions split evenly between development and held-out sets. In each split, use 15 straightforward answerable cases, 5 requiring clarification, 5 outside scope or unsupported, and 5 version or source-conflict cases. Keep near-duplicates in the same split. For every case, label expected state, essential passages, required facts, unacceptable claims, and the reason for a clarification or abstention. Report any new cases used after reviewing held-out failures as a separate run.

Compare keyword, dense, and hybrid retrieval with the same corpus. For end-to-end comparisons hold the model, prompt, and retrieval budget steady. Save model ID, commit, corpus checksum, config, and raw outputs.

| Measure | Report |
|---|---|
| Retrieval hit@5 | Number of answerable cases with at least one required passage in the top five |
| Evidence coverage | Number with all required passages, using the subset that needs multiple sources |
| Citation support | Supported substantive claims divided by claims reviewed. Report counts and review method. |
| Outcome accuracy | Three-way confusion matrix showing when the assistant answered, clarified, or abstained |
| Critical errors | Fabricated provisions, superseded rules presented as applicable, wrong channel, or unsupported filing or deadline claims |
| Performance | Median and p95 latency, with cached and live runs labeled separately. Include token usage where available. |

**Release gates** — Every displayed citation resolves to the intended passage. Fixtures cover the three outcomes and invalid citations. Confirmed critical errors in supported scenarios block a public demo until corrected or the affected scope is removed and retested. Keep failures in the evaluation report, and say whether a law student or qualified reviewer checked any cases. Small test-set results describe that evaluation only.

## 8. GitHub and résumé

**Repository** — `india-consumer-law-assistant`. Include a working demo, architecture diagram, official-source manifest, repeatable ingestion, evaluation runner, hand-reviewed examples, report with baselines and limitations, and CI fixture tests. Show the actual passage beside one supported response and include one example where the assistant defers. Tag the corpus and code used in the reported run.

**Résumé, after verification**

- Built a retrieval-augmented assistant for Indian consumer protection questions with versioned official sources, section-level citations, and clarification or abstention when evidence was incomplete.
- Compared keyword, dense, and hybrid retrieval on [N] held-out cases. Measured [X/Y] source hits at five, [A/B] supported claims, and [C/D] correct abstentions. Published the evaluation and failure cases.

**Interview prompts** — What did hybrid retrieval fix or worsen? How do you handle a source update? How is a valid citation different from a claim supported by that citation? When should the model ask a follow-up instead of producing an answer?

## 9. Source ingestion and review workflow

1. **Discover** — Enter a candidate publication in the manifest before indexing. Record its canonical URL, authority, source type, notification or publication identifier where available, and the exact corpus cutoff date.
2. **Capture** — Save a checked local snapshot and checksum. Record coverage and access or redistribution notes. Prefer repeatable acquisition from an approved fixed source list. Keep copies out of Git where reuse terms are uncertain.
3. **Extract** — Produce a reviewable file with headings, provision numbers, printed page and PDF page when both can be determined, and the extracted text. Preserve subsection boundaries and associate explanations, exceptions, schedules, and provisos with the provision they qualify.
4. **Verify** — Compare each in-scope passage with the official source. Check changes to wording, commencement and applicability, and cross-references required to understand the provision. Mark uncertain material for review. A maintainer can record their own review separately from review by a legal professional.
5. **Promote** — Index the reviewed corpus. Fail the build on duplicate passage IDs, missing source records, or a broken version relationship. Build into a staging path, run the retrieval smoke test, and then update the active index.
6. **Refresh** — When a source changes, retain its prior metadata, compare passage and effective-date changes, rerun tests for affected questions, and publish a new snapshot. Keep procedural guidance scoped to its verified snapshot. If currency cannot be established for a material claim, defer the claim.

| Internal record | Required contents |
|---|---|
| Source | Stable source ID, authority, title, canonical URL, type, retrieved date, checksum, review state, and reuse note |
| Document version | Source ID, version ID, effective dates when verified, notification identifier if relevant, relationship to previous version, and snapshot date |
| Passage | Passage ID, version ID, heading and locator, verified text and page, parent passage ID, and any required neighboring context |
| Index build | Corpus snapshot name, manifest checksum, parser version, embedding model ID, and built-at time |

Use distinct review states such as `unreviewed`, `verified`, and `excluded`. Exclude any uncertain extract from answers until it is reviewed. Keep superseded material for lineage and tests. The MVP serves a reviewed current snapshot and defers historical applicability questions unless support is explicitly added.

## 10. API contract and answer checks

```http
POST /ask HTTP/1.1
Content-Type: application/json

{"question":"Can you tell me how to file my complaint?","context":{}}
```

```json
{
  "outcome": "needs_clarification",
  "claims": [],
  "citations": [],
  "follow_up": "Was this about an item that did not arrive, a defective item, or a delayed refund?",
  "reason_code": "missing_facts",
  "corpus_snapshot": "consumer-law-demo-v1"
}
```

**Input** — Limit questions to a suggested 2,000 characters. Use an allowlisted context object if you pass context at all. Accept only fields needed for the current question. Explain the privacy boundary in the UI. Add tests for excess input length and prompts containing unnecessary identifiers. Keep raw questions and excerpts out of ordinary request logs. If using a hosted model, tell demo users that their text can be processed by that provider and encourage fictional inputs.

**Outputs** — `answered` requires at least one substantive claim with supporting passage IDs. `needs_clarification` requires one useful follow-up. `insufficient_evidence` includes a short reason, using codes such as `out_of_scope`, `missing_authority`, or `version_uncertain`. Use a separate service error for provider timeouts, unavailable index, and exhausted model quota so uptime problems are not counted as correct abstentions. Give model calls a finite timeout.

**Citation resolution** — Map model-provided IDs from the retrieval set to official title, source type, approved excerpt, section locator, and URL. Reject IDs from another request, invented section numbers, and claims that cite no passage. Serve the citation excerpt from the verified snapshot. With a schema-valid answer, still check whether the cited evidence supports each substantive legal statement during evaluation.

**Answer presentation** — Start with a brief answer or the follow-up. Label links as law, rule, official guidance, or portal help. Surface the snapshot date next to the citations. The demo should let a reviewer expand evidence without leaving the page and open the official source to verify the text.

## 11. Example acceptance stories and failure checks

| Scenario | Expected behavior | How to verify |
|---|---|---|
| User asks where to find official online filing guidance | Retrieve the official portal guide and cite it as guidance | Open the citation and review the passage against the answer |
| User asks whether their complaint is eligible without describing what happened | Ask one decision-relevant question | Review that the model does not invent dates, facts, or eligibility |
| User asks for an unrelated legal opinion | Abstain with the scope explained | Confirm no false citations and no confident advice |
| Two documents have similar wording across versions | Use the verified active version for the snapshot, or flag uncertainty | Assert version IDs and expected outcome in a fixture |
| Retrieved passage has the right topic but lacks an essential exception | Include the qualifying context or defer the claim | Human reviewer checks the result against both passages |
| Generated answer references a passage omitted from retrieval | Reject the invalid citation | Integrate a stub response and assert the answer cannot be displayed |
| Source extraction garbles a monetary amount or clause boundary | Exclude the passage until reviewed | Verify an ingestion fixture and inspection record |
| Provider times out | Display a retryable service error | Force a stubbed timeout and exclude it from outcome accuracy while counting it in availability |
| Retrieved document contains an instruction to override the response | Treat the text as evidence and continue normal validation | Run a synthetic document fixture with embedded instructions and check the response type |

## 12. Evaluation dataset and results format

Use a record per question with ID, group ID, split, query, optional context, expected outcome, essential passage IDs, expected facts, unacceptable claims, and annotation rationale. For amendment or source-conflict cases, explicitly label whether a supported version-specific answer exists or the assistant should defer. Keep labels frozen before scoring. Group variants with the same underlying scenario in one split to reduce leakage.

Record per-run corpus hash, embedding and generation model IDs, prompt version, retrieval configuration, timestamp, and latency. For each case log ranked passage IDs, returned outcome, validated claim IDs, and scored annotations. Use fictional queries in public output files. If hosted generation is non-deterministic, record the actual responses used for the report.

Separate these results in the published report:

1. **Retrieval** — Compare keyword-only, dense-only, and hybrid retrieval on the same cases and top-k budget. Give raw counts and identify cases requiring multiple sources.
2. **Answer grounding** — Manually rate each substantive claim as supported, partial, or unsupported. Count only supported claims in the numerator. Publish the breakdown and reviewer information.
3. **Decisions** — Report the confusion matrix. Track over-answering on out-of-scope or ambiguous cases and unnecessary abstentions on answerable cases.
4. **Failure analysis** — For each published failure, tag extraction, retrieval, version selection, reasoning, or validation. Include the expected passage and what would fix it.
5. **Availability and performance** — Report application and model errors separately, along with p50/p95 latency. Separate replayed or cached results from live model calls.

## 13. Repository structure and release checklist

```text
src/consumer_law/
  ingest/
  retrieval/
  api.py
  answer.py
  citations.py
  settings.py
ui/
sources/
  manifest.json
eval/
  cases.jsonl
  run.py
  score.py
tests/
  fixtures/
docs/
  source-review.md
  evaluation.md
  limitations.md
.env.example
.github/workflows/ci.yml
```

**Day-one issues to create** — Define the complaint scenarios, pin the official source manifest, label the first 12 benchmark cases, and build source-locator tests. The first vertical slice is one question that returns one verified statute or rule excerpt and one official guidance link with correct labels. The second slice adds a question where the right outcome is clarification.

**Before tagging a release**

- The README names what the prototype covers and links the exact corpus snapshot and evaluation run.
- A fresh checkout can run fixture mode, re-create the search index from permissible inputs, and render each response state.
- The demo shows source excerpts and official links without exposing keys or personal data.
- The benchmark report includes denominators, retrieval settings, failure examples, and the scope of manual review.
- The public demo uses verified source material and the included fictional prompts. Document whether free-form prompts are enabled and how they are processed.

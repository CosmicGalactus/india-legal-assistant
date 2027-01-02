# India Legal Assistant

[**Open the interactive intake prototype**](index.html) · Download the HTML file and open it in a browser. Organize facts for a follow-up conversation. This draft stays in your browser and provides no legal conclusions.

An India-first legal information assistant. Describe a situation in everyday language or ask a question, and the assistant identifies potentially relevant Indian law, explains what the official sources support, and links to the underlying provisions.

**Status — Planned.** This repository contains the product requirements and implementation backlog.

## What the first release will demonstrate

- Open-ended question intake without a required topic selection.
- Verified examples across constitutional rights, consumer disputes, and right to information.
- Clarifying questions when the state, date, or another fact could change the answer.
- Section-level citations, source versions, and a clear response when evidence is insufficient.
- A held-out evaluation showing where retrieval and answers succeed or fail.

## How it will work

Official sources are reviewed and indexed by provision. The API routes each question to relevant evidence and checks which versions and jurisdictions are supported. The model returns cited claims or a clarification. The backend resolves citation IDs against the reviewed corpus. The interface shows the explanation alongside official excerpts.

**Planned stack** — Python, FastAPI, SQLite FTS5, sentence-transformers, NumPy, Streamlit, pytest, and GitHub Actions.

## Sources and coverage

The Constitution of India is foundational. Central statutes, rules, amendments, and official guidance provide more specific evidence. The corpus starts with three reviewed topic packs and expands through documented source review. The demo uses fictional inputs and provides general information. See the PRD for direct source links and evaluation requirements.

## Roadmap

1. **General intake and official sources** — Define coverage, verify passages, and establish a search baseline.
2. **Legal applicability and cited answers** — Add cross-topic routing, context checks, response validation, and the interface.
3. **Cross-topic evaluation and first release** — Measure answers, publish failures, and make the demo reproducible.

- [Product requirements](docs/PRD.md)
- [Implementation issues](https://github.com/CosmicGalactus/india-legal-assistant/issues)
- [Milestones](https://github.com/CosmicGalactus/india-legal-assistant/milestones)

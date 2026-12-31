# India Consumer Law Assistant

An educational assistant for Indian online shopping complaints with official-source citations and a reproducible retrieval evaluation.

**Status — Planned.** This repository contains the product requirements and implementation backlog. Demo commands and results will be added once they are verified.

## Architecture

A reviewed source manifest feeds a section-aware parser and versioned search index. FastAPI retrieves evidence with exact lookup, keyword search, and optional dense search. The response validator resolves citations from the source index. Streamlit displays the answer and its evidence.

**Planned stack** — Python, FastAPI, SQLite FTS5, sentence-transformers, NumPy, Streamlit, pytest, and GitHub Actions.

## What the first release will demonstrate

The demo will show one supported answer, one clarification, and one abstention. A held-out benchmark will compare keyword, dense, and hybrid retrieval. It will report passage coverage, claim support, outcome errors, and latency.

The planned demo will include fictional questions about non-delivery, defective goods, and delayed refunds. Offline fixtures will run without model credentials.

## Scope

This educational prototype will use fictional scenarios and a dated corpus. It will provide general information and links to official sources. Individual legal advice, document uploads, and complaint submission are outside scope.

## Roadmap

1. **Official sources and search baseline**
2. **Source-cited answers and demo**
3. **Evaluation and first release**

- [Product requirements](docs/PRD.md)
- [Implementation issues](https://github.com/CosmicGalactus/india-consumer-law-assistant/issues)
- [Milestones](https://github.com/CosmicGalactus/india-consumer-law-assistant/milestones)

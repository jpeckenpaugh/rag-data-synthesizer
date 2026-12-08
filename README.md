[![Livive](docs/assets/livive-banner.png)](https://www.livive.net/)

# RAG Data Synthesizer

RAG Data Synthesizer is a workflow and toolset for building realistic fictional document collections for retrieval-augmented generation (RAG) development and evaluation. It supports collection planning, staff-authored source documents, fact and relationship tracking, visual assets, PDF rendering, and release review.

All organizations, people, policies, events, and records are fictional. The collections are educational test material, not operational, legal, clinical, or other professional guidance.

## Quickstart

```bash
uv sync --frozen
uv run pytest -v
```

See [corpus/README.md](corpus/README.md) for rendering PDFs and generating scenario visuals, and [config/default.toml](config/default.toml) for default paths.

## Documentation

- [Corpus generation workflow](docs/corpus-generation-workflow.md): planning, agent coordination, drafting, review, approval, and release steps.
- [Visual production guide](docs/visual-production.md): fact-grounded visual planning, deterministic asset generation, and visual QA.
- [Current corpus rendering runbook](corpus/README.md): Python 3.14 setup and commands to generate visuals and PDFs.
- [Scenario brief and settled choices](CLINIC_DETAILS.md)
- [Corpus plan](corpus/corpus.yml) | [Staff registry](corpus/staff.yml) | [Shared-fact ledger](corpus/fact-ledger.yaml)
- [Document index and PDF links](corpus/documents/README.md) | [Proposed RAG query examples](corpus/evaluation/QUERY-EXAMPLES.md)

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/rag-data-synthesizer)](https://getaiatlas.com/projects/jpeckenpaugh/rag-data-synthesizer)

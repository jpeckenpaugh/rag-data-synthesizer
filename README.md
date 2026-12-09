<p align="center">
  <a href="https://www.livive.net/">
    <img src="docs/assets/livive-banner.png" alt="Livive — interactive portfolio of games, AI/ML, vision, language, and dev tools" width="100%">
  </a>
</p>

# rag-data-synthesizer

An agentic workflow and Python 3.14 toolset for building realistic fictional
document corpora — planned facts, staff-authored source documents, deterministic
visuals, and reproducible Markdown→PDF rendering — for developing and evaluating
RAG pipelines.

[![CI](https://github.com/jpeckenpaugh/rag-data-synthesizer/actions/workflows/ci.yml/badge.svg)](https://github.com/jpeckenpaugh/rag-data-synthesizer/actions/workflows/ci.yml)

**→ [Explore the Livive project page](https://www.livive.net/p/rag-data-synthesizer/)** — project summary, stack, and tags for the Northstar corpus.

<p align="center">
  <a href="corpus/documents/pdf/NU-OPS-001.pdf">
    <img src="docs/assets/northstar-document-preview.png" alt="First page of NU-OPS-001, Operations Governance and Document Control, showing the Northstar letterhead, metadata panel, and policy body" width="100%">
  </a>
</p>
<p align="center"><sub>Rendered from Markdown · <a href="corpus/documents/pdf/NU-OPS-001.pdf">Open the PDF</a> · <a href="https://www.livive.net/p/rag-data-synthesizer/">Livive project page</a></sub></p>

## What it is

- **Scenario-first planning.** `corpus.yml`, `staff.yml`, and a shared fact ledger
  define the organization, people, documents, and accepted canon before prose is
  drafted.
- **Grounded authoring.** The Northstar urgent-care corpus ships as 21
  Markdown/PDF document pairs with front matter, owners, versions, effective
  dates, and access scopes.
- **Deterministic visuals.** Seeded Pillow generators produce portraits, diagrams,
  and data-backed graphics from the same approved registry the renderer uses.
- **Reproducible PDFs.** Markdown → WeasyPrint with local-only assets, source and
  output checksums, extracted-text checks, and a `reports/rendering.json`
  provenance report.
- **Reviewable releases.** Content review, approval, progress, and RAG query
  examples live beside the corpus; repository-integrity tests run in CI.

*All organizations, people, policies, events, and records are fictional. The
corpus is educational test material, not operational, legal, clinical, or other
professional guidance.*

## Quick start

Requires Python 3.14 and [uv](https://docs.astral.sh/uv/).

```sh
uv sync --frozen
uv run pytest -v
```

Render the Northstar PDFs (WeasyPrint needs Pango; on macOS run
`brew install pango` first):

```sh
uv run python scripts/render_pdfs.py \
  --input-dir corpus/documents/markdown \
  --output-dir corpus/documents/pdf \
  --corpus-yaml corpus/corpus.yml \
  --brand-yaml corpus/brand.yml \
  --illustrations-yaml corpus/illustrations.yml \
  --report reports/rendering.json
```

The renderer also refreshes `corpus/documents/README.md` and
`reports/rendering.json`. Scenario paths live in
[config/default.toml](config/default.toml). See the
[corpus runbook](corpus/README.md) for visual regeneration, `--report-only`, and
coordinator-note handling.

## Documentation

| Doc | Contents |
| --- | --- |
| [Corpus generation workflow](docs/corpus-generation-workflow.md) | Roles, planning, fact-ledger upkeep, drafting, review, visual production, and release |
| [Visual production guide](docs/visual-production.md) | Fact-grounded planning, deterministic asset generation, and visual QA |
| [Corpus runbook](corpus/README.md) | Python 3.14 setup, PDF rendering, visual regeneration, front matter, and review |
| [Scenario brief](CLINIC_DETAILS.md) | Northstar setting, document inventory, settled decisions, and acceptance targets |
| [Query examples](corpus/evaluation/QUERY-EXAMPLES.md) | Proposed retrieval and evaluation questions for the corpus |
| [Release reports](reports/content-approval.md) | Approval state and lifecycle; review findings, progress, and rendering provenance |

## Project layout

```
config/     default.toml paths for scenario inputs
corpus/     scenario plan, staff, fact ledger, assets, Markdown, PDFs, evaluation
docs/       reusable workflow and visual-production guides
reports/    approval, review, progress, and rendering provenance
schemas/    illustration registry JSON schema
scripts/    deterministic PDF renderer and visual generator
tests/      repository-integrity checks
docker/     containerized Python 3.14 test environment
```

## License

This repository does not include a `LICENSE` file, so no license is granted for
reuse or redistribution.

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/rag-data-synthesizer)](https://getaiatlas.com/projects/jpeckenpaugh/rag-data-synthesizer)

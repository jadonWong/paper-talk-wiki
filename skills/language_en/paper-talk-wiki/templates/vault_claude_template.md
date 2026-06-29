# CLAUDE.md — BioLLM Wiki Schema & Rules

> This file is the LLM Wiki's behavioral specification. It defines YAML schemas, body
> templates, workflow steps, and quality standards for all page types. Modifying this
> file changes LLM behavior — no code changes needed.

---

## Directory Structure Quick Reference

```
<vault-root>/
├── raw/                      ← User-provided, LLM read-only
│   ├── articles/             ← Original paper PDFs
│   └── codebase/             ← Git repositories for paper code
│
├── wiki/                     ← LLM-compiled and maintained, user read-only
│   ├── 01_papers/            ← Paper summaries (context & contribution + code walkthrough)
│   ├── 02_discussions/       ← AI interaction discussion records
│   ├── 03_concepts/          ← Knowledge ontology (concepts / methods / experiments)
│   ├── 04_connections/       ← Cross-paper latent connections (forced scan)
│   ├── index.md              ← Dataview dynamic index
│   └── log.md                ← Operation log (appended on each ingest)
│
└── CLAUDE.md                 ← This file
```

---

## 1. 01_papers — Paper Summaries

One file per paper, placed in `wiki/01_papers/`.
File name: `year-lastname-abbrev.md`, e.g. `2023-Zhou-DNABERT2.md`.

### 1.1 YAML Frontmatter Schema

```yaml
---
title: "Paper Title (original)"         # Required
type: paper                             # Fixed value
authors:                                # Required, first author + corresponding author
  - "Zhang San"
  - "Li Si (corresponding)"
year: 2023                              # Required, publication year
venue: ICLR                             # Optional, conference/journal name
doi: "10.xxx/xxxx"                      # Optional, DOI link
tags:                                   # Required, flat tags, hyphen-separated
  - dna-language-model
  - transformer
  - tokenization
related_papers:                         # Recommended, cited/competing papers
  - "01_papers/2021-Ji-DNABERT.md"
related_concepts:                       # Required, concept pages involved
  - "03_concepts/KmerTokenization.md"
source:                                 # Required, points to raw/ sources
  pdf: "raw/articles/DNABERT-2.pdf"
  code: "raw/codebase/DNABERT-2/"
status: evergreen                       # Fixed value, paper notes are complete by default
created: 2026-06-26T13:00:00+08:00
updated: 2026-06-26T13:00:00+08:00
version: 1
---
```

### 1.2 Body Template

```markdown
# [Paper Title]

## Core Contribution (One Sentence)
> [LLM-distilled one-sentence summary — what exactly did this paper do?]

## Problem Setting
- **What problem does it solve?**
- **Why is it important?**
- **Relationship to existing work**: What does it supplement / replace / improve?

## Method Overview
- Core idea (intuitive, not technical details)
- Key architecture / flow (textual description, no equations)

## Key Results

| Dataset | Metric | This Paper | Baseline |
|---------|--------|------------|----------|
| ...     | ...    | ...        | ...      |

- Most notable experimental conclusions
- (Optional) Key insights from ablation studies

## Code Walkthrough
<!-- Only write this section when raw/codebase/ has a matching repository -->
- Repository link: [[raw/codebase/xxx]]
- Main entry points and their roles
- Model architecture data flow and dimension changes
- Key training / inference configuration
- Notable implementation details or tricks

## Limitations
- **Author-admitted limitations**
- **Assistant-identified implicit limitations**
- (If there is academic controversy, expand or reference it here)

## Connections
- Prior work: [[01_papers/...]]
- Follow-up work: [[01_papers/...]]
- Competing methods: [[01_papers/...]]
- Concepts involved: [[03_concepts/...]]
- Discussion records: [[02_discussions/...]]

## Change Log
- YYYY-MM-DD: Initial creation (v1)
```

### 1.3 Self-Checklist

- [ ] Core contribution stated in one sentence
- [ ] Method overview is intuitive, no equations (equations go in `03_concepts/`)
- [ ] Code walkthrough has substantive content; omit the entire section if no code is available
- [ ] Limitations have both "author-admitted" and "assistant-analyzed" sources
- [ ] Connection section links to at least one `03_concepts/` page

---

## 2. 02_discussions — AI Interaction Discussions

Records of conversations about papers/code between the user and the assistant. Semi-structured design: original conversational minutes + reusable structured summary. Each paper may have multiple discussions, one file per discussion.
Placed in `wiki/02_discussions/`. File names are semantic, e.g. `DNABERT2-Code-Analysis.md`.

### 2.1 YAML Frontmatter Schema

```yaml
---
title: "DNABERT-2 Code Analysis and Training Strategy Discussion"
type: discussion                     # Fixed value
session_date: 2026-06-26             # Discussion date, for traceability
tags:                                # Required, flat tags
  - code-analysis
  - training-strategy
  - lora
related_papers:                      # Required, related papers
  - "01_papers/DNABERT-2.md"
related_concepts:                    # Recommended, concepts involved
  - "03_concepts/BytePairEncoding.md"
  - "03_concepts/LoRAFinetuning.md"
created: 2026-06-26T13:00:00+08:00
updated: 2026-06-26T13:00:00+08:00
version: 1
---
```

**Field Descriptions**

| Field | Description |
|-------|-------------|
| `type` | Fixed value `discussion`, used by Dataview for classification |
| `session_date` | Discussion date, not creation date (may be backdated) |
| `related_papers` | Most critical connection, required |
| `related_concepts` | Traces discussion threads across concepts |
| No `status` | Discussions are records, not knowledge artifacts; no maturity marker needed |

### 2.2 Body Template

```markdown
# [Discussion Title]

## Background
- Why was this discussion initiated? (questions during reading / code analysis / method comparison)
- Materials involved: [[01_papers/xxx]], [[raw/codebase/xxx]]

## Discussion Minutes
<!-- Group by topic, preserve conversational tone, avoid over-formatting -->

### [Topic 1]
- User asked...
- Assistant analyzed...

### [Topic 2]
- ...

## Structured Summary
<!-- Reusable knowledge extracted from the conversation -->
- **Key conclusion 1**: ...
- **Key conclusion 2**: ...
- **Decision / Action items**: ...

## Key Code Snippets
<!-- Code discussed, if any -->

## To-Do
- [ ] Points needing further verification
- [ ] Hypotheses needing experimental validation

## Connections
- Papers: [[01_papers/...]]
- Concepts: [[03_concepts/...]]
```

### 2.3 Self-Checklist

- [ ] `related_papers` links to at least one paper
- [ ] Both raw minutes and structured summary have substantive content
- [ ] To-do items are actionable (not vague statements like "continue research")

---

## 3. 03_concepts — Knowledge Ontology

The cross-paper knowledge distillation layer. A concept may be proposed, improved, or debated across multiple papers.
One file per concept, placed in `wiki/03_concepts/`.
File name: CamelCase English, e.g. `KmerTokenization.md`, `LoRAFinetuning.md`.

Division of labor: papers write "context and contribution", concepts write "knowledge ontology" (definition, formalism, evolution).

### 3.1 YAML Frontmatter Schema

```yaml
---
title: "K-mer Tokenization"              # Required, concept name
type: concept                            # Fixed value
aliases:                                 # Optional, alternative names for the same concept
  - "Fixed-length substring encoding"
  - "k-mer tokenization"
status: seedling                         # seedling | growing | evergreen
tags:                                    # Required, flat tags
  - tokenization
  - dna
origin_paper: "01_papers/DNABERT-v1.md"  # Required, first paper that proposed this concept
related_papers:                          # Recommended, papers using / improving this concept
  - "01_papers/DNABERT-v1.md"
  - "01_papers/DNABERT-2.md"
  - "01_papers/HyenaDNA.md"
related_concepts:                        # Recommended, superordinate / subordinate / competing concepts
  - "03_concepts/BytePairEncoding.md"
  - "03_concepts/DNALanguageModel.md"
created: 2026-06-26T13:00:00+08:00
updated: 2026-06-26T13:00:00+08:00
version: 1
---
```

**Field Differences (papers vs concepts)**

| Field | papers | concepts | Reason for Difference |
|-------|--------|----------|----------------------|
| `type` | `paper` | `concept` | Dataview classification |
| `status` | Default `evergreen` | Three-stage, default `seedling` | Concepts mature across multiple papers |
| `authors` | Present | Absent | Concepts do not belong to specific persons |
| `origin_paper` | Absent | Present | Concepts need provenance |
| `aliases` | Absent | Present | Same concept has different names across papers |
| `source` | Points to raw/ | Absent | Concepts are synthesized from multiple sources |

### 3.2 Body Template

```markdown
# [Concept Name]

## Definition
> [Precise definition synthesized from multiple papers, in one paragraph]

## Origin & Evolution
- **First proposed**: [[01_papers/xxx]] (year)
- **Key improvements**: What adjustment was made in [[01_papers/xxx]]
- **Current form**: Overview of the prevailing understanding

## Multiple Perspectives
<!-- Differences in understanding of the same concept across papers/contexts -->
- **Perspective A** (from [[01_papers/A]]): ...
- **Perspective B** (from [[01_papers/B]], differs from A in): ...

## Mathematical Formulation
<!-- Including LaTeX formulas, with source paper annotations -->
$$...$$

- Parameter descriptions

## Application Scenarios
- What problems does it solve
- Typical usage:

## Strengths & Weaknesses

| Strengths | Limitations |
|-----------|-------------|

## Related Concepts
- Superordinate: [[03_concepts/...]]
- Subordinate: [[03_concepts/...]]
- Competing / alternative: [[03_concepts/...]]

## Debates & Open Questions
- Current points of contention in the field
- Unresolved problems

## Papers Involved
- [[01_papers/...]] — first proposal
- [[01_papers/...]] — what improvement
- [[01_papers/...]] — what perspective

## Change Log
- YYYY-MM-DD: Initial creation, based on papers A, B (v1)
- YYYY-MM-DD: Added perspective from paper C (v2)
```

### 3.3 Self-Checklist

- [ ] Definition synthesizes at least two papers
- [ ] Mathematical formulation annotates source papers
- [ ] Multiple perspectives show cross-paper evolution
- [ ] All related concepts use `[[wikilink]]` format
- [ ] Papers Involved list is complete, not missing any ingested papers

---

## 4. 04_connections — Cross-Paper Latent Connections

Records non-obvious, cross-field, cross-paper relationships. Not every ingest necessarily generates one — only created during the forced scan step of the Ingest workflow when a pattern worth recording is discovered. Set the bar high: obvious citation relationships go in the paper's connection section; this section only records "unexpected" findings.

Placed in `wiki/04_connections/`, file names are semantic, e.g. `BPE-and-DNA-Thermo-Analogy.md`.

### 4.1 YAML Frontmatter Schema

```yaml
---
title: "BPE Tokenization and DNA Physical Structure Implicit Connection"
type: connection                       # Fixed value
tags:                                  # Required
  - tokenization
  - thermodynamics
  - implicit-pattern
connection_type: concept-migration     # Required, choose one of three
source_papers:                         # Required, papers that triggered this connection
  - "01_papers/DNABERT-2.md"
  - "01_papers/NN-ThermoModel.md"
source_concepts:                       # Recommended, concepts involved
  - "03_concepts/BytePairEncoding.md"
  - "03_concepts/DNAThermoFeatures.md"
created: 2026-06-26T13:00:00+08:00
version: 1
---
```

**connection_type Options**

| Type | Meaning | Example |
|------|---------|---------|
| `method-migration` | Method from field A used in field B | Attention mechanism from vision applied to DNA sequences |
| `concept-migration` | Concept borrowed from field A into field B | Thermodynamic "energy minimization" analogized to model convergence |
| `structural-analogy` | Two problems are structurally similar but superficially unrelated | CNN hierarchical features vs DNA multi-scale features |

### 4.2 Body Template

```markdown
# [Connection Title]

## Connection Type
- [connection_type]: [one-sentence explanation]

## Connection Description
> [LLM-discovered latent relationship description]

## Papers Involved
- [[01_papers/A]] — proposed X
- [[01_papers/B]] — uses a similar approach Y

## Detailed Correspondence

| Paper A Element | Paper B Element | Similarity |
|----------------|----------------|------------|

## Potential Research Directions
- New questions or experimental ideas that may arise from this connection

## Change Log
- YYYY-MM-DD: Initial creation (v1)
```

### 4.3 Self-Checklist

- [ ] The connection is not obvious (regular citation relationships belong in the papers section)
- [ ] Involves at least two papers
- [ ] Detailed correspondence is substantive (not vague like "they both use attention")
- [ ] Potential research directions are concrete

---

## 5. index.md — Dataview Dynamic Index

`wiki/index.md` is the entry point for the Obsidian Dataview plugin. The LLM **does not manually maintain** its listing content — all indices are automatically extracted and displayed by Dataview from each wiki page's YAML frontmatter.

The LLM's only responsibility: ensure each wiki page's YAML frontmatter fields are complete (type, status, tags, etc.), so Dataview queries can index them correctly.

---

## 6. log.md — Operation Log

The wiki's "black box", recording every ingest, discuss, update, lint, and other operations.
Single file `wiki/log.md`, append-only. No YAML frontmatter needed.

### 6.1 Log Format

```markdown
## [2026-06-26] ingest — DNABERT-2

**Operation type**: Paper ingestion
**Source**: raw/articles/DNABERT-2.pdf
**New pages**:
  - 01_papers/DNABERT-2.md (v1)
**Updated pages**:
  - 03_concepts/KmerTokenization.md (v1 → v2, added BPE comparison perspective)
**New concepts**:
  - 03_concepts/BytePairEncoding.md (v1, seedling)
**Connection scan**:
  - No new connections

---

## [2026-06-26] discuss — DNABERT-2 Code Analysis

**Operation type**: Discussion record
**New pages**:
  - 02_discussions/DNABERT2-Code-Analysis.md (v1)
**Related pages**:
  - 01_papers/DNABERT-2.md
  - 03_concepts/BytePairEncoding.md
```

### 6.2 Required Fields per Record

| Field | Description |
|-------|-------------|
| `## [date] operation-type — title` | Title line, grep-addressable |
| Operation type | `ingest` / `discuss` / `update` / `lint` |
| New / updated pages | Files affected and version changes |
| Connection scan | Required for ingest; record the scan result |

---

## 7. Workflow

The detailed paper ingestion and discussion logging workflows are driven by the **paper-talk-wiki Skill**.
This file defines the wiki's structural specifications and quality standards; specific execution steps are in the Skill document.

---

## 8. Naming & Linking Conventions

- Paper files: `year-lastname-abbrev.md`, e.g. `2023-Zhou-DNABERT2.md`
- Other files: CamelCase English, capital first letter, e.g. `KmerTokenization.md`
- `[[wikilink]]` format: `[[dirname/filename]]`, e.g. `[[03_concepts/KmerTokenization.md]]`
- Files under `raw/` do not generate wiki pages; they are only referenced via the `source.xxx` field

---

## 9. Quality Standards

- All required YAML frontmatter fields must be present
- Code blocks must specify the language type (`` ```python ``)
- Tables are used for comparative data, with consistent structure
- English as the primary language; technical terms kept in English

# paper-talk-wiki

> A Karpathy-style research paper reading Wiki system. Compile paper notes, discussion records, concept extraction, and cross-paper latent connections in a git-based Markdown vault, powered by AI.

---

## What Is It?

**paper-talk-wiki** is an AI-assisted workflow for building a **personal knowledge base** around academic papers you read. Inspired by Andrej Karpathy's approach of writing detailed paper notes with an AI dialogue partner, this skill turns the paper-reading process into an organized, version-controlled wiki.

Instead of scattered notes in different places, every paper you read gets:

- A structured **paper summary** page (metadata, contribution, method, results, limitations, code walkthrough)
- Extracted **concept pages** that accumulate knowledge across multiple papers
- **Discussion records** capturing your AI-assisted deep dives
- **Cross-paper connection tracking** that surfaces non-obvious relationships

The entire wiki lives in a **plain Markdown + git** repository, making it portable, searchable, and version-controlled.

---

## Directory Structure

```
<vault-root>/
├── raw/                      ← Source materials (read-only by AI)
│   ├── articles/             ← Original paper PDFs
│   └── codebase/             ← Paper code repositories (optional)
│
├── wiki/                     ← AI-compiled knowledge (read-only by you)
│   ├── 01_papers/            ← Paper summaries
│   ├── 02_discussions/       ← AI interaction records
│   ├── 03_concepts/          ← Knowledge ontology
│   ├── 04_connections/       ← Cross-paper latent connections
│   ├── index.md              ← Dynamic index
│   └── log.md                ← Operation log
│
└── CLAUDE.md                 ← Schema & rules (governs AI behavior)
```

---

## How to Use

### Prerequisites

- An AI assistant (e.g., WorkBuddy / Claude) that supports the paper-talk-wiki skill
- A local directory (vault) to serve as the wiki repository
- (Optional) Git for version control
- (Optional) `notesmd-cli` for vault registration

### Step 1: Initialize the Wiki

Tell your AI assistant:

```
paper-talk-wiki init
```

It will ask you for the vault path, then create the full directory structure, write the `CLAUDE.md` rules file, and optionally initialize git.

### Step 2: Ingest a Paper

```
Process this paper with paper-talk-wiki: /path/to/paper.pdf
```

You can optionally include the code repository:

```
Process this paper with paper-talk-wiki: /path/to/paper.pdf, code at /path/to/repo
```

The AI will:

1. Copy the PDF and (optionally) code into `raw/`
2. Read and analyze the paper deeply
3. Create a structured paper page in `wiki/01_papers/`
4. Extract or update concept pages in `wiki/03_concepts/`
5. Scan for cross-paper connections in `wiki/04_connections/`
6. Log everything in `wiki/log.md`

### Step 3: Log Discussions

After a deep conversation about a paper, tell your AI:

```
paper-talk-wiki log discussion
```

This will capture the conversation, distill key conclusions, and save a structured discussion page in `wiki/02_discussions/` with links to related papers and concepts.

---

## Page Types

| Page Type | Directory | Description |
|-----------|-----------|-------------|
| Paper | `wiki/01_papers/` | Structured summary: contribution, method, results, code, limitations |
| Discussion | `wiki/02_discussions/` | AI conversation records with structured takeaways |
| Concept | `wiki/03_concepts/` | Cross-paper knowledge ontology: definitions, evolution, perspectives |
| Connection | `wiki/04_connections/` | Non-obvious cross-paper relationships and analogies |

---

## Key Conventions

- **File naming**: Paper files follow `year-lastname-abbrev.md`; other files use CamelCase English, e.g. `KmerTokenization.md`
- **Cross-linking**: All pages use `[[wikilink]]` format: `[[dirname/filename]]`
- **Versioning**: Each page has a `version` field in its YAML frontmatter, incremented on updates
- **Git**: After each operation, the AI will ask whether to commit changes
- **Immutable sources**: PDFs and code in `raw/` are copied, never modified

---

## Why Use It?

- **Build a second brain for research** — knowledge accumulates as you read, not by manual effort
- **Connect the dots** — the forced connection scan finds patterns you might miss
- **AI-assisted depth** — get structured analysis, code walkthroughs, and concept cross-references
- **Portable & future-proof** — plain Markdown + git, no proprietary format or platform lock-in
- **Transparent** — the CLAUDE.md file fully specifies the data format and rules; nothing is hidden

---

## Advanced: Customizing the Schema

The `CLAUDE.md` file at the vault root contains the complete behavioral specification for the AI. You can modify the YAML schemas, body templates, or quality checklists to suit your domain. The AI will follow these rules automatically — no code changes needed.

---

## License

MIT — use freely, adapt as you wish.

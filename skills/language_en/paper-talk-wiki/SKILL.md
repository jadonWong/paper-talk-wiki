---
name: paper-talk-wiki (EN)
description: Karpathy-style research paper reading Wiki system. Compile paper notes, discussion records, concept extraction, and cross-paper latent connections in a git-based Markdown vault.
trigger:
  - mode: on_demand
    description: Explicit invocation. E.g. "process this paper with paper-talk-wiki: xxx.pdf" or "paper-talk-wiki log discussion"
---

# paper-talk-wiki Skill (English Edition)

## Prerequisites

- `notesmd-cli.exe` installed at `C:\Users\admin\.workbuddy\bin\notesmd-cli.exe`
- An Obsidian vault or any Markdown-based git repository

---

## 1. Init

### Trigger

User says "paper-talk-wiki init" or "initialize the paper wiki".

### Workflow

**Step 1: Obtain the vault path**
- If the user already specified the path → use it directly
- Otherwise ask: "Please provide the local path to your vault/repository"

**Step 2: Register the vault with notesmd-cli**
```bash
notesmd-cli add-vault "<path>"
notesmd-cli set-default-vault "<vault-name>"
```
Vault name is the last segment of the path.

**Step 3: Structure detection**
Scan the vault root directory:

- `wiki/01_papers/` exists **AND** `wiki/03_concepts/` exists **AND** `wiki/index.md` exists → **"already initialized"**
- Any of the above is missing → **"blank or incomplete"**
- Directory is non-empty but does not match the expected structure → **"non-wiki vault"**

**Step 4: Branch handling**

#### [Blank or Incomplete]
1. Report which items are missing
2. After user confirmation:
   - Create the full directory structure (`raw/` with articles/codebase, `wiki/` with 01~04 subdirectories)
   - Write `CLAUDE.md` from the built-in template
   - Write `wiki/index.md` (Dataview query skeleton)
   - Write `wiki/log.md` (empty log start)
3. If git is not initialized → `git init` + `git add .` + `git commit -m "init: paper-talk-wiki"`
4. Report initialization complete

#### [Already Initialized]
Count (list file names only, do NOT read content):
- Number of `.md` files in `wiki/01_papers/` → paper count
- Number of `.md` files in `wiki/02_discussions/` → discussion count
- Number of `.md` files in `wiki/03_concepts/` → concept count
- Number of `.md` files in `wiki/04_connections/` → connection count

Report the statistics to the user. Do NOT read the content of any file.

#### [Non-wiki Vault]
Show: "This repository is not a paper-talk-wiki structure and cannot be initialized. Please use a blank repository or one that matches the wiki structure."
Abort.

---

## 2. Ingest — Paper Ingestion

### Trigger

User says "process this paper with paper-talk-wiki: <paper_path>", optionally with a code path.
Example: "process this paper with paper-talk-wiki: /path/to/xxx.pdf, code at /path/to/repo"

### Workflow

**Step 0: Confirm vault is initialized**
- If not initialized → prompt the user to run init first, abort

**Step 1: Copy source materials**
- Copy the paper PDF to `raw/articles/`
- If code is provided → copy the code directory to `raw/codebase/<paper_abbrev>/`

**Step 2: Read the spec**
- Read `CLAUDE.md` from the vault root to obtain all YAML schemas and body templates

**Step 3: Deep reading of the paper**
- Extract: metadata (title, authors, year, venue)
- Extract: core contribution (one sentence)
- Extract: problem setting and method overview
- Extract: key results (in tables)
- Extract: limitations (author-admitted + assistant analysis)

**Step 4: Create the paper page**
- File name: `year-lastname-abbrev.md`, placed in `wiki/01_papers/`
- Generate according to CLAUDE.md §1.1 schema + §1.2 template
- Check if the file already exists → if so, update it (do not duplicate)
- If code is available → write a "Code Walkthrough" section
- Fill in the `related_concepts` field

**Step 5: Extract / update concept pages**
- For each core concept in the paper → check `wiki/03_concepts/`
- If the concept already exists → append the new paper to its "Papers Involved" list, update the exposition (increment version)
- If not → create a new file, CamelCase English name, status=seedling, mark origin_paper
- Backfill the paper page's `related_concepts` field

**Step 6: Cross-paper connection forced scan**
- Scan all existing connections under `wiki/04_connections/`
- Check if the new paper triggers a new connection → if so, create a connection page
- If none → skip (record "no new connection" in the log)

**Step 7: Write operation log**
- Append to `wiki/log.md`, recording:
  - Operation type (ingest), source file
  - List of newly created / updated pages and version changes
  - Connection scan result

**Important**: All file read/write operations use the vault root (`<vault_root>/`) as the base path, not the current project directory.

---

## 3. Discuss — Discussion Logging

### Trigger

User says "paper-talk-wiki log discussion" or "save this discussion to the wiki".

### Workflow

**Step 1: Organize the conversation**
- Review the current conversation history
- Extract: discussion topics, key conclusions, code snippets, action items

**Step 2: Generate a discussion page**
- File name: semantic, e.g. `DNABERT2-Code-Analysis.md`
- Generate according to CLAUDE.md §2.1 schema + §2.2 template
- Place in `wiki/02_discussions/`

**Step 3: Establish connections**
- `related_papers` → link to existing paper pages
- `related_concepts` → link to relevant concept pages
- Write cross-links using `[[wikilink]]` format

**Step 4: Write operation log**
- Append to `wiki/log.md`, recording operation type (discuss) and the new page created

---

## 4. Key Conventions

- All path operations are relative to the vault root, using absolute paths
- Paper PDFs and code are **copied** (originals are preserved)
- File naming follows CLAUDE.md §8 conventions
- After each operation, check whether a git commit is needed (execute after user confirmation)
- Required YAML frontmatter fields must never be omitted

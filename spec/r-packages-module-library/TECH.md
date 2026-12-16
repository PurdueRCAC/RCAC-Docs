---
slug: r-packages-module-library
title: Bring Installing R packages in line with the r-bioconductor 3.23-r-4.6.1 module
kind: fix
appetite: small
status: in_review
branch: fix/r-packages-module-library
base: main
current_phase: done
last_updated: '2026-12-01'
phases:
- id: P1
  name: Extract the library-locations snippet and include it in tutorial section 3
  status: done
  satisfies:
  - R1
  - R2
  - R12
  depends_on: []
  parallel: false
  hammerable: false
  hill: downhill
  verify: .venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
    && test -f docs/snippets/r-library-locations.md && ! grep -q '](' docs/snippets/r-library-locations.md
    && grep -q 'docs/snippets/r-library-locations.md' docs/lifesciences/tutorials/r-bioconductor.md
    && .venv/bin/python -I spec/r-packages-module-library/research/check_html.py s3
- id: P2
  name: Rewrite r-packages.md around the module and include the snippet in its numbered
    list
  status: done
  satisfies:
  - R3
  - R4
  - R5
  - R6
  - R7
  - R8
  - R9
  - R10
  - R11
  - R12
  depends_on:
  - P1
  parallel: false
  hammerable: false
  hill: downhill
  verify: '.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
    && .venv/bin/python -I spec/r-packages-module-library/research/check_html.py list
    && .venv/bin/python -I spec/r-packages-module-library/research/check_html.py s3
    && ! grep -Eq '', lib=|R_LIBS_USER=|local/r_packages|ml purge|usethis|4[.]4[.]1''
    docs/lifesciences/guides/r-packages.md && grep -q ''module --force purge'' docs/lifesciences/guides/r-packages.md
    && grep -q ''r-bioconductor/3.23-r-4.6.1'' docs/lifesciences/guides/r-packages.md
    && grep -q ''r-scrnaseq'' docs/lifesciences/guides/r-packages.md && grep -q ''^##
    Using RStudio$'' docs/lifesciences/guides/r-packages.md && grep -q ''^title: Installing
    R packages$'' docs/lifesciences/guides/r-packages.md && git diff --quiet main
    -- mkdocs.yml docs/assets/data/breadcrumbs.json docs/workshops/hands_on_workshops/single-cell-rnaseq/index.md'
review:
  last_reviewed_commit: 6a86194dee3535f8526a0e35c3228b1afad105be
  verdict: approved
  blocked_reason: ''
---
# TECH.md — Bring "Installing R packages" in line with the r-bioconductor 3.23-r-4.6.1 module

The **context engine and finite-state machine** for authoring this job. The YAML frontmatter
above is the resume ground-truth (read it with
`.venv/bin/python .agents/factory/bin/next_phase.py spec/r-packages-module-library/TECH.md`); the
per-phase checklists below are the work. `docs-draft` executes the next actionable phase, runs its
`verify:` command, updates state via `.venv/bin/python .agents/factory/bin/set_phase.py …`, and
makes one atomic content+state commit. Run from the repo root.

- **Vision / requirements (locked):** [`GOAL.md`](GOAL.md) — R-IDs are the contract.
- **Authoritative design:** [`PLAN.md`](PLAN.md) (§2 has the exact outline and wording sources).
- **Backing research:** [`research/tutorial-s3-baseline.html`](research/tutorial-s3-baseline.html)
  (tutorial §3 HTML from the `main` build at `3528c111`) and
  [`research/check_html.py`](research/check_html.py) (`s3` and `list` checks; run after a build).

## Frontmatter field reference

- `base`: **`main`**. `status` (top): `planned | in_progress | blocked | in_review | done`.
- phase `status`: `pending | in_progress | done | blocked`; `satisfies` = GOAL R-IDs;
  `depends_on` must be `done` first; `parallel: false` (both phases touch shared surface:
  `docs/snippets/**` and pages that include it); `hammerable: false` (build gate + HPC accuracy).
- `verify`: the exact command that proves the phase. `check_html.py` reads `site/`, so it must run
  after the `mkdocs build` at the start of the chain.

## Conventions (apply to every phase)

- [`../../AGENTS.md`](../../AGENTS.md), [`../../.agents/factory/style-guide.md`](../../.agents/factory/style-guide.md),
  [`../../.agents/factory/invariants.md`](../../.agents/factory/invariants.md).
- One phase per `docs-draft` invocation; one atomic commit with content + `TECH.md` state.
  Subject: `[fix] Draft r-packages-module-library P<n>: …`. **No `Co-Authored-By` trailer.**
- **Local commits only:** never push, never open a PR, never run `/docs-publish` (human instruction).
- No nav change, so no breadcrumbs regeneration. Never hand-edit generated files.
- Do not edit `research/tutorial-s3-baseline.html` to make the `s3` check pass; fix the tutorial.

---

## Phase P1 — Extract the library-locations snippet and include it in tutorial section 3
**Satisfies:** R1, R2, R12 · **Depends on:** —
**Goal:** the library-locations block lives in one snippet, the tutorial includes it, and tutorial
§3 renders byte-identically to before.

- [x] Create `docs/snippets/r-library-locations.md` with the tutorial's current lines 94–111
      moved verbatim: the `text` `.libPaths()` block, the 4-row table, "R searches these in order
      and uses the first copy of a package it finds.", "Two things to keep in mind:", and the two
      bullets. No links, no front-matter, no section markers.
- [x] In `docs/lifesciences/tutorials/r-bioconductor.md` §3, replace those lines with
      `--8<-- "docs/snippets/r-library-locations.md"` at column 0, keeping
      `## 3. Where your packages live`, the intro sentence, and one blank line on each side of the
      include. Change nothing else in the tutorial.
- [x] Build and run `check_html.py s3`; if it fails, fix blank lines/trailing newlines in the
      snippet or tutorial (never the baseline).
- **Verify:** see `verify:` in the frontmatter (strict gate, snippet exists and has no links,
  tutorial references it, `check_html.py s3`).
- **Touches:** `docs/snippets/r-library-locations.md` (new), `docs/lifesciences/tutorials/r-bioconductor.md`.

## Phase P2 — Rewrite r-packages.md around the module and include the snippet in its numbered list
**Satisfies:** R3–R12 · **Depends on:** P1
**Goal:** `r-packages.md` teaches the `r-bioconductor/3.23-r-4.6.1` workflow, shares the snippet,
and keeps its URL, title, nav label and `## Using RStudio` heading.

- [x] Keep the front-matter exactly as is. Replace the body per PLAN §2: intro paragraph with the
      tutorial link; a four-item numbered list (load the module + `r-scrnaseq` line; see where your
      packages go + the include **indented four spaces**; install packages without `lib=` + the
      `.Renviron` note copied verbatim from tutorial §5; test the installation).
- [x] Replace the `## Using RStudio` body (heading unchanged): RStudio (bioconductor),
      `R 4.6.1 / Bioconductor 3.23 (recommended)`, Negishi/Gautschi/Scholar, no setup, `.libPaths()`
      check, Gilbreth note, link to `../tutorials/r-bioconductor.md#4-rstudio-in-your-browser-open-ondemand`.
- [x] Keep `[Back to Life Sciences](../index.md){ .md-button }`.
- [x] Cross-check every command, path, module and app name against tutorial §2–§5 and FAQs 6–7
      (HPC accuracy, `hammerable: false`). Claim nothing about `r-scrnaseq` beyond its existence
      and `module spider r-scrnaseq`.
- [x] `.venv/bin/mkdocs serve` and eyeball both pages: list numbering 1–4, table and code block
      inside item 2, admonition inside item 3, tutorial §3 unchanged.
- **Verify:** see `verify:` in the frontmatter (strict gate, `check_html.py list` and `s3`, removed-
  content guard, required strings, `mkdocs.yml`/breadcrumbs/single-cell page equal to `main`).
- **Touches:** `docs/lifesciences/guides/r-packages.md`.

---

## How `docs-draft` drives this

1. `next_phase.py` prints the next actionable phase.
2. Pre-flight: clean tree, on `branch`, `base` (`main`) reachable, `.venv` present
   (`.venv/bin/python -c "import yaml, mkdocs"`).
3. Execute every `[ ]` in the phase (consult `PLAN.md` for detail).
4. Run the phase's `verify:` command — never advance on a checkbox alone.
5. Amend this file if reality diverges (note it in the commit body). STOP and escalate only on a
   **`GOAL.md` contradiction**.
6. Mark the phase `done`, advance `current_phase`, `--touch`; one `[fix]` commit; stop and report.

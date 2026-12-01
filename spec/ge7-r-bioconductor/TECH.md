---
slug: ge7-r-bioconductor
title: R, RStudio and r-bioconductor on RCAC clusters (GE Session 7 tutorial)
kind: feature
appetite: big
status: in_review
branch: feature/ge7-r-bioconductor
base: main
current_phase: done
last_updated: '2026-11-30'
phases:
- id: P1
  name: 'Scaffold page: front-matter, intro, prerequisites, stages 1-3, nav, breadcrumbs'
  status: done
  satisfies:
  - R1
  - R2
  - R6
  - R7
  - R8
  - R11
  depends_on: []
  parallel: false
  hammerable: false
  hill: downhill
  verify: .venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
    && grep -q 'lifesciences/tutorials/r-bioconductor.md' mkdocs.yml
- id: P2
  name: 'Stages 4-7: RStudio on OOD with screenshots, installing packages, batch and
    array jobs, conclusion'
  status: done
  satisfies:
  - R3
  - R4
  - R5
  - R6
  - R8
  - R12
  depends_on:
  - P1
  parallel: false
  hammerable: false
  hill: downhill
  verify: .venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
    && grep -q 'fig-03-rstudio-library-check.png' site/lifesciences/tutorials/r-bioconductor/index.html
- id: P3
  name: FAQs, back link, Session 7 hub Materials link, accuracy and style pass
  status: done
  satisfies:
  - R2
  - R4
  - R9
  - R10
  depends_on:
  - P2
  parallel: false
  hammerable: false
  hill: downhill
  verify: .venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
    && grep -q 'lifesciences/tutorials/r-bioconductor.md' docs/workshops/genomics_exchange/fall2026/session7/index.md
    && grep -q 'FAQs' site/lifesciences/tutorials/r-bioconductor/index.html
review:
  last_reviewed_commit: b0cd27e788853928ca4c45c5ba3da3900d6834e8
  verdict: approved
  blocked_reason: ''
---
# TECH.md: R, RStudio and r-bioconductor on RCAC clusters

The context engine and finite-state machine for this job. Read state with
`.venv/bin/python .agents/factory/bin/next_phase.py spec/ge7-r-bioconductor/TECH.md`.

- **Vision / requirements (locked):** [`GOAL.md`](GOAL.md).
- **Authoritative design:** [`PLAN.md`](PLAN.md) (page outline, scripts, alt text, nav snippet).
- **Backing research:** [`research/00-digest.md`](research/00-digest.md); facts in
  the Session 7 verification sheet (kept outside the repo).

## Conventions (apply to every phase)

- AGENTS.md, `.agents/factory/style-guide.md`, `.agents/factory/invariants.md`.
- One phase per `docs-draft` run; one atomic local commit with content and `TECH.md` state.
  **Subject: `[lifesciences] Draft ge7-r-bioconductor P<n>: ...`** (Arun's instruction; overrides
  `[{category}]`). No Co-Authored-By trailer. **Never push, never open a PR, never touch `main` or
  `dev`.**
- Page style: no em dashes, no emojis, sentence-style headings, `apptainer` wording,
  `<account-name>`, `module --force purge`, no `--mem`, `Rscript` called directly.
- No literal `{{`, `{%` or `{#` in page content.
- Nothing from Session 7 demo or instructor material; placeholders written fresh.
- Do not edit `docs/lifesciences/guides/r-packages.md` or create `docs/snippets/` files.

---

## Phase P1: Scaffold page
**Satisfies:** R1, R2, R6, R7, R8, R11 · **Depends on:** none
**Goal:** the page exists with front-matter, intro, Prerequisites/Objectives grid cards, stages 1 to
3 (including the extractable library table), is in nav, and builds clean.

- [x] Create `docs/lifesciences/tutorials/r-bioconductor.md` with front-matter per PLAN §2.
- [x] H1, intro (Session 7 hub link, cluster scope), grid cards.
- [x] `## 1.` why containers; `## 2.` find and load (full load sequence, `--force` note, GPU message, shell-function tip); `## 3.` where packages live (extractable table per R11, `.libPaths()` output, per-cluster and per-version text).
- [x] Temporary closing `[Back to Life Sciences](../index.md){ .md-button }`.
- [x] Add the "R and Bioconductor" subgroup to `mkdocs.yml` nav after `Workflows:`.
- [x] `.venv/bin/python tools/generate_breadcrumbs.py`.
- **Verify:** `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py && grep -q 'lifesciences/tutorials/r-bioconductor.md' mkdocs.yml`
- **Touches:** the new page, `mkdocs.yml`, `docs/assets/data/breadcrumbs.json` (generated).

## Phase P2: Stages 4 to 7
**Satisfies:** R3, R4, R5, R6, R8, R12 · **Depends on:** P1
**Goal:** OOD stage with availability admonition and the three screenshots; install stage; batch
and array stage with per-cluster table and Gilbreth pointer; conclusion.

- [x] `## 4.` RStudio (bioconductor): availability admonition (R3 wording), launch steps, fig-01, session card, fig-02, `.libPaths()` in RStudio, fig-03, Terminal-tab warning, legacy versions. Alt text from PLAN §2.
- [x] `## 5.` install extra packages (verified examples, binaries, install-yourself-first, `.Renviron` note with "in testing on Negishi with `r-bioconductor/3.23-r-4.6.1`", `sessionInfo()`, Reproducible Genomics link).
- [x] `## 6.` batch: single-job script, `sbatch`, `srun Rscript` explanation, cores-only, scratch, per-cluster table, Gilbreth pointer; array example with R arg snippet.
- [x] `## 7. Conclusion`.
- [x] `.venv/bin/mkdocs serve` and eyeball the stage 4 images and admonitions.
- **Verify:** `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py && grep -q 'fig-03-rstudio-library-check.png' site/lifesciences/tutorials/r-bioconductor/index.html`
- **Touches:** the page only.

## Phase P3: FAQs, hub link, accuracy and style pass
**Satisfies:** R2, R4, R9, R10 · **Depends on:** P2
**Goal:** complete page; hub links to it; every specific checked.

- [x] `## FAQs [click to expand]` with the eight numbered `??? note` entries from PLAN §2 (FAQ 7 generic, no rjags, no invented output; FAQ 3 only safe advice).
- [x] Session 7 hub line 18: `**Materials:** TBD` → relative link to the page (one-line change).
- [x] Accuracy pass: each command/path/version/label vs the Session 7 verification sheet (kept outside the repo) and `research/02-slurm-conventions.md`; no OpenBLAS claim; no renv claim.
- [x] Style pass: no em dashes, no emojis, no plain `module purge`, no `--mem`, no `{{`/`{%`/`{#`.
- **Verify:** `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py && grep -q 'lifesciences/tutorials/r-bioconductor.md' docs/workshops/genomics_exchange/fall2026/session7/index.md && grep -q 'FAQs' site/lifesciences/tutorials/r-bioconductor/index.html`
- **Touches:** the page, `docs/workshops/genomics_exchange/fall2026/session7/index.md`.

---

## How `docs-draft` drives this

1. `next_phase.py` prints the next actionable phase.
2. Pre-flight: clean tree, on `feature/ge7-r-bioconductor`, `.venv` present.
3. Execute every `[ ]`; consult PLAN / research.
4. Run `verify:`; never advance on a checkbox alone.
5. Amend this file if reality diverges; STOP on a GOAL contradiction.
6. Mark done, advance, `--touch`; one local `[lifesciences]` commit; stop and report.

# GOAL — Bring "Installing R packages" in line with the r-bioconductor 3.23-r-4.6.1 module

> **Origin spec.** The *what* and *why* — the locked contract `docs-review` grades against.
> The *how* lives in [`PLAN.md`](PLAN.md) and [`TECH.md`](TECH.md) (written by `docs-plan`).

- **slug:** r-packages-module-library
- **kind:** fix
- **appetite:** small

## Problem

`docs/lifesciences/guides/r-packages.md` ("Installing R Packages") tells readers to create a
custom library (`~/local/r_packages`), install with `lib=`, and append `R_LIBS_USER` to
`~/.Renviron`. It loads `ml r-scrnaseq/4.4.1-rstudio` after a plain `ml purge`. None of this
matches the current recommended module, `r-bioconductor/3.23-r-4.6.1`, which already gives every
user a writable, version-specific personal library (`~/R/rcac-noble/3.23-4.6`) and installs
prebuilt binaries. Following the page today creates a library shared across R versions, can leave
a `~/.Renviron` line that follows the user into every R version, and skips the
`module --force purge` the repo uses to clear the sticky xalt `LD_PRELOAD`. Its "major versions"
warning is also wrong (4.4.1 is a patch release; the real boundary is the image). The
`## Using RStudio` section repeats the `R_LIBS_USER` advice, although the RStudio (bioconductor)
OOD app needs no setup.

The Session 7 tutorial (`docs/lifesciences/tutorials/r-bioconductor.md`, now on `main`) documents
the correct behavior, including a "where your packages live" table that this guide also needs.
Copying the table would let the two pages drift.

Readers: researchers installing R/Bioconductor packages on RCAC clusters, including people who
arrive from the single-cell RNA-seq workshop page.

## Outcome / vision

A reader who opens "Installing R Packages" loads `r-bioconductor/3.23-r-4.6.1`, sees where their
packages go, installs with plain `BiocManager::install()` / `install.packages()`, confirms the
result with `.libPaths()`, and knows to ask RCAC only when a build fails. RStudio users are sent to
the RStudio (bioconductor) app with no library setup. The library-locations content is shared with
the Session 7 tutorial from one source, so both pages always show the same table. Existing links
and anchors to both pages keep working.

## Acceptance criteria (the contract)

**Library-locations snippet (shared)**

- **R1** — The library-locations content SHALL live in one snippet, `docs/snippets/r-library-locations.md`,
  containing the `.libPaths()` output block, the 4-row library table, the sentence "R searches these
  in order and uses the first copy of a package it finds.", and the two bullets on the personal
  library being per cluster and per R version. The snippet SHALL contain no links.
- **R2** — The Session 7 tutorial SHALL include the snippet in section 3 and keep the heading
  `## 3. Where your packages live` (anchor `#3-where-your-packages-live`). The built HTML of
  tutorial section 3 SHALL be unchanged compared with the build of `main` before this job.
- **R3** — `r-packages.md` SHALL include the same snippet. Where the include sits inside a numbered
  list, the built HTML SHALL render the code block and table as a code block and a table (not as
  literal Markdown or broken list items), with the list numbering continuing correctly after it.

**`r-packages.md` content**

- **R4** — The page SHALL keep its URL (`lifesciences/guides/r-packages/`), its title
  (`title: Installing R packages`), its nav label ("Installing R Packages") and the heading
  `## Using RStudio`. No existing heading is renamed.
- **R5** — The page SHALL state that packages install into the user's personal library
  automatically, and SHALL show the load sequence `module --force purge`,
  `module load biocontainers`, `module load r-bioconductor/3.23-r-4.6.1`.
- **R6** — The page SHALL show installs without a `lib=` argument
  (`BiocManager::install("DESeq2")`, `install.packages("data.table")`) and SHALL NOT instruct
  readers to create a custom library directory, pass `lib=`, or set `R_LIBS_USER` (in a shell,
  `~/.Renviron`, or `usethis::edit_r_environ()`). The incorrect "major versions" warning SHALL be
  gone.
- **R7** — IF a reader has `R_LIBS_USER` lines in `~/.Renviron` from an older guide, THEN the page
  SHALL tell them to run `.libPaths()` to see what R actually uses and to comment the lines out if
  they cause problems — the same, softer wording the tutorial uses (section 5 note and FAQ), with
  no stronger claim than the tutorial makes.
- **R8** — The page SHALL keep a test step that loads the module and runs `library()` and
  `.libPaths()`, with the expected first library `~/R/rcac-noble/3.23-4.6`.
- **R9** — Under `## Using RStudio`, the page SHALL send readers to the RStudio (bioconductor) OOD
  app with R 4.6.1 (recommended) on Negishi, Gautschi and Scholar, say no library setup is needed,
  note that Gilbreth has no RStudio (bioconductor) app, and link to the tutorial's OOD section.
- **R10** — The page SHALL link to the Session 7 tutorial
  (`../tutorials/r-bioconductor.md`) and SHALL tell readers to install packages themselves first
  and email rcac-help@purdue.edu only if a build fails.
- **R11** — The page's handling of the `r-scrnaseq` module SHALL follow the cluster check:
  WHERE `r-scrnaseq` exists on Negishi and Gautschi, the page SHALL keep a one-line mention of it;
  IF it is gone, THEN the page SHALL drop the mention AND
  `docs/workshops/hands_on_workshops/single-cell-rnaseq/index.md` line 45 SHALL no longer say the
  page "includes the `r-scrnaseq` module".
  [NEEDS CLARIFICATION: result of `module spider r-scrnaseq` on Negishi and Gautschi — EXISTS or GONE.
  The approval message carried the placeholder `<EXISTS on Negishi and Gautschi, or GONE>`.]

**Build**

- **R12** — `.venv/bin/mkdocs build --strict` SHALL finish with 0 warnings and 0 errors, both
  inbound links from the single-cell workshop page (lines 37 and 45) SHALL still resolve, and no
  change to `mkdocs.yml` or `docs/assets/data/breadcrumbs.json` SHALL be needed.

## Non-goals (no-gos)

- **renv** — not mentioned anywhere in this job (untested in the 3.23-r-4.6.1 image).
- The FU-2 pages: Gilbreth `gateway/interactive/rstudio.md`, `r-data-wrangling.md`,
  `publication-quality-plots.md`, and the userguide R job pages that use `module load r`.
- Any other content change to the Session 7 tutorial beyond swapping section 3's block for the
  snippet include.
- Nav, theme/CSS, the dev-only a11y layer, catalogs and breadcrumbs.
- Pushing, opening a PR, or running `/docs-publish`. Commits on this branch stay local.

## Clarifications

- **Q:** Does renv appear on `r-packages.md`? — **A:** No; leave renv out entirely (resolved 2026-12-01).
- **Q:** Which `.Renviron` wording? — **A:** The tutorial's softer wording, on both pages (resolved 2026-12-01).
- **Q:** Snippet name and contents? — **A:** `docs/snippets/r-library-locations.md` with the
  `.libPaths()` block, the 4-row table, the "R searches these in order" sentence and both bullets
  (resolved 2026-12-01).
- **Q:** Which headings must survive? — **A:** On `r-packages.md`: the URL, the title and
  `## Using RStudio`. On the tutorial: `## 3. Where your packages live` (resolved 2026-12-01).
- **Q:** Extra verification? — **A:** Check the built HTML of the snippet inside the numbered list
  on `r-packages.md`; diff the built HTML of tutorial section 3 before and after; strict build at
  0 warnings and 0 errors (resolved 2026-12-01).
- **Q:** Does `r-scrnaseq` still exist on Negishi and Gautschi? — **A:**
  [NEEDS CLARIFICATION: cluster check result not yet supplied; blocks R11 and `/docs-plan`.]

## Related materials

- Source: "FU-1: `fix/r-packages-module-library`" in the GE Session 7 follow-ups notes (outside the
  repo, written 2026-11-30), conflict table rows 1–11.
- Gold standard: `docs/lifesciences/tutorials/r-bioconductor.md` sections 3, 4 and 5 and its FAQs.
- Prior job: `spec/ge7-r-bioconductor/` (verification sheet facts for `r-bioconductor/3.23-r-4.6.1`,
  2026-11-30; site survey in `research/01-site-survey.md`).
- Inbound links: `docs/workshops/hands_on_workshops/single-cell-rnaseq/index.md` lines 37 and 45.
- Snippet convention: `docs/templates.md` (`--8<-- "docs/snippets/…"`, path from repo root).

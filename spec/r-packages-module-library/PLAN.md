# PLAN — Bring "Installing R packages" in line with the r-bioconductor 3.23-r-4.6.1 module

> **Status:** Draft for review · **Last updated:** 2026-12-01
> **Authoritative design.** The *how*. Vision/contract is [`GOAL.md`](GOAL.md); the phased
> executable roadmap is [`TECH.md`](TECH.md). `appetite: small`, so there is no research fan-out;
> the only research artifacts are the section-3 HTML baseline and the check script in
> [`research/`](research/).

## 1. Summary

Two phases. P1 moves the "where your packages live" block out of the Session 7 tutorial into
`docs/snippets/r-library-locations.md` and includes it back, proving with a byte-for-byte HTML diff
that tutorial section 3 is unchanged. P2 rewrites the body of `r-packages.md` around the
`r-bioconductor/3.23-r-4.6.1` module, includes the same snippet inside its numbered list, and keeps
the URL, title, nav label and `## Using RStudio` heading. All facts are taken from the merged
tutorial (gold standard, verified on the clusters on 2026-11-30), so no new HPC claims are introduced.

## 2. Design

- **Archetype:** `r-packages.md` is a Life Sciences guide (reference/how-to); its front-matter
  (`title`, `tags: [Life Sciences, R, Guides]`, `search.boost: 1`) is kept as is. The tutorial is a
  tutorial lesson; only its section 3 body changes. The snippet is an include, not a page
  (`docs/snippets/` is in `exclude_docs`), so it has no front-matter.
- **Navigation:** no change. `Installing R Packages: lifesciences/guides/r-packages.md`
  (`mkdocs.yml` line 381) and the tutorial entry (line 404) stay. No breadcrumbs regeneration.

### Snippet: `docs/snippets/r-library-locations.md` (new)

The contiguous block that is now tutorial lines 94–111, moved verbatim:

1. the `text` code block with the four-entry `.libPaths()` output;
2. the 4-row table (Order · Location · What it holds · Can you install here?);
3. "R searches these in order and uses the first copy of a package it finds.";
4. "Two things to keep in mind:" — the lead-in to the bullets (included because it sits between the
   sentence and the bullets; leaving it in the tutorial would break the order);
5. the two bullets (per cluster, per R version).

No links (R1); no `{{`/`{%` (it is processed by `pymdownx.snippets` after the macros pass anyway).
No `--8<-- [start:…]` section markers: both pages include the whole file.

### Tutorial: `docs/lifesciences/tutorials/r-bioconductor.md` (edited)

Section 3 keeps its heading and its first sentence ("R looks for packages in several libraries.
Run `.libPaths()` … to see them:"), followed by a blank line and
`--8<-- "docs/snippets/r-library-locations.md"` at column 0. Nothing else in the tutorial changes.

### `docs/lifesciences/guides/r-packages.md` (rewritten body)

Outline (front-matter unchanged; H1 still comes from the nav label "Installing R Packages"):

- **Intro paragraph.** The `r-bioconductor` module runs R and Bioconductor in a container and gives
  you a personal library that R installs into automatically, so you do not need a custom folder,
  a `lib=` argument, or `~/.Renviron` changes. Link to
  [the Session 7 tutorial](../tutorials/r-bioconductor.md) for the full walkthrough (RStudio,
  batch jobs, FAQs). → R5, R10
- **Numbered list** (one `<ol>`, four items, four-space indentation for item bodies):
  1. **Load the module** — `bash` block: `module --force purge` / `module load biocontainers` /
     `module load r-bioconductor/3.23-r-4.6.1`. One sentence: the default on Gautschi, Negishi and
     Scholar, and the only version on Gilbreth (tutorial §2). One sentence on `r-scrnaseq`: for
     single-cell work, the biocontainers module `r-scrnaseq` is also available; run
     `module spider r-scrnaseq` to list its versions. No version number or library behavior is
     claimed for it. → R5, R11
  2. **See where your packages go** — "Run `.libPaths()` in R, or `Rscript -e '.libPaths()'` at
     the prompt:", then the include line **indented four spaces**
     (`    --8<-- "docs/snippets/r-library-locations.md"`). `pymdownx.snippets` re-indents the
     included lines to the include line's indentation, so the code block, table, sentence and
     bullets stay inside list item 2 and the list continues at 3 (tested locally, see §4).
     → R1, R3
  3. **Install packages** — `bash` block with
     `Rscript -e 'BiocManager::install("DESeq2")'` and `Rscript -e 'install.packages("data.table")'`;
     then "or in an R session" with an `r` block of the same two calls. No `lib=`. Short prose,
     reusing tutorial §5 wording: R installs into your personal library and says so ("Installing
     package into '/home/<username>/R/rcac-noble/3.23-4.6' (as 'lib' is unspecified)"); most
     packages are prebuilt binaries and take a few seconds; check `library(<package>)` first;
     install it yourself first and email rcac-help@purdue.edu only if a build fails (with package,
     cluster, module version and full error). Then an indented `!!! note "Old ~/.Renviron settings
     follow you"` with the tutorial §5 wording verbatim. → R6, R7, R10
  4. **Test the installation** — `bash` block with the same three-line load sequence, then an `r`
     block: `library(DESeq2)`, `library(data.table)`, `.libPaths()`. Expected: both load, and the
     first `.libPaths()` entry is `/home/<username>/R/rcac-noble/3.23-4.6`. → R8
- **`## Using RStudio`** (heading kept, body replaced). No library setup is needed. In Open
  OnDemand on Negishi, Gautschi or Scholar, start **RStudio (bioconductor)** with
  `R 4.6.1 / Bioconductor 3.23 (recommended)`; it uses the same image and personal library as the
  module. Run `.libPaths()` to check, then install as in step 3. Gilbreth has no RStudio
  (bioconductor) app; use the module from a terminal. Link:
  [RStudio in your browser](../tutorials/r-bioconductor.md#4-rstudio-in-your-browser-open-ondemand)
  (anchor verified in the current build). → R9
- **Back-link** `[Back to Life Sciences](../index.md){ .md-button }` kept.

Removed: the `mkdir local/r_packages` step, the "major versions" warning, every `lib=`, the
`echo 'R_LIBS_USER=…' >> ~/.Renviron` step, `usethis::edit_r_environ()` / `R_LIBS_USER=…`, all
`ml purge` / `ml r-scrnaseq/4.4.1-rstudio` lines. The per-R-version bullet in the snippet replaces
the wrong "major versions" warning. → R6

- **Cross-links:** the two inbound links from `single-cell-rnaseq/index.md` (lines 37, 45) are
  untouched and keep resolving because the URL is unchanged; line 45's "includes the `r-scrnaseq`
  module" stays true through the step-1 mention (R11).
- **Accessibility:** no images; headings unchanged (H1 from nav, one H2); the snippet table keeps
  its header row; link text is descriptive ("the Session 7 tutorial", "RStudio in your browser").

### Requirement → design map

| R-ID | Design element(s) that satisfy it |
|------|-----------------------------------|
| R1 | New `docs/snippets/r-library-locations.md` with the five-part block above, no links (P1) |
| R2 | Tutorial §3 keeps heading + intro sentence, includes the snippet; `check_html.py s3` diff vs `research/tutorial-s3-baseline.html` (P1) |
| R3 | Indented include in list item 2 of `r-packages.md`; `check_html.py list` (P2) |
| R4 | Front-matter untouched, nav untouched, `## Using RStudio` kept; `check_html.py list` checks H1 and H2 (P2) |
| R5 | Intro paragraph + list item 1 load sequence (P2) |
| R6 | List item 3 installs without `lib=`; removed steps listed above; grep guard in P2 verify (P2) |
| R7 | `!!! note` in item 3, tutorial §5 wording verbatim (P2) |
| R8 | List item 4 test step (P2) |
| R9 | Rewritten `## Using RStudio` body with tutorial §4 link (P2) |
| R10 | Intro link to the tutorial; item 3 "install yourself first / rcac-help if a build fails" (P2) |
| R11 | One-line `r-scrnaseq` mention in item 1; single-cell page not edited (P2) |
| R12 | `--strict` gate in both phases' `verify:`; `git diff --quiet main -- mkdocs.yml docs/assets/data/breadcrumbs.json` in P2 (P1, P2) |

## 3. Invariant gate (constitution check)

Walked before design (gate #1) and again after (gate #2).

- **§1 Branch & deploy** — work on `fix/r-packages-module-library` from `main` at `3528c111`;
  local commits only, no push/PR/publish (human instruction, GOAL non-goals).
- **§3 Generated-content firewall** — no catalog or `breadcrumbs.json` edits; nav is unchanged so no
  regeneration is needed. P2 verify asserts both files equal `main`.
- **§4 Nav is manual** — no new pages; the snippet is an excluded include and needs no nav entry.
- **§5 Links relative, assets absolute** — two relative links (`../tutorials/r-bioconductor.md`,
  with and without anchor); `--strict` validates them. No assets.
- **§6 Front-matter** — unchanged on both pages.
- **§7 Macros/snippets/Jinja** — include path is repo-root-relative per `docs/templates.md`. No
  literal `{{`/`{%` added. A mistyped include fails silently, so both phases grep the built HTML
  (`check_html.py`) instead of trusting `--strict`. `docs/snippets/**` is a high-impact path:
  any CONFIRMED review finding on it forces a human gate.
- **§8 Build integrity (hammerable: false)** — baseline is empty and the current build passes with
  0 warnings; both phases run the gate.
- **§9 Content a11y (hammerable: false)** — no images; heading order unchanged; table header kept;
  descriptive link text.
- **§10 Per-cluster parallelism** — not touched (no userguide pages).
- **§11 HPC accuracy (hammerable: false)** — every command, path, module name and app name is
  copied from the merged tutorial (§2, §3, §4, §5, FAQs 6–7), itself verified on the clusters on
  2026-11-30 (`spec/ge7-r-bioconductor/`). `r-scrnaseq` existence on Negishi and Gautschi is
  confirmed by the human (GOAL Clarifications); no version or behavior is claimed for it.

### Deviation justifications

| Deviation | Why needed | Simpler alternative rejected because |
|-----------|-----------|--------------------------------------|
| A helper script (`research/check_html.py`) and a committed HTML baseline under `spec/` | The human asked for a before/after HTML diff of tutorial §3 and a render check inside the list; `--strict` cannot see either | Eyeballing alone is not repeatable by `/docs-review`; rebuilding `main` in a worktree each time costs a second ~40 s build |

## 4. Rabbit holes (resolved)

- **Does an include inside a numbered list render?** → Yes. Tested with Python-Markdown and the
  site's extensions: a four-space-indented `--8<--` line inside item 2 produced one `<ol>` with the
  code block, the 4-row table, the sentence and the bullets all inside item 2's `<li>`, and the next
  item continued as 3. P2 re-checks this on the real build (`check_html.py list`).
- **What is the tutorial §3 "before" HTML?** → Captured from the `--strict` build of `main` at
  `3528c111` (this branch differs from `main` only in `spec/`) into
  [`research/tutorial-s3-baseline.html`](research/tutorial-s3-baseline.html): the HTML from
  `<h2 id="3-where-your-packages-live">` up to the next `<h2 id=`. `check_html.py s3` passes on it
  today.
- **H1 text** → the rendered H1 is "Installing R Packages" (from the nav label), not the
  front-matter `title`; both stay unchanged, and the check looks for the rendered H1.
- **`r-scrnaseq` wording** → existence confirmed by the human; its versions and library behavior
  were not verified, so the page only names it and shows `module spider r-scrnaseq`.

## 5. Risks & open questions

- **Snippet bullets read slightly tutorial-flavored on the guide** ("the legacy R 4.6.0 option in
  the RStudio app"). They are accurate in both places; accepted as the cost of one source (human
  decision 4).
- **`check_html.py list` assumes no nested `<ol>`** inside the four-item list. The design has none;
  if drafting adds one, update the script in the same commit.
- **Tutorial whitespace.** A stray blank line or trailing newline difference around the include can
  change the §3 HTML; the `s3` check catches it, and the fix is to adjust blank lines, not the baseline.
- No open questions.

## 6. Verification strategy

- **Build integrity:** `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py`
  → 0 warnings, 0 errors (baseline is empty).
- **Silent-include guard + R2:** `check_html.py s3` (tutorial §3 byte-identical to the baseline).
- **R3/R4 render:** `check_html.py list` (one `<ol>`, table + code block inside it, no leaked
  Markdown, H1 and `using-rstudio` H2 present).
- **R6 guard:** no `lib=`, `R_LIBS_USER=`, `local/r_packages`, `ml purge`, `usethis` or `4.4.1` left
  in `r-packages.md`.
- **R12:** `mkdocs.yml` and `breadcrumbs.json` identical to `main`.
- **Render:** `.venv/bin/mkdocs serve`, view both pages (list numbering, admonition inside item 3,
  table inside item 2).
- **HPC accuracy:** each claim cross-checked line by line against tutorial §2–§5 and FAQs 6–7.

# REVIEW — Bring "Installing R packages" in line with the r-bioconductor 3.23-r-4.6.1 module

> Adversarial QA by `docs-review`, run in an isolated/clean context. The correctness pass grades the
> branch diff against [`GOAL.md`](GOAL.md) + the invariants + the style guide **only** — it does not
> see `PLAN.md`/`TECH.md` (avoids grading-its-own-homework / plan-sycophancy). Every finding cites
> **evidence** — a build/render/link result or a direct read of the diff — not an assertion.

- **Reviewed commit:** 6a86194dee3535f8526a0e35c3228b1afad105be  ·  **Base:** main (3528c111)  ·  **Date:** 2026-12-01
- **Verdict:** approved (no CONFIRMED findings; 3 LOW PLAUSIBLE items for human triage)
- **Cycle:** 1 of ≤3

## Verification run

- `git diff main...HEAD -- docs mkdocs.yml` → only `r-packages.md`, `r-bioconductor.md` and the new
  `docs/snippets/r-library-locations.md` change; `mkdocs.yml` and `breadcrumbs.json` untouched.
- `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py` →
  `PASS: no new --strict warnings (0 present, all in baseline of 0)`, exit 0.
- `main` rebuilt independently in a temporary `git worktree` → tutorial §3 HTML
  (`<h2 id="3-where-your-packages-live">` to the next `<h2 id=`) byte-identical (2514 bytes each);
  the whole tutorial page diff against `main` is empty. Worktree removed afterwards.
- Built `site/lifesciences/guides/r-packages/index.html` → one `<ol>` with 4 `<li>` numbered 1–4;
  item 2 holds the `.libPaths()` code block, a `<table>` with `<thead>` + 4 body rows, the "R searches
  these in order…" sentence and the two-bullet list; item 3 holds the code blocks and the
  `admonition note`. No literal `--8<--` and no empty include in either page.
- Links → the single-cell workshop page (lines 37, 45) resolves to the unchanged r-packages URL;
  `#4-rstudio-in-your-browser-open-ondemand` exists in the built tutorial.
- Title / H1 / nav → `<title>Installing R packages…`, `<h1>Installing R Packages</h1>`, nav entry
  `mkdocs.yml:381` identical to `main`; `## Using RStudio` kept.
- Removed-content grep (`renv|R_LIBS_USER|lib=`) → only "you do not need…" statements and the
  `.Renviron` note; no renv.
- HPC claims on r-packages.md cross-checked against the merged tutorial (load sequence, defaults,
  `--force purge` reason, `.libPaths()` output, install message, binaries, rcac-help wording,
  RStudio app label and clusters, Gilbreth note) → all match.

## Requirement → evidence matrix

| R-ID | Implemented by (file) | Verified how | Status |
|------|-----------------------|--------------|--------|
| R1 | `docs/snippets/r-library-locations.md` | read + link grep | ✅ |
| R2 | `r-bioconductor.md:94` include, heading kept | byte diff vs independent `main` build | ✅ |
| R3 | `r-packages.md:27` indented include in item 2 | built HTML structure | ✅ |
| R4 | front-matter, nav, `## Using RStudio` unchanged | `<title>`, H1, nav vs `main` | ✅ |
| R5 | `r-packages.md:11`, `:15-18` | diff + render | ✅ |
| R6 | `r-packages.md:31-41`; old steps removed | grep + diff | ✅ |
| R7 | `r-packages.md:54-55` (verbatim tutorial §5 note) | text compare | ✅ |
| R8 | `r-packages.md:57-73` | render | ✅ |
| R9 | `r-packages.md:77-81` | render + anchor check | ✅ |
| R10 | `r-packages.md:11`, `:52` | render, link resolves | ✅ |
| R11 | `r-packages.md:23` | grep; single-cell line 45 still true | ✅ |
| R12 | strict build; inbound links; `mkdocs.yml`/breadcrumbs untouched | executed | ✅ |

Unmapped changes (possible scope creep): none in content (`spec/` records are not published).

## Findings

No CONFIRMED findings.

### [LOW/PLAUSIBLE] `r-scrnaseq` availability names no cluster
- **Where:** `docs/lifesciences/guides/r-packages.md:23`
- **Concern:** existence was confirmed only on Negishi and Gautschi; a Scholar or Gilbreth reader may
  not find it. `module spider r-scrnaseq` limits the harm.
- **Authoritative source to check:** `module spider r-scrnaseq` on Scholar and Gilbreth; if absent,
  add "on Negishi and Gautschi".

### [LOW/PLAUSIBLE] Intro says "On RCAC clusters" without the tutorial's cluster scope
- **Where:** `docs/lifesciences/guides/r-packages.md:11`
- **Concern:** the tutorial covers Gautschi, Negishi, Scholar and Gilbreth and excludes Anvil and
  Rossmann; an Anvil reader may try `r-bioconductor/3.23-r-4.6.1` where it may not exist.
- **Authoritative source to check:** `module avail r-bioconductor` on Anvil, or reuse the tutorial's
  scope sentence.

### [LOW/PLAUSIBLE] DESeq2 may already be in the image
- **Where:** `docs/lifesciences/guides/r-packages.md:32,39,43-48`
- **Concern:** if DESeq2 is among the ~400 built-in packages, `BiocManager::install("DESeq2")` may
  skip it with a "use `force = TRUE`" warning, and the reader would not see the promised
  "Installing package into…" message. The "check whether a package is already there" sentence comes
  after the command. The DESeq2 example itself is required by R6.
- **Authoritative source to check:** `library(DESeq2)` in a fresh 3.23-r-4.6.1 session with an empty
  personal library, or list `/usr/local/lib/R/site-library` in the image.

## Human-gate triggers

- No CONFIRMED finding touches a high-impact file. The branch adds `docs/snippets/r-library-locations.md`
  (high-impact path) with no defect found.
- Three PLAUSIBLE HPC-accuracy items remain on a commonly used page → human triage recommended before
  any publish (merges to `main` auto-deploy within ~5 minutes).

## Human triage (2026-12-01)

- **`r-scrnaseq` cluster scope** — available on Negishi, Gautschi and Scholar; not on Gilbreth.
  Left as is: Gilbreth is generally not used for this work. No change.
- **DESeq2 example** — kept as is (R6 example). No change.
- **Intro cluster scope (Anvil)** — Anvil is out of scope for this page and the tutorial. Left as is. No change.

## Optional completeness sub-pass (separate reviewer; may see TECH.md)

- Not run.

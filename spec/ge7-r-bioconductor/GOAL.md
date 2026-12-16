# GOAL: R, RStudio and r-bioconductor on RCAC clusters (Genomics Exchange Session 7)

> **Origin spec.** The *what* and *why*, the locked contract `docs-review` grades against.
> The *how* lives in [`PLAN.md`](PLAN.md) and [`TECH.md`](TECH.md) (written by `docs-plan`).

- **slug:** ge7-r-bioconductor
- **kind:** feature
- **appetite:** big (new tutorial page, one job, single deliverable)
- **branch:** `feature/ge7-r-bioconductor` (off local `main`; `dev` untouched)

## Problem

Life sciences researchers, mostly biologists with limited HPC background, use R and Bioconductor
on RCAC clusters but have no single page explaining how the current `r-bioconductor` module
works: it is a container, it has several library locations, packages install as prebuilt binaries,
and the RStudio (bioconductor) Open OnDemand app shares the same image and personal library. The
existing [Installing R Packages](../../docs/lifesciences/guides/r-packages.md) guide predates the
3.23-r-4.6.1 module and its per-image personal library (`~/R/rcac-noble/3.23-4.6`), so readers
following it today get a custom-library workflow that the new module no longer needs. The page is
also the written companion for Genomics Exchange Fall 2026 Session 7 (Dec 1, 2026).

## Outcome / vision

One tutorial page (archetype D) under Life Sciences that takes a reader from "load the module" to
"install my own packages, use RStudio in a browser, and run R in a batch job", on Gautschi,
Negishi, Scholar and Gilbreth, with every command and path verified on those clusters on
2026-11-30 (external verification sheet, kept outside the repo).

### Proposed outline (for approval; adjust after approval only)

Front-matter: `title`, `tags` (`Life Sciences`, `R`, `HPC`, `Genomics Exchange`, `Tutorials`).
H1, a short intro linking the Session 7 hub, a "Before you start" admonition (account, which
clusters this covers), then:

1. **Why R on a cluster is a container problem.** System-library dependency pain; what the
   module bundles (R 4.6.1, Bioconductor 3.23, ~400 packages, its own compilers, apptainer image).
   Scope note: Gautschi, Negishi, Scholar, Gilbreth; Anvil and Rossmann not covered.
2. **Find and load the module.** `module --force purge`, `module load biocontainers`,
   `module spider` / `module avail`, load `r-bioconductor/3.23-r-4.6.1` (the default); copy exact
   version names (case differs); 4.6.0 is legacy. The informational GPU message on Scholar and
   Gilbreth login nodes.
3. **Where your packages live.** One table: personal library, RCAC extras library (read-only),
   image library, base R; what `.libPaths()` shows; the personal library is per cluster (each
   cluster has its own home).
4. **RStudio in your browser (Open OnDemand).** Plain statement of availability: RStudio
   (bioconductor) app on Negishi, Gautschi and Scholar; Gilbreth has no RStudio app by design
   (use the module from a terminal); Anvil not covered. Launch steps, the R version field (check it
   every launch; the form remembers the last choice), cores (about 2 GB memory per core, no memory
   field), start-up time, pick "RStudio (bioconductor)" not the plain "RStudio" entry, the
   RStudio Terminal tab is inside the container (no `module`). Screenshots: launch form
   (`fig-01`), running session card (`fig-02`), `.libPaths()` and a binary install in RStudio
   (`fig-03`).
5. **Install extra packages.** Install it yourself first (`install.packages`,
   `BiocManager::install`, binaries make it fast); do not mix libraries across R versions; old
   `~/.Renviron` settings follow you in; renv for reproducibility (link to Reproducible Genomics);
   ask RCAC only when a build fails.
6. **Run R in a batch job.** sbatch template (`<account-name>`, cores only, no `--mem`,
   `module --force purge`), `Rscript` called directly (not via `srun`), a small array example,
   where to write output.
7. **Conclusion and next steps.**

`## FAQs [click to expand]` with numbered `??? note` entries: Rscript not found (shell function,
not via `srun`/parallel/shebang); my packages disappeared; RStudio will not start (quota,
`~/.local/share/rstudio`); `module: command not found` in RStudio's Terminal; which R version am
I on; moving from an older module; a package build fails.

Close with `[Back to Life Sciences](../index.md){ .md-button }` (prev/next comes from the theme
footer, per the 2026-08-27 Life Sciences decision).

## Acceptance criteria (the contract)

- **R1**: The page SHALL exist under `docs/lifesciences/`, be listed in `mkdocs.yml` `nav:` in the
  Life Sciences block, and `mkdocs build --strict` SHALL report no new warning or error versus
  `.agents/factory/strict-baseline.txt`.
- **R2**: The page SHALL follow archetype D as briefed: front-matter `title`, `tags` and
  `search.boost: 1` (amended 2026-11-30), with tags in the
  order `Life Sciences`, topical tags, `Tutorials` last; numbered `## N.` stages ending in
  `## N. Conclusion`; a closing `## FAQs [click to expand]` with numbered `??? note` entries; a
  `Back to Life Sciences` button.
- **R3**: WHEN a reader looks up where the RStudio app is available, the page SHALL state plainly
  that the RStudio (bioconductor) OOD app is on Negishi, Gautschi and Scholar, that Gilbreth has no
  RStudio app (use the module from a terminal), and that Anvil is not covered, with no implied
  parity across clusters.
- **R4**: Every command, module name, path, version, form field and default on the page SHALL match
  the 2026-11-30 verification sheet; any specific not confirmed there SHALL appear as
  `[NEEDS CLARIFICATION]` and not as fact.
- **R5**: Every job script SHALL use `module --force purge`, `#SBATCH --account=<account-name>`,
  size by cores only (no `--mem`), and call `Rscript` directly (not through `srun`).
- **R6**: WHEN a reader follows the module-loading steps, the page SHALL show the full sequence
  `module --force purge`, `module load biocontainers`, `module load r-bioconductor/3.23-r-4.6.1`.
- **R7**: The page SHALL explain the library locations in one table and SHALL state that the
  personal library is per cluster and per R version.
- **R8**: Prose SHALL use `apptainer` wording, sentence-style headings, no em dashes, no emojis;
  page links relative, assets by absolute path; any image SHALL carry descriptive alt text.
- **R9**: The page SHALL link the Session 7 hub page and the Reproducible Genomics guide, and the
  Session 7 hub's `Materials:` line SHALL link back to the page with a relative link.
- **R10**: Nothing from the session's instructor or demo material (coaching notes, run sheet,
  demo scripts or outputs, meeting links or passcodes) SHALL be added to this repository.
- **R11**: The "where your packages live" table SHALL be a self-contained block (no heading inside
  it, no reference to this page's step numbers, no macros, no relative links unless they resolve
  from any page under `docs/lifesciences/`), so a later job can move it into `docs/snippets/`
  unchanged.
- **R12**: The page SHALL show exactly three screenshots, one per decision point (launch form,
  running session, library check), each at most 1600 px wide, with no username or Slurm account
  visible and with descriptive alt text.

## Non-goals (no-gos)

- Not covering Anvil, Rossmann, GPU jobs, or Bell (retired).
- Not documenting or troubleshooting the old plain "RStudio" OOD app.
- Not editing `docs/lifesciences/guides/r-packages.md` or creating `docs/snippets/` files on this
  branch (deferred to `fix/r-packages-module-library`).
- Not editing `docs/stylesheets/`, `overrides/`, or anything on `dev`.
- Not regenerating or hand-editing the software catalog.
- Not building slides, demo scripts, the reminder email, or instructor material (outside the repo).
- Not committing; work stays uncommitted on the feature branch until Arun asks.
- R in Jupyter (IRkernel is not bundled) is out of scope.

## Clarifications

- **Q:** Brief says the unified app is on "every cluster except Anvil"; is Gilbreth included?
  **A:** No. Gilbreth has no RStudio app by design (GPU-only); the article says use the module from
  a terminal there (user instruction and verification sheet, 2026-11-30).
- **Q:** Is body text gated on the verification sheet? **A:** Yes; the sheet exists as of
  2026-11-30. Body drafting still waits for outline approval (user, 2026-11-30).
- **Q:** Page location? **A:** `docs/lifesciences/tutorials/r-bioconductor.md`, added to the
  Life Sciences Tutorials block of `mkdocs.yml` `nav:`; image folder unchanged. A link from
  `r-packages.md` to this page was also requested, but `r-packages.md` stays untouched on this
  branch, so that link moves to FU-1 (`fix/r-packages-module-library`). (Arun, 2026-11-30;
  conflict flagged to Arun)
- **Q:** Session 7 hub? **A:** Change its `Materials:` line to a relative link to this page, as a
  one-line edit on this branch. (Arun, 2026-11-30)
- **Q:** FAQ failed-build entry? **A:** Generic symptom and fix path only; no invented error output;
  do not name rjags. (Arun, 2026-11-30)
- **Q:** `search.boost`? **A:** Add `search.boost: 1`, matching other Life Sciences pages; this
  amends the brief's "title and tags only" (R2). (Arun, 2026-11-30)
- **Q:** `R_LIBS_USER` / `.Renviron`? **A:** State it only as "in testing on Negishi with
  `r-bioconductor/3.23-r-4.6.1`", not as a general rule. (Arun, 2026-11-30)
- **Q:** OpenBLAS thread count? **A:** Leave out unless tested. (Arun, 2026-11-30)
- **Q:** Images? **A:** Approved. Redactions flattened into pixel data, PNG metadata stripped
  (only IHDR/IDAT/IEND chunks), job ID and session ID blanked on fig-02 (node name kept). Alt text
  descriptive; absolute `/assets/...` paths. (Arun, 2026-11-30)
- **Outline approved** (Arun, 2026-11-30). OOD scope as in R3; Rossmann also not covered.
- **Q:** What happens to the conflicting `guides/r-packages.md`? **A:** Not edited on this
  branch. Its conflicts are recorded outside the repo (GE-7 session folder, `followups.md`) for a separate
  `fix/r-packages-module-library` job after this tutorial merges. That job keeps its URL and
  headings stable and moves the shared library-locations table into `docs/snippets/` for both
  pages to include. This tutorial writes the table so it can be extracted unchanged (R11).
  (Arun, 2026-11-30)
- **Q:** Screenshots? **A:** Yes: Arun's Gautschi OOD screenshots, one per decision point (launch
  form, running session, library check), no decoration; username and account removed; max width
  1600 px; descriptive alt text; absolute paths. Prepared in
  `docs/assets/images/lifesciences/r-bioconductor/` (`fig-01-ood-launch-form.png`,
  `fig-02-ood-session-running.png`, `fig-03-rstudio-library-check.png`), following the per-page
  folder convention of `nfcore-ondemand/`. (Arun, 2026-11-30)

## Related materials

- Session hub: `docs/workshops/genomics_exchange/fall2026/session7/index.md`
- Gold standard (same series, archetype D): `docs/lifesciences/tutorials/nfcore-ondemand.md`
  (Session 6, PR #336)
- Companion: `docs/lifesciences/guides/reproducibility.md` (Session 1)
- Overlapping older page: `docs/lifesciences/guides/r-packages.md`
- Prev/next convention: commit `9667b90d` (theme footer, body carries only the hub link)
- Source of truth for specifics: the Session 7 verification sheet dated 2026-11-30, kept outside
  the repo and not copied into it.

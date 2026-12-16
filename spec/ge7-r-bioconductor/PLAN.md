# PLAN: R, RStudio and r-bioconductor on RCAC clusters (GE Session 7)

> **Status:** Draft for review · **Last updated:** 2026-11-30
> **Authoritative design.** Vision/contract is [`GOAL.md`](GOAL.md); the phased roadmap is
> [`TECH.md`](TECH.md). Backing detail: [`research/`](research/).

## 1. Summary

One new archetype D tutorial, `docs/lifesciences/tutorials/r-bioconductor.md`, built in three
publishable phases: scaffold with the first three stages and the nav entry, then the OOD, install
and batch stages with the three prepared screenshots, then FAQs and the one-line Session 7 hub
link. Every specific comes from the 2026-11-30 verification sheet
(the Session 7 verification sheet (kept outside the repo)); Slurm directives follow the
Life Sciences generic-guide pattern ([`research/02-slurm-conventions.md`](research/02-slurm-conventions.md));
page conventions mirror the Session 6 tutorial ([`research/01-site-survey.md`](research/01-site-survey.md)).

## 2. Design

- **Archetype:** D, tutorial. Front-matter exactly:
  ```yaml
  title: R, RStudio and r-bioconductor on RCAC Clusters
  tags:
    - Life Sciences
    - R
    - HPC
    - Genomics Exchange
    - Tutorials
  search:
    boost: 1
  ```
- **File:** new `docs/lifesciences/tutorials/r-bioconductor.md`. One-line edit to
  `docs/workshops/genomics_exchange/fall2026/session7/index.md` line 18 (`**Materials:** TBD` →
  `**Materials:** [Tutorial: R, RStudio and r-bioconductor on RCAC clusters](../../../../lifesciences/tutorials/r-bioconductor.md)`).
  Nothing else edited (`r-packages.md` untouched; no `docs/snippets/` files).

### Page outline

`# R, RStudio and r-bioconductor on RCAC clusters`

Intro (2 short paragraphs): what the page covers; that it accompanies
[Genomics Exchange Fall 2026, Session 7](../../workshops/genomics_exchange/fall2026/session7/index.md);
covered clusters: Gautschi, Negishi, Scholar, Gilbreth; Anvil and Rossmann are not covered.

Grid-cards **Prerequisites** / **Objectives** block, as in the Session 6 tutorial (replaces the
"Before you start" admonition named in the GOAL outline: same content, series convention; no R-ID
affected). Prerequisites: an RCAC account on one of the four clusters and a Slurm account
(`<account-name>`; `slist` lists yours on Gautschi, as the Session 6 page says); a terminal or a
browser for Open OnDemand. Helpful: [HPC Orientation for Biologists](../guides/hpc-orientation.md).

1. `## 1. Why R on a cluster is a container problem`: system libraries and compilers vary by host;
   the module runs R 4.6.1 and Bioconductor 3.23 inside an apptainer image (Ubuntu 24.04) with
   about 400 packages and its own compilers, so it behaves the same on Rocky 8 and Rocky 9 hosts.
2. `## 2. Find and load the module`: code block with `module --force purge`,
   `module load biocontainers`, `module spider r-bioconductor`, `module avail r-bioconductor`,
   `module load r-bioconductor/3.23-r-4.6.1`, `R --version`. Text: 3.23-r-4.6.1 is the default
   `(D)` (only version on Gilbreth); copy names exactly (case varies); older versions remain for
   old projects. Note admonition: why `--force` (xalt `LD_PRELOAD`), linking
   [Running Bioinformatics on RCAC](../guides/running-bioinformatics.md). Note: GPU message on
   Scholar and Gilbreth login nodes is informational. Tip: `R` and `Rscript` are shell functions
   provided by the module (forward-reference the batch rule in plain words, no step number).
3. `## 3. Where your packages live`: one sentence, then the **extractable table block** (R11),
   then `.libPaths()` example output, then text: personal library per cluster and per R version.
   Extractable block = a single Markdown table plus at most one sentence directly under it, no
   heading, no links, no step references, no macros:

   | Order | Location (`.libPaths()`) | What it holds | Can you install here? |
   |---|---|---|---|
   | 1 | `~/R/rcac-noble/3.23-4.6` | Your personal library for R 4.6.1 | Yes, this is the default |
   | 2 | `/opt/R/host-site-library` | RCAC extras library, maintained by RCAC staff | No |
   | 3 | `/usr/local/lib/R/site-library` | Packages built into the image (about 400) | No |
   | 4 | `/usr/local/lib/R/library` | Base R | No |

   Sentence under it: "R searches these in order and uses the first copy of a package it finds."
4. `## 4. RStudio in your browser (Open OnDemand)`: availability admonition (R3):
   "The RStudio (bioconductor) app is available on Negishi, Gautschi and Scholar. Gilbreth has no
   RStudio (bioconductor) app; use the module from a terminal there. Anvil and Rossmann are not
   covered by this tutorial." Numbered launch steps (Gautschi as the worked example): Interactive
   Apps → Bioinformatics Apps → **RStudio (bioconductor)** (not the separate "RStudio" entry);
   fill Account, Partition, QoS, Wall Time, Cores (about 2 GB memory per core on Gautschi, no
   memory field); **check R version** = `R 4.6.1 / Bioconductor 3.23 (recommended)` every time
   (the form remembers the last choice); leave "Load extra RCAC site library (advanced)" checked;
   Launch. fig-01 after the form step. Then session card: Queued → Running, usually under 5
   minutes; "R packages and versions" panel; Connect to RStudio Server. fig-02. Then in RStudio:
   run `.libPaths()`; matches the module. fig-03. Warning admonition: RStudio's Terminal tab runs
   inside the container, so `module` is not found there; use a login-node terminal.
   Legacy options: `R 4.4.0 / Bioconductor 3.19 (legacy)` and `R 4.6.0 / Bioconductor 3.23
   (legacy, retires 2027-01-15)` use different personal libraries; packages do not carry over.
5. `## 5. Install extra packages`: code: `install.packages("praise")`,
   `BiocManager::install("Biobase")` (both verified); R prints where it installs. Binaries first
   (Bioconductor container binaries, then a dated Posit Package Manager snapshot for CRAN), so most
   installs take seconds. Install it yourself first; contact RCAC only if a build fails. Warning:
   do not point R 4.6.1 at an older library or set `lib=` to a shared folder across versions.
   Note: an old `~/.Renviron` is read inside the container; "in testing on Negishi with
   `r-bioconductor/3.23-r-4.6.1`" an `R_LIBS_USER` line from an older setup was picked up but
   the extra folder did not appear in `.libPaths()`; check `.libPaths()` and comment such lines
   out if they cause trouble. Record versions with `sessionInfo()`; link
   [Reproducible Genomics](../guides/reproducibility.md). (renv left out: untested in the image.)
6. `## 6. Run R in a batch job`: single-job script (below), `sbatch` command, then array example.
   Text: call `Rscript` directly; `srun Rscript` fails because `Rscript` is a shell function from
   the module, not a program (same for `timeout`, `xargs`, GNU parallel, `#!/usr/bin/env Rscript`).
   Size by cores; do not set `--mem` (Gautschi and Negishi `cpu`: about 2 GB per core). Write
   output under `$RCAC_SCRATCH`, copy results to Depot; scratch is not backed up and unused files
   are purged after 60 days. Per-cluster table: Gautschi `cpu`, Negishi `cpu`, Scholar account
   `scholar`, partition `cpu`, 4 h max on the default QoS; Gilbreth: GPU partitions only, see its
   [Running Jobs on Gilbreth](../../userguides/gilbreth/run_jobs/index.md), so run
   CPU-only R work on the other clusters.

   ```bash
   #!/bin/bash
   #SBATCH --job-name=r-analysis
   #SBATCH --account=<account-name>
   #SBATCH --partition=<partition-name>
   #SBATCH --nodes=1
   #SBATCH --ntasks=1
   #SBATCH --cpus-per-task=4
   #SBATCH --time=01:00:00
   #SBATCH --output=%x_%j.out

   module --force purge
   module load biocontainers
   module load r-bioconductor/3.23-r-4.6.1

   cd "$RCAC_SCRATCH/r-analysis"
   Rscript analysis.R
   ```

   Array variant: `#SBATCH --array=1-4`, `--output=%x_%A_%a.out`,
   `INPUT=$(sed -n "${SLURM_ARRAY_TASK_ID}p" inputs.txt)`, `Rscript analysis.R "$INPUT"`, plus
   a 3-line R snippet reading `commandArgs(trailingOnly = TRUE)`. `analysis.R` is a placeholder
   the reader supplies; no demo files are reproduced.
7. `## 7. Conclusion`: 3 to 4 bullets recap; next steps: Session 7 hub, Reproducible Genomics,
   [R Skills for Biological Data](../guides/r-data-wrangling.md), rcac-help@purdue.edu.

`## FAQs [click to expand]`, numbered `??? note`:
1. "Rscript: command not found" in a job or tool (shell function; call directly after `module load`).
2. My packages disappeared (different cluster, different R version, or the Negishi library move:
   reinstall in an R 4.6.1 session; try `library()` first, many are already included).
3. RStudio will not start or keeps failing (home quota; `~/.local/share/rstudio` can grow large;
   check quota; contact RCAC before deleting session state). [NEEDS CLARIFICATION check in P3:
   only state removing state if a verified/safe instruction exists; otherwise "contact RCAC".]
4. `module: command not found` in RStudio's Terminal (inside the container).
5. Which R version am I using? (`R --version`, `BiocManager::version()`, the OOD R version field).
6. Moving from an older module or RStudio app (reinstall into the new personal library; old
   libraries left in place; `.Renviron` check).
7. A package fails to build (generic symptom: compile error mentioning a missing header or
   library; fix path: try `BiocManager::install()`, check whether it is already in the image with
   `library()`, then email rcac-help@purdue.edu with the package name, cluster and error; no rjags,
   no invented output).
8. Why did my OOD session start with a legacy R version? (form remembers last choice).

Close: `[Back to Life Sciences](../index.md){ .md-button }`.

- **Navigation:** in `mkdocs.yml` Life Sciences → Tutorials, a new subgroup after `Workflows:`:
  ```yaml
          - R and Bioconductor:
            - R, RStudio and r-bioconductor: lifesciences/tutorials/r-bioconductor.md
  ```
  Then regenerate breadcrumbs with `.venv/bin/python tools/generate_breadcrumbs.py`.
- **Reuse:** no `main.py` macros (no Life Sciences page uses them; no `resource` var). No snippet
  includes on this branch.
- **Assets:** `/assets/images/lifesciences/r-bioconductor/fig-01-ood-launch-form.png`,
  `fig-02-ood-session-running.png`, `fig-03-rstudio-library-check.png` (committed in `00c1207c`).
  No width attribute (screenshots, as in Session 6).
- **Cross-links (relative from `docs/lifesciences/tutorials/`):** `../guides/hpc-orientation.md`,
  `../guides/running-bioinformatics.md`, `../guides/reproducibility.md`,
  `../guides/r-data-wrangling.md`, `../../workshops/genomics_exchange/fall2026/session7/index.md`,
  `../../userguides/gilbreth/run_jobs/index.md`, `../index.md`.
- **Accessibility:** alt text (draft):
  - fig-01: "Open OnDemand launch form for RStudio (bioconductor) on Gautschi, filled in with
    partition cpu, the account left blank, QoS normal, a wall time of 2 hours, 4 cores, R version
    R 4.6.1 / Bioconductor 3.23 (recommended), and Load extra RCAC site library checked. A notice
    at the top says R 4.6.0 retires on 2027-01-15 and that R 4.6.1 keeps your packages in
    ~/R/rcac-noble/3.23-4.6."
  - fig-02: "A running RStudio (bioconductor) session card on Gautschi showing 1 node and 4 cores,
    the R packages and versions panel open with the library search order and an example
    BiocManager::install command, and the Connect to RStudio Server button."
  - fig-03: "RStudio console showing .libPaths() with the personal library
    /home/<username>/R/rcac-noble/3.23-4.6 first, followed by /opt/R/host-site-library,
    /usr/local/lib/R/site-library and /usr/local/lib/R/library; BiocManager::version() returning
    3.23; and install.packages("praise") installing a binary package into the personal library."
  - One H1; `##` stages; `###` only inside a stage; tables with header rows; descriptive link text.
- **Style:** no em dashes, no emojis, sentence-style headings, `apptainer` wording,
  `<account-name>` placeholder. No `{{`, `{%` or `{#` in content (Jinja); `${SLURM_ARRAY_TASK_ID}` is safe.

### Requirement → design map

| R-ID | Design element(s) |
|------|-------------------|
| R1 | New file in `docs/lifesciences/tutorials/`; nav subgroup "R and Bioconductor"; breadcrumbs regenerated; strict gate each phase |
| R2 | Front-matter above; `## 1.`–`## 7. Conclusion`; `## FAQs [click to expand]` with numbered `??? note`; Back button |
| R3 | Availability admonition at the top of stage 4; repeated in the intro scope sentence |
| R4 | Every specific sourced from the Session 7 verification sheet (kept outside the repo); P3 line-by-line check; unverified items omitted (OpenBLAS, renv) or marked |
| R5 | Stage 6 scripts: `module --force purge`, `<account-name>`, cores only, `Rscript` direct |
| R6 | Stage 2 code block and both stage 6 scripts show the full three-command sequence |
| R7 | Stage 3 table plus per-cluster / per-version text |
| R8 | Style rules above; image paths absolute; alt text drafted |
| R9 | Intro and Conclusion links; hub Materials line edit (P3) |
| R10 | Only the page, nav, breadcrumbs and hub line change; no demo/instructor content; placeholders `analysis.R`, `inputs.txt` written fresh |
| R11 | Stage 3 extractable block rules |
| R12 | Three figures in stage 4, one per decision point; images already redacted and stripped |

## 3. Invariant gate (constitution check)

Walked before research and again after this design.

- §1 Branch/deploy: work on `feature/ge7-r-bioconductor`, local commits only (Arun, 2026-11-30); no push, no PR, `dev` and `main` untouched.
- §2 Dev-only a11y layer: not touched.
- §3 Generated firewall: `breadcrumbs.json` regenerated by the tool, never hand-edited; no catalog edits.
- §4 Nav: new page added to `nav:` in P1, same commit; breadcrumbs regenerated.
- §5 Links relative, assets absolute: all page links relative; images `/assets/...`.
- §6 Front-matter: archetype D with `search.boost: 1` (GOAL R2 as amended).
- §7 Macros/Jinja: no macros; no literal `{{`/`{%`/`{#`; R examples avoid rlang `{{ }}`.
- §8 Build integrity: strict gate at every phase; baseline currently 0 warnings.
- §9 WCAG: alt text drafted; heading hierarchy; header rows; descriptive links.
- §10 Per-cluster parallelism: not a cluster user guide; not applicable.
- §11 HPC accuracy: specifics only from the verification sheet and repo gold pages; Gilbreth batch handled by pointer, not an invented template; Scholar account/time from `scholar/run_jobs/queues.md`.
- §12 Commits: subjects `[lifesciences] ...` per Arun's instruction (overrides the skill's `[{kind}]`), no Co-Authored-By.

### Deviation justifications

| Deviation | Why needed | Simpler alternative rejected because |
|-----------|-----------|--------------------------------------|
| Grid-cards Prerequisites/Objectives instead of a "Before you start" admonition | Matches the Session 6 gold standard and other tutorials | An admonition would make Session 7 look different from the series; content is the same |
| No Gilbreth batch template | Gilbreth docs require a GPU request and `--mem`, contradicting R5 and wasting GPUs on CPU-only R | A Gilbreth template would either break R5 or teach a GPU request for CPU work |

## 4. Rabbit holes (resolved)

- One `#SBATCH` set for four clusters → not possible; placeholder `<partition-name>` plus a
  per-cluster table; Gilbreth pointer ([02](research/02-slurm-conventions.md)).
- Memory per core claim → stated only for Gautschi and Negishi `cpu` (documented) and the
  Gautschi OOD form (verified); not for Scholar or Gilbreth ([02](research/02-slurm-conventions.md)).
- Existing R pages that conflict (r-packages, r-data-wrangling, publication-quality-plots,
  Gilbreth RStudio userguide page) → not edited here; logged outside the repo as FU-1/FU-2
  ([01](research/01-site-survey.md)).
- renv → untested in the image; left out; follow-up.
- Jinja hazards in R code → no rlang `{{ }}` in examples ([01](research/01-site-survey.md)).

## 5. Risks & open questions

- Scholar `-A scholar`: documented rule, but enforcement unclear; page says "on Scholar, use the
  account `scholar`" as the docs do.
- FAQ 3 (RStudio will not start): only state what is safe; default to "check quota, contact RCAC".
- Gilbreth userguide RStudio page contradicts "no RStudio (bioconductor) app"; the tutorial's
  wording is limited to the bioconductor app, which is verified. FU-2.
- Link target for Gilbreth job docs: resolved to `userguides/gilbreth/run_jobs/index.md` (in nav,
  `mkdocs.yml` line 153).

## 6. Verification strategy

- **Build integrity:** `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py` every phase (baseline 0).
- **Nav:** `grep -q 'lifesciences/tutorials/r-bioconductor.md' mkdocs.yml`.
- **Images render:** `grep -q 'fig-03-rstudio-library-check.png' site/lifesciences/tutorials/r-bioconductor/index.html` (P2).
- **Hub link:** `grep -q 'r-bioconductor.md' docs/workshops/genomics_exchange/fall2026/session7/index.md` (P3).
- **Style:** no em dashes (`grep -c '—'` = 0 on the page), no `module purge` without `--force`, no `--mem`, no `srun Rscript` outside the explanation.
- **Render:** `.venv/bin/mkdocs serve` and view grid cards, admonitions, tables, FAQs.
- **HPC accuracy:** P3 checks every command, path, version and form label against the Session 7 verification sheet (kept outside the repo) and `research/02-slurm-conventions.md`.

---

*Backing research: [`research/00-digest.md`](research/00-digest.md).*

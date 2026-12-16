# 01 Site survey: how the existing site handles R / RStudio / r-bioconductor

Surveyed 2026-11-30 on `feature/ge7-r-bioconductor`. Read-only; line numbers are from the working tree.

## 1. Gold standard: `docs/lifesciences/tutorials/nfcore-ondemand.md` (460 lines)

- **Front-matter** (L1-9): `title` + `tags` (`Life Sciences`, `Nextflow`, `HPC`, `Genomics Exchange`, `Tutorials`). It has **no `search.boost`**; every other tutorial (braker, gemoma, helixer, hifi-assembly, juicer, mitohifi) has `search:\n  boost: 1` after tags. GOAL R2 (amended) asks for `search.boost: 1`, so mirror the older tutorials there, not nfcore-ondemand.
- **H1** (L11) repeats the title exactly.
- **Intro** (L13): one paragraph: what the tutorial does, on which cluster, the worked example, then last sentence `It accompanies [Genomics Exchange Fall 2026, Session 6](../../workshops/genomics_exchange/fall2026/session6/index.md).` Then two short bold-term definition paragraphs (L15 **Open OnDemand (OOD)**, L17 **nf-core**).
- **Prerequisites are NOT an admonition.** L19-39 is a Material grid-cards block: `<div class="grid cards" markdown>` with two cards `-   :material-check-circle: **Prerequisites**` and `-   :material-information: **Objectives**`, each followed by `    ---` and an indented bullet list; closes `</div>`. Same pattern in `juicer.md:14`, `gemoma.md:15`, `r-data-wrangling.md:20`, `hpc-orientation.md:14`. No lifesciences page uses a "Before you start" admonition. GOAL outline says "Before you start admonition"; recommend the grid-cards Prerequisites/Objectives block to match the site (flag to planner).
- **Bold-label + table** before stages (L41-50): `**When to use the OOD app and when to use the command line**` then a pipe table with `|---|---|` separators (no alignment colons). Tables throughout use this minimal form (L83, L107, L245, L380).
- **Stages**: `## N. Sentence-case title` (L52 `## 1. Log in to the Gautschi gateway` ... L401 `## 11. Conclusion`). Sub-structure inside stages uses bold paragraph labels (`**Where your data should live**` L105, `**Known limits**` L389), not `###`.
- **Admonitions**: titled, e.g. `!!! warning "What the one-time restart interrupts"` (L70), `!!! tip "..."` (L171, L254), `!!! note "..."` (L220), `!!! danger "Scratch is purged"` (L293). Collapsible code: `??? note "What the staging script does (click to expand)"` (L121).
- **Code blocks**: ` ```bash ` for commands, ` ```text ` for URLs (L56). Job script (L327-336) starts `#!/bin/bash`, `# FILENAME: ge06_rnaseq.sbatch`, `#SBATCH --account=<account-name>`, `--partition=cpu`, `--nodes=1`, `--ntasks-per-node=1`, `--cpus-per-task=4`, `--time=04:00:00`, `--output=%x-%j.out`.
- **Images**: absolute site-root path, long descriptive alt text (1-3 sentences describing what is visible and the relevant field values), no caption syntax, e.g. L79, L196, L213, L227, L291:
  `![Scheduling section of the rnaseq 3.26.0 form filled in ...](/assets/images/lifesciences/nfcore-ondemand/fig-07-form-scheduling.png)`
  Only the diagram carries a width attr: L240 `...diag-01-after-launch.png){ width="480" }`. Screenshots have no width attr.
- **Conclusion** (L401-405): one recap paragraph in second person past tense ("You ran ..."), then a "Next, ..." paragraph linking forward (Session 5 hub).
- **Troubleshooting** (L407-423): `## Troubleshooting` table `| Symptom | Likely cause | Fix |`, followed by a link line. (Not required by GOAL; optional.)
- **FAQ** (L425-458): heading exactly `## FAQs [click to expand]`; entries `??? note "1. Do I need to know Nextflow to use these apps?"` with 4-space-indented one-paragraph answers; numbered 1..11, question form.
- **Closing** (L460): `[Back to Life Sciences](../index.md){ .md-button }` (same in `r-packages.md:82`).
- **Session hub link**: only in the intro (L13) as `../../workshops/genomics_exchange/fall2026/session6/index.md`; for this page use `../../workshops/genomics_exchange/fall2026/session7/index.md`. Reproducible Genomics link form: `[Reproducible Genomics on RCAC](../guides/reproducibility.md)` (L386).
- Wording: uses `apptainer image` (L240 alt text); no em dashes in the gold standard body.

## 2. Existing pages about R / RStudio / r-bioconductor / Rscript

**Catalog**: there is **no** `docs/software/apps_md/r-bioconductor.md`, and `bioconductor` appears nowhere under `docs/software/`. Related catalog pages: `docs/software/apps_md/rstudio.md` (standalone `module load rstudio`, versions per cluster; unrelated to the container app), `docs/software/apps_md/r.md`. Do not link the catalog as the source for r-bioconductor.

Life Sciences pages:

- `docs/lifesciences/guides/r-packages.md` (nav L381 "Installing R Packages"). **Conflicts.** Tells users to make `~/local/r_packages` (L16-17), load `ml biocontainers` + `ml r-scrnaseq/4.4.1-rstudio` (L28-30, L51-53), install with `lib="~/local/r_packages"` (L31-39), and append `R_LIBS_USER=...` to `~/.Renviron` (L45, L68-78). Contradicts current facts (personal library `~/R/rcac-noble/3.23-4.6` is automatic; `.Renviron` settings "follow you in" and can cause cross-version mixing). Out of scope to edit (GOAL non-goal, FU-1). Good place for this page's FAQ "moving from an older module" to mention old `.Renviron` lines without linking it as current guidance. Relative link from new page: `../guides/r-packages.md`.
- `docs/lifesciences/guides/r-data-wrangling.md` L25, L42-47, L51: "Interactive Apps > RStudio Server" on Negishi gateway, request "1 core, 4 GB memory, 2 hours"; Terminal tab use. **Conflicts mildly**: app name is the old "RStudio Server" (not "RStudio (bioconductor)"), and a memory field (new app has no memory field, ~2 GB/core). Not to be edited here; record for follow-up. Cross-link target: `../guides/r-data-wrangling.md` (good "next steps").
- `docs/lifesciences/guides/publication-quality-plots.md` L23, L40-45, L49, L74-82: same old "RStudio Server" wording and memory request; recommends `options(bitmapType = "cairo")`. Same mild conflict. Cross-link target: `../guides/publication-quality-plots.md` (next steps).
- `docs/lifesciences/guides/hpc-orientation.md` L65, L71, L91; `qc-for-genomics.md` L54, L74: generic mention of RStudio as an OOD app. No conflict. Cross-link `../guides/hpc-orientation.md` for prerequisites (modules, OOD, sbatch basics).
- `docs/lifesciences/guides/reproducibility.md`: sections `## Environment: what you loaded` (L39) etc.; **no mention of `renv`**. Link `[Reproducible Genomics on RCAC](../guides/reproducibility.md)`, optionally `#environment-what-you-loaded`.

User guides (all old plain-R / plain-RStudio content; none mention r-bioconductor):

- `docs/userguides/{gautschi,scholar}/gateway/interactive_apps.md` (`## RStudio Server` gautschi L60-68, scholar L71-79), `docs/userguides/{negishi,gilbreth}/gateway/interactive/rstudio.md`: describe the old "RStudio" app ("Connect to RStudio Server"). **Gilbreth page (`gilbreth/gateway/interactive/rstudio.md`, linked from `gilbreth/gateway/interactive_apps.md:26`) implies an RStudio app exists on Gilbreth** - conflicts with R3 ("Gilbreth has no RStudio app by design"). Flag for follow-up; do not link it.
- `docs/userguides/{gautschi,negishi,gilbreth}/run_jobs/.../example_rstudio.md`: `module load r; module load rstudio; rstudio` via ThinLinc/X11. Unrelated legacy path.
- `docs/userguides/{gautschi,negishi,gilbreth}/run_jobs/.../example_running_r_jobs.md` (e.g. gautschi L28-36): job script `module load r` + `R --vanilla --no-save < myjob.R`, no `#SBATCH` lines. Conflicts with R5 style; these R example pages are **not in `nav:`** (only `run_jobs/index.md` is, mkdocs.yml L141/L165) so are weak link targets. `example_installing_r_packages.md` uses `module load r/4.4.1`.
- `docs/userguides/{gautschi,negishi,scholar,gilbreth,anvil}/faqs.md` `### RStudio Server Timeout` (gautschi L84-86) includes `docs/snippets/rstudio_timeout.md` (60 min inactivity, re-login via `connection.yml` password). Possibly applicable to the new app; only cite if verified on the sheet. Link: `../../userguides/gautschi/faqs.md#rstudio-server-timeout`.
- `docs/snippets/examples/apps/r*.md` (used only by hammer guides); hammer is irrelevant here.
- Blog: `docs/blog/posts/Addressing-RStudio-Server-Timeouts-issue.md`, `universal_launcher.md` (mention only).

**Good cross-link targets** (relative from `docs/lifesciences/tutorials/`, all in nav):
- Session 7 hub `../../workshops/genomics_exchange/fall2026/session7/index.md`
- `../guides/reproducibility.md`, `../guides/hpc-orientation.md`, `../guides/r-data-wrangling.md`, `../guides/publication-quality-plots.md`
- Gateway guides: `../../userguides/gautschi/gateway.md`, `../../userguides/negishi/gateway.md`, `../../userguides/scholar/gateway.md` (nav L143/L167/L179); Gilbreth gateway `../../userguides/gilbreth/gateway.md` (L155) only for "use a terminal".
- `../index.md` (back button).

## 3. Macros

- `main.py` macros are all `fn(resource)` cluster snippets (`ssh_keys_snippet`, `slurm_general_jobs`, `module_system`, `biocontainers_snippet` L778, `apptainer_snippet` L772, `scratch_purge`, ...). They expect a single cluster and produce full userguide sections; this page spans four clusters and has no `resource`.
- **No lifesciences page uses any macro or `{{ }}`** (grep of `docs/lifesciences` for `{{`/`{%` returns nothing). Recommend no macros (also required for the library table by R11). Hardcode `<account-name>` placeholders as nfcore-ondemand does.

## 4. Jinja hazards

- The macros plugin renders every page (mkdocs.yml L96 `- macros`); invariant §7 (`.agents/factory/invariants.md` L84-92): literal `{{` / `{%` must be wrapped in `{% raw %}...{% endraw %}` (example: `docs/templates.md` L71-73, L79-82) or the page given `render_macros: false` front-matter (used only by hubzero pages, e.g. `docs/hubzero/index.md:4`).
- Shell `${SLURM_ARRAY_TASK_ID}`, `$HOME`, `${USER}` are safe (single brace). R code is safe unless it uses `{{ }}` embracing (rlang/dplyr `{{ var }}`) or glue templates with double braces; avoid those or wrap in raw. `{#` also starts a Jinja comment: avoid `{#` in code (e.g. a shell `${#array[@]}` is fine because `$` precedes `{`, but double-check any `{#`).

## 5. Nav and breadcrumbs

Exact Tutorials block, `mkdocs.yml` L391-402 (6-space indent for `- Tutorials:`):

```yaml
      - Tutorials:
        - Gene Prediction:
          - BRAKER3: lifesciences/tutorials/braker.md
          - GeMoMa: lifesciences/tutorials/gemoma.md
          - Helixer: lifesciences/tutorials/helixer.md
        - Genome Assembly:
          - HiFiasm (HiFi reads): lifesciences/tutorials/hifi-assembly.md
          - Mitochondrial Genomes (MitoHiFi): lifesciences/tutorials/mitohifi.md
        - Hi-C Analysis:
          - Juicer: lifesciences/tutorials/juicer.md
        - Workflows:
          - nf-core on Open OnDemand: lifesciences/tutorials/nfcore-ondemand.md
```

Life Sciences block starts L369; Guides subgroup L376-390 (R pages at L381-383); next section `- Agentic AI:` at L403.

- Recommendation: add a new subgroup at the end of Tutorials (after Workflows), since no existing subgroup fits:
  ```yaml
          - R and Bioconductor:
            - R, RStudio and r-bioconductor: lifesciences/tutorials/r-bioconductor.md
  ```
  (Alternative "Workflows" is wrong topic.) Keep it under Tutorials per GOAL clarification, not Guides, even though the R guides live in Guides.
- `docs/lifesciences/index.md` L31-37 Tutorials card text "In-depth tutorials for gene prediction, genome assembly, and Hi-C analysis." was not updated for nfcore-ondemand either; optional, not required.
- Breadcrumbs: `tools/generate_breadcrumbs.py` resolves `mkdocs.yml` from its own location (L30-31 `ROOT_DIR = ..`), writes `docs/assets/data/breadcrumbs.json`. Run from repo root: `.venv/bin/python tools/generate_breadcrumbs.py`. CI (`.github/workflows/update_breadcrumbs.yml` L50) also regenerates and bot-commits on `mkdocs.yml` change, so regenerating locally is optional but keeps the branch consistent (generated-content firewall: never hand-edit the JSON).

## 6. Session 7 hub

- `docs/workshops/genomics_exchange/fall2026/session7/index.md` L18: `    - **Materials:** TBD` (inside `!!! info "Session details"`, 4-space indent).
- Relative path from hub to page: `../../../../lifesciences/tutorials/r-bioconductor.md` (hub is 4 levels below `docs/`; same depth used in session1 L19 `../../../../lifesciences/guides/reproducibility.md`).
- Other hubs: session1 L18-19 uses `**Slides:**` plus `**Guide:** [Reproducible Genomics on RCAC](../../../../lifesciences/guides/reproducibility.md)`; session5 L18-19 has `**Materials:**` (GitHub repo) and a separate `**Guide:** [Script to Pipeline: ...](../../../../lifesciences/guides/script-to-pipeline.md)`; session2 L18 `**Materials:** This page.`; session3/4 external links; **session6 L18 is still `**Materials:** TBD`** even though nfcore-ondemand exists (not in scope).
- Suggested L18: `    - **Materials:** [R, RStudio and r-bioconductor on RCAC clusters](../../../../lifesciences/tutorials/r-bioconductor.md)` (GOAL R9 says Materials line, not a new Guide line).
- Hub front-matter tags already include `R` (L5).

## 7. Content-level a11y on lifesciences pages

- Gold standard: descriptive alt text, 1-3 sentences, names the screen, the visible state and key field values; absolute `/assets/images/lifesciences/<page-slug>/fig-NN-*.png`; no width attr on screenshots (`{ width="480" }` only on a diagram).
- Older pages are weaker and should not be copied: relative `../../assets/...` image paths (helixer.md, hifi-assembly.md L228/235, hpc-orientation.md), and placeholder alt text (`![Fig1]`, `![pid]` helixer.md:346).
- `docs/snippets/rstudio_timeout.md` uses raw `<img alt="Rstudio login required">` inside stray `<td>` tags; do not imitate.
- Prepared images exist: `docs/assets/images/lifesciences/r-bioconductor/fig-01-ood-launch-form.png` (1456x1643), `fig-02-ood-session-running.png` (1600x900), `fig-03-rstudio-library-check.png` (1546x655); all within the 1600 px cap (R12). fig-01 is tall (portrait); consider `{ width="..." }` only if it renders too large, as the gold standard does for its tall diagram.
- Link text is descriptive (page titles), never "here"; tables have header rows; headings sentence case and sequential (`##` stages, no skipped levels).

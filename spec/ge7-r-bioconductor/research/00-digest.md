# 00: Research digest

- **01 site survey** ([01-site-survey.md](01-site-survey.md)): mirror the Session 6 tutorial
  (grid-cards Prerequisites/Objectives, numbered `## N.` stages, `??? note "N. ..."` FAQs, Back to
  Life Sciences button, absolute image paths with long alt text). Other tutorials carry
  `search.boost: 1`. No macros on Life Sciences pages; avoid literal `{{`/`{%`/`{#`. No software
  catalog page for r-bioconductor. Conflicting older pages (r-packages, r-data-wrangling,
  publication-quality-plots, the Gilbreth userguide RStudio page) are out of scope here and logged
  as follow-ups outside the repo. Nav: new "R and Bioconductor" subgroup after Workflows in the
  Life Sciences Tutorials block. Hub link path: `../../../../lifesciences/tutorials/r-bioconductor.md`.
- **02 Slurm conventions** ([02-slurm-conventions.md](02-slurm-conventions.md)): no single
  directive set fits all four clusters. Use `--account=<account-name>` and
  `--partition=<partition-name>` (Life Sciences generic pattern), `--cpus-per-task`, `--time`
  of 4 h or less (Scholar default QoS cap), `--output=%x_%j.out` / `%x_%A_%a.out`, no `--qos`, no
  `--mem`. Per-cluster note: Gautschi and Negishi `cpu`; Scholar account `scholar`, partition `cpu`;
  Gilbreth GPU partitions only (docs require a GPU and `--mem`), so no Gilbreth template. "About
  2 GB per core" only for Gautschi and Negishi `cpu`. Scratch: `$RCAC_SCRATCH`, 60-day purge.
- **Verified facts:** taken from the Session 7 verification sheet (kept outside the repo); every module, path,
  version, OOD label and behavior the page may state, from the 2026-11-30 verification sheet,
  with the unverified items (OpenBLAS threads, `R_LIBS_USER` effect, renv) excluded.

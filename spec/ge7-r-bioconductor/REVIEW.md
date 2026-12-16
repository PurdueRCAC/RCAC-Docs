# REVIEW: R, RStudio and r-bioconductor on RCAC clusters (GE Session 7)

> Adversarial QA by `docs-review`. The correctness pass ran in a fresh subagent given only GOAL.md,
> invariants.md, review-rubric.md, style-guide.md, strict-baseline.txt, the diff, and the cycle-1
> REVIEW.md (to check F1-F5); it did not read PLAN.md, TECH.md, research/ or META.md.

## Cycle 2

- **Reviewed commit:** b0cd27e788853928ca4c45c5ba3da3900d6834e8 · **Base:** main · **Date:** 2026-11-30
- **Verdict:** approved (no CONFIRMED findings; all cycle-1 findings fixed)
- **Cycle:** 2 of <=3

### Verification run

- `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py` ->
  `PASS: no new --strict warnings (0 present, all in baseline of 0)`; no ERROR or traceback.
- Rendered `site/lifesciences/tutorials/r-bioconductor/index.html`: one H1; H2 stages 1-7 then FAQs;
  H3 only under H2; 3 images with descriptive alt and absolute `/assets/...` src; 4 content tables,
  all with `<thead>`; 8 FAQ `<details>`; no literal `{{`/`{%`; all relative links and `#anchors` resolve.
- Session 7 hub `Materials:` link resolves. Nav entry at `mkdocs.yml:411-412`.
- `breadcrumbs.json` regenerated: byte-identical to committed file.
- PNGs fig-01/02/03: <=1600 px wide, IHDR/IDAT/IEND only; account, session ID, job ID and username
  blank or absent (node hostname `a009` only, allowed by GOAL).
- Style greps clean (no non-ASCII, dashes, `singularity`, `--mem`, plain `module purge`; `srun Rscript`
  only in warning prose at L258, L341). R10 grep clean. No `Co-Authored-By` trailers.
- HPC cross-checks: ~2 GB/core (`gautschi/run_jobs/queues.md:54`, `negishi/run_jobs/queues.md:39`);
  Scholar `--account=scholar`, 4 h `normal` (`scholar/run_jobs/queues.md:18,83`); Gautschi standby 4 h (fig-01).

### Requirement -> evidence matrix

| R-ID | Implemented by | Verified how | Status |
|------|----------------|--------------|--------|
| R1 | new page; nav `mkdocs.yml:411-412` | strict PASS; nav read | ✅ |
| R2 | front-matter L1-11; stages 1-7 ending in Conclusion; 8 FAQ `??? note`; Back button L373 | source + HTML | ✅ |
| R3 | scope statement L17, L118, L329 | read; no contradiction | ✅ |
| R4 | page body | repo-source checks pass; sheet-only claims PLAUSIBLE (below) | ✅ / human sign-off |
| R5 | sbatch scripts L229-246, L282-301 | `module --force purge`, `<account-name>`, cores only, direct `Rscript` | ✅ |
| R6 | L60-71 and both scripts | read | ✅ |
| R7 | table L99-104; bullets L110-111 | read | ✅ |
| R8 | whole page | greps; links relative; assets absolute; alt text | ✅ |
| R9 | hub links L15, L333; Reproducible Genomics L211, L334; hub Materials line | diff + render | ✅ |
| R10 | one hub line; no demo/meeting content | diff + grep | ✅ (history note below) |
| R11 | table L99-104 | read | ✅ |
| R12 | exactly 3 images | PNG parse + visual | ✅ |

Unmapped changes (scope creep): none.

### Cycle-1 findings status

- **F1** fixed: single-job `cp` copies only `analysis.R` (L223); `inputs.txt` copied in array section (L276).
- **F2** fixed: array script named `r-array.sh` (L280), `sbatch r-array.sh` (L306), upper bound tied to `inputs.txt` line count (L309).
- **F3** fixed: L120 now says Negishi offers other partitions, Scholar other partitions and QoS options.
- **F4** fixed: redundant BiocManager step removed from FAQ 7 (L367-368).
- **F5** fixed: fig-02 alt text now says the newest versions use the same image as the module.

### Findings

No CONFIRMED findings.

#### [LOW/PLAUSIBLE] P1. Claims traceable only to the external verification sheet
- **Where:** `docs/lifesciences/tutorials/r-bioconductor.md` L75 (`R --version` date 2026-06-24),
  L85 (Scholar/Gilbreth GPU message text), L201 (install repository order), L209 (`R_LIBS_USER` on
  Negishi), L258 (`execve()` error text), L348 (Negishi October 2026 library move).
- **Concern:** not machine-checkable from the repo; need human HPC-accuracy sign-off before publish.

### Human-gate triggers

- No CONFIRMED finding touches a high-impact file (`mkdocs.yml` nav and `breadcrumbs.json` verified clean).
- P1 needs human sign-off (`main` auto-deploys).
- `research/03-verified-facts.md` was added and later removed (b0cd27e7). A squash merge keeps it off
  `main`, but it remains in this branch's remote history; confirm that is acceptable or delete the
  branch after merge.

### Optional completeness sub-pass

Not run.

---

## Cycle 1 (history)

> Adversarial QA by `docs-review`. The correctness pass ran in a fresh subagent given only GOAL.md,
> invariants.md, review-rubric.md, style-guide.md and strict-baseline.txt, plus the diff; it did not
> read PLAN.md, TECH.md, research/ or META.md. Every finding cites executed evidence.

- **Reviewed commit:** 635bcb715fa8970b9630939d2cb9e937d4af2edc · **Base:** main · **Date:** 2026-11-30
- **Verdict:** changes-requested (two LOW CONFIRMED findings; the rubric routes any CONFIRMED finding back to drafting)
- **Cycle:** 1 of ≤3

### Verification run

- `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py` →
  `PASS: no new --strict warnings (0 present, all in baseline of 0)`; no ERROR or traceback.
- Rendered HTML of `site/lifesciences/tutorials/r-bioconductor/index.html` parsed: one H1; H2 steps
  1 to 7 then FAQs; H3 only under H2; 3 images with non-empty descriptive alt; 8 FAQ `<details>`;
  4 content tables, all with header rows; no literal `{{`/`{%`; all internal links resolve.
- Session 7 hub: `Materials:` links to `../../../../lifesciences/tutorials/r-bioconductor/`, resolves.
- Nav: page present in the Life Sciences → Tutorials block of `mkdocs.yml`.
- `breadcrumbs.json`: regenerated with `tools/generate_breadcrumbs.py`; byte-identical to the
  committed file (restored; tree clean).
- PNGs: fig-01 1456×1643, fig-02 1600×900, fig-03 1546×655; chunks IHDR/IDAT/IEND only; viewed all
  three: no username, account, job ID or session ID visible (compute node hostname shown in fig-02).
- Style greps: no em/en dashes, no non-ASCII; `apptainer` wording; no plain `module purge` command,
  no `--mem`, no `srun Rscript` in scripts.
- R10 grep for meeting/passcode/coaching/run-sheet terms: no matches on the page.

### Requirement → evidence matrix

| R-ID | Implemented by | Verified how | Status |
|------|----------------|--------------|--------|
| R1 | new page; nav entry in Life Sciences → Tutorials | strict build PASS; nav read | ✅ |
| R2 | front-matter (title, ordered tags, `search.boost: 1`); stages 1–7 ending in Conclusion; FAQs 1–8 as `??? note`; Back button | source + rendered HTML; compared to Session 6 tutorial | ✅ |
| R3 | scope statement at L17, L118, L316 | byte-identical comparison | ✅ |
| R4 | page body | claims traced to the verification sheet and repo sources (below) | ✅ (wording items F3–F4) |
| R5 | both sbatch scripts | read | ✅ |
| R6 | stage 2 and both scripts | read | ✅ |
| R7 | library table; per-cluster and per-version bullets | read | ✅ |
| R8 | whole page | greps; links relative; images `/assets/...` | ✅ (alt wording F5) |
| R9 | hub links (intro, Next steps); Reproducible Genomics links; hub Materials line | diff + HTML | ✅ |
| R10 | one hub line changed; no demo/meeting content on the page | diff + grep | ✅ (see human-gate note on `research/`) |
| R11 | library table has no heading, step refs, macros or links | read | ✅ |
| R12 | exactly three images, one per decision point | PNG parse + visual | ✅ |

Unmapped changes (possible scope creep): none.

### Findings

#### [LOW/CONFIRMED] F1. Setup `cp` fails when `inputs.txt` does not exist
- **Where:** `docs/lifesciences/tutorials/r-bioconductor.md:219-223`
- **Failure scenario:** the text says `inputs.txt` is only needed for the job array, but
  `cp analysis.R inputs.txt "$RCAC_SCRATCH/r-analysis/"` prints `cp: cannot stat 'inputs.txt'` and
  exits non-zero for a reader who only runs the single job.
- **Evidence:** diff read; standard `cp` behavior.
- **Touches:** R4.

#### [LOW/CONFIRMED] F2. Job array script has no file name and no submit command
- **Where:** `docs/lifesciences/tutorials/r-bioconductor.md:273-294`
- **Failure scenario:** the single job says "save as `r-analysis.sh`" and shows `sbatch r-analysis.sh`;
  the array section only says "then:", so the reader has to invent a name and the `sbatch` line.
  (Directory, `--array=1-4`, log name and `commandArgs` snippet are otherwise consistent.)
- **Evidence:** diff read.
- **Touches:** R4, R5.

#### [LOW/PLAUSIBLE] F3. "Different QoS options" for Negishi is not supported
- **Where:** `docs/lifesciences/tutorials/r-bioconductor.md:120`
- **Concern:** the sheet records different QoS options only for Scholar; for Negishi only extra
  partitions (`gpu`, `login`). `negishi/run_jobs/queues.md` lists `normal` and `standby` for `cpu`.
- **Authoritative source to check:** the Negishi RStudio (bioconductor) form.

#### [LOW/PLAUSIBLE] F4. FAQ 7 step 1 implies only `BiocManager::install()` checks the Bioconductor binaries
- **Where:** `docs/lifesciences/tutorials/r-bioconductor.md:354`
- **Concern:** stage 5 (L201) and the sheet say every install checks the Bioconductor container
  binaries first, so step 1's "also checks the Bioconductor binary repository" is redundant or
  inconsistent.
- **Authoritative source to check:** `getOption("repos")` in the module.

#### [LOW/PLAUSIBLE, prose a11y] F5. fig-02 alt text overstates "each R version uses the same image"
- **Where:** `docs/lifesciences/tutorials/r-bioconductor.md:162`
- **Concern:** the panel text says "The newest versions use the same image as `module load
  r-bioconductor/<version>`"; legacy options run a different build. Suggested: "...that the newest R
  versions use the same image as the module...".

### Additional checks requested by the human
1. **Numeric/version claims:** all traced to the verification sheet or repo sources (versions and
   dates, module names and case, ~400 packages, library paths, 2027-01-15, form fields, ~2 GB/core
   (`gautschi/run_jobs/queues.md:54`, `negishi/run_jobs/queues.md:39`), standby 4 h, start-up,
   Scholar `scholar`/`cpu`/4 h (`scholar/run_jobs/queues.md:20,83`), Gilbreth GPU-only
   (`gilbreth/run_jobs/gpu_jobs.md:44`), 60-day purge (`docs/snippets/`), gateway URLs, `slist`,
   `myquota`). **Not traceable:** (a) Negishi "different QoS options" (F3); (b) BiocManager-only binary
   check (F4); (c) FAQ 6 "old libraries are left where they were" (logically true, untested);
   (d) "select **Delete** on the session card" (generic OOD; button visible in fig-02);
   (e) `R.version.string` (standard base R).
2. **Code blocks:** all conventions pass; setup, script, `cd`, submit, log names, array range and
   R snippet are consistent apart from F1 and F2.
3. **Images:** alt text descriptive and accurate (except F5); no username, account, job ID or
   session ID visible.
4. **OOD scope statement:** byte-identical at L17, L118, L316; nothing on the page contradicts it.

### Human-gate triggers

- No CONFIRMED finding touches a high-impact file (`mkdocs.yml` nav and generated
  `breadcrumbs.json` both verified clean).
- PLAUSIBLE items F3–F5 need human triage before publish (`main` auto-deploys).
- The reviewer, by the blindness rule, did not open `spec/ge7-r-bioconductor/research/`. GOAL says the
  verification sheet stays outside the repo; `research/03-verified-facts.md` (since removed from the branch, 2026-11-30) was a committed extract of
  technical facts from it. A human should confirm that extract is acceptable before publish.

### Optional completeness sub-pass

Not run.

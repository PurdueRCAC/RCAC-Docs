# REVIEW — AI for Biologists on RCAC

> Adversarial QA by `docs-review`, run by a fresh reviewer subagent. The reviewer graded the working tree against [`GOAL.md`](GOAL.md), the invariants and the style guide only, and did not read `PLAN.md` or `TECH.md`.

- **Reviewed commit:** e2fdb871b7644a7013344ad084809c962c3c57e5 (the reviewer graded the identical working tree before commit, plus the one link-text fix)
- **Base:** main
- **Date:** 2026-12-08
- **Verdict:** approved
- **Cycle:** 1 of ≤3

## Verification run

- **Strict build:** `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py` reports 2 warnings. Both are hyper-shell links in `software/math_stat_catalog.md` and `software/programming_catalog.md`.
  - They are pre-existing on `main`: `git diff main --name-only -- docs/software` is empty.
  - They are out of scope; GOAL's second amendment sends them to a separate fix job.
  - This change introduces no new warnings.
- **Built page** (`site/lifesciences/guides/ai-for-biologists/index.html`):
  - 16 internal anchors resolve, and all relative links resolve.
  - One H1; the rest are unnumbered H2s.
  - The table has a header row, and there are no images.
- **Nav:** the entry is in `mkdocs.yml` after Reproducible Genomics. The prev/next buttons match the nav order.
- **Breadcrumbs:** a regenerated `breadcrumbs.json` is byte-identical to the working tree.
- **External links:** all 10 return HTTP 200.
- **Forbidden content:** none found. No `--mem`, BioNeMo, Anvil, Negishi, `sbatch`, `#SBATCH` or `[NEEDS CLARIFICATION]`.

## Requirement → evidence matrix

| R-ID | Status | Evidence |
|------|--------|----------|
| R1 | ✅ | At-a-glance table with 10 rows |
| R2 (amended) | ✅ | Five labels on every topic; unnumbered topical headings |
| R3 | ⚠️ | 9 of 10 topics list tiers. GenAI Studio is a web service with no tier list (finding 1) |
| R4 | Withdrawn | Recipe and marker removed; tier 2 defined in two sentences |
| R5 | ✅ | Verbatim GenAI docs quotes, API limit, banner sentence, Recommended tag |
| R6 | ✅ | Data section |
| R7 (amended) | ✅ | Claims trace to the inventory or RCAC docs; no BioNeMo |
| R8 | ✅ | "Tell us what to deploy next" |
| R9 | ✅ | Tags, nav, no new strict warnings. Placement question in finding 2 |
| R10 | ✅ | Relative, descriptive links |
| R11 | ✅ | Browser lines on topics 1, 2, 3, 5, 6 and 9; third-party data note |

Unmapped changes: none.

## Findings

### [MEDIUM/CONFIRMED] GenAI Studio topic has no tier list (R3)

**Where:** the "LLM assistants: Purdue GenAI Studio" topic. It describes a web service in one line. This has been the case in every approved draft.

**For the human:** accept it as an intentional exception, or add tiers.

### [LOW/CONFIRMED, fixed] Duplicate link text "Purdue GenAI Studio" pointed to two targets

**Fix:** the Related pages link is renamed to "GenAI Studio documentation".

### [LOW/PLAUSIBLE] Nav placement

**Concern:** R9 says "Guides", but the entry sits under Getting Started, after Reproducible Genomics, as the first amendment directs.

### [LOW/PLAUSIBLE] Tier 1 for running your own model names GPU partitions, not a module

**Where:** the "Running your own model on RCAC" topic, and the at-a-glance cells "GPU partitions" and "Web service".

**Concern:** this is a labelling question only.

### [LOW/PLAUSIBLE] Helixer and scvi-tools first steps load `biocontainers` before `module spider`

**Concern:** the third amendment allows showing confirmed parent modules.

### [pre-existing] Two hyper-shell strict warnings on `main`

**Status:** a separate fix job.

## Human triage (instructor, 2026-12-08)

- **GenAI Studio without a tier list:** accepted as an exception, recorded in GOAL.md.
- **Nav placement:** kept after Reproducible Genomics, and R9's wording corrected to match.
- **Tier 1 listing GPU partitions:** accepted.
- **Helixer and scvi-tools loading `biocontainers` first:** allowed by the third amendment.
- **Hyper-shell warnings:** remain a separate fix job, with no baseline entries.

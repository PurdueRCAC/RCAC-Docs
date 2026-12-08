# GOAL — AI for Biologists on RCAC (Genomics Exchange Session 8 guide)

> **Origin spec.** The *what* and *why* — the locked contract `docs-review` grades against.
> The *how* lives in [`PLAN.md`](PLAN.md) and [`TECH.md`](TECH.md).

- **slug:** ge8-ai-for-biologists
- **kind:** feature
- **appetite:** small (one guide page plus one nav entry; the inventory done before shaping stands in for the research fan-out)

## Problem

Biologists at Purdue keep hearing about AI tools for structure prediction, sequence models, image analysis,
annotation, and single-cell work, but there is no single RCAC page that says which of these exist, which
are already installed on the GPU clusters, and what to do when a tool is not installed. RCAC-Docs has
pages for GenAI Studio, a Helixer tutorial, and NGC catalog entries, but nothing that connects them for
a reader with no programming or machine-learning background. Genomics Exchange Session 8 (Dec 8, 2026)
needs a companion page that attendees can return to.

## Outcome / vision

A single guide, `docs/lifesciences/guides/ai-for-biologists.md`, that opens with a summary table of ten
AI use cases and then gives each one the same short pattern: what it does, example tools, where on RCAC
(three tiers), first step, limits. A reader can tell in under a minute whether a tool is ready to load on
Gautschi or Gilbreth, whether they would need to run it themselves on a GPU partition, or whether to ask
RCAC to install it.

## Acceptance criteria (the contract)

- **R1** — The page SHALL open with a summary table covering all ten topics, giving for each the example tools and the tier-1 module status on Gautschi and Gilbreth.
- **R2** — Each of the ten topic sections SHALL follow the same fixed pattern, in this order: What it does, Example tools, Where on RCAC, First step, Limits.
- **R3** — "Where on RCAC" SHALL use three tiers on every topic: (1) ready-made module, (2) run it yourself on a GPU partition with a container or conda environment, (3) on request via rcac-help@purdue.edu. A tier-1 entry SHALL name only a module verified in the Dec 7, 2026 cluster output on Gautschi or Gilbreth. Anvil SHALL NOT appear. Negishi SHALL appear only where an existing RCAC docs page documents a CPU-capable module there (none at shaping time).
- **R4** — The page SHALL contain one generic tier-2 recipe. Its Slurm example SHALL start with `module --force purge` and SHALL NOT use `--mem`. The recipe SHALL carry a `[NEEDS CLARIFICATION]` marker until the instructor confirms it has been tested.
- **R5** — The GenAI Studio topic SHALL use the RCAC docs wording for eligibility and for the L2 data policy, SHALL state the documented API rate limit, and SHALL say that current usage limits are posted in the GenAI Studio banner. It SHALL NOT state a separate chat limit and SHALL NOT name specific model versions. It SHALL instead point to the live model selector and the **Recommended** tag.
- **R6** — The page SHALL include a short section on what data is appropriate for AI services, consistent with the GenAI Studio data-classification wording.
- **R7** — The page SHALL NOT state a tool version, model name, or availability claim that is not verified by the inventory or an RCAC docs page. Anything unverified SHALL carry `[NEEDS CLARIFICATION]`. BioNeMo's bundled models SHALL NOT be named.
- **R8** — The page SHALL end with a note inviting readers to tell RCAC which tools to deploy next.
- **R9** — The page SHALL carry front-matter tags `Life Sciences`, `Genomics Exchange`, `Guides`, SHALL appear in `mkdocs.yml` nav under Life Sciences › Getting Started, directly after Reproducible Genomics, and `mkdocs build --strict` SHALL report no new warnings.
- **R10** — The page SHALL link to the Session 8 workshop page, the Helixer tutorial, the GenAI Studio docs, and the Gautschi and Gilbreth queue pages, using relative links and descriptive link text.

## Non-goals (no-gos)

- Not editing the Session 8 workshop page beyond replacing "Materials: TBD" with a link to the guide (amended 2026-12-07); its description TODOs belong to the instructor.
- Not adding modules, biocontainers, or catalog entries; not hand-editing generated catalogs.
- Not documenting Anvil or Negishi availability.
- No screenshots or new assets.
- No live GPU job walkthroughs or per-tool tutorials; depth stays at "first step".
- Not naming BioNeMo bundled models or GenAI Studio model versions.
- No commits until the instructor says so (overrides the factory's commit-per-step default).

## Clarifications

- **Q:** Which clusters does "where on RCAC" cover? — **A:** Gilbreth and Gautschi only. Drop Anvil. Negishi only where an existing docs page documents a CPU-capable module (resolved 2026-12-07).
- **Q:** How should availability be framed? — **A:** Three tiers on every topic, with tier 1 limited to the verified cluster output (resolved 2026-12-07).
- **Q:** GenAI Studio chat limit? — **A:** State only the documented API limit, plus "current usage limits are posted in the GenAI Studio banner" (resolved 2026-12-07).
- **Q:** Name BioNeMo bundled models or GenAI Studio model versions? — **A:** No (resolved 2026-12-07).
- **Q:** How are parent-resolved hits treated? — **A:** Verified only if the follow-up output confirms them after loading the parent. `scvi-tools/0.16.2` (biocontainers) and `bionemo/2.7.1` (ngc) on Gautschi are confirmed. Helixer on Gautschi is unverified (`use.own`, `biocontainers_test` only) (resolved 2026-12-07).
- **Q:** AlphaFold 3.0.1 weights and database paths; shared AlphaFold, Boltz and ColabFold databases? — **A:** No help or show output was captured, so the article carries `[NEEDS CLARIFICATION]` for these until the instructor supplies output (decision 2026-12-07).
- **Q:** Tier-2 recipe status? — **A:** The article carries `[NEEDS CLARIFICATION]` until the instructor confirms it has been tested (decision 2026-12-07).

### Amendment 2026-12-07 (instructor direction)

- **R11 (new)** — Topics 1, 2, 3, 5, 6 and 9 SHALL each carry one "Try it in a browser" line. The line SHALL use only the public pages the instructor named, each checked to resolve, and SHALL describe nothing beyond what the instructor stated. The data section SHALL say these are third-party services and that unpublished sequences and images should not be uploaded.
- **R3 re-confirmed:** tier 3 reads "access on request: contact rcac-help@purdue.edu". Gated tools say so in "First step".
- **Resolved:** AlphaFold 3 on Gautschi is verified (`biocontainers alphafold/3.0.1`, gated, `run_alphafold.py` presets parameters and databases). The AlphaFold `[NEEDS CLARIFICATION]` markers are removed, and the Depot parameter path is not printed.
- **Resolved:** Helixer on Gautschi is verified (`helixer` 0.3.4 and 0.3.8 under `biocontainers`). Gilbreth stays `[NEEDS CLARIFICATION]`.
- **Resolved:** BioNeMo is mentioned under topic 2 only, with "check the module help for what it includes". The nav entry goes after Reproducible Genomics. Cluster data rules come from an RCAC docs page or carry `[NEEDS CLARIFICATION]`, never the GenAI Studio L2 wording.
- **Scope added:** the Session 8 page's "Materials: TBD" becomes a link to the guide, on this branch.

### Amendment 2026-12-07, second round (instructor direction)

- **Resolved:** Helixer on Gilbreth is verified (`helixer` 0.3.4 and 0.3.8 under `biocontainers`). The marker is removed.
- **Changed:** cluster data rules are now one sentence: contact rcac-help@purdue.edu before using sensitive or regulated data in cluster jobs. The Data Depot quotation and the marker are removed. The GenAI Studio L2 wording is unchanged.
- **Unchanged:** the tier-2 recipe keeps its `[NEEDS CLARIFICATION]` marker until the instructor has tested it. The two hyper-shell `--strict` warnings come from `main` and go to a separate fix job.

### Amendment 2026-12-07, third round (instructor review)

- **Changed:** a parent module is shown only where it is confirmed: `biocontainers` for `scvi-tools`, `helixer` and `alphafold/3.0.1`, and `ngc` for `bionemo` on Gautschi. For AlphaFold 2, DeepVariant and Clair3 on Gautschi and for AlphaFold, Parabricks and PyTorch on Gilbreth, the article shows `module spider <name>` and says it lists the versions and what to load first.
- **Changed:** topic 10 lists the Gilbreth partitions as `a30` or `a10` only. The tiers section calls Gautschi and Gilbreth "RCAC's community GPU clusters".

### Amendment 2026-12-08, fourth round (instructor direction)

- **Purpose:** the page is an awareness guide. It says what exists and where to look on RCAC; it is not a how-to. The introduction states this in one sentence. "First step" gives only where to look or whom to contact: a `module spider` line, a link to an RCAC page, a browser page, or rcac-help@purdue.edu. Run instructions, job scripts, and tool invocations are removed. The AlphaFold 3 `module load` line stays.
- **R4 withdrawn:** the generic tier-2 recipe and its `[NEEDS CLARIFICATION]` marker are removed. Tier 2 is defined in two sentences that link to the Apptainer and queues pages and say to check the tool's license first.
- **R2 / R1 format:** topic headings are unnumbered and topical, following the Life Sciences guide convention. The "#" column in the At a glance table stays as row numbers. The page ends with prev/next and back buttons, per archetype D, and keeps `search.boost: 1`.
- **R7 / BioNeMo:** BioNeMo is removed everywhere. Topic 2 has no tier 1; its first step is ESMFold or ESM-2 in the browser.
- **Added limits:** topics 7 and 8 say the installed versions are older than upstream, with no version numbers. Topic 4 says a model without image input accepts an image but cannot see it. Topic 5 reports the December 7, 2026 test: 142, about 320, and 338 nuclei from three GenAI Studio vision models, against human counts of 336 and 342.
- **Topic 10:** awareness only; storage is one sentence.

### Amendment 2026-12-08, review decisions (instructor)

- **R3 exception accepted:** the LLM assistants (Purdue GenAI Studio) topic is a web service and has no tier list. Its "Where on RCAC" is a single line. This is an accepted exception to R3's "three tiers on every topic".
- **R3 accepted:** tier 1 under "Running your own model on RCAC" lists GPU partitions, not a module.
- **R9 corrected:** the nav entry sits under Life Sciences › Getting Started, directly after Reproducible Genomics (as the first amendment directed). R9's text above now says so.
- **Out of scope:** the two pre-existing hyper-shell `--strict` warnings on `main` remain a separate fix job. No baseline entries are added.

## Related materials

- Inventory (outside the repo): `~/Documents/GenomicsExchange_Fall-2026/GE-8/inventory.md`
- Session page: `docs/workshops/genomics_exchange/fall2026/session8/index.md`
- Gold standard to mirror (voice, front matter, summary table): `docs/lifesciences/guides/reproducibility.md`
- Sources: `docs/services/genai/{index,models,api}.md`, `docs/lifesciences/tutorials/helixer.md`, `docs/userguides/{gautschi,gilbreth}/run_jobs/{queues,gpu_jobs,apptainer_example}.md`, `docs/software/ngc_md/{bionemo,parabricks,pytorch}.md`

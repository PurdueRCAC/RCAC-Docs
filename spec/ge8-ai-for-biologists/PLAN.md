# PLAN — AI for Biologists on RCAC

> **Status:** Draft for review · **Last updated:** 2026-12-07
> Vision/contract is [`GOAL.md`](GOAL.md); the phased roadmap is [`TECH.md`](TECH.md).
> Research for this small-appetite job is the external inventory (see GOAL › Related materials).

## 1. Summary

One new Life Sciences guide page, mirroring `reproducibility.md`: a summary table, a short explainer
of the three tiers, a data-appropriateness section, ten topic sections in one fixed pattern, one generic
tier-2 recipe, and a closing "tell us what to deploy next" note. One nav line. No macros, snippets or
assets needed.

## 2. Design

- **Archetype:** D, tutorial/guide under `docs/lifesciences/guides/`. Front matter: `title`, `tags`
  (Life Sciences, Genomics Exchange, Guides), `search.boost: 1`.
- **File:** `docs/lifesciences/guides/ai-for-biologists.md` (new).
- **Nav:** `mkdocs.yml`, under Life Sciences › Guides, after `Reproducible Genomics`:
  `- AI for Biologists: lifesciences/guides/ai-for-biologists.md`. Then regenerate breadcrumbs.
- **Topic pattern:** each topic is an H2. The five pattern items are bold run-in labels, not H3s,
  so the table of contents stays at ten readable entries:
  **What it does** · **Example tools** · **Where on RCAC** (Tier 1 / Tier 2 / Tier 3 bullets) ·
  **First step** · **Limits**.

### Outline

```
# AI for Biologists on RCAC
  Intro: 2–3 sentences, audience (no programming or ML assumed), link to Session 8 page.

## At a glance
  Table: # | Use case | Example tools | Ready-made module on Gautschi | on Gilbreth
    1 Protein structure | AlphaFold, Boltz, Chai-1 | alphafold | alphafold
    2 Protein language models | ESM | bionemo (framework) | —
    3 DNA/RNA foundation models | Evo, Nucleotide Transformer, AgroNT | — | —
    4 LLM assistant | Purdue GenAI Studio | web service | web service
    5 Image analysis | Cellpose, StarDist; vision LLMs | — (vision LLM via GenAI Studio) | —
    6 Genome annotation | Helixer | — (tutorial) | — (tutorial)
    7 DL inside pipelines | Dorado, DeepVariant, Clair3, Parabricks | deepvariant, clair3 | parabricks
    8 Single-cell models | scVI, scGPT, Geneformer | scvi-tools | —
    9 Protein design | RFdiffusion, ProteinMPNN | — | —
   10 Your own model | PyTorch containers, Apptainer | GPU partitions | pytorch (NGC), GPU partitions
  "—" means tiers 2 and 3 apply.

## Where on RCAC: three tiers
  Tier 1 ready-made module (`module spider <name>` shows versions and the parent module to load).
  Tier 2 run it yourself on a GPU partition (container or conda) → link to the recipe section.
  Tier 3 ask rcac-help@purdue.edu to install it.
  Scope note: Gautschi and Gilbreth are the GPU clusters; availability checked Dec 7, 2026.

## What data is appropriate for AI services
  GenAI Studio L2 wording (verbatim from services/genai/index.md); restricted/FERPA/HIPAA not allowed;
  tools/MCP integrations not covered; models you run yourself on a cluster follow that cluster's data
  rules → [NEEDS CLARIFICATION] if no RCAC page states this; unpublished data and collaborator data:
  ask the data steward.

## 1. Protein structure prediction
  Tier 1: alphafold on Gautschi and Gilbreth. AlphaFold 3 on Gautschi: weights and database paths
  [NEEDS CLARIFICATION]. Boltz, Chai-1, ColabFold: tiers 2/3.
  First step: `module spider alphafold`. Limits: a prediction is a model, not a measurement; databases/weights.
## 2. Protein language models
  Tier 1: bionemo framework container on Gautschi (`ngc` → `bionemo`), no bundled models named. ESM: tier 2.
## 3. DNA and RNA foundation models
  Tier 1: none. Tiers 2/3. Limits: research-grade, large GPU memory needs → phrased without numbers.
## 4. LLM assistants: Purdue GenAI Studio
  Eligibility (docs wording), sign-in, Recommended tag + live model selector, API limit 20/min,
  "current usage limits are posted in the GenAI Studio banner", pilot status, may hallucinate.
## 5. Image analysis
  Cellpose/StarDist for segmentation and counting: tiers 2/3. Vision LLMs in GenAI Studio for qualitative
  description only; do not use them to count.
## 6. AI genome annotation
  Helixer: tier 2 via the existing RCAC tutorial (container + GPU job); tier 3 for a module.
## 7. Deep learning already inside common pipelines
  Tier 1: deepvariant, clair3 on Gautschi; parabricks (NGC) on Gilbreth. Dorado: tiers 2/3.
## 8. Single-cell models
  Tier 1: scvi-tools on Gautschi (load `biocontainers` first). scGPT, Geneformer: tiers 2/3.
## 9. Protein design
  Tiers 2/3 only.
## 10. Running your own model on RCAC
  GPU partitions from the queues pages (Gautschi `ai`, `smallgpu`; Gilbreth `a10`, `a30`, `a100-40gb`,
  `a100-80gb`, `h100`), access depends on your group's purchase; NGC PyTorch on Gilbreth; Apptainer;
  where to keep model weights (Depot vs scratch; purge) → link storage pages.

## Run it yourself: a generic GPU recipe   (tier 2)
  !!! warning "[NEEDS CLARIFICATION: recipe not yet tested]"
  apptainer pull docker://<image> → Slurm script: `module --force purge`, -A, -p, --gpus-per-node,
  --cpus-per-task, -t (no --mem) → `apptainer exec --nv`. Conda alternative in one line.

## Tell us what to deploy next
  Email rcac-help@purdue.edu with the tool, the cluster, and a link.

## Related pages
  Session 8 · GenAI Studio · Helixer tutorial · Gautschi queues · Gilbreth queues · Apptainer examples.
```

### Requirement → design map

| R-ID | Design element(s) |
|------|-------------------|
| R1 | "At a glance" table |
| R2 | Ten H2 topic sections with the five bold labels in fixed order |
| R3 | "Where on RCAC: three tiers" section + tier bullets in each topic; tier-1 names from inventory only |
| R4 | "Run it yourself" recipe with warning admonition |
| R5 | Topic 4 text |
| R6 | "What data is appropriate" section |
| R7 | No versions in prose; module names only; `[NEEDS CLARIFICATION]` markers |
| R8 | "Tell us what to deploy next" |
| R9 | Front matter + nav line + strict build |
| R10 | Related pages + inline links |

## 3. Invariant gate

- Branch/deploy: work on `feature/ge8-ai-for-biologists` off up-to-date `main`; no commit until instructed.
- Generated-content firewall: catalogs untouched; breadcrumbs regenerated by script, not hand-edited.
- Nav is manual: one line added.
- Links relative, no assets.
- Front matter per archetype D.
- Jinja: no `{{` in the page; Slurm `${VAR}` syntax is safe, but escape any `{{`/`{%` with `{% raw %}` if introduced.
- Build integrity: `--strict` against baseline.
- WCAG: tables with header rows, descriptive link text, heading order H1 → H2.
- Per-cluster parallelism: not applicable (cross-cutting guide).
- HPC accuracy: every module name from the Dec 7 cluster output; partitions from sinfo + queues pages.

### Deviation justifications

| Deviation | Why needed | Simpler alternative rejected because |
|-----------|-----------|--------------------------------------|
| No commits per lifecycle step | Instructor instruction | — |

## 4. Rabbit holes (resolved)

- Which modules exist → Dec 7 cluster output (inventory.md).
- Parent-module hits → follow-up output confirms scvi-tools and bionemo; Helixer stays unverified.

## 5. Risks & open questions

- AlphaFold 3 weights/databases and shared structure databases: `[NEEDS CLARIFICATION]` in the page.
- Tier-2 recipe untested: `[NEEDS CLARIFICATION]` admonition in the page.
- Whether non-GenAI-Studio data rules for cluster jobs are stated on an RCAC page: check during drafting, else mark.

## 6. Verification strategy

- `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py`
- `grep -q 'ai-for-biologists.md' mkdocs.yml`
- Grep the page for `--mem` (must be absent) and for tier-1 names against inventory.md.
- Render check with `mkdocs serve`.

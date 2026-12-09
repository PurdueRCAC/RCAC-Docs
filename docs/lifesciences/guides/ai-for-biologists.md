---
title: AI for Biologists on RCAC
tags:
  - Life Sciences
  - Genomics Exchange
  - Guides
search:
  boost: 1
---

# AI for Biologists on RCAC

AI tools now cover much of a biologist's work, from predicting protein structures to calling variants and counting cells. This guide lists ten common uses, names example tools for each, and shows where to find them on RCAC. It is an awareness guide: it tells you what exists and where to look on RCAC, not how to run each tool. No programming or machine-learning background is assumed. For the live session, see [Genomics Exchange Fall 2026, Session 8](../../workshops/genomics_exchange/fall2026/session8/index.md).

## At a glance

A module name in the Gautschi or Gilbreth column means a ready-made module was confirmed on that cluster on December 7, 2026. A dash means you can run the tool yourself or request access (see [Where on RCAC: three tiers](#where-on-rcac-three-tiers)).

| # | Use case | Example tools | Module on Gautschi | Module on Gilbreth |
|---|---|---|---|---|
| 1 | [Protein structure prediction](#protein-structure-prediction) | AlphaFold, Boltz, Chai-1 | `alphafold` (includes AlphaFold 3, access gated) | `alphafold` (AlphaFold 2) |
| 2 | [Protein language models](#protein-language-models) | ESM | — | — |
| 3 | [DNA and RNA foundation models](#dna-and-rna-foundation-models) | Evo, Nucleotide Transformer, AgroNT | — | — |
| 4 | [LLM assistants](#llm-assistants-purdue-genai-studio) | Purdue GenAI Studio | Web service | Web service |
| 5 | [Image analysis](#image-analysis-segmentation-and-counting) | Cellpose, StarDist, vision LLMs | — | — |
| 6 | [AI genome annotation](#ai-genome-annotation) | Helixer | `helixer` | `helixer` |
| 7 | [Deep learning inside pipelines](#deep-learning-already-inside-common-pipelines) | Dorado, DeepVariant, Clair3, Parabricks | `deepvariant`, `clair3` | `parabricks` |
| 8 | [Single-cell models](#single-cell-models) | scVI, scGPT, Geneformer | `scvi-tools` | — |
| 9 | [Protein design](#protein-design) | RFdiffusion, ProteinMPNN | — | — |
| 10 | [Running your own model](#running-your-own-model-on-rcac) | PyTorch containers, Apptainer | GPU partitions | `pytorch`, GPU partitions |

## Where on RCAC: three tiers

Every topic below uses the same three tiers. Gautschi and Gilbreth are RCAC's community GPU clusters, so this guide covers those two.

1. **Ready-made module.** RCAC has installed the tool. Run `module spider <name>` on a login node to see the versions and any parent module you must load first, such as `biocontainers` or `ngc`.
2. **Run it yourself.** You can run a tool yourself in a container or conda environment on a GPU partition; [Apptainer on Gautschi](../../userguides/gautschi/run_jobs/apptainer_example.md), [Apptainer on Gilbreth](../../userguides/gilbreth/run_jobs/apptainer_example.md), [Gautschi partitions](../../userguides/gautschi/run_jobs/queues.md), and [Gilbreth partitions](../../userguides/gilbreth/run_jobs/queues.md) explain how. Check the tool's license before you run it yourself.
3. **Access on request.** Contact <rcac-help@purdue.edu>. Some tools have license terms that prevent open deployment, so access may require a request from your PI.

## What data is appropriate for AI services

Where your data goes depends on the service.

- **Purdue GenAI Studio.** The [GenAI Studio documentation](../../services/genai/index.md) states that it is "authorized for use with public and sensitive data (L2), as defined in Purdue's Data Classification and Handling Procedures. It is not authorized for restricted data, including data regulated by FERPA or HIPAA." External tools or MCP servers connected to a chat are not covered by that authorization.
- **Models you run on Gautschi or Gilbreth.** Before you use sensitive or regulated data in jobs on a cluster, contact <rcac-help@purdue.edu>.
- **"Try it in a browser" pages.** These are third-party services outside Purdue. Do not upload unpublished sequences or images to them. Use published or example data.

If you are unsure how your data is classified, ask your Data Steward before you use any AI service.

## Protein structure prediction

**What it does:** Predicts the 3D structure of a protein, or of a complex of proteins and other molecules, from its sequence.

**Example tools:** AlphaFold, Boltz, Chai-1, ColabFold.

**Where on RCAC:**

- Tier 1 on Gautschi: `alphafold`, including AlphaFold 3 (`alphafold/3.0.1`). AlphaFold 3 access is gated; see First step.
- Tier 1 on Gilbreth: `alphafold`, AlphaFold 2 only.
- Tier 2: Boltz, Chai-1, ColabFold.
- Tier 3: access on request: contact <rcac-help@purdue.edu>.

**First step:** AlphaFold 3 on Gautschi requires registration. Your PI, or an equivalent group lead, emails <rcac-help@purdue.edu> with the subject "AlphaFold3 access request" and a list of group members. Unregistered users see a message when they load the module. Once registered, load it with:

```bash
module --force purge
module load biocontainers alphafold/3.0.1
```

For AlphaFold 2 on either cluster, run `module spider alphafold`; it lists the versions and what to load first.

**Limits:** A predicted structure is a model, not a measurement; check the confidence scores before you interpret it. AlphaFold 3 use is governed by the [AlphaFold 3 Model Parameters Terms of Use](https://github.com/google-deepmind/alphafold3/blob/v3.0.1/WEIGHTS_TERMS_OF_USE.md), which permit non-commercial use only.

**Try it in a browser:** [AlphaFold Server](https://alphafoldserver.com) is free for non-commercial use, with a daily job quota. For structures that have already been predicted, search the [AlphaFold Protein Structure Database](https://alphafold.ebi.ac.uk).

## Protein language models

**What it does:** Turns a protein sequence into numbers (embeddings) that capture its likely structure and function. Embeddings are used to score the effect of amino acid changes, cluster proteins, or train small predictors.

**Example tools:** ESM models.

**Where on RCAC:**

- Tier 1: none.
- Tier 2: ESM models.
- Tier 3: access on request: contact <rcac-help@purdue.edu>.

**First step:** Try ESMFold or ESM-2 in the browser on a published sequence.

**Limits:** An embedding or a variant-effect score is a prediction to prioritize experiments, not a replacement for them. Scores from different models are not directly comparable.

**Try it in a browser:** [ESMFold](https://build.nvidia.com/meta/esmfold) and [ESM-2](https://build.nvidia.com/meta/esm2-650m) on NVIDIA's build.nvidia.com.

## DNA and RNA foundation models

**What it does:** Learns patterns in genomic sequence, then scores or classifies new sequences: for example, the likely effect of a variant or whether a region is a promoter.

**Example tools:** Evo, Nucleotide Transformer, AgroNT (trained on plant genomes).

**Where on RCAC:**

- Tier 1: none.
- Tier 2: all of the above.
- Tier 3: access on request: contact <rcac-help@purdue.edu>.

**First step:** Try a published sequence in the browser, then decide whether the model answers your question before you set it up on a cluster.

**Limits:** These are research models. Results depend on how closely your organism and question match the model's training data, and they need experimental validation.

**Try it in a browser:** [Evo 2](https://build.nvidia.com/arc/evo2-40b) on NVIDIA's build.nvidia.com.

## LLM assistants: Purdue GenAI Studio

**What it does:** A chat assistant that explains code and error messages, drafts text, answers documentation questions, and describes images. It also has an API for scripts.

**Example tools:** [Purdue GenAI Studio](https://genai.rcac.purdue.edu/), which hosts open-weight models on Purdue-managed infrastructure.

**Where on RCAC:** A web service at <https://genai.rcac.purdue.edu/>, not a module. GenAI Studio is "only available to Purdue students, faculty, and staff with a valid Purdue account and access to Purdue Single Sign-On (SSO) authentication."

**First step:** Sign in through CILogon with Purdue University Main Campus. Open the model selector and start with a model tagged **Recommended**. For a question about an image, pick a model that accepts image input. The [hosted models page](../../services/genai/models.md) explains what each model is good for. The live selector always shows what is currently available.

**Limits:**

- The service is a pilot. Models can produce confident, wrong answers, so check anything you will rely on.
- A model without image input will accept an attached image but cannot see it.
- The API allows 20 requests per minute per user (see the [API page](../../services/genai/api.md)). Current usage limits are posted in the GenAI Studio banner.
- Data rules: see [What data is appropriate for AI services](#what-data-is-appropriate-for-ai-services).

## Image analysis: segmentation and counting

**What it does:** Finds the outline of each cell or nucleus in a microscopy image (segmentation), so you can count and measure them.

**Example tools:**

- Cellpose and StarDist, for segmentation and counting.
- Vision LLMs in GenAI Studio, for describing an image in words.

**Where on RCAC:**

- Tier 1: none for Cellpose or StarDist. A vision LLM is available through GenAI Studio.
- Tier 2: Cellpose, StarDist.
- Tier 3: access on request: contact <rcac-help@purdue.edu>.

**First step:** Try Cellpose in the browser on a published example image, then compare its count with a count you make by hand on the same image.

**Limits:**

- Use vision LLMs for qualitative description only. They are not reliable for counting objects. In a test on December 7, 2026, three GenAI Studio vision models counted 142, about 320, and 338 nuclei on one published image where two human counters recorded 336 and 342.
- Check segmentation results against hand counts on a few images before you trust a full run.

**Try it in a browser:** [Cellpose-SAM Space](https://huggingface.co/spaces/mouseland/cellpose) on Hugging Face.

## AI genome annotation

**What it does:** Predicts gene models in a genome assembly from the sequence alone, without RNA-seq or protein evidence.

**Example tools:** Helixer.

**Where on RCAC:**

- Tier 1 on Gautschi and Gilbreth: `helixer`, under `biocontainers`.
- Tier 2: Helixer from a container.
- Tier 3: access on request: contact <rcac-help@purdue.edu>.

**First step:** On Gautschi or Gilbreth, list the installed versions:

```bash
module --force purge
module load biocontainers
module spider helixer
```

To run it, follow the [Helixer tutorial](../tutorials/helixer.md).

**Limits:** Helixer needs a GPU. Its gene models are predictions; compare them with evidence-based annotation such as [BRAKER3](../tutorials/braker.md) or [GeMoMa](../tutorials/gemoma.md) before you publish them.

**Try it in a browser:** [Helixer web interface](https://plabipd.de/helixer_main.html).

## Deep learning already inside common pipelines

**What it does:** Many standard sequencing tools already use deep learning internally, such as base callers for nanopore reads and variant callers. You use them like any other pipeline step.

**Example tools:** Dorado (nanopore base calling), DeepVariant and Clair3 (variant calling), Parabricks (GPU-accelerated pipelines that include DeepVariant).

**Where on RCAC:**

- Tier 1 on Gautschi: `deepvariant`, `clair3`.
- Tier 1 on Gilbreth: `parabricks` (see the [Parabricks catalog page](../../software/ngc_md/parabricks.md)).
- Tier 2: Dorado.
- Tier 3: access on request: contact <rcac-help@purdue.edu>.

**First step:** Run `module spider <name>` on the cluster listed. It lists the versions and what to load first.

- Gautschi: `module spider deepvariant` or `module spider clair3`.
- Gilbreth: `module spider parabricks`.

**Limits:**

- Accuracy depends on matching the model to your data, such as the sequencing platform and chemistry. Each tool's documentation lists the models it provides.
- The installed versions are older than the current upstream releases. Run `module spider <name>` to see them, and email <rcac-help@purdue.edu> to request an update.

## Single-cell models

**What it does:** Learns a compact representation of each cell from single-cell RNA-seq counts. This is used for integrating batches, annotating cell types, and comparing conditions.

**Example tools:** scVI (scvi-tools), scGPT, Geneformer.

**Where on RCAC:**

- Tier 1 on Gautschi: `scvi-tools`, under `biocontainers`.
- Tier 2: scGPT, Geneformer.
- Tier 3: access on request: contact <rcac-help@purdue.edu>.

**First step:** On Gautschi:

```bash
module --force purge
module load biocontainers
module spider scvi-tools
```

**Limits:**

- The installed version is older than the current upstream release. Run `module spider scvi-tools` to see it, and email <rcac-help@purdue.edu> to request an update.
- Check the installed version against the version the tutorial you follow was written for. Cell type labels from a pretrained model are suggestions; confirm them with marker genes.

## Protein design

**What it does:** Generates new protein backbones (RFdiffusion) or new sequences that should fold onto a given backbone (ProteinMPNN).

**Example tools:** RFdiffusion, ProteinMPNN.

**Where on RCAC:**

- Tier 1: none.
- Tier 2: RFdiffusion, ProteinMPNN.
- Tier 3: access on request: contact <rcac-help@purdue.edu>.

**First step:** Try ProteinMPNN in the browser on a published structure. If it fits your project, contact <rcac-help@purdue.edu> about running it on a cluster.

**Limits:** Designs are hypotheses. Most need structure prediction and lab testing before they are useful.

**Try it in a browser:** [ProteinMPNN Space](https://huggingface.co/spaces/simonduerr/ProteinMPNN) on Hugging Face.

## Running your own model on RCAC

**What it does:** Runs a model that is not installed, such as a new release or a model from a paper's repository, on RCAC GPUs.

**Example tools:** Apptainer containers, NGC PyTorch containers, conda environments.

**Where on RCAC:**

- Tier 1 on Gautschi: GPU partitions such as `ai` and `smallgpu` (see [Gautschi queues](../../userguides/gautschi/run_jobs/queues.md)).
- Tier 1 on Gilbreth: GPU partitions such as `a30` or `a10` (see [Gilbreth queues](../../userguides/gilbreth/run_jobs/queues.md)). For the NGC PyTorch containers, run `module spider pytorch`.
- Tier 2: see [Where on RCAC: three tiers](#where-on-rcac-three-tiers).
- Tier 3: access on request: contact <rcac-help@purdue.edu>.

**First step:** Find out which GPU partitions your group's account can use. The queues pages explain how each partition is purchased and charged.

**Limits:**

- GPU access depends on what your group has purchased. Standby jobs on Gilbreth may wait hours or days to start.
- Model weights can be large, so plan where to keep them: see [Gautschi scratch space](../../userguides/gautschi/storage/scratch_space.md) and [Data Depot](../../userguides/depot/overview.md).

## Tell us what to deploy next

If a tool you need is not on this page, or is only in tiers 2 and 3, email <rcac-help@purdue.edu> with the tool name, a link to its source, and the cluster you use. Requests help us decide what to install next.

## Related pages

- [Genomics Exchange Fall 2026, Session 8: AI for biologists](../../workshops/genomics_exchange/fall2026/session8/index.md)
- [GenAI Studio documentation](../../services/genai/index.md)
- [Gene prediction using Helixer](../tutorials/helixer.md)
- [Gautschi partitions](../../userguides/gautschi/run_jobs/queues.md) and [Gilbreth partitions](../../userguides/gilbreth/run_jobs/queues.md)
- [Apptainer on Gautschi](../../userguides/gautschi/run_jobs/apptainer_example.md) and [Apptainer on Gilbreth](../../userguides/gilbreth/run_jobs/apptainer_example.md)
- [NGC container catalog](../../software/ngc_catalog.md)
- [Reproducible Genomics on RCAC](reproducibility.md)

[Previous: Reproducible Genomics](reproducibility.md){ .md-button }
[Back to Life Sciences](../index.md){ .md-button }
[Next: Nextflow and nf-core](nextflow.md){ .md-button .md-button--primary }

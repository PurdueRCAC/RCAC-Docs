# Research 02: Slurm conventions for the R batch + array examples

Scope: Gautschi, Negishi, Scholar, Gilbreth. Sources are repo pages (file:line). No web lookups were needed.

## 1. Partition / QoS / account per cluster

| Cluster | `--account` | `--partition` | QoS | Evidence |
|---|---|---|---|---|
| Gautschi | **Required** ("you must explicitly define the account") | **Required** ("the desired partition must also be specified"). CPU partition: `cpu` | `normal` default; `standby` optional (4 h max) | `docs/userguides/gautschi/run_jobs/queues.md:28,50,54,58,74`; example `creating_the_submission_script.md:19-21` (`--account=myLabAccount --partition=cpu --qos=normal`) |
| Negishi | **Required** | **Required**. CPU partition: `cpu` | `normal` default; `standby` optional | `docs/userguides/negishi/run_jobs/queues.md:14,35,39,43,98`; example `creating_the_submission_script.md:21-23` |
| Scholar | **Always `scholar`** ("All jobs submitted to Scholar should utilize the `scholar` queue") | **Required** ("Scholar necessitates that you specify a partition"). CPU partition: `cpu` | `normal` (default, **4 h max**), `long` (up to 3 days), `debug` | `docs/userguides/scholar/run_jobs/queues.md:18-20,30,34,81-83,97-99,103-105` |
| Gilbreth | **Required** | **Required**. Partitions are all GPU types: `a10`, `a30`, `a100-40gb`, `a100-80gb`, `training` | `normal` default; `standby` optional; `training` QoS mandatory on `training` | `docs/userguides/gilbreth/run_jobs/queues.md:34,38,57,76,95,119,131`; `submit_script.md:23` |

Notes:

- Scholar's own examples are inconsistent: `submit_script.md:57`, `directives.md:28` show only `--partition=cpu` with **no** `-A`, while `queues.md:18-20,40` says use `-A scholar`. Use of `-A scholar` is the documented rule; whether it is enforced (default account) is **NEEDS CLARIFICATION**. Note also the users' real account on Scholar is literally `scholar`, so the `<account-name>` placeholder works if the prose says "on Scholar, use `scholar`".
- Scholar `normal` QoS caps walltime at 4 h (`queues.md:83`). Any example `--time` must be <= 4:00:00 to be valid on Scholar without `--qos=long`.
- Gautschi/Negishi `standby` also caps at 4 h (`gautschi/queues.md:70`, `negishi/queues.md:52`), but standby is opt-in, so it does not constrain the default example.

**Is there one set of directives valid on all four?** No.
- `--partition=cpu` is documented on Gautschi, Negishi and Scholar, but **Gilbreth has no CPU partition** (every documented partition is a GPU type; `gilbreth/run_jobs/queues.md:34-125`).
- `--account` is required everywhere; on Scholar its value is fixed to `scholar`.

**Existing Life Sciences precedent:**
- Generic multi-cluster guides use placeholders: `--account=<account-name>` + `--partition=<partition-name>` (`docs/lifesciences/guides/hpc-orientation.md:304-305`; `running-bioinformatics.md:348-349,417-418,451-452`; `tutorials/mitohifi.md:111-112`; `guides/trinity.md:99-100`; `guides/nextflow.md:358-359` uses `-A`/`-p` short form). `running-bioinformatics.md:398` table: `--partition` = "Cluster-specific".
- Single-cluster tutorials hardcode `--partition=cpu`: `tutorials/nfcore-ondemand.md:330-331` (Gautschi); `guides/reproducibility.md:103`.
- No page uses `--qos` in Life Sciences examples; QoS is left at default `normal`.
- No Life Sciences page uses per-cluster tabs for directives.

## 2. Memory per core (supports "memory scales with cores; don't set `--mem`")

| Cluster | Documented memory allocation | Evidence |
|---|---|---|
| Gautschi `cpu` | "allocated proportional to your core request ... about 2 GB of memory per core" (192 cores / 384 GB) | `gautschi/run_jobs/queues.md:54` |
| Gautschi `highmem` | ~8 GB/core; must use >48 cores | `gautschi/run_jobs/queues.md:113,122` |
| Negishi `cpu` | "allocated proportional to your core request ... about 2 GB of memory per core" (128 cores / 256 GB) | `negishi/run_jobs/queues.md:39` |
| Negishi `highmem` | ~8 GB/core; must use >64 cores | `negishi/run_jobs/queues.md:58,65` |
| Scholar `cpu` | **Not documented** as proportional. Only node specs: sub-cluster A 128 cores/256 GB, B 64 cores/256 GB (i.e. ~2 GB and ~4 GB/core arithmetic, not a stated policy) | `scholar/overview.md:34-35` |
| Gilbreth | **Not proportional to cores.** Docs say "you should request memory proportional the number of GPUs you request" and "GPU jobs must specify the number of GPUs ... as well as the memory to use"; every Gilbreth example sets `--mem` | `gilbreth/run_jobs/queues.md:38,57`; `submit_script.md:19,77`; `simple_job.md:40`; `directives.md:16,24` |

So "memory scales with cores; do not set `--mem`" is documented for Gautschi and Negishi only. Scholar: **NEEDS CLARIFICATION**. Gilbreth: the documented rule contradicts it (`--mem` is expected).

Also note: the existing Life Sciences gold pages themselves set `--mem` (`hpc-orientation.md:310`; `running-bioinformatics.md:354,403,421,455` with table advice "start with 16--32G"). `nfcore-ondemand.md:330-336` and `reproducibility.md:103-108` do not. The project's "no `--mem`" rule is therefore newer than some gold pages; the tutorial should follow the project rule, not copy those pages.

## 3. Job array pattern and `--output` convention

- `docs/lifesciences/guides/running-bioinformatics.md:409-436`: `#SBATCH --array=0-5`, `--output=fastqc_%A_%a.out`, `--error=fastqc_%A_%a.err`, line selection `sed -n "$((SLURM_ARRAY_TASK_ID + 1))p" ${FASTQ_LIST}` (0-based IDs).
- `docs/lifesciences/guides/sra-download.md:233-235,248`: `--array=1-10%5`, `--output=sra_%A_%a.out`, `--error=sra_%A_%a.err`, `sed -n "${SLURM_ARRAY_TASK_ID}p"` (1-based). (This page uses plain `module purge` at :238 and no partition, so it is not a gold model for directives.)
- `docs/lifesciences/guides/productivity-tips.md:746-776`: `--array=1-24`, `--output=logs/sample_%a.out`, `${SLURM_ARRAY_TASK_ID}`; documents `%N` throttle (`--array=1-100%20`) and `scancel <jobid>_<taskid>`.
- Cluster user guides (gautschi/negishi/scholar/gilbreth `run_jobs/`) contain **no** job-array page.
- `--output` convention for non-array jobs: `%x_%j.out` / `%x_%j.err` (`hpc-orientation.md:311-312`; `running-bioinformatics.md:355-356,405-406,456-457`). Variants exist: `%x-%j.out` (`nfcore-ondemand.md:336`), `bioc-probe-%j.out` (`reproducibility.md:108`). Recommended: `%x_%j.out` for single jobs, `<name>_%A_%a.out` for arrays (1-based `--array=1-N` with `sed -n "${SLURM_ARRAY_TASK_ID}p"` is the simplest to explain).

## 4. Scratch variable, path and purge wording

- Variable: **`$RCAC_SCRATCH`** on all four clusters (all `storage/scratch_space.md` and `storage/environment_variables.md` render shared snippets via macros: `scratch_space(resource)` / `environment_variables(resource)`; e.g. `gautschi/storage/scratch_space.md:11`, `gilbreth/storage/scratch_space.md:12`). `$SCRATCH` is not documented.
- Snippet text (`docs/snippets/scratch_space.md:12-24`): path `/scratch/{cluster}/myusername`; "The value of variable `$RCAC_SCRATCH` is your scratch directory path. Use this variable in any scripts. Your actual scratch directory path may change without warning, but this variable will remain current." `findscratch` also documented (`:15`).
- Purge wording (`docs/snippets/scratch_space.md:6-10`): "Files in scratch directories are **not recoverable** ... **not backed up**" and "Files that have not been accessed or had content modified in 60 days **are purged**", linking `https://www.rcac.purdue.edu/policies/scratchpurge`. Longer policy text: `docs/snippets/scratchpurge.md` ("Any file not accessed or had content modified in 60 days will be subject to purge"; `purgelist`), rendered via `scratch_purge` macro (`main.py:822`), currently used only on Anvil (`docs/userguides/anvil/policies.md:36`).
- Note: `running-bioinformatics.md:361,429-441` hardcodes `/scratch/negishi/${USER}/...`; `nfcore-ondemand.md:341-343` uses `${RCAC_SCRATCH}`. Use `$RCAC_SCRATCH` (cluster-neutral).

## 5. `module --force purge` and the xalt / LD_PRELOAD reason

- `docs/lifesciences/guides/running-bioinformatics.md:111-129`: "Use `module --force purge` (not just `module purge`) to remove **sticky modules** like `xalt` that use a newer `glibc` and conflict with containerized tools", with the GLIBC_2.33/2.34 `libxalt_init.so` error example. Also `:195`: "Use `module --force purge` at the top of every SLURM script ... The `--force` flag ... also removes sticky modules (like `xalt`) that a plain `module purge` would leave behind."
- `docs/lifesciences/guides/script-to-pipeline.md:304-305` (danger admonition): "The sticky XALT module sets `LD_PRELOAD`, SLURM passes your environment to every job ..., and that `LD_PRELOAD` breaks programs inside containers. A plain `module purge` does not remove sticky modules."
- `docs/workshops/genomics_exchange/fall2026/session4/index.md:35`: "xalt is a sticky module on Gautschi and its `LD_PRELOAD` breaks some container images."
- Cluster user guides' R examples do **not** purge (`gautschi/run_jobs/examples/example_running_r_jobs.md:29-38` just `module load r` and `R --vanilla --no-save < myjob.R`; same on negishi/gilbreth). Some LS pages still use plain `module purge` (`reproducibility.md:110`, `sra-download.md:238`).
- Best phrasing to reuse: the `running-bioinformatics.md:195` sentence, cross-linked.

## 6. Scholar and Gilbreth differences

**Scholar (teaching cluster)**
- Account is the shared `scholar` queue (`scholar/run_jobs/queues.md:18-20`); partitions `cpu`, `gpu`, `spark-batch`, `spark-interactive` (`:34,50,68`).
- Default `normal` QoS max walltime **4 hours**; `long` up to 3 days (lower priority); `debug` 30 min, 1 running job (`:81-105`).
- `submit_script.md:31` says "Each compute node in Scholar has 20 processor cores", which contradicts `overview.md:34-35` (128/64 cores). Stale; do not cite. NEEDS CLARIFICATION if a core count matters.
- No memory-per-core policy documented (see section 2).

**Gilbreth (GPU-only)**
- No CPU partition; every partition is a GPU type (`gilbreth/run_jobs/queues.md:36-125`).
- "On Gilbreth, specifying the number of GPUs requested per node is required." (`simple_job.md:33`); "Requesting a GPU from the scheduler is required." (`gpu_jobs.md:44`); `submit_script.md:19` adds memory must be specified. Every Gilbreth example includes `--gpus-per-node=1` (or `--gres=gpu:1`) and `--mem`.
- Consequence: a CPU-only R/Bioconductor batch example as written for the other three clusters would be invalid on Gilbreth per the docs; it would need a GPU partition, a GPU request and `--mem`, which (a) violates the "no `--mem`" rule and (b) wastes a GPU on CPU-only R work.

## Recommendation

Use the Life Sciences generic-guide pattern, not per-cluster tabs:

```bash
#SBATCH --job-name=deseq2
#SBATCH --account=<account-name>
#SBATCH --partition=<partition-name>
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --time=01:00:00          # <= 4 h keeps it valid under Scholar's default normal QoS
#SBATCH --output=%x_%j.out
module --force purge
module load r/<version>          # whatever research 01 settles on
Rscript analysis.R
```

Array: add `#SBATCH --array=1-N` and `--output=<name>_%A_%a.out`, and select inputs with `sed -n "${SLURM_ARRAY_TASK_ID}p" samples.txt`. Write outputs under `$RCAC_SCRATCH/...`.

Follow it with a short table or note: Gautschi/Negishi `cpu` (use the account names from `slist`); Scholar `-A scholar -p cpu`; Gilbreth has only GPU partitions, and its docs require a GPU and `--mem`. Recommend running CPU-only R work on Gautschi/Negishi/Scholar, or **escalate** whether Gilbreth belongs in the target list for the batch example at all (NEEDS CLARIFICATION). Make the "memory scales with cores (about 2 GB/core on the `cpu` partition)" claim only for Gautschi and Negishi.

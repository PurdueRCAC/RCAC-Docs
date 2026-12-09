---
title: Installing R packages
tags:
  - Life Sciences
  - R
  - Guides
search:
  boost: 1
---

On RCAC clusters, the `r-bioconductor` module runs R and Bioconductor inside a container and gives you a personal library. R installs packages into it automatically, so you do not need to create a package folder, pass a `lib=` argument, or edit `~/.Renviron`. For the full walkthrough, including RStudio, batch jobs and FAQs, see the [R, RStudio and r-bioconductor tutorial](../tutorials/r-bioconductor.md).

1.  **Load the module:**

    ```bash
    module --force purge
    module load biocontainers
    module load r-bioconductor/3.23-r-4.6.1
    ```

    `3.23-r-4.6.1` is the default on Gautschi, Negishi and Scholar, and the only version on Gilbreth. Use `module --force purge` rather than `module purge`: a plain purge leaves sticky modules loaded, and on some clusters these break programs inside containers.

    For single-cell work, the biocontainers module `r-scrnaseq` is also available. Run `module spider r-scrnaseq` to list its versions.

2.  **See where your packages go.** Run `.libPaths()` in R, or `Rscript -e '.libPaths()'` at the prompt:

    --8<-- "docs/snippets/r-library-locations.md"

3.  **Install the packages:**

    ```bash
    Rscript -e 'BiocManager::install("DESeq2")'
    Rscript -e 'install.packages("data.table")'
    ```

    _You can also run this within an R session, if you prefer:_

    ```r
    BiocManager::install("DESeq2")
    install.packages("data.table")
    ```

    You do not need a `lib=` argument. R installs into your personal library and tells you so:

    ```text
    Installing package into '/home/<username>/R/rcac-noble/3.23-4.6'
    (as 'lib' is unspecified)
    ```

    Most packages install as prebuilt Linux binaries, so they usually take a few seconds. Before installing, check whether a package is already there: `library(<package>)` loads it if it is in the image or the RCAC extras library.

    Install packages yourself first. If an install fails, email rcac-help@purdue.edu with the package name, the cluster, the module version, and the full error message.

    !!! note "Old `~/.Renviron` settings follow you"
        R reads your `~/.Renviron` inside the container. In testing on Negishi with `r-bioconductor/3.23-r-4.6.1`, an `R_LIBS_USER` line left over from an older setup was read, but the folder it added did not appear in `.libPaths()`. If you have such lines from an older guide, run `.libPaths()` to see what R actually uses, and comment the lines out if they cause problems.

4.  **Test the installation:**

    ```bash
    module --force purge
    module load biocontainers
    module load r-bioconductor/3.23-r-4.6.1
    ```

    and in an R session:

    ```r
    library(DESeq2)
    library(data.table)
    .libPaths()
    ```

    Both packages should load, and the first library listed should be `/home/<username>/R/rcac-noble/3.23-4.6`.

## Using RStudio

RStudio needs no library setup. In Open OnDemand on Negishi, Gautschi or Scholar, start the **RStudio (bioconductor)** app and select `R 4.6.1 / Bioconductor 3.23 (recommended)` as the R version. It uses the same container image and the same personal library as the module, so packages you install in RStudio are available in batch jobs, and the other way round.

In the RStudio console, run `.libPaths()` to check that `/home/<username>/R/rcac-noble/3.23-4.6` is listed first, then install packages as in step 3.

Gilbreth has no RStudio (bioconductor) app; on Gilbreth, use the module from a terminal. For step-by-step instructions with screenshots, see [RStudio in your browser](../tutorials/r-bioconductor.md#4-rstudio-in-your-browser-open-ondemand) in the tutorial.

[Back to Life Sciences](../index.md){ .md-button }

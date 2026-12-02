```text
[1] "/home/<username>/R/rcac-noble/3.23-4.6" "/opt/R/host-site-library"
[3] "/usr/local/lib/R/site-library"            "/usr/local/lib/R/library"
```

| Order | Location (`.libPaths()`) | What it holds | Can you install here? |
|---|---|---|---|
| 1 | `~/R/rcac-noble/3.23-4.6` | Your personal library for R 4.6.1 | Yes, this is the default |
| 2 | `/opt/R/host-site-library` | RCAC extras library, maintained by RCAC staff | No |
| 3 | `/usr/local/lib/R/site-library` | Packages built into the image (about 400) | No |
| 4 | `/usr/local/lib/R/library` | Base R | No |

R searches these in order and uses the first copy of a package it finds.

Two things to keep in mind:

- **Your personal library is per cluster.** The path `~/R/rcac-noble/3.23-4.6` is the same on every cluster, but each cluster has its own home directory. A package you install on Gautschi is not visible on Negishi; install it on each cluster you use.
- **Your personal library is per R version.** R 4.6.1 uses `~/R/rcac-noble/3.23-4.6`. Older R versions use other folders; for example, the legacy R 4.6.0 option in the RStudio app uses `~/R/x86_64-pc-linux-gnu-library/4.6`, because packages built for one do not work in the other. When you change R version, reinstall the packages you need.

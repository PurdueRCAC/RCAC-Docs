# MkDocs → Zensical migration: change record

**Date:** 2026-12-09 · **Branch:** `zensical` (from `main` @ `1edb33b1`) · **Status:** uncommitted, not yet merged

The site build moves from MkDocs 1.6.1 + Material for MkDocs 9.6.16 to **Zensical 0.1.6**
(zensical-ui 0.0.45 templates). Zensical reads the existing `mkdocs.yml` natively, so the config
file, `nav:`, and all content stay where they were.

## Compatibility assessment

Zensical's claim of broad MkDocs compatibility mostly holds for this site, but not fully:

| Feature | Under Zensical 0.1.6 |
|---|---|
| `mkdocs.yml` (nav, theme, extra, exclude_docs, extra_css/js, custom_dir, `!ENV`) | Works unchanged |
| Plugins: `search`, `blog`, `tags`, `rss`, `git-revision-date-localized`, `macros` | Native re-implementations; all our options accepted |
| Markdown extensions (`toc`, `admonition`, `attr_list`, `md_in_html`, `pymdownx.*`) | Work; emoji must use the `zensical.extensions.emoji` namespace |
| `main.py` macros (`define_env`) | Work |
| `on_post_page_macros` in `main.py` | **Not supported**: never called |
| `hooks:` | **Not supported** (ours, `hooks/socialmedia.py`, was already disabled) |
| Theme overrides (Material 9.6.16 copies) | **Broke**: templates render with MiniJinja; `page.file` and `page.is_homepage` don't exist; the nav model changed |
| Default look | Zensical defaults to the `modern` variant; ours needs `classic` |
| Pinned dependencies | Zensical 0.1.6 needs `pymdown-extensions>=11`, so installing it next to the old pins silently resolves to 0.0.31, which fails on nested blog `date:` front matter |

## Changes

### Build and dependencies
- **`requirements.txt`**: replaced the MkDocs/Material/plugin pins with `zensical==0.1.6` and
  its dependencies, plus `requests`, `pyyaml`, `markdown` and `jinja2` for `tools/`.
- **`Dockerfile.geddes-prod`**: `mkdocs build --verbose` → `zensical build --clean`
  (still `python:3.11-slim` → `nginx:alpine`, still `ENV CI=true` for revision dates).
- **`.gitignore`**: adds `/.cache/` (Zensical's build cache).

### `mkdocs.yml`
- `theme.variant: classic`, so `docs/stylesheets/*.css` keep applying as written.
- Emoji: `material.extensions.emoji.*` → `zensical.extensions.emoji.*`.

### Theme overrides (`overrides/`)
Each override was rebuilt on the zensical-ui template of the same name, then the RCAC changes
were re-applied. Every rebuilt file has a header naming the upstream version it tracks.

| File | Change |
|---|---|
| `base.html` | Upstream base + the keyboard-operable drawer overlay (`div role="button"`) |
| `main.html` | Homepage check `page.is_homepage` → `page.is_homepage or page.url == ""` (hero banner) |
| `partials/comments.html` | Giscus condition `page.file.src_uri.startswith('blog/posts')` → guarded `page.config.date.created` (blog posts only) |
| `partials/content.html` | **New.** Upstream content partial + HUBzero banner after the H1 and stamp after the body |
| `partials/hubzero-status.html` | **New.** Template port of the banner/stamp logic formerly in `main.py` (same wording) |
| `partials/logo.html` | Decorative logo `alt=""` |
| `partials/nav.html`, `nav-item.html`, `toc.html` | Upstream + `div role="button"` titles and "Expand …" labels |
| `partials/palette.html` | Upstream + `fieldset`/`legend` grouping and toggle `aria-label`s |
| `partials/source.html` | Unchanged (empty: hides the repo widget) |
| `partials/header.html`, `partials/search.html` | **Deleted.** Zensical's own versions already carry the labels; search is now Zensical's dialog |

### `main.py`
- Removed `on_post_page_macros` and its helpers (`_hubzero_banner`, `_hubzero_stamp`,
  `HUBZERO_VERSION`). The logic now lives in `overrides/partials/hubzero-status.html`.
  All `define_env` macros are unchanged.

### Content fixes
Zensical checks anchors as warnings (MkDocs only logged them at INFO), which surfaced six
broken links:
- `docs/userguides/depot/{faqs,overview,recover/manual}.md`: `#windows-network-drive--smb` → `#windows-network-drive-smb`
- `docs/userguides/fortress/faqs.md`: `#hsihtar-put-error--5-on-transfer` → `#hsihtar-put-error-5-on-transfer`
- `docs/userguides/hammer/faqs.md`: in-page anchor that never existed → `../fortress/faqs.md#hsihtar-unable-to-authenticate-user-with-remote-gateway-error-2-or-9`
- `docs/userguides/gautschi/run_jobs/examples/example_running_r_jobs.md`: `/docs/userguides/gautschi/run_jobs/index.md` → `../index.md`

### Site JavaScript
- `docs/assets/js/external-links.js`: skips `.md-icon` links (Zensical's edit/view buttons carry
  screen-reader text, so they were getting external-link icons) and pins the icon size inline.

### Documentation factory (`.agents/`) and docs
- **`bin/strict_check.py`**: parses Zensical output (`Warning:` + `╭─[ page ]` locator,
  `Error:`, tracebacks) and fails on `Macro rendering failed in …` (Zensical logs these but exits 0).
  Warnings normalize to `<message> [<page>]`. The legacy MkDocs format is still parsed.
- **Gate command** everywhere (skills, templates, invariants, methodology, rubric, getting-started):
  `.venv/bin/zensical build --clean 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py`.
  It deliberately omits `--strict`, because Zensical's strict mode aborts at the first warning.
- **Nav orphans**: docs no longer claim the build warns about them (it doesn't, and MkDocs
  `--strict` didn't by default either); they point to `grep -q '<page>.md' mkdocs.yml`.
- `settings.json` and the `docs-plan`/`docs-draft` skill allowlists: `.venv/bin/mkdocs` → `.venv/bin/zensical`.
- `strict-baseline.txt`: header rewritten; the baseline stays empty.
- `harness-log.md`: entry recording this change.
- **`AGENTS.md`** (CLAUDE.md): project description, commands, stack, repo map, invariant 8, deploy
  chain, CI note, and a new MiniJinja/macros caveat section.
- **`README.md`**: local setup with `uv`/venv and `zensical serve`.
- **`tools/hubzero/README.md`**: points to the new banner/stamp partial.

## Verification

| Check | Result |
|---|---|
| Build gate (`zensical build --clean \| strict_check.py`) | PASS: 0 warnings, 0 errors |
| Page set vs the MkDocs build | 1483 / 1483, identical paths |
| Article text, word-for-word, all pages | Only 6 pages differ outside the blog listings, all cosmetic (code-highlight tokens, image alt text, bold placement) |
| Sidebar nav links (Gautschi guide) | 865 / 865 |
| HUBzero banners / stamps | 2 / 411 in both builds |
| Homepage hero, Giscus (11 blog pages), RSS/JSON feeds, tags, extra CSS/JS | Present |
| Production mode (`CI=true`) | 1483 pages in ~3m20s; revision dates render; excluded pages stay excluded; 5 harmless git-date warnings (gilbreth gateway pages) |
| Screenshots, light and dark | Visual parity; no console errors |
| `tools/generate_breadcrumbs.py` | Runs; `breadcrumbs.json` unchanged |
| Docker image build | **Not run** (no Docker on the build host) |

## Visible differences after the switch
- The blog intro post (`pin: true`) is pinned to the top; Material 9.6.16 community ignored `pin`.
- Search is Zensical's button-style search dialog (Ctrl+K).
- None for page tags: Zensical renders them below the content by default, but
  `overrides/partials/content.html` moves them back above the title, where Material put them.
- Edit/view-source buttons carry an `aria-label` (`overrides/partials/actions.html`); upstream's
  visually-hidden text inherited the faint icon colour and failed contrast checks.

## Open items / risks
1. **`dev` branch deploy.** After merge, `sync_main_to_dev.yml` brings the Zensical-only
   `requirements.txt` to `dev`, while dev's `Dockerfile.geddes` presumably still runs
   `mkdocs build`, so the dev deploy is expected to break. The sync also merges with `-X ours`,
   so conflicting override hunks keep dev's Material-era versions. `dev` needs its own Zensical
   migration of its a11y layer.
2. **Production image** should be built and smoke-tested once before merging (merging to `main`
   deploys within ~5 minutes).
3. **Upgrading Zensical**: re-diff each file in `overrides/` against the new
   `zensical_ui/templates` and re-apply the RCAC changes; re-check `strict_check.py` against the
   new log format.
4. **AGENTS.md drift (pre-existing)**: it still describes a list of dev-only files that the sync
   workflow force-preserves; the workflow now preserves only `docs/index.md` and `.github/workflows/`.

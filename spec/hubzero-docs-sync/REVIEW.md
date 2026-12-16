# REVIEW — HUBzero documentation: final sync from hubzero-cms

> Adversarial QA by `docs-review`, run in an isolated/clean context. The correctness pass grades the
> branch diff against [`GOAL.md`](GOAL.md) + the invariants + the style guide **only** — it does not
> see `PLAN.md`/`TECH.md` (avoids grading-its-own-homework / plan-sycophancy). Every finding cites
> **evidence** — a build/render/link result or a direct read of the diff — not an assertion.

- **Reviewed commit:** b8fa00ce81aa572b7a92a21ef323f033098c3e4e  ·  **Base:** main  ·  **Date:** 2026-11-09
- **Verdict:** approved
- **Cycle:** 1 of ≤3

## Verification run

Commands actually executed by the blind reviewer (fresh subagent, denied PLAN/TECH/research/META) and
their outcomes. The working tree was left clean at the reviewed commit.

- `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py` →
  `PASS: no new --strict warnings (0 present, all in baseline of 0)`; build exit 0; no `WARNING`,
  `ERROR`, or `Traceback` in the log. The only nav-orphan INFO lines are the pre-existing
  `index.md, tags.md, templates.md`; none under `hubzero/`.
- `find site/hubzero -name index.html | wc -l` → **448**. `site/hubzero/{managers/installing,
  developers/aws, developers/tutorials, license}/` absent; `site/hubzero/sysadmins/` present.
  Landing "The books" links in order `sysadmins, managers, users, tools, developers, reference`.
- **R2 independent re-derivation** — a scratch script re-implementing upstream's
  `build_site.load_section` over `git ls-tree` at `cb28d5e8…` + `gh-pages/site.json`: upstream
  published pages 448 · local pages 448 · missing 0 · extra 0 · title mismatches 0 · `upstream:`
  path mismatches 0.
- **R4/R10 HTML sweep** of all 448 `site/hubzero/**/index.html` articles: images 188, empty/missing
  `alt` 0, missing image files 0, empty headings 0, pages with H1 count ≠ 1: 0, heading-level
  skips 0. The three GOAL-named images (`admin-menu-bar.png`, `maintenance-dashboard.png`,
  `spam-antispam-plugins.png`) resolve under `site/assets/images/hubzero/managers/media/`.
- **R6/R7** — `grep -rl 9c1a8c67 docs/hubzero` → 0; pages lacking the new pin `cb28d5e8…` → 0 of 448.
  Status stamps render per status (generated 154 / rewritten 268 / reviewed 23 / draft 1 / none 2),
  wording matching upstream `build_review_stamp` at the pin. `&lt;!-- status` visible in site → 0.
- **R8** — `tools/hubzero/import_docs.py check` and `check --final` → `check: PASS (448 pages; books:
  sysadmins, managers, users, tools, developers, reference)`, with the three expected
  `image … resolved by basename` notes. Full `import` + `tools/generate_breadcrumbs.py` then
  `git status --porcelain -- docs/hubzero docs/assets/images/hubzero docs/assets/data/breadcrumbs.json
  mkdocs.yml tools` → 0 lines (byte-identical re-import). Tree restored afterward.
- **R9** landing render — `<title>About Hubzero - RCAC Documentation</title>`, one H1; MIT bullet and
  provenance paragraph both link `blob/cb28d5e8…/LICENSE`; "maintained in" present; the "in the
  repository and is published" / "lives in" sentence absent; no `site/hubzero/license/`.
- **R5** — script over the 32 upstream `reference/api/*.md` vs rendered output: source endpoints 257,
  rendered endpoint `h2` 257; parameter-table row counts equal on every page.
- **R11** — `site/index.html` HUBzero card `href="hubzero/"`; source card links `hubzero/index.md`.
- **R12** — `hubzero.github.io` in `docs/hubzero` → 0. `help.hubzero.org` → 2 hits, both inside the
  fenced `composer.json` include (`developers/templates/packaging.md:237`,
  `developers/components/packaging.md:83`), exempt per the R12 amendment. Upstream's three
  `hubzero.github.io` references now point to `../index.md#about-the-documentation` /
  `#about-the-documentation` / the `/hubzero/` replacement.
- **R13** — `site/hubzero/users/publications/index.html` contains `Assigned to &lt;name&gt;`; raw
  `<name>` absent.
- **R1/§4** — `mkdocs.yml` nav region: System administrators, Hub managers, Hub users, Tools,
  Developers, Reference, Writing guide; all hunks inside the `>>>/<<< hubzero nav` markers.
  `generate_breadcrumbs.py` → 717 entries, `git diff` 0 lines, 16 `sysadmins` entries.
- **Invariants §2/§3/§7/§12** — `git diff --stat main...HEAD -- docs/stylesheets overrides
  docs/assets/js requirements.txt Dockerfile.geddes-prod k8s .github` → empty. `Co-Authored-By`
  in `git log main..HEAD` → 0; all 7 subjects are `[feature] Imperative…`. `render_macros: false`
  on 448/448 pages; the 5 pages containing literal `{{` keep it inside fences.
- Eyeballed article HTML of the landing page, `sysadmins/installing/`,
  `sysadmins/preparing/debian-12/`, `developers/conventions/php-style/`, `reference/api/answers/`,
  `users/publications/` — prose, tables and code blocks render with no stray markup.

Orchestrator sanity check (post hand-back): tree clean; `site/hubzero` 448 pages; license and aws
directories absent; `blob/cb28d5e8` on the landing page; `Assigned to &lt;name&gt;` rendered.

## Requirement → evidence matrix

| R-ID | Implemented by (file/commit) | Verified how | Status |
|------|------------------------------|--------------|--------|
| R1 | `mkdocs.yml` nav region; `docs/hubzero/index.md` (60aef283) | nav + landing link order vs `site.json` | ✅ |
| R2 | `tools/hubzero/import_docs.py`, `import.yml` `expected_pages: 448` | independent re-derivation from upstream tree: 448 = 448, 0 missing/extra/title mismatches; removed pages absent | ✅ |
| R3 | importer link rewriting | `--strict` PASS with empty baseline; importer `check` link/anchor pass | ✅ |
| R4 | `Resolver` basename fallback (60aef283) | 188 images, 0 empty alt, 0 missing files; 3 named images OK | ✅ |
| R5 | imported `reference/api/*` | 257/257 endpoint headings; parameter-table rows equal | ✅ |
| R6 | `hubzero:` front-matter + `main.py` stamp (b8fa00ce) | 448/448 carry the new pin, 0 carry the old; stamps render per status | ✅ |
| R7 | front-matter conversion | no metadata header text in `site/` | ✅ |
| R8 | importer + `import.yml` | full re-import + breadcrumbs → 0 porcelain lines | ✅ |
| R9 | `retitle`, `replacements:`, `about_block` (6f6a57d7) | landing render checks | ✅ |
| R10 | `drop_empty_headings` (bc2a1871) | 0 empty headings, 1 H1/page, 0 level skips across 448 pages | ✅ |
| R11 | `docs/index.md` card | `href="hubzero/"` in `site/index.html` | ✅ |
| R12 | `rewrite_pages_text`, `pages_targets`, `replacements:` | 0 `hubzero.github.io`; `help.hubzero.org` only in exempt fenced include | ✅ |
| R13 | `escape_unknown_tags` (bc2a1871) | `Assigned to &lt;name&gt;` rendered | ✅ |

Unmapped changes (possible scope creep): none of substance. The "About these docs" nav group
collapsing to a bare "Writing guide" entry follows from R9 (license page dropped); the home card
text naming system administrators follows from R1; the `memberimportarchive` nav label and the new
`massmail` reference page come from upstream titles/pages at the pin (R2).

## Findings

No CONFIRMED findings. Every candidate was refuted by command (an API-reference row-count
discrepancy was the checker counting a header row; the one "rewritten" stamp without "against" on
`reference/index.md` matches upstream's own stamp for a page with no `reviewed-against`; the
literal-`{{` count matched upstream file-for-file, all inside fences).

### [LOW/PLAUSIBLE] Landing "Status" bullet promises a per-page review list the section does not hold
- **Where:** `docs/hubzero/index.md` ("About the documentation" section, Status bullet)
- **Concern:** The bullet links `#about-the-documentation`, the section it sits in, with text
  saying it shows "which pages have been reviewed"; the section has no per-page list. This is
  exactly the mapping R12 specifies for upstream's status page, so it is contract-conformant.
  A reword is a later editorial choice for the HUBzero team, not a defect of this cycle.
- **Authoritative source to check:** GOAL R12 (status-page links → the landing section); Nick's call.

### [LOW/PLAUSIBLE] Writing guide still describes upstream's `gh-pages` pipeline
- **Where:** `docs/hubzero/style.md:15`, `:20`, `:161`
- **Concern:** The page describes `gh-pages/build_site.py` / `site.json` as the publishing pipeline.
  It is carry-through prose, explicitly out of scope by the GOAL non-goals ("not correcting or
  reviewing HUBzero content"). Worth a note for the HUBzero team's first edit cycle in RCAC-Docs.
- **Authoritative source to check:** `tools/hubzero/README.md` (the actual pipeline, until retired).

## Human-gate triggers

- Not triggered by a defect: there is no CONFIRMED finding. The diff does touch high-impact files
  (`mkdocs.yml` nav region, `main.py` status-stamp wording, `tools/hubzero/**`, regenerated
  `docs/assets/data/breadcrumbs.json`), all verified by execution above. Per GOAL, the PR is merged
  by Geoffrey Lentner, which is the normal sign-off for those paths. A merge to `main` auto-deploys
  within ~5 minutes; the four accepted 404s (`managers/installing`, `developers/aws`,
  `developers/tutorials`, `license`) go live with it.

## Optional completeness sub-pass (separate reviewer; may see TECH.md)

- Not run this cycle (not requested).

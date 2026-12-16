---
slug: hubzero-docs-sync
title: 'HUBzero documentation: final sync from hubzero-cms'
kind: feature
appetite: big
status: in_review
branch: feature/hubzero-docs-sync
base: main
current_phase: done
last_updated: '2026-12-16'
phases:
- id: P1
  name: 'Pin bump and structure: six books, root pages, nav, image fallback, config-driven
    final check'
  status: done
  satisfies:
  - R1
  - R2
  - R3
  - R4
  - R5
  - R6
  - R7
  - R8
  - R11
  depends_on: []
  parallel: false
  hammerable: false
  hill: downhill
  verify: .venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
    && grep -q 'hubzero/sysadmins/index.md' mkdocs.yml && HUBZERO_CMS="${HUBZERO_CMS:-../hubzero-cms}"
    .venv/bin/python tools/hubzero/import_docs.py check --final
- id: P2
  name: 'Landing page: About Hubzero title, maintained-here sentence, MIT notice,
    home card'
  status: done
  satisfies:
  - R9
  - R11
  - R12
  depends_on:
  - P1
  parallel: false
  hammerable: false
  hill: downhill
  verify: .venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
    && grep -q 'id="about-hubzero"' site/hubzero/index.html && grep -q 'blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/LICENSE'
    site/hubzero/index.html && ! grep -q 'in the repository and is published' site/hubzero/index.html
    && grep -q 'system administrators' docs/index.md && HUBZERO_CMS="${HUBZERO_CMS:-../hubzero-cms}"
    .venv/bin/python tools/hubzero/import_docs.py check --final
- id: P3
  name: 'Fold-in transforms: drop empty generated headings, escape unknown-element
    placeholders, extend check'
  status: done
  satisfies:
  - R10
  - R12
  - R13
  depends_on:
  - P2
  parallel: false
  hammerable: false
  hill: downhill
  verify: .venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
    && grep -q 'Assigned to &lt;name&gt;' site/hubzero/users/publications/index.html
    && ! grep -rq 'id="_1"' site/hubzero/reference/configuration/plugins/ && HUBZERO_CMS="${HUBZERO_CMS:-../hubzero-cms}"
    .venv/bin/python tools/hubzero/import_docs.py check --final
- id: P4
  name: 'Integration: banner wording in main.py, a11y sweep, growth, README, upstream
    note'
  status: done
  satisfies:
  - R3
  - R6
  - R8
  - R10
  depends_on:
  - P3
  parallel: false
  hammerable: false
  hill: downhill
  verify: .venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
    && grep -q 'carried over from the earlier documentation' main.py && ! grep -q
    'help.hubzero.org' main.py && HUBZERO_CMS="${HUBZERO_CMS:-../hubzero-cms}" .venv/bin/python
    tools/hubzero/import_docs.py check --final
review:
  last_reviewed_commit: a04984455ba20495dc3aec6550f85a102b73b740
  verdict: approved
  blocked_reason: ''
---
# TECH.md — HUBzero documentation: final sync from hubzero-cms

The **context engine and finite-state machine** for authoring this job. The YAML frontmatter
above is the resume ground-truth (read it with
`.venv/bin/python .agents/factory/bin/next_phase.py spec/hubzero-docs-sync/TECH.md`); the
per-phase checklists below are the work. `docs-draft` executes the next actionable phase, runs its
`verify:` command, updates state via `.venv/bin/python .agents/factory/bin/set_phase.py …`, and
makes one atomic content+state commit. Run from the repo root through `.venv/bin/`.

- **Vision / requirements (locked):** [`GOAL.md`](GOAL.md). R-IDs are the contract (R12 amended
  2026-11-09 with sign-off).
- **Authoritative design:** [`PLAN.md`](PLAN.md).
- **Backing research:** [`research/00-digest.md`](research/00-digest.md) and briefs 01–05.
- **First port's record** (what the importer already does and why):
  [`../hubzero-docs/`](../hubzero-docs/).

## Frontmatter field reference

- `base`: the branch this merges into: **`main`** (trunk and production).
- `status` (top): `planned | in_progress | blocked | in_review | done`
- `appetite`: `small | big`. Caps phase count and draft-iteration budget (circuit breaker).
- phase `status`: `pending | in_progress | done | blocked`
- `satisfies`: GOAL R-IDs this phase delivers (traceability anchor for `docs-review`).
- `depends_on`: phase ids that must be `done` first.
- `parallel`: every phase is `false`. Each one changes the importer and re-imports the whole
  tree, rewriting `mkdocs.yml`'s nav region.
- `hammerable`: every phase is `false`. R2 requires every source page and R8 a byte-identical
  re-import, so scope-hammering may cut render polish, never pages, rules, or the gate.
- `hill`: `uphill` → `crest` → `downhill`. A phase stuck `uphill` across drafts escalates.
- `verify`: the `--strict` gate, then phase-specific greps on `site/`, then
  `import_docs.py check --final`. `check` reads `site/`, so it runs after the build, and it needs
  the local clone at `HUBZERO_CMS` (defaults to `../hubzero-cms`, this session's clone). All six
  books are enabled from P1, so `--final` applies from P1.

## Conventions (apply to every phase)

- Voice, archetype conventions, and load-bearing rules come from
  [`../../AGENTS.md`](../../AGENTS.md) (the constitution),
  [`../../.agents/factory/style-guide.md`](../../.agents/factory/style-guide.md), and
  [`../../.agents/factory/invariants.md`](../../.agents/factory/invariants.md).
- One phase per `docs-draft` invocation; one atomic commit with **both** content and the
  `TECH.md` state change. Subjects: `[feature] Draft hubzero-docs-sync P<n>: …`.
- **No `Co-Authored-By` trailer.**
- **hubzero-cms is read-only input.** Never write to `$HUBZERO_CMS`, never change its checkout.
  The importer reads blobs at the pinned SHA.
- **Never hand-edit `docs/hubzero/**`, `docs/assets/images/hubzero/**`, or the nav region.**
  Every fix lands as an importer rule, then a re-import. The one hand edit this job makes outside
  `tools/` and `main.py` is the home-card sentence in `docs/index.md` (P2).
- **Every phase ends with a full re-import:** `HUBZERO_CMS=… .venv/bin/python tools/hubzero/import_docs.py import`,
  then `.venv/bin/python tools/generate_breadcrumbs.py`, then the verify command. Record the
  `import` stat line in the commit body; the new stats must equal the measured counts
  (`empty-headings` 15, `escaped-tags` 1, `replacements` 1, `retitled` 1, `images-by-basename` 3
  at NEW) once their rule exists.
- Pinned source commit: `cb28d5e87fb71b3c414835b4e473ba54049c6f01` (`tools/hubzero/import.yml`),
  never the clone's HEAD.
- `git add` by explicit path (`docs/hubzero docs/assets/images/hubzero docs/assets/data/breadcrumbs.json mkdocs.yml tools/hubzero spec/hubzero-docs-sync …`),
  never `-A` or `.`: the command sandbox shows phantom untracked dotfiles in the repo root.

---

## Phase P1 — Pin bump and structure
**Satisfies:** R1, R2, R3, R4, R5, R6, R7, R8, R11 · **Depends on:** —
**Goal:** the section is re-imported at NEW with six books, two root pages, a flattened nav, the
three wrong-depth images displayed, and `check --final` driven by config. The landing still shows
upstream's H1 (P2 retitles it).

- [x] `tools/hubzero/import.yml`: `commit` → `cb28d5e87fb71b3c414835b4e473ba54049c6f01`;
      `{slug: sysadmins, title: System administrators, dir: docs/sysadmins}` first in `all_books`
      and first in `books`; `root_pages` → `docs/index.md` (title About Hubzero, landing) and
      `docs/STYLE.md`; delete the `docs/LICENSE.md` entry; `pages_targets: status/:
      docs/index.md#about-the-documentation`; add `expected_pages: 448`; update the comments
      (six books, no `docs/plan/`).
- [x] `import_docs.py` parity: `LANDING_NAMES = ("index.md", "readme.md")` and the
      `load_section` probe order; `SKIP_DOC_DIRS = {"_tools"}`
      ([`research/02`](research/02-upstream-renderer.md) §1 rows 1–2).
- [x] `about_block`: the MIT link becomes `{repo}/blob/{commit}/LICENSE` (the full paragraph
      rewrite is P2; this phase only removes the broken `license.md` link that `--strict` flags).
- [x] `build_nav`: emit non-landing root pages directly after the books; remove `ABOUT_GROUP`.
- [x] `Resolver`: a missing relative **image** target falls back to `docs/<book>/media/<basename>`
      when that blob exists (warning "resolved by basename"); stat `images-by-basename`.
- [x] `run_check`: `--final` asserts every `all_books` slug is enabled and
      `len(pages) == config["expected_pages"]`; R4 also fails on an `<img>` whose `src` contains
      `github.com/hubzero/hubzero-cms/tree/`. `main()` `--final` help text updated.
- [x] Re-import; `tools/generate_breadcrumbs.py`; build; confirm the import stats
      (448 pages, 170 assets, six books, `images-by-basename: 3`, 0 GitHub fallbacks).
- [x] Render check (`mkdocs serve`): `sysadmins/` landing and `sysadmins/preparing/docker/`
      (caddyfile/dockerfile fences), `managers/getting-started/administrator-interface/` and
      `managers/spam/` (images display), `managers/security/` (split chapter), nav shows Writing
      guide directly under HUBzero.
- **Verify:** `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py && grep -q 'hubzero/sysadmins/index.md' mkdocs.yml && HUBZERO_CMS="${HUBZERO_CMS:-../hubzero-cms}" .venv/bin/python tools/hubzero/import_docs.py check --final`
- **Touches:** `tools/hubzero/**`, `docs/hubzero/**`, `docs/assets/images/hubzero/**`,
  `mkdocs.yml`, `docs/assets/data/breadcrumbs.json`.

## Phase P2 — Landing page
**Satisfies:** R9, R11, R12 · **Depends on:** P1
**Goal:** the landing is titled About Hubzero, credits the project, carries the MIT notice linking
the pinned `LICENSE`, says the pages are maintained in RCAC-Docs, and no longer says the Markdown
lives in the hubzero-cms repository. The home card names system administrators.

- [x] `build_model`: root-page title precedence `entry.get("title") or first_heading(body)`.
- [x] `retitle(lines, kinds, title)` transform before `add_heading_ids`: rewrite the first
      text-kind H1 to `# {page.title}` when it differs; stat `retitled` (expect 1).
- [x] `import.yml` `replacements:` map and `apply_replacements()` on the raw body before
      `expand_includes`: whitespace-normalised, exactly one match or `ImportError_`; the
      `docs/index.md` entry replaces the "The source is Markdown under `docs/` in the repository
      and is published at https://hubzero.github.io/hubzero-cms/." sentence with "The pages are
      maintained in the [RCAC-Docs repository](https://github.com/PurdueRCAC/RCAC-Docs) and
      published at https://docs.rcac.purdue.edu/hubzero/."; stat `replacements` (expect 1).
- [x] `about_block`: the new paragraph from PLAN §2 item 9 (credit to HUBzero and Purdue, import
      at the pin, maintained here by the HUBzero team, MIT link to the pinned `LICENSE`).
- [x] `docs/index.md` home card sentence: "…with guides for system administrators, hub managers,
      hub users, tool developers, and CMS developers, and the REST API reference." (hand edit).
- [x] Re-import; breadcrumbs; build. Render check: landing `<title>`/H1 "About Hubzero", the
      about paragraph, the License bullet → GitHub blob at the pin, the Status bullet →
      `#about-the-documentation`, six book links; home card.
- **Verify:** `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py && grep -q 'id="about-hubzero"' site/hubzero/index.html && grep -q 'blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/LICENSE' site/hubzero/index.html && ! grep -q 'in the repository and is published' site/hubzero/index.html && grep -q 'system administrators' docs/index.md && HUBZERO_CMS="${HUBZERO_CMS:-../hubzero-cms}" .venv/bin/python tools/hubzero/import_docs.py check --final`
- **Touches:** `tools/hubzero/**`, `docs/hubzero/index.md` (via import), `docs/index.md`,
  `docs/assets/data/breadcrumbs.json`.

## Phase P3 — Fold-in transforms
**Satisfies:** R10, R12, R13 · **Depends on:** P2
**Goal:** no heading without text, the `<name>` placeholder visible, and `check` asserting both
plus the amended R12.

- [x] `drop_empty_headings(lines, kinds)` as the first transform after `line_kinds`: regex
      `^ {0,3}#{1,6}(?:[ \t]+#*)?[ \t]*$` on text-kind lines, drop the line and the blank it
      leaves, return lines and kinds together; stat `empty-headings` (expect 15:
      `reference/configuration/plugins/cron.md` ×11, `courses.md` ×4).
- [x] `escape_unknown_tags(lines, kinds)` before `neutralize_shortcodes`: `TAGISH_RE`, HTML
      living-standard element list, masks for code spans, link destinations and bare URLs; stat
      `escaped-tags` (expect 1: `users/18-publications.md:282`).
- [x] `run_check`: `SiteParser` tracks h1–h6 → R10 "heading with no text" inside `<article>`;
      R13 "unknown element" for a start tag inside `<article>` not in the element list; R12 scans
      text-kind lines of the committed body for the GitHub Pages host **and** `help.hubzero.org`
      (code samples exempt, GOAL amendment).
- [x] Re-import; breadcrumbs; build. Render check: cron and courses plugin pages (parameter tables
      sit under their plugin H2, no stray `¶`), publications curation table ("Assigned to <name>"
      visible), the `<a id>` headings in `users/usage/` and `managers/maintenance/cron/` still
      render as anchors, the packaging pages' `composer.json` sample unchanged.
- **Verify:** `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py && grep -q 'Assigned to &lt;name&gt;' site/hubzero/users/publications/index.html && ! grep -rq 'id="_1"' site/hubzero/reference/configuration/plugins/ && HUBZERO_CMS="${HUBZERO_CMS:-../hubzero-cms}" .venv/bin/python tools/hubzero/import_docs.py check --final`
- **Touches:** `tools/hubzero/**`, `docs/hubzero/**` (via import), `docs/assets/data/breadcrumbs.json`.

## Phase P4 — Integration
**Satisfies:** R3, R6, R8, R10 · **Depends on:** P3
**Goal:** the hook's banner matches upstream, the whole section passes the a11y sweep and
`check --final`, the importer's README describes the finished state, and the upstream note is
drafted.

- [x] `main.py` `_hubzero_banner`: `imported`/`merged` text → "This page was carried over from
      the earlier documentation and has not been checked against Hubzero 2.4."; drop the
      help.hubzero.org link and the `source`/`modified`/`source-state`/`merged-from` clauses; the
      draft banner and the stamps stay. Verify with a throwaway `status: imported` page (built,
      not committed); record the rendered text in the commit body.
- [x] a11y sweep per the review rubric on all 448 built pages: one H1, no skips, image alt, no
      empty headings, admonition titles, table headers, no vague link text.
- [x] Measure `site/search/search_index.json` and `site/` HTML count; record in the commit body
      (non-goal, for the record).
- [x] `tools/hubzero/README.md`: six books, 448 pages, root pages `index.md`/`style.md`, the
      `replacements:` and `expected_pages:` keys, the new rules, "touch-up re-import done", and
      "After the handover" as the next refactor cycle.
- [x] Draft (don't send) `spec/hubzero-docs-sync/upstream-note.md` for Nick: the three wrong
      image depths, `gen_config_reference.py`'s empty-fieldset heading, the `<name>` placeholder
      (fixed here, still wrong upstream), F6 (empty code spans, wrapped bold run).
- [x] Final re-import must be a no-op (R8): `import` then `git status --porcelain -- docs mkdocs.yml`
      empty.
- **Verify:** `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py && grep -q 'carried over from the earlier documentation' main.py && ! grep -q 'help.hubzero.org' main.py && HUBZERO_CMS="${HUBZERO_CMS:-../hubzero-cms}" .venv/bin/python tools/hubzero/import_docs.py check --final`
- **Touches:** `main.py`, `tools/hubzero/README.md`, `spec/hubzero-docs-sync/upstream-note.md`.

---

## How `docs-draft` drives this

1. `next_phase.py` prints the next actionable phase (statuses are authoritative; the
   `current_phase` pointer is reconciled against them).
2. Pre-flight: clean tree, on `branch`, `base` (`main`) reachable, the uv-synced `.venv` present
   (`.venv/bin/python -c "import yaml, mkdocs"`), and `$HUBZERO_CMS` (or `../hubzero-cms`) has the
   pinned commit (`git -C … cat-file -e cb28d5e87fb71b3c414835b4e473ba54049c6f01^{commit}`).
3. Execute every `[ ]` in the phase (consult `PLAN.md` / `research/` for detail).
4. Run the phase's `verify:` command. Never advance on a checkbox alone.
5. Amend this file freely if reality diverges (regenerate frontmatter with `set_phase.py`; note
   the amendment in the commit body). STOP and escalate only on a **`GOAL.md` contradiction**.
6. Mark the phase `done`, advance `current_phase`, `--touch`; one `[feature]` commit; stop and
   report.

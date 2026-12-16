# 03 — Importer dry run at the new pin

Dry run of `tools/hubzero/import_docs.py` re-importing at
`NEW = cb28d5e87fb71b3c414835b4e473ba54049c6f01` (committed tree is at
`OLD = 9c1a8c678002bdfb41860f90915a3589ab60339e`). Everything below ran in a scratch
copy (`git archive HEAD` of `feature/hubzero-docs-sync`) with the repo's `.venv`; the
hubzero-cms clone was read only via `git cat-file`. Nothing in the repository was changed.

**Headline.** The config-only bump runs to completion without a traceback. Three small
changes get a clean `--strict` build and a passing `check`: two in `import.yml` (the
`pages_targets` source path, besides the planned edits) and one in `import_docs.py`
(the landing-page provenance paragraph still linked `license.md`). `check --final`
fails on exactly one rule: the hard-coded 416. Output: 448 pages, 170 assets,
six books; `--strict` has zero warnings and zero errors.

## Stage A — config-only bump: ran, but produced two defects it did not flag as errors

- Run 1 (planned edits only: `commit`, `sysadmins` first in `all_books` and in `books`,
  landing source `docs/index.md`, license root page removed): **exit 0**, no traceback,
  no `ImportError_`. `LANDING_NAMES`/`load_section` already accept `index.md` (verified:
  42 `index.md` landings at NEW, 34 `README.md` at OLD, all picked up).
- Defect 1 (visible in the run-1 warnings): `pages_targets: status/: docs/README.md#…`
  no longer resolves (docs/README.md does not exist at NEW), so the two
  `hubzero.github.io/hubzero-cms/status/` links on `docs/index.md` and
  `docs/developers/18-contributing.md` were left pointing at GitHub Pages (4 warnings
  "GitHub Pages link with no page here"). `check` would later flag these as R12.
- Defect 2 (visible only at build time): `about_block()` in `import_docs.py` appends
  `… released under the [MIT License](license.md).` to the landing page. With the
  license page gone this is a broken relative link; `mkdocs build --strict` reports it
  as the one new warning (Stage B, build 1).
- Run 2 (after fix 1) and run 3 (after fix 2) both exit 0 with identical stats.

Final stdout (run 3), unreferenced list elided to the appendix:

```
Imported 448 pages and 170 assets from cb28d5e8 (books: sysadmins, managers, users, tools, developers, reference).
  explicit heading ids: 1106; callouts: 794; list lines re-indented: 3010; blank lines before lists: 3; blank lines after tables: 1; blank lines between list items: 9; shortcodes kept literal: 36; table code pipes: 1; resumed ordered lists: 2; links to not-yet-imported pages (GitHub): 0; GitHub Pages references repointed: 3
  42 unreferenced files in enabled books (not copied):
    docs/managers/media/admin-menu-bar.png
    … (41 more; appendix A)
  warning: docs/managers/01-getting-started/01-administrator-interface.md: link to missing file '../../media/maintenance-dashboard.png'; linked its directory 'docs'
  warning: docs/managers/01-getting-started/01-administrator-interface.md: link to missing file '../../media/admin-menu-bar.png'; linked its directory 'docs'
  warning: docs/managers/11-spam.md: link to missing file '../media/spam-antispam-plugins.png'; linked its directory 'docs'
Next: .venv/bin/python tools/generate_breadcrumbs.py
```

- Page count 448 = 2 root pages + 16 sysadmins + 95 managers + 38 users + 34 tools +
  108 developers + 155 reference (matches `.md` counts in the upstream tree).
- The three warnings are **new upstream defects** (none existed at OLD): two relative
  image paths in the new `01-getting-started/` chapter folder climb one directory too
  far (`../../media/` where `../media/` is meant), and `11-spam.md` uses `../media/`
  for a file that lives in `docs/managers/media/`. The importer's fallback turns each
  into `<img src="https://github.com/hubzero/hubzero-cms/tree/<NEW>/docs">`, i.e. a
  broken image with intact alt text (confirmed in Stage D). Worth reporting upstream;
  the files themselves are present (`admin-menu-bar.png`, `spam-antispam-plugins.png`
  are in the unreferenced list; `maintenance-dashboard.png` is referenced correctly by
  two other pages so it is copied).
- Nav region in `mkdocs.yml`: 453 lines before → **493 lines** after (markers
  included); `git diff --stat mkdocs.yml`: +51/−11.

### Candidate change 1 — `tools/hubzero/import.yml` (planned edits + `pages_targets`)

```diff
-commit: 9c1a8c678002bdfb41860f90915a3589ab60339e
+commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
@@ pages_targets:
-  status/: docs/README.md#about-the-documentation
+  status/: docs/index.md#about-the-documentation
@@ all_books:
+  - {slug: sysadmins, title: System administrators, dir: docs/sysadmins}
   - {slug: managers, title: Hub managers, dir: docs/managers}
@@
-books: [managers, users, tools, developers, reference]
+books: [sysadmins, managers, users, tools, developers, reference]
@@ root_pages:
-  - {source: docs/README.md, output: hubzero/index.md, title: About Hubzero, landing: true}
+  - {source: docs/index.md, output: hubzero/index.md, title: About Hubzero, landing: true}
   - {source: docs/STYLE.md, output: hubzero/style.md, title: Writing guide}
-  - {source: docs/LICENSE.md, output: hubzero/license.md, title: License}
```

(The comments near `books:`/`all_books:` still say "five"; cosmetic.)

### Candidate change 2 — `tools/hubzero/import_docs.py`, `about_block()` (~line 945)

```diff
         f"[`{commit[:8]}`]({repo}/tree/{commit}/docs), and the HUBzero team maintains them "
-        "here. Like the HUBzero code, they are released under the [MIT License](license.md).\n"
+        "here. Like the HUBzero code, they are released under the "
+        f"[MIT License]({repo}/blob/{commit}/LICENSE).\n"
     )
```

Upstream's own `docs/index.md` already has `- [License](../LICENSE) — MIT, the same as
the code.`, which the resolver turns into the same GitHub blob link, so the landing
page carries the MIT notice twice (once from upstream, once from `about_block`).
The planner may prefer to drop the sentence from `about_block` instead.

### Candidate change 3 — not applied; needed for `check --final` (Stage B)

`import_docs.py` line 1187–1188 (`if len(pages) != 416` / message), line 1354
(`--final` help "all five books, 416 pages"), and `README.md` lines 11, 42, 92
(`license.md`, "416 pages", "all five books"); docstring at line 280 and 938–939
mention README/LICENSE. Either bump 416 → 448 or make the count a config value
(`expected_pages:` in `import.yml`).

## Stage B — build and check: clean after the two fixes; `--final` fails only on 416

- Breadcrumbs: `tools/generate_breadcrumbs.py` resolves `ROOT_DIR` from its own file
  location (line 59), so running the copy's script writes the copy's
  `docs/assets/data/breadcrumbs.json`: 717 entries, 448 under `hubzero/`.
- Build 1 (before candidate change 2): `strict_check` **FAIL**, one new warning:
  `Doc file 'hubzero/index.md' contains a link 'license.md', but the target
  'hubzero/license.md' is not found among documentation files.` No other
  WARNING/ERROR lines at all (hubzero or otherwise); `mkdocs` "Aborted with 1 warnings".
- Build 2 (after candidate change 2): `strict_check` **PASS** ("0 present, all in
  baseline of 0"), `mkdocs exit=0`, "Documentation built in 50.03 seconds". Zero
  WARNING/ERROR lines mentioning hubzero. (The only noise is three `SyntaxWarning:
  invalid escape sequence` INFO lines from `main.py` on first compile; pre-existing,
  not hubzero.)
- `import_docs.py check` → **exit 0**: `check: PASS (448 pages; books: sysadmins,
  managers, users, tools, developers, reference)` plus the three `note:` lines
  repeating the missing-image warnings. Note that R4 did not catch the three
  `<img src="https://github.com/…/tree/…/docs">` fallbacks: the image check only
  verifies `/assets/…` sources exist. A planner may want R4 to also flag `tree/`
  image sources.
- `import_docs.py check --final` → **exit 1**, exactly one finding:
  `FAIL R2 --final: 448 pages, expected 416` / `check: 1 finding(s)`. The "every book
  is enabled" rule passes (all six in `books:`), R1 (landing links every book's
  `index.md` relatively) passes, R11 (home card) passes, R3 --final (no docs page
  still on GitHub) passes.

## Stage C — diff vs the committed tree: 42 added / 10 deleted / 406 modified pages; images almost wholly replaced

Snapshot: committed tree = 416 pages, 146 assets (11 MB). After import = 448 pages,
170 assets (13 MB).

| | count | notes |
|---|---|---|
| pages added | 42 | sysadmins 16, developers 11, managers 8, users 6, reference 1 (`configuration/components/massmail.md`) |
| pages deleted | 10 | list below |
| pages modified | 406 | 36 change **only** the front-matter `commit:` line; 39 more change only other front-matter (legacy `source`/`source-id`/`imported`/`modified` fields dropped upstream, `upstream:` path changes); 331 have body changes |
| of the 331 body changes | 105 | body byte-identical after normalising the pinned SHA in GitHub `blob/` links (mostly `reference/`) |
| | 122 | identical after also normalising `#Lnnn` line anchors |
| | ~209 | real prose changes (upstream `docs/` diff OLD→NEW: 661 files, +11279/−10479). 75 pages gain a `screenshots:` meta field; copy diff over modified pages is +13881/−3753 lines |
| images added | 150 (11.3 MB) | 74 managers/media, 70 users/media, 5 sysadmins/media, 1 developers/media |
| images deleted | 126 (9.0 MB) | 84 managers, 38 users, 3 developers, 1 tools; **0** basenames in common — upstream re-shot and renamed its screenshots |
| images modified | 2 | |

Deleted output pages (all expected: three upstream deletions, the license page, and
six chapters that became folders):

```
docs/hubzero/license.md
docs/hubzero/managers/installing.md        (upstream 00-installing.md deleted; content now in sysadmins/)
docs/hubzero/developers/aws.md             (upstream 17-aws.md deleted)
docs/hubzero/developers/tutorials.md       (upstream 02-tutorials.md deleted)
docs/hubzero/managers/getting-started.md   -> managers/getting-started/index.md + 3 children
docs/hubzero/managers/security.md          -> managers/security/index.md + 3 children
docs/hubzero/users/courses.md              -> users/courses/index.md + 2 children
docs/hubzero/users/projects.md             -> users/projects/index.md + 2 children
docs/hubzero/developers/database.md        -> developers/database/index.md + 4 children
docs/hubzero/developers/conventions.md     -> developers/conventions/index.md + 5 children
```

Chapter splits land as `<chapter>/index.md` plus children, and the nav nests them
(e.g. `"Security considerations":` → `hubzero/managers/security/index.md`, "Security
questions", "Operating system hardening", "Hardening the CMS"). The sysadmins book
is 16 pages: `index.md`, `installing.md`, `preparing/index.md` + 10 OS pages,
`installing-the-hub.md`, `upgrading.md`, `docker-image.md`. One nav title changed:
"Member import (archive)" → "Member import: changes from earlier instructions". The
"About these docs" group shrinks to the Writing guide alone.

Old URLs that now 404 without redirects: `/hubzero/license/`, `/hubzero/managers/installing/`,
`/hubzero/developers/aws/`, `/hubzero/developers/tutorials/`. The six split chapters keep
their URL (`X.md` and `X/index.md` both render at `/hubzero/…/X/`).

## Stage D — spot checks on the built copy: as expected, one leak, no regressions

- `site/hubzero/sysadmins/index.html` exists (359 KB). The landing page's `<article>`
  links all six books relatively (`sysadmins/` 1, `managers/` 1, `users/` 2, `tools/` 2,
  `developers/` 1, `reference/` 2).
- Landing `<h1>`: **"Hubzero documentation"** (upstream's new H1; was "About Hubzero"
  as the `title` in `import.yml`/site.json — the importer uses `first_heading`, so the
  nav/`<title>` follow the H1). `<title>`: "Hubzero documentation - RCAC Documentation".
  "MIT License" links to `github.com/hubzero/hubzero-cms/blob/<NEW>/LICENSE`.
- Literal "```" outside `<pre>/<code>`: **0** files. `twemoji` images: **0**.
  `{{` outside code: **0** files.
- `<name>` leakage: **1** file, `users/publications/index.html` (raw `<name>` tag in
  "Assigned to <name>"), as expected at this stage.
- Empty `<h3>`: **15** — 11 in `reference/configuration/plugins/cron/`, 4 in
  `reference/configuration/plugins/courses/` (`<h3 id="_1">…</h3>` with only the
  permalink), as expected.
- `help.hubzero.org`: **2** occurrences (both the bare URL in an attribute in
  `developers/templates/packaging/` and `developers/components/packaging/`; not links to
  docs). `hubzero.github.io`: **0**. Links to `/hubzero/license/`: **0**.
- `<a href>` into `github.com/hubzero/hubzero-cms/blob/<NEW>`: **1650**. Any mention of
  the OLD SHA anywhere under `site/hubzero/`: **0**.
- Broken-image fallbacks (`<img src="https://github.com/…/tree/<NEW>/docs">`): 2 files,
  `managers/spam/` (1 img) and `managers/getting-started/administrator-interface/` (2 img).

## Stage E — size, for the record

- `site/search/search_index.json`: **7,506,126 bytes** (7.2 MiB).
- HTML files under `site/`: **1505**; under `site/hubzero/`: **448**.
- `site/` 653 MB total; `site/hubzero/` 165 MB; `site/assets/images/hubzero/` 13 MB.

## Appendix A — the 42 unreferenced files (not copied)

<details><summary>42 paths</summary>

```
docs/managers/media/admin-menu-bar.png          (referenced with a wrong relative path, see Stage A)
docs/managers/media/events-210event.png
docs/managers/media/publications-curation1.png
docs/managers/media/publications-pub-batch-1.png
docs/managers/media/spam-antispam-plugins.png   (referenced with a wrong relative path, see Stage A)
docs/managers/media/storefront-createsku1.png … storefront-createsku7.png   (7 files)
docs/managers/media/storefront-picture1.png … storefront-picture13.png      (13 files)
docs/users/media/curation-pub-cur-6.png
docs/users/media/curation-pub-cur-8.png
docs/users/media/curation-publicationscuration-pendingapproval.png
docs/users/media/publications-210publications.png
docs/users/media/resources-210resources.png
docs/users/media/storefront-comhublogin10.png, -11, -13, -4, -7            (5 files)
docs/users/media/users-tools2.gif
docs/tools/media/gettingstarted-tools2.gif
docs/tools/media/process-rappture-01.png
docs/developers/media/languages-210langman.png, 2, 3, 4                     (4 files)
```

</details>

## Appendix B — pages deleted upstream between OLD and NEW (`docs/**/*.md`, excluding `docs/plan/` and README→index renames)

```
docs/LICENSE.md
docs/developers/02-tutorials.md
docs/developers/06-database.md      (split into 06-database/)
docs/developers/17-aws.md
docs/developers/19-conventions.md   (split into 19-conventions/)
docs/managers/00-installing.md
docs/managers/01-getting-started.md (split into 01-getting-started/)
docs/users/02-courses.md            (split into 02-courses/)
docs/users/16-projects.md           (split into 16-projects/)
```

(`docs/managers/security.md` → `security/` likewise; it was a rename with the same
prefix so it does not appear in the delete-only filter.)

## Appendix C — scratch artefacts

Scratch copy and logs:
`/tmp/claude-1000/-home-su-nkisseberth-hubzero-refresh-RCAC-Docs/74217694-771b-4d52-ade8-48ca00177896/scratchpad/agent03/`
(`copy/` = imported + built tree; `importA.log`, `importA2.log`, `importA3.log`,
`build1.log`, `strict1.log`, `build2.log`, `strict2.log`, `check.log`, `checkfinal.log`).

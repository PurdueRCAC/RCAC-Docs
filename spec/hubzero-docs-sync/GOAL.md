# GOAL — HUBzero documentation: final sync from hubzero-cms

> **Origin spec.** The *what* and *why* — the locked contract `docs-review` grades against.
> The *how* lives in [`PLAN.md`](PLAN.md) and [`TECH.md`](TECH.md) (written by `docs-plan`).

- **slug:** hubzero-docs-sync
- **kind:** feature
- **appetite:** big

## Problem

The HUBzero documentation went live at `/hubzero/` on 2026-11-02 (PR #312): 416 pages in five
books, imported by `tools/hubzero/import_docs.py` from `hubzero/hubzero-cms` (`2.4-main`, `docs/`)
at commit `9c1a8c67`. Since that pin Nick Kisseberth has kept polishing the source in hubzero-cms:
55 commits touch `docs/` (Oct 27 – Nov 9), changing 655 files. The section on docs.rcac.purdue.edu
is now a week behind the material it is meant to be the canonical home of. Among the changes:

- a sixth book, **System administrators** (`docs/sysadmins/`, 16 pages), listed first in
  upstream's `gh-pages/site.json`, which absorbs the old `managers/00-installing.md`;
- `README.md` renamed to `index.md` throughout, and six single-file chapters split into folders
  (`developers/06-database`, `developers/19-conventions`, `managers/01-getting-started`,
  `users/02-courses`, `users/16-projects`, `managers/security`);
- `docs/LICENSE.md` and `docs/plan/` removed, upstream's own site now linking the repository's
  MIT `LICENSE`; `developers/17-aws.md` and `developers/02-tutorials.md` removed;
- every `help.hubzero.org` reference gone (239 files at the pin, none at head), and new
  screenshots across the books.

The first port's review also left four findings for human triage that upstream has not fixed
(`spec/hubzero-docs/REVIEW.md` F4, F7, F8; `upstream-note.md` defect 1).

This is the **last translation** from hubzero-cms. After it lands, RCAC-Docs is the only home of
the HUBzero documentation and the HUBzero team edits the pages here.

## Outcome / vision

A reader of docs.rcac.purdue.edu/hubzero/ sees what the hubzero-cms source says at the new pin:
six books, the new system-administrator material, the reorganised chapters, the new screenshots,
and none of the removed pages. The landing page is titled as upstream titles it, credits the
project, carries the MIT notice with a link to the licence on GitHub, and says that these pages are
maintained here. The importer is updated so this re-import is reproducible, and its `check` gates
derive their expectations from `import.yml` rather than hard-coded counts, so review can verify
the result the same way the first port was verified. The importer itself is retired in a separate
refactor cycle once this one merges.

## Acceptance criteria (the contract)

R1–R12 keep the first port's numbering (`spec/hubzero-docs/GOAL.md`) so each ID means the same
thing in both records; the text is amended where this cycle changes it. R13 is new.

- **R1** — The site nav SHALL contain a top-level HUBzero section at `/hubzero/` whose landing
  page links each of the **six** books, in upstream `site.json` order (System administrators
  first).
- **R2** — For every source page in `docs/` at the pinned commit `cb28d5e87fb71b3c414835b4e473ba54049c6f01`
  that hubzero.github.io publishes (the `site.json` books and root pages), the HUBzero section
  SHALL contain exactly one rendered page with the same title, whatever its review status; and
  no page SHALL remain whose source was removed since the first pin (`managers/installing`,
  `developers/aws`, `developers/tutorials`, `license`). Expected about 448 pages (446 book pages
  plus the two root pages); `docs-plan` confirms the exact count against upstream's builder.
- **R3** — IF a reader follows any internal link inside the HUBzero section, THEN it SHALL
  resolve, and `mkdocs build --strict` SHALL report no new warning.
- **R4** — Where a source page includes an image, including the screenshots added since the
  first pin, the rendered page SHALL display it, with non-empty alt text.
- **R5** — The REST API reference SHALL render every endpoint listed in the source
  `reference/api` pages, with its method, path, and parameters.
- **R6** — Each HUBzero page SHALL show the source's review status, and SHALL record its upstream
  path and the **new** pinned commit.
- **R7** — The source metadata header SHALL NOT appear as visible page text.
- **R8** — WHEN the import is re-run against the pinned commit, it SHALL reproduce the committed
  pages, images, nav region, and breadcrumbs with no diff.
- **R9** — The HUBzero landing page SHALL be titled **About Hubzero** (as upstream's site titles
  it), SHALL credit the upstream project, SHALL carry its MIT license notice with a link to
  `LICENSE` in the hubzero-cms repository at the pinned commit, SHALL state that the pages are
  maintained in RCAC-Docs, and SHALL NOT say the Markdown lives in the hubzero-cms repository.
  There SHALL be no `/hubzero/license/` page.
- **R10** — Every HUBzero page SHALL pass the accessibility checks `docs-review` applies to the
  rest of the site, and no page SHALL contain a heading with no text.
- **R11** — The site home page SHALL carry a HUBzero card that links to `/hubzero/`.
- **R12** — No HUBzero page SHALL reference hubzero.github.io or help.hubzero.org in its
  documentation text. A link to hubzero.github.io SHALL point to the same page under `/hubzero/`,
  and a link to its status page SHALL point to the landing page's "About the documentation"
  section. Source files expanded verbatim from the repository at the pinned commit (the
  `<!--include: …-->` code samples) are exempt, so a code sample stays faithful to the code it
  shows. *(Amended 2026-11-09 during `/docs-plan`; see Clarifications.)*
- **R13** — WHEN a reader views the publications curation table (users book), the Assign row
  SHALL show the placeholder `<name>` as visible text rather than swallowing it as an HTML tag.

## Non-goals (no-gos)

- **No change to hubzero-cms.** It is read-only input. Defects fixed here (R9, R10's empty
  headings, R13) are importer transforms or landing-page text, not upstream edits.
- **Not correcting or reviewing HUBzero content** beyond the exceptions the criteria name (R9,
  R10, R12, R13). Review status and prose carry through unchanged.
- **No redirects or stub pages** for the URLs that disappear (`/hubzero/managers/installing/`,
  `/hubzero/developers/aws/`, `/hubzero/developers/tutorials/`, `/hubzero/license/`). The 404s
  are accepted on a week-old section (Nick, 2026-11-09). The chapter-to-folder splits keep their
  URLs under `use_directory_urls`, so nothing else moves.
- **Not retiring the importer.** `tools/hubzero/` and the two nav markers stay so `check` verifies
  this cycle; a follow-up `refactor/` cycle deletes them per `tools/hubzero/README.md`.
- **Not generating the API reference from code**; the `reference/api` pages are imported as they
  stand.
- **Not redirecting or shutting down help.hubzero.org** (Pascal Meunier, after this lands), and
  not retiring hubzero.github.io.
- **No further sync** after this cycle: this is the last translation from hubzero-cms.
- **Nav weight and search-index size** are out of scope.
- **No theme or CSS changes** beyond what the section needs to render.

## Clarifications

All resolved with Nick Kisseberth on 2026-11-09.

- **Q:** Pin? **A:** `2.4-main` head at the start of the cycle, `cb28d5e87fb71b3c414835b4e473ba54049c6f01`
  (Nov 9). Its last docs commit is `662c36757a`, which removes the AWS and video-tutorial pages.
  Polish is done.
- **Q:** The license page? **A:** Drop `/hubzero/license/`. The landing page keeps the MIT notice
  and links the repository's `LICENSE` on GitHub, as upstream's own site now does
  (`gh-pages/redirects.json` maps `license` there).
- **Q:** URLs that disappear? **A:** Accept the 404s. No redirect plugin, no stub pages.
- **Q:** Importer retirement? **A:** A follow-up `refactor/` cycle after this PR merges.
- **Q:** Fold-ins from the first port? **A:** All four: F4 (landing title → R9), F7 (empty
  generated headings → R10), F8 (the "lives in hubzero-cms" sentence → R9), and upstream-note
  defect 1 (`<name>` → R13). Upstream-note defect 2 (the `test.php` link) is already fixed
  upstream and needs nothing.
- **Q:** Kind and appetite? **A:** `feature` / `big`, so the plan may fan out research on the
  upstream diff and the importer changes.
- **Q:** Who merges? **A:** Geoffrey Lentner. The cycle ends with a pull request; nothing is merged
  by the agent.

### Amendments during `/docs-plan` (2026-11-09, Nick Kisseberth)

- **Q:** R12 and `help.hubzero.org` inside a code sample? The developers' packaging pages include
  `core/components/com_kb/composer.json` from the source tree, whose `issues` field is
  `https://help.hubzero.org`. **A:** R12 covers documentation text only; verbatim source-file
  includes are exempt. R12 amended above and re-confirmed; the check asserts outside code blocks.
- **Q:** Upstream's renderer now wraps standalone images in a figure with the alt text as a visible
  caption. Mirror it? **A:** No. Plain images stay; R4 is unchanged.
- **Q:** Three new upstream image references use the wrong relative depth
  (`managers/01-getting-started/01-administrator-interface.md` ×2, `managers/11-spam.md`); the
  files exist in the book's `media/`. **A:** The importer resolves a missing relative image by
  its basename in the book's `media/` directory, with a warning, so R4 holds; the defect goes in
  this cycle's upstream note. This is a link-resolution rule, like the existing missing-source-file
  rule, not a content edit. R4 re-confirmed.

## Related materials

- Source: <https://github.com/hubzero/hubzero-cms/tree/2.4-main/docs>; local read-only clone at
  `$HUBZERO_CMS` (`../hubzero-cms`). Upstream builder `gh-pages/build_site.py`, book list
  `gh-pages/site.json`, and `gh-pages/redirects.json` (for reference only; not consumed).
- First port: `spec/hubzero-docs/` (GOAL, PLAN, TECH, REVIEW, `upstream-note.md`), PR #312
  (squash `9cd1a4d8`, 2026-11-02).
- Importer and its touch-up procedure: `tools/hubzero/README.md`, `tools/hubzero/import.yml`.
- Known importer changes the plan must cover: `all_books`/`books` gain `sysadmins`; the landing
  root page's source becomes `docs/index.md`; the license root page goes; `check --final` must
  derive the page and book counts from `import.yml` instead of hard-coding 416 and five.

# Research digest — hubzero-docs-sync

Synthesis of five briefs researched in parallel on 2026-11-09 (read-only against the hubzero-cms
clone at the two pins and a scratch copy of this repository). The cited detail lives in each
brief; this is the decision-ready summary that `PLAN.md` and `TECH.md` build on.

- [`01-upstream-diff.md`](01-upstream-diff.md): what changed in `docs/` between the pins —
  structure, the sysadmins book, the header schema, constructs, links, the 55 commits.
- [`02-upstream-renderer.md`](02-upstream-renderer.md): what changed in `gh-pages/`
  (`build_site.py`, `site.json`, `redirects.json`, `STYLE.md`) and the landing page at NEW.
- [`03-importer-dry-run.md`](03-importer-dry-run.md): the importer run at NEW in a scratch copy —
  what broke, the minimal fixes, counts, the diff against the committed tree, built-site probes.
- [`04-landing-and-roots.md`](04-landing-and-roots.md): root pages, the landing title and text
  (F4, F8, R9), the nav group, the home card, inbound links to removed pages.
- [`05-fold-in-transforms.md`](05-fold-in-transforms.md): empty generated headings (R10/F7) and
  the `<name>` placeholder (R13), with experiments and blast radius.

OLD = `9c1a8c678002bdfb41860f90915a3589ab60339e` (first port). NEW =
`cb28d5e87fb71b3c414835b4e473ba54049c6f01` (this cycle's pin).

## Settled

1. **The mechanism is the touch-up re-import, and it works at NEW.** A config-only bump runs to
   completion: 448 pages (2 root + 446 book), 170 assets, six books, `--strict` clean after one
   broken link is fixed, `check` passes, `check --final` fails only on its hard-coded 416 (03).
2. **Scale of the diff.** 42 pages added (sysadmins 16, developers 11, managers 8, users 6,
   reference 1), 10 output pages removed (`license`, `managers/installing`, `developers/aws`,
   `developers/tutorials`, and six `X.md` that became `X/index.md`), 406 modified of which 75
   change only front-matter and 105 more only the pinned SHA in source links; about 209 pages
   have real prose changes. Images: 150 added (11.3 MB), 126 deleted (9.0 MB), none shared by
   name: the screenshots were re-shot and renamed (03, 01).
3. **Config changes** (`import.yml`): pin → NEW; `sysadmins` ("System administrators",
   `docs/sysadmins`) first in `all_books` and in `books`; landing source `docs/index.md`; no
   license root page; `pages_targets: status/` → `docs/index.md#about-the-documentation`
   (the old `docs/README.md` target silently left 4 GitHub Pages links unresolved) (03, 02).
4. **Upstream renderer parity.** Unchanged: `slugify`, heading anchors, `parse_meta`, ordering
   and slug rules, include expansion, the five callout kinds, markdown-it config. Changed:
   landing-name precedence `index.md` before `README.md` (no directory has both; flip for
   parity), `SKIP_DOC_DIRS = {"_tools"}`, the footer license link → GitHub `LICENSE`, figures
   (decided: not mirrored), and the `imported`/`merged` banner wording (02).
5. **`main.py` follows the banner.** Upstream's "Not yet reviewed" banner is now exactly
   "**Not yet reviewed.** This page was carried over from the earlier documentation and has not
   been checked against Hubzero 2.4." with no help.hubzero.org link and no source/year/merged
   clauses. No page at either pin carries `imported` or `merged`, so the change is latent, but R6
   promises upstream's wording. Draft banner and the reviewed/rewritten/generated stamps are
   unchanged (02).
6. **Landing title (F4 → R9).** Upstream drops the body H1 and titles the page "About Hubzero"
   from `site.json`; our `build_model` prefers the body H1. Fix: configured `title` wins for root
   pages, and a `retitle` transform rewrites the body H1 line to it. `check` R2 passes unchanged;
   the nav label stays "HUBzero" (section index); the H1 anchor becomes `#about-hubzero`, which
   nothing links (04).
7. **Landing text (F8, R9).** `docs/index.md` at NEW was rewritten; the F8 sentence survives as
   "The source is Markdown under `docs/` in the repository and is published at
   https://hubzero.github.io/hubzero-cms/." Fix: a declarative `replacements:` map in
   `import.yml` (source path → `{old, new}`), whitespace-normalised, exactly one match or the
   import fails. The `about_block` paragraph is rewritten to credit HUBzero and Purdue, record the
   import at the pin, say the pages are maintained here by the HUBzero team, and link the MIT
   License at `{repo}/blob/{commit}/LICENSE`. The landing's own `[License](../LICENSE)` bullet
   already resolves to that blob URL for free (the Resolver indexes the whole tree) (04, 02).
8. **Nav.** The "About these docs" group would hold only "Writing guide"; flatten it to a direct
   entry after the six books. Nav region grows from 453 to about 493 lines (04, 03).
9. **Home card (R11).** Revise the sentence to name system administrators first; a one-line hand
   edit in `docs/index.md` (04).
10. **Empty headings (R10/F7).** 15 `### ` lines, all in two `generated` pages
    (`reference/configuration/plugins/cron.md` ×11, `courses.md` ×4), produced by
    `gen_config_reference.py` for fieldsets with neither label nor name. Upstream emits a literal
    `<h3></h3>`; Python-Markdown gives `<h3 id="_1">¶</h3>`. Fix: drop them (and the trailing
    blank) as the first transform after `line_kinds`, returning lines and kinds in lockstep.
    No heading id shifts: both slug counters already skip empties. `check` gains an h1–h6
    empty-text assertion (05).
11. **Placeholder (R13).** Exactly one non-element tag-shaped run outside code in 446 pages:
    `<name>` at `users/18-publications.md:282`. Fix: escape tag-shaped runs whose name is not an
    HTML element (full living-standard list), on text lines after masking code spans, link
    destinations and bare URLs; autolinks and comments cannot match. `check` gains an
    unknown-element assertion inside `<article>` (05).
12. **Three new upstream image defects** (`managers/01-getting-started/01-administrator-interface.md`
    :90, :94 and `managers/11-spam.md:83`) climb one directory too far; the importer's fallback
    renders broken images and `check` R4 does not notice. Decided: resolve by basename in the
    book's `media/` with a warning; `check` R4 also flags any `<img>` whose `src` is a GitHub
    `tree/` URL (01, 03; GOAL amendment).
13. **R12 scope.** The only surviving `help.hubzero.org` strings at NEW sit inside the
    `composer.json` include on two developers' packaging pages. Decided: R12 covers documentation
    text; the check scans text-kind lines only (03; GOAL amendment).
14. **`check --final`** hard-codes 416 pages and "five books". Fix: `expected_pages: 448` in
    `import.yml` (an explicit human-set number, so an accidentally dropped book is caught) and
    "every book in `all_books` is enabled" (03).
15. **Nothing else is new in kind.** Same five callout labels, same 130 includes (all targets
    exist), no Jinja, no emoji shortcodes, no footnotes or details blocks; header keys shrank
    (`source`, `source-id`, `modified`, `imported`, `merged-from`, `source-state` gone), no new
    keys; statuses at NEW: 268 rewritten, 154 generated, 23 reviewed, 1 draft. New fence languages
    `nginx`, `apache`, `dockerfile` highlight; `caddyfile` (3) and `dotenv` (1) have no Pygments
    lexer and fall back to plain text without a build warning (01, 03).
16. **No hand-maintained page links any removed URL.** Inbound references exist only in generated
    output that the re-import, breadcrumbs, or config replace. The four accepted 404s are the only
    external casualties (04).
17. **Growth.** Search index 7.5 MB (was 7.6 MB at the first port's measurement); 1,505 HTML files
    (448 under `hubzero/`); `site/` 653 MB. Out of scope, recorded (03).

## Decided (Nick Kisseberth, 2026-11-09)

At the GOAL gate: pin NEW; drop `/hubzero/license/`; accept the four 404s; retire the importer in
a follow-up refactor cycle; fold in F4, F7, F8 and the `<name>` defect; `feature`/`big`.
During `/docs-plan`: R12 covers prose, not verbatim source includes (GOAL amended); figures are not
mirrored; missing images resolve by basename in `media/`.

## Still open

- F6 (five empty code spans in generated configuration pages; one wrapped bold run in
  `managers/09-components/08-citations.md`) is still present upstream and is not folded in. It
  goes in the upstream note with the three image paths.
- No page at NEW exercises the `imported`/`merged` banner, so the `main.py` wording change can
  only be verified by a throwaway page during drafting, not on a committed page.

# PLAN — HUBzero documentation: final sync from hubzero-cms

> **Status:** Draft for review · **Last updated:** 2026-11-09
> **Authoritative design.** The *how*. Vision/contract is [`GOAL.md`](GOAL.md); the phased
> executable roadmap is [`TECH.md`](TECH.md). Backing detail is in [`research/`](research/).
> Every design element traces to a GOAL R-ID.

## 1. Summary

Re-run the first port's importer at the new pin, after teaching it the six things upstream changed
and the four things the first review left open. Every change to `docs/hubzero/**`, the images, and
the nav region is importer output; nothing there is hand-edited, so R8 keeps holding and `check`
stays the acceptance gate. The dry run ([`research/03`](research/03-importer-dry-run.md)) shows the
bump already runs clean with two config fixes and one link fix; the rest of the work is seven small,
generic importer rules, a `main.py` wording update, and a one-line home-card edit. Four phases, each
ending in a full re-import and `check --final`. This fits a big appetite: the risk is in the 655-file
upstream diff and in getting each rule deterministic, not in writing prose.

## 2. Design

- **Archetype.** Unchanged from the first port: the landing is the hub/landing archetype (style
  guide §E, `hide: [footer]`); imported pages keep the HUBzero section contract (`tags: [HUBzero]`,
  `render_macros: false`, `description` from `summary`, `hubzero:` map with `upstream`, `commit`,
  `status`, and every header key verbatim). The `hubzero.commit` value becomes
  `cb28d5e87fb71b3c414835b4e473ba54049c6f01` on all 448 pages (R6).

- **Page structure.** Everything under `docs/hubzero/` is importer output at NEW:
  - `index.md`: upstream `docs/index.md`, retitled **About Hubzero** (R9), with one sentence
    replaced (R9) and the provenance paragraph appended under its "About the documentation" H2.
  - `style.md`: upstream `STYLE.md`, unchanged in treatment.
  - `sysadmins/**` (16 pages, new), `managers/**` (95), `users/**` (38), `tools/**` (34),
    `developers/**` (108), `reference/**` (155): prefixes stripped, `index.md` landings, the one
    collision mapping kept. Six chapters become `X/index.md` plus children at the same URLs.
  - Removed: `license.md`, `managers/installing.md`, `developers/aws.md`, `developers/tutorials.md`
    (R2). No redirects or stubs (GOAL non-goal).
  - `docs/assets/images/hubzero/**`: 170 referenced files; 126 old screenshots go, 150 new arrive.

- **Navigation placement.** The importer-owned region between `# >>> hubzero nav` and
  `# <<< hubzero nav` is rewritten: `HUBzero` → `hubzero/index.md`, then the six books in
  `site.json` order (System administrators, Hub managers, Hub users, Tools, Developers, Reference),
  then **`Writing guide: hubzero/style.md` directly**, the one-item "About these docs" group
  flattened away (R1). Breadcrumbs regenerate with `tools/generate_breadcrumbs.py` after every
  import.

- **Importer changes** (`tools/hubzero/`), each a generic rule, in pipeline order:
  1. `import.yml`: `commit: cb28d5e8…`; `sysadmins` first in `all_books` and `books`;
     `root_pages` = `docs/index.md` (title About Hubzero, landing) and `docs/STYLE.md`; no license
     entry; `pages_targets: status/: docs/index.md#about-the-documentation`; new
     `expected_pages: 448`; new `replacements:` map (below); comments say six books.
  2. Parity constants: `LANDING_NAMES`/`load_section` probe `index.md` before `README.md`;
     `SKIP_DOC_DIRS = {"_tools"}` ([`research/02`](research/02-upstream-renderer.md) §1).
  3. `build_model`: root-page title precedence `entry.get("title") or first_heading(body)`, as
     upstream's `entry.get("title", title)` (R9, F4).
  4. `apply_replacements(body, entries, source)` on the raw body before includes and link
     rewriting: each `{old, new}` matches whitespace-normalised, **exactly once**, else
     `ImportError_` (drift fails loudly). Entry for `docs/index.md`: "The source is Markdown under
     `docs/` in the repository and is published at https://hubzero.github.io/hubzero-cms/." →
     "The pages are maintained in the [RCAC-Docs repository](https://github.com/PurdueRCAC/RCAC-Docs)
     and published at https://docs.rcac.purdue.edu/hubzero/." (R9, F8).
  5. `drop_empty_headings(lines, kinds)`: first transform after `line_kinds`; removes a text-kind
     line matching `^ {0,3}#{1,6}(?:[ \t]+#*)?[ \t]*$` and the blank it leaves; returns lines and
     kinds together. 15 lines at NEW, two generated pages; no id shifts (R10, F7;
     [`research/05`](research/05-fold-in-transforms.md) §1).
  6. `retitle(lines, kinds, title)`: before `add_heading_ids`, if the first text-kind H1 differs
     from `page.title`, replace it with `# {title}`. Fires once (the landing) (R9, F4).
  7. `Resolver`: a relative image target that does not exist at the commit is looked up by
     basename as `docs/<book>/media/<basename>`; found → used with a warning "resolved by
     basename"; not found → existing nearest-directory fallback. Fires three times at NEW (R4).
  8. `escape_unknown_tags(lines, kinds)`: before `neutralize_shortcodes`; on text lines, after
     masking code spans, link destinations and bare URLs, a run matching
     `</?([A-Za-z][A-Za-z0-9-]*)(?:\s[^<>\n]*)?/?>` whose name is not in the HTML
     living-standard element list becomes `&lt;…&gt;`. Fires once at NEW (R13;
     [`research/05`](research/05-fold-in-transforms.md) §2).
  9. `about_block`: new paragraph — "These pages document the [HUBzero](https://hubzero.org)
     platform, developed at Purdue University. They were imported into the RCAC documentation from
     the `docs/` directory of the [hubzero-cms repository]({repo}) at commit
     [`cb28d5e8`]({repo}/tree/{commit}/docs) and are now maintained here, in RCAC-Docs, by the
     HUBzero team. Like the HUBzero code, they are released under the
     [MIT License]({repo}/blob/{commit}/LICENSE)." (R9).
  10. `build_nav`: root pages other than the landing are emitted directly after the books;
      `ABOUT_GROUP` removed (R1).
  11. `run_check`: `--final` requires every `all_books` slug enabled and
      `len(pages) == config["expected_pages"]` (R2); R12 scans only text-kind lines of the
      committed body for the GitHub Pages host **and** `help.hubzero.org`; `SiteParser` tracks
      h1–h6 and R10 flags any heading with empty text inside `<article>`; R13 flags any start tag
      inside `<article>` whose name is not a known element; R4 flags an `<img>` whose `src` is a
      GitHub `tree/` URL. New stats: `empty-headings`, `escaped-tags`, `replacements`,
      `retitled`, `images-by-basename`.
  12. `main()` help text and `README.md`: six books, 448 pages, root pages `index.md` and
      `style.md`, touch-up done, retirement is the next cycle.

- **`main.py`.** `_hubzero_banner`: for `imported`/`merged`, the text becomes "This page was
  carried over from the earlier documentation and has not been checked against Hubzero 2.4."
  (the admonition title already says "Not yet reviewed"); the help.hubzero.org link and the
  `source`/`modified`/`source-state`/`merged-from` clauses go. Draft banner and stamps unchanged
  (R6; [`research/02`](research/02-upstream-renderer.md) §1 row 5).

- **Home card (R11).** `docs/index.md` card sentence: "Documentation for the HUBzero science
  gateway platform, with guides for system administrators, hub managers, hub users, tool
  developers, and CMS developers, and the REST API reference." Link unchanged.

- **Reuse.** No RCAC macros or snippets. The transforms reuse the importer's own skeletons:
  `neutralize_shortcodes` for masking, `line_kinds` for kind gating, the Resolver's existing
  missing-file fallback for the image rule.

- **Assets.** Only referenced images, under `/assets/images/hubzero/<book>/…`; 42 unreferenced
  `media/` files are listed and skipped as before.

- **Cross-links & tags.** `tags: [HUBzero]` everywhere. The landing links all six books relatively;
  13 cross-links into the sysadmins book from other books resolve once it is enabled.

- **Accessibility plan.** Source measured clean except the 15 empty generated headings, which the
  importer drops (R10). Every image keeps its alt; the three repaired image paths display their
  files. `check` asserts alt, empty headings, and unknown elements on the built site.

- **Upstream note.** `spec/hubzero-docs-sync/upstream-note.md` (draft, not sent): the three
  wrong image depths, the `gen_config_reference.py` empty-fieldset heading, the `<name>` placeholder
  (fixed here, still wrong upstream), and F6 (empty code spans, wrapped bold run).

### Requirement → design map

| R-ID | Design element(s) that satisfy it |
|------|-----------------------------------|
| R1   | `import.yml` books in `site.json` order with `sysadmins` first; flattened `build_nav`; landing links all six books (upstream text); `check --final` R1 rule |
| R2   | Pin bump; `root_pages` without license; `expected_pages: 448`; importer deletes and regenerates the tree so removed sources leave no page; `check` R2 title parity |
| R3   | Existing link resolver; `pages_targets` repointed; `--strict` gate; `check` link/anchor scan |
| R4   | Image copy; basename fallback for the three wrong paths; `check` R4 alt, existence, and no `tree/` image sources |
| R5   | Unchanged importer heading-id rules; `check` R5 endpoint/parameter parity |
| R6   | Front-matter `hubzero.commit` at NEW on every page; `main.py` banner wording follows upstream |
| R7   | Existing header strip; `check` R7 |
| R8   | Deterministic importer; `check` byte-compare of pages, images, nav region; breadcrumbs regenerated |
| R9   | `build_model` title precedence + `retitle` ("About Hubzero"); `replacements` (F8 sentence); rewritten `about_block` (credit, MIT link to pinned `LICENSE`, maintained here); no license root page |
| R10  | `drop_empty_headings`; `check` h1–h6 empty-text rule; rubric a11y sweep on the built site |
| R11  | Home card present; sentence revised to name system administrators |
| R12  | Existing `pages_url` resolver; `pages_targets` fixed; `check` text-only scan for both hosts |
| R13  | `escape_unknown_tags`; `check` unknown-element rule |

## 3. Invariant gate (constitution check)

Checked against [`../../.agents/factory/invariants.md`](../../.agents/factory/invariants.md) before
research (gate #1) and again after this design (gate #2).

- **§1 Branch/deploy:** work on `feature/hubzero-docs-sync`; PR into `main`; never `dev`; the agent
  never merges.
- **§2 Dev a11y layer:** untouched.
- **§3 Generated-content firewall:** `docs/hubzero/**`, `docs/assets/images/hubzero/**`, the nav
  region and `breadcrumbs.json` are only regenerated. The one hand edit in a hand-maintained page
  is the home card sentence in `docs/index.md`.
- **§4 Nav is manual:** every page is in the importer-written `nav:` region; hubs are `index.md`;
  breadcrumbs regenerate each phase.
- **§5 Links relative / assets absolute:** unchanged rules; the new LICENSE and README links are
  external GitHub URLs.
- **§6 Front-matter:** section contract unchanged; landing keeps `hide: [footer]`.
- **§7 Macros/Jinja:** `render_macros: false` on every page; `main.py` changes one string.
- **§8 Build integrity:** every phase runs the `--strict` gate; the dry run is already clean.
- **§9 Content a11y:** empty headings removed; alt preserved; `check` asserts both.
- **§10 Per-cluster parallelism:** not touched.
- **§11 HPC accuracy:** not applicable; content accuracy is Nick's review, carried through.
- **§12 Commits/PR:** `[feature] Draft hubzero-docs-sync P<n>: …`; squash PR; no trailer.
- **High-impact files touched:** `mkdocs.yml` (nav region), `main.py` (banner string), `tools/**`,
  `docs/index.md`. Any confirmed review finding on them forces the human gate, as in the first port.

### Deviation justifications

| Deviation | Why needed | Simpler alternative rejected because |
|-----------|-----------|--------------------------------------|
| Importer rewrites the landing H1 and one sentence of upstream text | R9 (F4, F8): upstream's own site shows "About Hubzero", and the F8 sentence is false here | Editing upstream is out of scope (read-only); a hand edit to `docs/hubzero/index.md` breaks R8 and is lost on re-import |
| Importer drops 15 upstream headings and escapes one `<name>` | R10 and R13 are reader-facing defects the GOAL folds in; both rules are generic and fire only on real defects | Leaving them matches upstream but ships an a11y defect and a sentence missing its object |
| A hand-set `expected_pages: 448` beside a derivable count | A derived count can only agree with itself; the explicit number catches a dropped book or a broken walk | Keeping 416 hard-coded in Python is what this cycle removes |
| Three images resolved by basename rather than by upstream's path | R4 requires the image to display; the files exist, only the relative depth is wrong | Shipping broken images and waiting for an upstream fix contradicts "last translation" |

## 4. Rabbit holes (resolved)

- Does the importer even run at NEW? → Yes; two config fixes and one link fix make it clean
  ([`research/03`](research/03-importer-dry-run.md)).
- Did upstream change rendering rules the importer mirrors? → Only landing-name order, skip dirs,
  figures (not mirrored), and the banner wording ([`research/02`](research/02-upstream-renderer.md)).
- How to retitle the landing without breaking `check` R2 or the banner hook? → Title precedence in
  `build_model` plus an H1 rewrite; nav label unaffected ([`research/04`](research/04-landing-and-roots.md) §4).
- Does the License bullet need rewriting? → No; the Resolver already maps `../LICENSE` to the GitHub
  blob at the pin ([`research/04`](research/04-landing-and-roots.md) §5).
- Will dropping empty headings shift anchors? → No; both slug counters skip them
  ([`research/05`](research/05-fold-in-transforms.md) §1).
- Is `<name>` the only placeholder? → Yes, in 446 pages; 1,048 other `<…>` runs are in code
  ([`research/05`](research/05-fold-in-transforms.md) §2, §4).
- Do any hand-maintained pages link removed URLs? → No ([`research/04`](research/04-landing-and-roots.md) §8).
- New fence languages without a lexer? → `caddyfile`, `dotenv` fall back to plain text with no
  warning ([`research/01`](research/01-upstream-diff.md) §2, §4; dry-run build clean).

## 5. Risks & open questions

- **Resolved (GOAL amended):** R12 exempts verbatim source includes; figures not mirrored; missing
  images resolve by basename (Nick, 2026-11-09).
- **Risk: a transform fires more widely than measured.** Each rule records a stat; `import` output
  must show `empty-headings: 15`, `escaped-tags: 1`, `replacements: 1`, `retitled: 1`,
  `images-by-basename: 3` at NEW. Any other number stops the phase.
- **Risk: the banner change is unverifiable on committed pages.** No page at NEW is `imported` or
  `merged`. P4 verifies with a throwaway page under `mkdocs serve`/build and records the rendered
  text in the commit body; the committed site only exercises the stamps.
- **Risk: `check` needs the local clone** (`HUBZERO_CMS`). Verify strings default it to
  `../hubzero-cms`, where this session's clone lives.
- **Risk: review diff size.** 406 modified pages plus 42 added. The reviewer's whole-corpus
  comparison against upstream's own renderer (as in the first review) is the right tool; the dry
  run's scratch method (git archive, upstream `build_site.py`) is documented in
  [`research/03`](research/03-importer-dry-run.md).
- **Open: the `[Status](#about-the-documentation)` bullet links to its own section**, inherited
  from the first port. Harmless; left as is.
- **Growth** (non-goal): search index 7.5 MB, unchanged in order of magnitude. Recorded in P4.

## 6. Verification strategy

- **Build integrity:** `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py`.
- **Nav:** `grep -q 'hubzero/sysadmins/index.md' mkdocs.yml`; breadcrumbs regenerated.
- **R-gate:** `HUBZERO_CMS="${HUBZERO_CMS:-../hubzero-cms}" .venv/bin/python tools/hubzero/import_docs.py check --final`
  after every build, from P1 on (all six books are enabled from the first import). It covers R1,
  R2 (448), R3, R4 (incl. `tree/` images), R5, R6/R7, R8, R10 (empty headings), R11, R12
  (text-only, both hosts), R13 (unknown elements).
- **Phase-specific greps on `site/`:** P2 asserts `id="about-hubzero"`, the pinned `LICENSE` blob
  link, and the absence of "in the repository and is published" on the landing; P3 asserts
  `Assigned to &lt;name&gt;` on the publications page and no `<h3 id="_1">` under
  `reference/configuration/plugins/`; P4 asserts the new banner string in `main.py`.
- **Import stats:** each phase's commit body records the `import` stat line; the five new stats
  must match the measured counts (§5).
- **Render:** `.venv/bin/mkdocs serve` spot-checks: the landing (title, about paragraph, six
  books), a sysadmins page with `caddyfile`/`nginx` fences, the two repaired image pages, a split
  chapter (`managers/security/`), cron and courses plugin pages (no empty headings), the
  publications curation table, and a `generated` stamp.
- **Front-matter:** asserted by `check`.
- **Accessibility:** `check` (alt, empty headings, unknown elements) plus the rubric sweep in P4.
- **Accuracy:** not applicable (GOAL non-goal); fidelity to the source is what `check` proves.

---

*Backing research: [`research/00-digest.md`](research/00-digest.md).*

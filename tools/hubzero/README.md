# HUBzero documentation importer

`import_docs.py` ported the HUBzero documentation (the `docs/` tree of
[hubzero-cms](https://github.com/hubzero/hubzero-cms)) into this site under
`/hubzero/`. It is a one-off port tool, and its work is done: the first port
(`spec/hubzero-docs/`) and the final touch-up re-import (`spec/hubzero-docs-sync/`)
have both landed, and the HUBzero team now edits the pages here. The next step
is to retire it; see "After the handover".

## What it writes

- `docs/hubzero/**`: one page per published source page, plus the two root
  pages (`index.md` from upstream's `docs/index.md`, retitled "About Hubzero"
  as hubzero.github.io titles it, and `style.md` from `STYLE.md`). There is no
  license page: the repository's MIT `LICENSE` covers the documentation, and the
  landing page links it.
- `docs/assets/images/hubzero/**`: the images and files those pages reference.
- The `HUBzero` nav subtree in `mkdocs.yml`, between the
  `# >>> hubzero nav` and `# <<< hubzero nav` markers: the landing page, the six
  books in `site.json` order, then the writing guide.

All three are generated. Do not edit them by hand while the importer is in use;
`check` will flag it.

## Inputs

- `import.yml`: the source repository, the **pinned commit**, the books in
  `site.json` order, `books:` (the books enabled), `expected_pages:` (the page
  count `check --final` requires), the root pages, `replacements:` (the one
  sentence rewritten on the landing page), and the collision map for the one
  pair of sources that would map to the same output.
- `$HUBZERO_CMS`: a local clone of hubzero-cms that contains the pinned commit.
  Files are read with `git` at that commit, never from the clone's working tree.

```bash
git clone --depth=1 https://github.com/hubzero/hubzero-cms ~/Software/github.com/hubzero/hubzero-cms
git -C ~/Software/github.com/hubzero/hubzero-cms fetch --depth=1 origin <commit>   # if missing
```

## Running it

From the repository root:

```bash
export HUBZERO_CMS=~/Software/github.com/hubzero/hubzero-cms
.venv/bin/python tools/hubzero/import_docs.py import
.venv/bin/python tools/generate_breadcrumbs.py
.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
.venv/bin/python tools/hubzero/import_docs.py check            # after the build
.venv/bin/python tools/hubzero/import_docs.py check --final    # every book, expected_pages, home card
```

`import` deletes and regenerates its outputs, then prints counts and any warnings
(missing includes, broken source links, images resolved by basename, unreferenced
files).

`check` exits non-zero and names the page and rule (GOAL R2–R8, R10–R13) for each
finding. It re-imports in memory and byte-compares with what is committed (R8),
then checks titles, front-matter, and the built `site/hubzero/` for links,
anchors, images and alt text, headings with no text, element names that are not
HTML (a placeholder read as a tag), API endpoint headings, and references to
hubzero.github.io or help.hubzero.org in documentation text (code samples
expanded from the source tree are exempt).

## What it changes, and why

The rules mirror upstream `gh-pages/build_site.py`, so a page here shows what
hubzero.github.io shows:

- The `<!-- status: …; … -->` header becomes `hubzero:` front-matter. `summary`
  becomes `description`. Every page gets `tags: [HUBzero]` and
  `render_macros: false` (some pages contain `{{ … }}` that is not ours).
- Paths lose their numeric prefixes; a directory's `index.md` (or `README.md`)
  is its landing page.
- `<!--include: path[:start-end]-->` becomes a fenced block from the pinned
  commit. Unlike upstream, a directive inside a code block is left as text.
- Links to pages become relative links. Links to code in the repository go to
  GitHub at the pinned commit. A link to a source file that does not exist at
  that commit (an upstream defect) goes to its nearest existing directory, with
  a warning. Images go to `/assets/images/hubzero/`; an image whose relative path
  is wrong but whose file exists in the book's `media/` directory is resolved by
  its basename, with a warning.
- Headings whose Python-Markdown id would differ from upstream's get an explicit
  `{ #id }`, so existing anchors keep working.
- `> **Note:** …` callouts (Note, Tip, Warning, Important, Caution) become
  Material admonitions, as upstream renders them as styled callouts. A callout
  ends at the next heading, list item, fence, or rule, as a CommonMark blockquote
  does.
- Python-Markdown needs a few things CommonMark does not, so the importer adds
  them: list content re-indented to 4 spaces; a blank line before a list that
  follows a paragraph; a blank line where a heading, list, fence, quote, or HTML
  block directly follows a table row; a blank line before a list item that
  follows a later paragraph of the previous item; `:word:` runs kept literal
  (the site renders emoji shortcodes); and ordered lists continued across an
  intervening block.
- A heading with no text (upstream's configuration generator emits one for a
  fieldset with neither label nor name) is dropped, and a tag-shaped
  placeholder such as `<name>` outside code is escaped so readers see it; both
  are reader-facing defects upstream renders the same way.
- References to hubzero.github.io point here instead (GOAL R12). A link becomes a
  relative link to the same page; a bare URL in prose becomes its
  `docs.rcac.purdue.edu/hubzero/` URL. Pages with no source page (upstream's
  generated status page) map through `pages_targets` in `import.yml`.
- The landing page is the one page whose words change: it is titled as upstream's
  `site.json` titles it (the body H1 is rewritten), the sentence placing the
  source in the hubzero-cms repository is replaced through `replacements:` (the
  import fails if the upstream sentence drifts), and a provenance paragraph is
  appended with the credit, the pinned commit, and the MIT license link.

The review-status banner and stamp are **not** in the page body. `main.py`
(`on_post_page_macros`) renders them from `hubzero.status` at build time, so a
maintainer changes a page's status by editing that one field.

## Lifecycle

1. **Port** (done, 2026-11-02): five books, 416 pages, at `9c1a8c67`.
2. **Touch-up re-import** (done, 2026-11-09): six books, 448 pages, at
   `cb28d5e8`. This was the last translation from hubzero-cms; RCAC-Docs is now
   the only home of the HUBzero documentation.
3. **Handover**: the HUBzero team edits the pages in this repository.
4. **Retire** the importer: below.

## After the handover

Once the HUBzero team maintains the pages here, `check`'s R8 comparison fails by
design. At that point delete `tools/hubzero/` and the two nav marker comments in
`mkdocs.yml`; the nav becomes ordinary hand-maintained nav. The `main.py` status
hook stays, since it reads only front-matter. This is planned as a small
`refactor/` cycle once the sync has merged.

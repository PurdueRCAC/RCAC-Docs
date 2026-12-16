# REVIEW — HUBzero documentation: final sync from hubzero-cms

> Adversarial QA by `docs-review`, run in an isolated/clean context. The correctness pass grades the
> branch diff against [`GOAL.md`](GOAL.md) + the invariants + the style guide **only** — it does not
> see `PLAN.md`/`TECH.md` (avoids grading-its-own-homework / plan-sycophancy). Every finding cites
> **evidence** — a build/render/link result or a direct read of the diff — not an assertion.

- **Reviewed commit:** a04984455ba20495dc3aec6550f85a102b73b740  ·  **Base:** main (`23248d13`)  ·  **Date:** 2026-12-16
- **Verdict:** approved
- **Cycle:** 2 of ≤3

Cycle 1 (2026-11-09) approved `b8fa00ce` with no CONFIRMED findings. That branch's history was lost
locally, and the work was rebuilt as one commit on current `main` (`a0498445`). This cycle re-reviews
the rebuilt commit from scratch rather than trusting the claim that its import output is identical.
The blind reviewer was a fresh subagent. It was barred from reading PLAN, TECH, `research/`, META and
the cycle-1 review.

## Verification run

Commands the blind reviewer ran and what they returned. Upstream was extracted at the pin with
`git archive cb28d5e8 docs gh-pages`. Every independent check ran on scripts the reviewer wrote
from that extract. None relies on the importer's own `check`.

- `.venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py` →
  **PASS**: 0 warnings against a baseline of 0. The build exits 0, and the log has no `ERROR` or
  `Traceback`.
- `tools/hubzero/import_docs.py check` and `check --final` → **PASS**: 448 pages in six books. The
  run prints the three expected "resolved by basename" image notes.
- **R8 reproducibility:** a full `import` followed by `tools/generate_breadcrumbs.py` (725 entries)
  leaves `git status --porcelain` with 0 lines.
- **R2 parity, derived independently:** the reviewer ran upstream `gh-pages/build_site.py`
  `load_section` over `site.json` at the pin. Upstream publishes 448 pages: sysadmins 16, managers
  95, users 38, tools 34, developers 108, reference 155 and root 2. Matching them against each
  page's `hubzero.upstream` front-matter gives 448↔448, with 0 missing, 0 extra and 0 duplicates.
  On all 448 pages the rendered H1 equals the upstream title, the status equals the upstream status
  and the recorded commit is the pin.
- **Nav order:** the order inside the nav markers matches upstream's walk order on all 448 entries.
  Every `mkdocs.yml` hunk falls inside the markers.
- **Removed pages:** `managers/installing`, `developers/aws`, `developers/tutorials`, `license` and
  `plan` are absent from `docs/`, `site/`, the nav and the breadcrumbs, and no link points to them.
- **Rendered sweep of `site/hubzero/**`** (448 pages):
  - exactly 1 H1 on every page;
  - no empty headings and no skipped heading levels;
  - 188 images, all resolving and all with non-empty alt text;
  - no raw `<!-- status` comments;
  - no tables without a header row;
  - no empty links and no vague link text.
- **Image files:** all 172 files are byte-identical (sha1) to upstream at the pin. The images that
  pages reference and the images present on disk match exactly.
- **Internal links:** a scan of 13,963 article hrefs finds 0 broken files and 0 broken anchors.
- **GitHub links:** all 1,690 point at the pin, and all 829 unique blob/tree paths exist at
  `cb28d5e8`.
- **R5:** the 32 source `reference/api` pages hold 257 endpoint headings and 1,221 parameter rows.
  All of them render.
- `mkdocs serve` was not run. The reviewer inspected the built HTML directly.

Orchestrator sanity check after hand-back:
- the working tree is clean and HEAD is still `a0498445`;
- the hubzero-cms clone is untouched;
- `site/hubzero` holds 448 pages;
- `license/` and `managers/installing/` are absent;
- the landing page's `<title>` is "About Hubzero - RCAC Documentation".

## Requirement → evidence matrix

| R-ID | Implemented by (file/commit) | Verified how | Status |
|------|------------------------------|--------------|--------|
| R1 | `mkdocs.yml` nav region, `docs/hubzero/index.md` (a0498445) | nav order = upstream walk order; landing links the six books in `site.json` order | ✅ |
| R2 | `tools/hubzero/import_docs.py`, `import.yml` | independent `load_section` re-derivation: 448↔448, titles equal; removed pages absent | ✅ |
| R3 | importer link rewriting | `--strict` PASS; 13,963 hrefs, 0 broken files/anchors | ✅ |
| R4 | importer image resolution (basename fallback) | 188/188 images resolve with alt; 172 files sha1-identical to upstream | ✅ |
| R5 | imported `reference/api/*` | 257/257 endpoints, 1,221/1,221 parameter rows | ✅ |
| R6 | `hubzero:` front-matter + `main.py` stamp/banner | status matches upstream on 448/448 (445 stamps, 1 Draft banner, 2 root pages without status); pin on 448/448 | ✅ |
| R7 | front-matter conversion | no metadata header in the HTML | ✅ |
| R8 | importer + `import.yml` | re-import + breadcrumbs → 0 porcelain lines | ✅ |
| R9 | landing retitle, sentence replacement, about block | title/H1 "About Hubzero"; MIT `LICENSE` blob at the pin linked; "maintained in the RCAC-Docs repository"; old sentence gone; no `/hubzero/license/` | ✅ |
| R10 | empty-heading drop | 0 empty headings, 1 H1/page, 0 level skips | ✅ |
| R11 | `docs/index.md` home card | card links `hubzero/index.md` | ✅ |
| R12 | link/text rewriting | `help.hubzero.org` only in the two exempt `composer.json` includes; 0 `hubzero.github.io` | ✅ |
| R13 | unknown-tag escape | `Assigned to &lt;name&gt;` rendered on `users/publications/` | ✅ |

Unmapped changes (possible scope creep): none.
- `main.py`: the banner wording follows upstream `build_status_banner` at the pin, and the
  `help.hubzero.org` sentence is gone (R6, R12).
- `docs/index.md`: one line of card text naming system administrators (R1, R11).
- `breadcrumbs.json`: regenerated, which the zero diff on regeneration confirms.

Invariants:
- §2: the a11y layer, `requirements.txt`, the Dockerfile, k8s and `.github` are untouched.
- §12: the single commit subject is `[feature] …`, and no commit in `main..HEAD` has a
  `Co-Authored-By` trailer.

## Findings

No CONFIRMED and no PLAUSIBLE findings this cycle.

Cycle 1 left two LOW/PLAUSIBLE notes for the HUBzero team. Both are still true and both still sit
outside this cycle's scope:
- the landing page's Status bullet links its own section, which R12 prescribes;
- `style.md` still describes upstream's `gh-pages` pipeline, which is carry-through prose and a
  GOAL non-goal.

The only technical-accuracy-type content is the sysadmin installation prose. GOAL rules it out of
scope ("not correcting or reviewing HUBzero content").

## Human-gate triggers

- **Not triggered by a defect,** because there is no CONFIRMED finding.
- **High-impact files touched:** `mkdocs.yml` (nav markers only), `main.py`, `tools/hubzero/**` and
  the regenerated `breadcrumbs.json`. All were verified by running the checks above.
- **Sign-off:** Geoffrey Lentner merges, per GOAL.
- **Deploy:** a merge to `main` deploys within ~5 minutes. The accepted 404s go live with it.

## Optional completeness sub-pass (separate reviewer; may see TECH.md)

- Not run this cycle (not requested).

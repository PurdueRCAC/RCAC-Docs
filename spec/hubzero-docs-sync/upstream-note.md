# Upstream defects note — DRAFT, not sent

Draft for Nick Kisseberth about defects in `hubzero-cms` `docs/` at `cb28d5e8` found during
the final sync (spec/hubzero-docs-sync). The port works around each one with an importer rule,
so readers here are not affected; the fix still belongs upstream. Nothing here changes the port.

---

**Subject:** Four small things in hubzero-cms docs/ (found during the final RCAC sync)

Re-importing the books into docs.rcac.purdue.edu at cb28d5e8 turned up the following. The
importer compensates for each, so nothing is broken on the RCAC site, but they are worth fixing
at the source.

1. **Three image paths climb one directory too far.**
   `docs/managers/01-getting-started/01-administrator-interface.md` lines 90 and 94 use
   `../../media/…` (the chapter is one level deeper than the old single file, so `../media/…`
   is meant), and `docs/managers/11-spam.md` line 83 uses `../media/spam-antispam-plugins.png`
   where `media/…` is meant. The files are all in `docs/managers/media/`. On hubzero.github.io
   these render as broken images.

2. **Empty headings from the configuration reference generator.**
   `docs/_tools/gen_config_reference.py` (`render_fieldset`) writes `### ` when a fieldset has
   neither a `label` nor a `name` (for example `core/plugins/cron/courses/courses.xml:18`,
   `<fieldset group="emaildigest">`). That is 15 empty `<h3>` elements on
   `reference/configuration/plugins/cron.md` (11) and `courses.md` (4), a WCAG heading-content
   issue. Either give those fieldsets a label in the XML or have the generator skip the heading
   when the title is empty.

3. **`<name>` in the publications curation table** (`docs/users/18-publications.md:282`): the
   placeholder in "*Assigned to <name>*" is read as an HTML tag, so readers see "Assigned to".
   Backticks or `&lt;name&gt;` fix it. (Reported after the first port; still present.)

4. **Generated configuration pages with an empty option value** render an empty code span
   (`` `` ``): `reference/configuration/components/answers.md:18`, `members.md:24, 36, 63`,
   `plugins/system.md:274`. And `docs/managers/09-components/08-citations.md:226–227` wraps a
   bold run across a line break (`**Citation` / `- Default**`), so the second line starts a
   list item. Both render wrong on hubzero.github.io too.

The `test.php` link reported after the first port is fixed at cb28d5e8; thanks.

GL

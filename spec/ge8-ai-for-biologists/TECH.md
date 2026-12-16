---
slug: ge8-ai-for-biologists
title: AI for Biologists on RCAC (Genomics Exchange Session 8 guide)
kind: feature
appetite: small
status: in_review
branch: feature/ge8-ai-for-biologists
base: main
current_phase: done
last_updated: '2026-12-08'
phases:
- id: P1
  name: Draft the AI for Biologists guide and add it to nav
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
  - R9
  - R10
  depends_on: []
  parallel: false
  hammerable: false
  hill: crest
  verify: .venv/bin/mkdocs build --strict 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
    && grep -q 'ai-for-biologists.md' mkdocs.yml && ! grep -q -- '--mem' docs/lifesciences/guides/ai-for-biologists.md
review:
  last_reviewed_commit: e2fdb871b7644a7013344ad084809c962c3c57e5
  verdict: approved
  blocked_reason: ''
---
# TECH.md — AI for Biologists on RCAC

- **Vision / requirements (locked):** [`GOAL.md`](GOAL.md)
- **Authoritative design:** [`PLAN.md`](PLAN.md)

## Conventions

From `AGENTS.md`, `.agents/factory/style-guide.md`, `.agents/factory/invariants.md`. No commits until the
instructor says so; no `Co-Authored-By` trailer when committing.

---

## Phase P1 — Draft the guide and add it to nav
**Satisfies:** R1–R10 · **Depends on:** —

- [ ] Write `docs/lifesciences/guides/ai-for-biologists.md` per the PLAN outline.
- [ ] Add `- AI for Biologists: lifesciences/guides/ai-for-biologists.md` after `Reproducible Genomics` in `mkdocs.yml`.
- [ ] `.venv/bin/python tools/generate_breadcrumbs.py`.
- [ ] `.venv/bin/mkdocs serve` render check.
- **Verify:** see frontmatter.
- **Touches:** the new page, `mkdocs.yml`, `docs/assets/data/breadcrumbs.json`.

---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/developers/19-conventions/index.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: rewritten
  reviewed-against: 2.4-main @ 348f0057c2
  reviewed: '2026-09-10'
  screenshots: none
---

# Conventions

The rules a change has to follow to land in Hubzero. Most of them exist so that
one person can read code another person wrote; a few of them — the naming
rules especially — exist because the autoloader turns a class name into a file
path and gets it wrong when the name is wrong.

Each chapter describes what the code in this repository actually does, with the
counts to show how consistently, and says where core is not uniform so you know
which way to follow.

## See also

- [Contributions](../contributing.md#contributions) — the process a change goes through.
- [Working on the documentation](../contributing.md#working-on-the-documentation) — writing these pages.
- [Developers](../index.md) — how the pieces the conventions
    govern actually work.

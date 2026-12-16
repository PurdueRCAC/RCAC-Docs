---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/developers/03-foundation/index.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: rewritten
  reviewed-against: 2.4-main @ 348f0057c2
  reviewed: '2026-09-10'
---

# Foundation

This section shows how the framework under every extension is put
together. It covers what is on disk, what a request runs through, and how
your classes are found. It also covers how extensions reach each other, and
the handful of names an extension uses constantly.

Start with [Structure](structure.md) to see the request lifecycle and
where files belong. Then read [Extensions](extensions.md) for the four
extension types and [Facades](facades.md) for calls such as
`Request::getString()` and `Lang::txt()`. A **facade** is a short class name
that forwards a call to a framework service. The remaining chapters explain
how the framework finds classes, registers services, and calls plugins.

## In this section

- [Structure](structure.md) — the directory layout, what belongs in
    `core/` against `app/`, and the request lifecycle end to end.
- [Constants](constants.md) — the paths, the version, and the entry guard.
- [Autoloading](autoloading.md) — how a class name becomes a file, and
    what to check when it does not.
- [Events](events.md) — how extensions reach each other, and why an event
    sometimes reaches nobody.
- [Extensions](extensions.md) — what a component, plugin, module, and
    template are, and how the platform finds them.
- [Facades](facades.md) — the short names for the container's services,
    and the import rule that makes them work. **The one to read.**
- [Service providers](providers.md) — how those services are registered
    and resolved, and how to add one.

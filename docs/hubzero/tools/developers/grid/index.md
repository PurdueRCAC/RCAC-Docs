---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/tools/developers/05-grid/index.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: reviewed
  reviewed-against: 2.4-main @ e097e0236d
  reviewed: '2026-09-10'
  screenshots: none
---

# Accessing outside computing resources

A tool runs in a tool session on the hub's execution hosts. The session
carries the interface the user works in. Light calculations run in the
session itself. Heavier ones go to a cluster or a national resource through
the `submit` command. That keeps the session responsive, and `submit`
returns the results when the job finishes.

!!! note
    `submit` is part of the tool execution platform, which is
    separate software and is **not in this repository**. Nothing on these
    pages could be checked against the code here. The CMS holds no trace of
    the command; the only mention left in `com_tools` is
    [a migration that dropped an old `submit` sessions table](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_tools/migrations/Migration20180702134743ComToolsRemoveSubmitSessions.php).
    The material is kept as the written record and corrected where it
    contradicted itself. For what your client accepts, `submit --help` on
    your own hub is the authority.

## The pages here

Most tools now reach `submit` from a Jupyter notebook. If you are writing a
new tool, read [Submitting from a Jupyter notebook](jupyter-submit.md).
The submit command reference below explains what the options it sets
actually do.

- [Submit command](submitcmd.md) — what `submit` does, its options, and
    the parameter sweep syntax. Start here whichever way you call it.
- [Submitting from a Jupyter notebook](jupyter-submit.md) — calling
    `submit` from a cell, and the `SubmitCommand` class from the
    `hubzero.submit` library.
- [Pegasus workflow submission](pegasuswf.md) — running a workflow you
    built yourself, rather than a sweep `submit` generates for you.
- [Submitting from a Rappture tool](rappture-submit.md) — kept for hubs
    that still run Rappture tools. Rappture is deprecated; do not start a new
    tool with it.

Related reading: [Jupyter notebooks as tools](../jupyter-notebooks/index.md)
for publishing a notebook in the first place, and
[registering a tool](../../../managers/maintenance/tools.md) for the
publishing option that marks a tool as a web application.

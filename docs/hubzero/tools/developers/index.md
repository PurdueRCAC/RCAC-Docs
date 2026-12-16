---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/tools/developers/index.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: rewritten
  reviewed-against: 2.4-main @ e097e0236d
  reviewed: '2026-09-10'
  screenshots: none
---

# Tool developers

This book covers writing a program that runs on a hub's execution hosts and
appears in a member's browser. It then follows the program from the
registration form to a published resource page.

!!! important
    Two pieces of software are involved and only one of them is
    in this repository. The CMS here holds the contribution pipeline, the tool
    pages, and the session screens. Everything else is the tool platform,
    separate software installed alongside a hub: the execution hosts, the
    middleware that starts sessions, the container images, the shared file
    system, the `invoke_app` and `submit` clients, and the Rappture toolkit.
    Most of what these pages describe happens on the platform and could not be
    checked here. Each page says at the top what was checked against the CMS
    and what was carried over unchecked from the earlier documentation.

## Where to start

| Page | What it covers |
|---|---|
| [Prerequisites](prerequisites.md) | What a tool session is and the environment your tool runs in |
| [The contribution process](process.md) | The nine states a tool passes through, from the developer's side |
| [What you can publish as a tool](overview.md) | The kinds of program a hub can run: Linux GUI, Jupyter, Sim2L, R/Shiny, Dash, web application |
| [Tool repository structure](toolrepostructure.md) | The directory layout the hub expects, and starter invoke scripts |
| [Launching tools with invoke scripts](invoke.md) | The invoke script, its options, and what the CMS hands it |
| [Combining tools in one session](nanowhim.md) | Running several applications on one session desktop |
| [Accessing outside computing resources](grid/index.md) | Sending work from a session to a cluster with `submit` |
| [Accessing your home directory](accesshomedir.md) | `sftp`, WebDAV, and `filexfer` |
| [Tool paths](toolpaths/index.md) | Environment variables and where a tool reads and writes files |
| [Importing and exporting user files](fileinout.md) | `importfile` and `exportfile` |
| [Large data paths](largedatapaths.md) | Storage for data too big for a home directory |
| [Jupyter notebooks](jupyter-notebooks/index.md) | Publishing a notebook as a tool |

## The other two sides

- Hub managers run the pipeline: [Tools](../../managers/maintenance/tools.md)
    walks the states from the administrator's side and lists every field on the
    registration form.
- Hub members run the result: [Tools](../../users/tools.md) describes a
    tool session as the user sees it.
- Hub administrators configure the platform:
    [Tool administrators](../administrators.md).

## Background material

These recorded seminars are hosted on nanoHUB. They are the original source
for much of this book and are still online, though they predate the Git and
Jupyter options in the current registration form.

- [Bootcamp course for new developers](https://nanohub.org/resources/14671)
- [Overview of the tool development process](https://nanohub.org/resources/14668)
- [Using workspaces](https://nanohub.org/resources/3081)
- [Using Subversion for source code control](https://nanohub.org/resources/14669)

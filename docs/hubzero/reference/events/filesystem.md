---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/filesystem.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('filesystem.*') call sites and core/plugins/filesystem/
---

# Filesystem events

Events in the `filesystem` group. A plugin in `core/plugins/filesystem/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `filesystem.onAfterSaveFileAttachments` { #filesystem-onaftersavefileattachments }

Fired from:

- [`core/components/com_publications/models/attachments/file.php:1382`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/components/com_publications/models/attachments/file.php#L1382) with `[$pub, $configs, $elementId, $element]`

No plugin in the source tree listens for this event.

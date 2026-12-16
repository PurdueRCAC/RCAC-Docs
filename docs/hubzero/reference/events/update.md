---
tags:
- HUBzero
render_macros: false
hubzero:
  upstream: docs/reference/events/update.md
  commit: cb28d5e87fb71b3c414835b4e473ba54049c6f01
  status: generated
  source: Event::trigger('update.*') call sites and core/plugins/update/
---

# Update events

Events in the `update` group. A plugin in `core/plugins/update/` receives an event by defining a public method with the event's name; the arguments are those the call site passes, in order.

## `update.onAfterRepositoryUpdate` { #update-onafterrepositoryupdate }

No call site in the CMS fires this event; the listener may answer an event fired by another package or by an older plugin.

Listeners:

- `plg_update_cache` — [`onAfterRepositoryUpdate()`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/update/cache/cache.php)
- `plg_update_support` — [`onAfterRepositoryUpdate()`](https://github.com/hubzero/hubzero-cms/blob/cb28d5e87fb71b3c414835b4e473ba54049c6f01/core/plugins/update/support/support.php)
